# self_correction.py: Evaluate accuracy changes after one self-correction pass
#
# Description:
# Count how answers change between correct and wrong when a language model
# revises them once, estimate the transition rates, and decide whether to adopt
# the revision with an exact binomial test. Compare the results across initial
# accuracies and evaluation sizes with synthetic data.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with NumPy and SciPy installed:
#   python -B python/self_correction/self_correction.py
#
# Requirements:
# - Python 3.7 or later
# - NumPy with numpy.random.default_rng and Generator.multinomial
# - SciPy 1.7.0 or later, which provides scipy.stats.binomtest

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from scipy.stats import binomtest

ALPHA = 0.05
SEED = 42
FIX_RATE = 0.40
BREAK_RATE = 0.15


@dataclass(frozen=True)
class Transitions:
    """Counts of questions grouped by correctness before and after revision."""

    kept: int  # correct before, correct after
    broken: int  # correct before, wrong after
    fixed: int  # wrong before, correct after
    missed: int  # wrong before, wrong after


def tally(before, after):
    """Pair the results by question ID and count the four transitions."""
    if before.keys() != after.keys():
        raise ValueError("before and after must contain the same question IDs")
    pairs = [(before[key], after[key]) for key in before]
    return Transitions(
        kept=pairs.count((True, True)),
        broken=pairs.count((True, False)),
        fixed=pairs.count((False, True)),
        missed=pairs.count((False, False)),
    )


def estimate(t):
    """Return p, q, and r, using None for a rate that has no denominator."""
    correct = t.kept + t.broken
    wrong = t.fixed + t.missed
    total = correct + wrong
    p = correct / total if total else None
    q = t.fixed / wrong if wrong else None
    r = t.broken / correct if correct else None
    return p, q, r


def boundary(q, r):
    """Return the initial accuracy that revision leaves unchanged."""
    if q is None or r is None or q + r == 0:
        return None
    return q / (q + r)


@lru_cache(maxsize=None)
def judge(fixed, broken):
    """Return the exact two-sided p-value and the resulting decision."""
    changed = fixed + broken
    if changed == 0:
        return 1.0, "hold"
    p_value = float(binomtest(fixed, changed, 0.5).pvalue)
    if p_value >= ALPHA:
        return p_value, "hold"
    return p_value, "adopt" if fixed > broken else "reject"


def cell_probabilities(p, q, r):
    """Return probabilities in the order kept, broken, fixed, missed."""
    return [p * (1 - r), p * r, (1 - p) * q, (1 - p) * (1 - q)]


def compare_initial_accuracy(size=100_000):
    """Compare theoretical and simulated accuracy after one revision."""
    rng = np.random.default_rng(SEED)
    limit = boundary(FIX_RATE, BREAK_RATE)
    print(f"boundary={limit:.4f}")
    for p in (0.50, 0.60, limit, 0.80, 0.90):
        cells = cell_probabilities(p, FIX_RATE, BREAK_RATE)
        kept, broken, fixed, _ = rng.multinomial(size, cells)
        theory = cells[0] + cells[2]
        before = (kept + broken) / size
        after = (kept + fixed) / size
        print(f"p={p:.4f} theory={theory:.4f} "
              f"before={before:.4f} after={after:.4f}")


def compare_sample_size(trials=10_000):
    """Count the decisions made when the same evaluation is repeated."""
    rng = np.random.default_rng(SEED)
    cells = cell_probabilities(0.80, FIX_RATE, BREAK_RATE)
    for size in (100, 200, 500, 1000):
        fixed, broken = round(size * cells[2]), round(size * cells[1])
        p_value, decision = judge(fixed, broken)
        counts = {"adopt": 0, "hold": 0, "reject": 0}
        for row in rng.multinomial(size, cells, size=trials):
            counts[judge(int(row[2]), int(row[1]))[1]] += 1
        rates = {name: count / trials for name, count in counts.items()}
        print(f"n={size} fixed={fixed} broken={broken} "
              f"p_value={p_value:.4f} decision={decision} rates={rates}")


if __name__ == "__main__":
    compare_initial_accuracy()
    compare_sample_size()
