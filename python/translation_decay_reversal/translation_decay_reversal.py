# translation_decay_reversal.py: Locate when an intervention effect reverses
#
# Description:
# Model an intervention that multiplies the translation rate per mRNA molecule
# by a and the mRNA decay rate by b, with 1 < a < b. Protein production rises
# at first and later falls below its initial value. Calculate the time at
# which the production rate returns to its initial value with a closed-form
# expression, and compare it with numerical integration of the balance
# equations. Locate the later times at which the protein level returns to its
# initial value and the accumulated excess production returns to zero.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with Python and SciPy installed:
#   python -B python/translation_decay_reversal/translation_decay_reversal.py
#
# Requirements:
# - Python 3.6 or later
# - SciPy 1.4.0 or later, which provides the DOP853 method of
#   scipy.integrate.solve_ivp

import math

from scipy.integrate import solve_ivp


def rate_crossing_time(level, a, b, delta):
    """Return the time at which the relative production rate falls to level."""
    return math.log(a * (b - 1) / (level * b - a)) / (b * delta)


def simulate(a, b, delta, delta_p, level=1.0, t_end=200.0):
    """Integrate the relative balance equations for 1 < a < b."""

    def rhs(t, y):
        mrna, protein, _ = y
        rate = a * mrna
        return [
            delta * (1 - b * mrna),
            delta_p * (rate - protein),
            rate - 1,
        ]

    def rate_event(t, y):
        return a * y[0] - level

    def protein_event(t, y):
        return y[1] - level

    def excess_event(t, y):
        return y[2]

    events = [rate_event, protein_event, excess_event]
    for event in events:
        # The excess starts at zero, and the protein level starts at its
        # threshold when level is 1, so only downward crossings are the
        # reversals of interest.
        event.direction = -1

    solution = solve_ivp(
        rhs, (0, t_end), [1, 1, 0], events=events,
        method="DOP853", rtol=1e-10, atol=1e-12, max_step=0.05,
    )
    rate_time, protein_time, excess_time = (
        times[0] for times in solution.t_events
    )
    return rate_time, protein_time, excess_time, max(solution.y[1])


a, b, delta, delta_p = 2, 3, 0.5, 0.1

rate, protein, excess, peak = simulate(a, b, delta, delta_p)
print(f"rate reversal (formula)     {rate_crossing_time(1, a, b, delta):.4f} h")
print(f"rate reversal (integration) {rate:.4f} h")
print(f"protein reversal            {protein:.4f} h")
print(f"excess returns to zero      {excess:.4f} h")
print(f"peak protein level          {peak:.4f}")

print(f"rate falls to 1.2           {rate_crossing_time(1.2, a, b, delta):.4f} h")
print(f"rate falls to 0.8           {rate_crossing_time(0.8, a, b, delta):.4f} h")
_, protein, _, _ = simulate(a, b, delta, delta_p, level=0.8)
print(f"protein falls to 0.8        {protein:.4f} h")
