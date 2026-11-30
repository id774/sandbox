# ctmc_rate_estimation.py: Estimate transition rates in a two-state CTMC
#
# Description:
# Compare stationary failure occupancy and mean failure holding time, and
# recover transition rates from seeded exponential holding-time samples.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
#   python3 -B python/ctmc_rate_estimation/ctmc_rate_estimation.py
#
# Requirements:
# - Python 3.8 or later
# - Python standard library only (math and random)
#
# Verified Environment:
# Tested with Python 3.12.16 on Ubuntu 22.04.5 LTS (x86_64).
#
# Exit Status:
# - 0: All ten checks pass.
# - 1: One or more checks fail.

import math
import random


CASES = (("A", 1.0, 4.0), ("B", 2.0, 4.0), ("C", 1.0, 2.0))
SEED = 42
CYCLES = 100_000
ABS_TOL = 1e-12


def require_positive(value):
    if not math.isfinite(value) or value <= 0:
        raise ValueError("rate or duration must be finite and positive")


def stationary_probability(k_in, k_out):
    require_positive(k_in)
    require_positive(k_out)
    return k_in / (k_in + k_out)


def mean_holding_time(k_out):
    require_positive(k_out)
    return 1.0 / k_out


def recover_rates(p, tau_b):
    if not 0.0 < p < 1.0:
        raise ValueError("occupancy must be between 0 and 1")
    require_positive(tau_b)
    return p / ((1.0 - p) * tau_b), 1.0 / tau_b


def simulate(k_in, k_out, cycles=CYCLES, seed=SEED):
    require_positive(k_in)
    require_positive(k_out)
    if not isinstance(cycles, int) or cycles <= 0:
        raise ValueError("cycles must be a positive integer")
    rng = random.Random(seed)
    t_a = t_b = 0.0
    for _ in range(cycles):
        t_a += rng.expovariate(k_in)
        t_b += rng.expovariate(k_out)
    p = t_b / (t_a + t_b)
    tau_b = t_b / cycles
    return p, tau_b, *recover_rates(p, tau_b)


def close(actual, expected):
    return math.isclose(actual, expected, rel_tol=0, abs_tol=ABS_TOL)


def relative_error(actual, expected):
    return abs(actual - expected) / expected


def rejects(p, tau_b):
    try:
        recover_rates(p, tau_b)
    except ValueError:
        return True
    return False


def main():
    theory = [
        (stationary_probability(a, b), mean_holding_time(b), a, b)
        for _, a, b in CASES
    ]
    observed = [simulate(a, b) for _, a, b in CASES]
    print("case p_theory p_est tau_theory tau_est k_in_est k_out_est")
    for (name, _, _), expected, actual in zip(CASES, theory, observed):
        p, tau, _, _ = expected
        p_hat, tau_hat, a_hat, b_hat = actual
        print(f"{name} {p:.6f} {p_hat:.6f} {tau:.6f} {tau_hat:.6f} "
              f"{a_hat:.6f} {b_hat:.6f}")

    checks = {
        "V01": close(theory[0][0], 0.2),
        "V02": all(close(row[0], 1 / 3) for row in theory[1:]),
        "V03": all(close(stationary_probability(3 * a, 3 * b), p)
                   for p, _, a, b in theory),
        "V04": close(theory[1][1], 0.25) and close(theory[2][1], 0.5),
        "V05": all(close(x, y) for p, tau, a, b in theory
                   for x, y in zip(recover_rates(p, tau), (a, b))),
        "V06": all(abs(o[0] - e[0]) <= 0.01
                   for e, o in zip(theory, observed)),
        "V07": all(relative_error(o[1], e[1]) <= 0.02
                   for e, o in zip(theory, observed)),
        "V08": all(relative_error(o[i], e[i]) <= 0.02
                   for e, o in zip(theory, observed) for i in (2, 3)),
        "V09": all(rejects(p, t) for p, t in (
            (0, 1), (1, 1), (-0.1, 1), (1.1, 1), (0.5, 0),
            (0.5, -1), (float("nan"), 1), (0.5, float("inf")),
        )),
        "V10": observed == [simulate(a, b) for _, a, b in CASES],
    }
    for name, passed in checks.items():
        print(f"{name} {'PASS' if passed else 'FAIL'}")
    if not all(checks.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
