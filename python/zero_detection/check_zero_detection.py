# check_zero_detection.py: Check rate limits after zero detections
#
# Description:
# Compare the functions in zero_detection.py with closed forms and boundary
# conditions. Simulate the zero-detection ratio when the sensitivity is known
# and when it is omitted, and calculate the largest error rate of the procedure
# that includes the injection test.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with NumPy and SciPy installed:
#   python -B python/zero_detection/check_zero_detection.py
#
# Requirements:
# - Python 3.7 or later
# - NumPy 1.17 or later, for numpy.random.default_rng
# - SciPy 1.7.0 or later, for scipy.stats.binomtest

import math

import numpy as np
from scipy.stats import binom

from zero_detection import rate_upper, required_n, sensitivity_lower

N = 1000
ALPHA = 0.05
TRIALS = 2_000_000
SEED = 42


def check_functions():
    """Compare the functions with closed forms and boundary conditions."""
    for injected in (5, 20, 100):
        assert math.isclose(sensitivity_lower(injected, injected),
                            0.025 ** (1 / injected), rel_tol=1e-9)
    assert sensitivity_lower(0, 20) == 0
    assert rate_upper(N, 0) == 1
    for sensitivity in (1.0, 0.9, 0.5, 0.1):
        n = required_n(0.001, sensitivity)
        assert rate_upper(n, sensitivity) <= 0.001
        assert rate_upper(n - 1, sensitivity) > 0.001


def simulate(rng, rate, sensitivity):
    """Return the zero-detection ratio and the mean number of misses."""
    occurred = rng.binomial(N, rate, TRIALS)
    detected = rng.binomial(occurred, sensitivity)
    zero = detected == 0
    return zero.mean(), occurred[zero].mean()


def worst_overall_error():
    """Return the largest error rate, including the sensitivity test."""
    worst = 0.0
    for injected in (5, 20, 100):
        counts = np.arange(injected + 1)
        limits = np.array([rate_upper(N, sensitivity_lower(int(d), injected))
                           for d in counts])
        # The error rate peaks just above one of the reported limits.
        rates = np.unique(limits[limits < 1]) * (1 + 1e-9)
        for sensitivity in np.linspace(0.01, 1.0, 100):
            weights = binom.pmf(counts, injected, sensitivity)
            for rate in rates:
                error = (weights[limits < rate].sum()
                         * (1 - rate * sensitivity) ** N)
                worst = max(worst, error)
    return worst


if __name__ == "__main__":
    check_functions()
    rng = np.random.default_rng(SEED)
    for label, known in (("known", True), ("omitted", False)):
        for sensitivity in (1.0, 0.5, 0.1):
            rate = rate_upper(N, sensitivity if known else 1.0, ALPHA)
            zero, missed = simulate(rng, rate, sensitivity)
            print(f"{label:7} sensitivity={sensitivity:4.0%} rate={rate:.3%} "
                  f"zero={zero:.2%} missed={missed:.2f}")
    print(f"worst_overall_error={worst_overall_error():.2%}")
