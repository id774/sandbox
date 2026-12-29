# check_cost_limit.py: Calculate the cost limit for a check before verification
#
# Description:
# Decide whether to add a check that selects which answers of a language model
# to verify. Compare four policies by the expected error rate plus cost,
# calculate the check cost below which verifying only the flagged questions has
# the lowest total, and confirm the limit with a backward calculation. Compare
# decisions based on bootstrap intervals across evaluation sizes. All answers
# are synthetic.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with NumPy installed:
#   python -B python/check_cost_limit/check_cost_limit.py
#
# Requirements:
# - Python 3.6 or later, for formatted string literals
# - NumPy with numpy.random.default_rng

import numpy as np

SEED = 42
ERROR_RATE = 0.20
VERIFY_COST = 0.06
CHECK_COST = 0.01
# Rates at which verification changes answers in the synthetic data.
REPAIR_HIGH = 0.90
REPAIR_LOW = 0.10
HARM = 0.025


def count_changes(flagged, before, after):
    """Count questions by check result and by change in correctness."""
    change = np.asarray(after, dtype=int) - np.asarray(before, dtype=int)
    table = np.zeros((2, 3), dtype=int)
    np.add.at(table, (np.asarray(flagged, dtype=int), change + 1), 1)
    return table


def group_values(table):
    """Return each group's share of questions and its net gain per question."""
    total = table.sum(axis=(-2, -1))[..., np.newaxis]
    share = table.sum(axis=-1) / total
    net = (table[..., 2] - table[..., 0]) / total
    return share, net


def cost_limit(table, verify_cost):
    """Return the cost limit for verifying flagged questions only."""
    share, net = group_values(table)
    return np.minimum(net[..., 1] - verify_cost * share[..., 1],
                      verify_cost * share[..., 0] - net[..., 0])


def policy_totals(table, error_rate, verify_cost, check_cost):
    """Return the expected error rate plus cost of each policy."""
    share, net = group_values(table)
    return {
        "stop": error_rate,
        "verify all": error_rate - net.sum() + verify_cost,
        "check and stop": error_rate + check_cost,
        "verify flagged": (error_rate - net[1] + check_cost
                           + verify_cost * share[1]),
    }


def check_is_optimal(table, verify_cost, check_cost):
    """Choose the best action after the check, then decide on the check."""
    share, net = group_values(table)
    verify_change = verify_cost * share - net
    with_check = check_cost + np.minimum(verify_change, 0).sum()
    without_check = min(0, verify_change.sum())
    return with_check < without_check


def limit_interval(table, verify_cost, rng, resamples=1000):
    """Return a 95% percentile bootstrap interval for the cost limit."""
    total = table.sum()
    samples = rng.multinomial(total, table.ravel() / total, size=resamples)
    limits = cost_limit(samples.reshape(-1, 2, 3), verify_cost)
    return np.quantile(limits, [0.025, 0.975])


def decide(table, verify_cost, check_cost, rng):
    """Compare the check cost with the interval for the cost limit."""
    low, high = limit_interval(table, verify_cost, rng)
    if check_cost < low:
        return "adopt"
    if check_cost > high:
        return "reject"
    return "hold"


def expected_table(high_rate, low_rate):
    """Return expected proportions with half the questions at each rate."""
    rows = []
    for repair in (REPAIR_HIGH, REPAIR_LOW):
        gained = ERROR_RATE * repair
        lost = (1 - ERROR_RATE) * HARM
        rows.append([lost, 1 - lost - gained, gained])
    high, low = np.array(rows) / 2
    flagged = high_rate * high + low_rate * low
    return np.array([high + low - flagged, flagged])


if __name__ == "__main__":
    rates = [(1.0, 0.0), (0.8, 0.2), (0.7, 0.3), (0.6, 0.4)]
    print("Policies at each check accuracy")
    for pair in rates:
        table = expected_table(*pair)
        share, net = group_values(table)
        totals = policy_totals(table, ERROR_RATE, VERIFY_COST, CHECK_COST)
        print(pair, "gain", np.round(net / share, 3),
              f"limit {cost_limit(table, VERIFY_COST):+.3f}",
              {name: f"{value:.3f}" for name, value in totals.items()})

    print("Limits at each verification cost")
    for cost in (0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.14):
        limit = cost_limit(expected_table(0.8, 0.2), cost)
        print(f"{cost:.2f} {limit:+.3f} {CHECK_COST < limit}")

    rng = np.random.default_rng(SEED)
    mismatches = adopted = 0
    for _ in range(10000):
        low_rate, high_rate = np.sort(rng.random(2))
        table = expected_table(high_rate, low_rate)
        verify_cost, check_cost = rng.uniform(0, (0.20, 0.05))
        optimal = check_is_optimal(table, verify_cost, check_cost)
        mismatches += optimal != (check_cost < cost_limit(table, verify_cost))
        adopted += optimal
    print(f"Mismatches {mismatches} of 10000, check chosen in {adopted}")

    print("Decisions at each evaluation size")
    for pair in ((0.8, 0.2), (0.7, 0.3)):
        expected = expected_table(*pair)
        truth = CHECK_COST < cost_limit(expected, VERIFY_COST)
        for size in (200, 1000, 5000, 20000):
            rng = np.random.default_rng(SEED)
            counts = {"adopt": 0, "hold": 0, "reject": 0}
            wrong = 0
            for _ in range(1000):
                table = rng.multinomial(size, expected.ravel()).reshape(2, 3)
                counts[decide(table, VERIFY_COST, CHECK_COST, rng)] += 1
                point = CHECK_COST < cost_limit(table, VERIFY_COST)
                wrong += point != truth
            print(pair, size, f"wrong {wrong / 1000:.1%}", counts)
