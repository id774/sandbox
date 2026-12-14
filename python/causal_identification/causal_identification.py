# causal_identification.py: Distinguish causal models through interventions
#
# Description:
# Compare observational statistics and intervention effects for two linear
# Gaussian models with the same observational distribution.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with Python and NumPy installed:
#   python -B python/causal_identification/causal_identification.py
#
# Requirements:
# - Python 3
# - NumPy with numpy.random.default_rng
#
# Verified Environment:
# Tested with Python 3.13.5 and NumPy 2.3.5.

import numpy as np


def observe_a(rng, n):
    x, ey = rng.standard_normal((2, n))
    return x, 0.8 * x + 0.6 * ey


def observe_b(rng, n):
    z, ex, ey = rng.standard_normal((3, n))
    return (
        np.sqrt(0.8) * z + np.sqrt(0.2) * ex,
        np.sqrt(0.8) * z + np.sqrt(0.2) * ey,
    )


def intervene_a(rng, n, value):
    return 0.8 * value + 0.6 * rng.standard_normal(n)


def intervene_b(rng, n, value):
    z, ey = rng.standard_normal((2, n))
    return np.sqrt(0.8) * z + np.sqrt(0.2) * ey


def observational_stats(x, y):
    design = np.column_stack((np.ones(x.size), x))
    intercept, slope = np.linalg.lstsq(design, y, rcond=None)[0]
    residual = y - (intercept + slope * x)
    r2 = 1 - np.sum(residual ** 2) / np.sum((y - y.mean()) ** 2)
    return (
        x.mean(), y.mean(), x.var(ddof=1), y.var(ddof=1),
        np.cov(x, y, ddof=1)[0, 1], np.corrcoef(x, y)[0, 1],
        slope, r2,
    )


def main():
    rng = np.random.default_rng(42)
    models = (("A", observe_a, intervene_a), ("B", observe_b, intervene_b))
    for n in (100, 10_000, 1_000_000):
        print(f"n={n}")
        for name, observe, intervene in models:
            stats = observational_stats(*observe(rng, n))
            print(name, "obs", " ".join(f"{v:.5f}" for v in stats))
            means, variances = [], []
            for value in (-2, 0, 2):
                y = intervene(rng, n, value)
                mean, var = y.mean(), y.var(ddof=1)
                means.append(mean)
                variances.append(var)
                print(f"{name} do({value:+d}) {mean:.5f} {var:.5f} {np.sqrt(var / n):.5f}")
            effect = (means[2] - means[0]) / 4
            se = np.sqrt((variances[0] + variances[2]) / n) / 4
            lo, hi = effect - 1.96 * se, effect + 1.96 * se
            print(f"{name} effect {effect:.5f} {se:.5f} {lo:.5f} {hi:.5f}")


if __name__ == "__main__":
    main()
