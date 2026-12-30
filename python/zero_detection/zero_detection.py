# zero_detection.py: Calculate rate limits after zero detections
#
# Description:
# Calculate the upper limit of an occurrence rate when a check detects nothing.
# Include the lower confidence limit of the sensitivity, which is estimated by
# injecting known anomalies, and calculate the number of checks needed to keep
# the upper limit at or below a target rate.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with SciPy installed:
#   python -B python/zero_detection/zero_detection.py
#
# Requirements:
# - Python 3.7 or later
# - SciPy 1.7.0 or later, for scipy.stats.binomtest

import math

from scipy.stats import binomtest

ALPHA_SENSITIVITY = 0.025
ALPHA_RATE = 0.025


def sensitivity_lower(detected, injected, alpha=ALPHA_SENSITIVITY):
    """Return the one-sided lower confidence limit of the sensitivity."""
    result = binomtest(detected, injected, alternative="greater")
    return float(result.proportion_ci(1 - alpha, method="exact").low)


def rate_upper(n, sensitivity, alpha=ALPHA_RATE):
    """Return the upper limit of the occurrence rate after zero detections."""
    if sensitivity <= 0:
        return 1.0
    return min(1.0, (1 - alpha ** (1 / n)) / sensitivity)


def required_n(target, sensitivity, alpha=ALPHA_RATE):
    """Return the smallest number of checks that keeps the limit at target."""
    if sensitivity <= 0:
        raise ValueError("sensitivity must be greater than 0")
    return math.ceil(math.log(alpha) / math.log1p(-target * sensitivity))


if __name__ == "__main__":
    results = ((5, 5), (20, 20), (100, 100), (18, 20), (90, 100))
    for detected, injected in results:
        lower = sensitivity_lower(detected, injected)
        print(f"{detected}/{injected}: sensitivity>={lower:.1%} "
              f"rate<={rate_upper(1000, lower):.3%} "
              f"required_n={required_n(0.001, lower)}")
