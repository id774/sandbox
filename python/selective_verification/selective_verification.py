# selective_verification.py: Compare error rates after answer rejection
#
# Description:
# Compare fixed acceptance rates for correct and incorrect candidates, estimate
# sampling error, and select a score threshold under coverage and error bounds.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with Python and NumPy installed:
#   python -B python/selective_verification/selective_verification.py
#
# Requirements:
# - Python 3
# - NumPy with default_rng, Generator.beta, and array operations
#
# Verified Environment:
# Tested with Python 3.13.5 and NumPy 2.3.5 on Linux.

import numpy as np

P = 0.20
CASES = {
    "none": (1.00, 1.00),
    "indiscriminate": (0.80, 0.80),
    "A": (0.90, 0.20),
    "B": (0.70, 0.05),
    "adverse": (0.50, 0.80),
}


def theoretical(p, a, b):
    coverage = (1 - p) * a + p * b
    error = p * b
    risk = error / coverage if coverage > 0 else float("nan")
    return coverage, error, risk


def observed(correct, accepted):
    n11 = np.count_nonzero(correct & accepted)
    n10 = np.count_nonzero(correct & ~accepted)
    n01 = np.count_nonzero(~correct & accepted)
    n00 = np.count_nonzero(~correct & ~accepted)
    n = len(correct)
    coverage = (n11 + n01) / n
    error = n01 / n
    risk = n01 / (n11 + n01) if n11 + n01 else float("nan")
    a = n11 / (n11 + n10) if n11 + n10 else float("nan")
    b = n01 / (n01 + n00) if n01 + n00 else float("nan")
    return coverage, error, risk, a, b


def compare(n=100000, seed=42):
    rng = np.random.default_rng(seed)
    correct = rng.random(n) >= P
    u = rng.random(n)
    for name, (a, b) in CASES.items():
        accepted = u < np.where(correct, a, b)
        c, e, r, ah, bh = observed(correct, accepted)
        ct, et, rt = theoretical(P, a, b)
        print(f"{name:15s} C={c:.4f} E={e:.4f} R={r:.4f} "
              f"theory=({ct:.4f},{et:.4f},{rt:.4f}) "
              f"a_hat={ah:.4f} b_hat={bh:.4f}")


def sample_error():
    for n in (1000, 10000, 100000):
        errors = []
        for seed in range(100):
            rng = np.random.default_rng(seed)
            correct = rng.random(n) >= P
            accepted = rng.random(n) < np.where(correct, 0.9, 0.2)
            errors.append(abs(observed(correct, accepted)[2] - theoretical(P, 0.9, 0.2)[2]))
        print(f"n={n:6d} mean_absolute_error={np.mean(errors):.5f} "
              f"p95_absolute_error={np.percentile(errors, 95):.5f}")


def threshold_sweep(n=100000, seed=42):
    rng = np.random.default_rng(seed)
    correct = rng.random(n) >= P
    scores = np.empty(n)
    scores[correct] = rng.beta(8, 2, correct.sum())
    scores[~correct] = rng.beta(2, 8, (~correct).sum())
    rows = []
    for threshold in np.linspace(0, 1, 101):
        c, _, r, a, b = observed(correct, scores >= threshold)
        eligible = c >= 0.70 and np.isfinite(r) and r <= 0.06
        rows.append((threshold, c, r, a, b, eligible))
    eligible_rows = [row for row in rows if row[-1]]
    if eligible_rows:
        best = max(eligible_rows, key=lambda row: row[1])
        print(f"threshold={best[0]:.2f} coverage={best[1]:.4f} "
              f"risk={best[2]:.4f} a_hat={best[3]:.4f} "
              f"b_hat={best[4]:.4f}")
    else:
        print("No eligible threshold")
    return rows


if __name__ == "__main__":
    compare()
    sample_error()
    threshold_sweep()
