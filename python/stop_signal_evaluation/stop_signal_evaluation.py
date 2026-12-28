# stop_signal_evaluation.py: Evaluate a signal for stopping model reasoning
#
# Description:
# Compare the answers obtained by stopping at a signal with the answers
# obtained by continuing the reasoning of a language model. Estimate the rates
# at which wrong answers become correct and correct answers become wrong,
# calculate the net value of continuing with a confidence interval, and
# calculate the number of questions needed to tell that value from zero. The
# two conditions use synthetic data.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root:
#   python -B python/stop_signal_evaluation/stop_signal_evaluation.py
#
# Requirements:
# - Python 3.8 or later, which provides statistics.NormalDist
# - Python standard library only

from math import ceil
from statistics import NormalDist, mean, stdev


def summarize(rows, loss_per_token):
    """Return the repair rate, harm rate, net value, and its 95% interval."""
    wrong = [after for before, after, _ in rows if not before]
    right = [after for before, after, _ in rows if before]
    values = [after - before - loss_per_token * tokens
              for before, after, tokens in rows]
    value = mean(values)
    margin = NormalDist().inv_cdf(0.975) * stdev(values) / len(values) ** 0.5
    return {
        "repair": mean(wrong) if wrong else None,
        "harm": 1 - mean(right) if right else None,
        "value": value,
        "interval": (value - margin, value + margin),
    }


def required_questions(gained, lost, cost, power=0.8):
    """Return the number of questions needed to tell the net value from zero."""
    gain = gained - lost
    variance = gained + lost - gain ** 2
    z = NormalDist().inv_cdf(0.975) + NormalDist().inv_cdf(power)
    return ceil(z ** 2 * variance / (gain - cost) ** 2)


TOKENS = 6400
COST = 0.02
WRONG, CORRECT = 200, 800
# Questions that change from wrong to correct and from correct to wrong.
CONDITIONS = {"A": (100, 40), "B": (20, 40)}

if __name__ == "__main__":
    questions = WRONG + CORRECT
    for name, (gained, lost) in CONDITIONS.items():
        rows = ([(0, 1, TOKENS)] * gained
                + [(0, 0, TOKENS)] * (WRONG - gained)
                + [(1, 0, TOKENS)] * lost
                + [(1, 1, TOKENS)] * (CORRECT - lost))
        result = summarize(rows, COST / TOKENS)
        low, high = result["interval"]
        needed = required_questions(gained / questions, lost / questions, COST)
        print(f"{name}: repair={result['repair']:.2f} "
              f"harm={result['harm']:.2f} value={result['value']:+.3f} "
              f"interval=[{low:+.3f}, {high:+.3f}] questions={needed}")
