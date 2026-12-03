# warning_threshold.py: Compare warning activation and release thresholds
#
# Description:
# Compare single-threshold and two-threshold warning decisions under fixed
# probabilities, asymmetric error losses, and switching costs.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
#   python3 -B python/warning_threshold/warning_threshold.py
#
# Requirements:
# - Python 3.1 or later (automatic field numbering in str.format)
# - Built-in Python functionality only
#
# Exit Status:
# - 0: All eleven checks pass and the comparison is printed.
# - Nonzero: An unhandled error, including a failed check.

FN = 9
FP = 1
SCALE = 100
EVAL_COST = 50
PROBABILITIES = [2, 9, 11, 9, 11, 9, 12, 16, 13, 8, 4]


def risk(p, state):
    return FP * (SCALE - p) if state else FN * p


def choose(p, previous, cost, allowed=(0, 1)):
    if not 0 <= p <= SCALE or previous not in (0, 1) or cost < 0:
        raise ValueError("invalid probability, state or cost")
    if not allowed or any(k not in (0, 1) for k in allowed):
        raise ValueError("invalid allowed states")
    if len(set(allowed)) == 1:
        return allowed[0]
    gap = (FN + FP) * p - SCALE * FP
    if previous == 0:
        return int(gap > cost)
    return int(gap >= -cost)


def simulate(probabilities, decision_cost, evaluation_cost):
    previous = 0
    states = []
    switches = errors = 0
    for p in probabilities:
        state = choose(p, previous, decision_cost)
        errors += risk(p, state)
        switches += abs(state - previous)
        states.append(state)
        previous = state
    switching = switches * evaluation_cost
    return states, switches, errors, switching, errors + switching


def check(condition, name):
    if not condition:
        raise AssertionError(name)


def verify():
    check(all(choose(p, k, 0) == (k if p == 10 else int(p > 10))
              for p in range(101) for k in (0, 1)), "V01")
    check([choose(p, 0, 50) for p in (14, 15, 16)] == [0, 0, 1], "V02")
    check([choose(p, 1, 50) for p in (4, 5, 6)] == [0, 1, 1], "V03")
    check(all(choose(p, k, 50) == k
              for p in range(5, 16) for k in (0, 1)), "V04")
    check(all(choose(p, k, 50) == p // 100
              for p in (0, 100) for k in (0, 1)), "V05")
    check(all(choose(p, 1, c) == 1
              for p in range(101) for c in (100, 200)), "V06")
    check(all(choose(p, 0, c) == 0
              for p in range(101) for c in (900, 1000)), "V07")
    check(simulate(PROBABILITIES, 0, 50) ==
          ([0, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0], 6, 806, 300, 1106)
          and simulate(PROBABILITIES, 50, 50) ==
          ([0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0], 2, 866, 100, 966), "V08")
    check(choose(0, 1, 50, (1,)) == 1
          and choose(100, 0, 50, (0,)) == 0
          and choose(100, 0, 50, (1,)) == 1
          and choose(0, 1, 50, (0,)) == 0, "V09")
    try:
        choose(0, 0, 50, ())
    except ValueError:
        pass
    else:
        raise AssertionError("V09 empty allowed states")
    check(simulate([14] * 3, 50, 50)[-1] == 378
          and 3 * risk(14, 1) + 50 == 308, "V10")
    # Compare the threshold implementation with direct loss minimization.
    for cost in (0, 20, 50, 100, 200, 900, 1000):
        for p in range(101):
            for previous in (0, 1):
                for allowed in ((0,), (1,), (0, 1)):
                    expected = min(
                        allowed,
                        key=lambda k: (risk(p, k) + cost * abs(k - previous),
                                       k != previous),
                    )
                    check(choose(p, previous, cost, allowed) == expected, "V11")


def decimal(value):
    return '{}.{:02d}'.format(*divmod(value, SCALE))


def main():
    verify()
    print("V01-V11: PASS")
    print("cost states switches error switching total")
    for cost in (0, 20, 50, 100, 200):
        states, n, errors, switching, total = simulate(
            PROBABILITIES, cost, EVAL_COST
        )
        print(decimal(cost), ''.join(map(str, states)), n,
              decimal(errors), decimal(switching), decimal(total))
    print("three updates:", decimal(simulate([14] * 3, 50, 50)[-1]),
          decimal(3 * risk(14, 1) + 50))


if __name__ == "__main__":
    main()
