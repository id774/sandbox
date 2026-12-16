# wasserstein_distribution_comparison.py: Compare distributions with Wasserstein distances
#
# Description:
# Compare means, variances, and first- and second-order Wasserstein distances
# for one-dimensional discrete distributions, check the inequalities that
# relate them, and test a difference-detection condition based on estimation
# error bounds in a seeded simulation with known true distributions.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with Python, NumPy, and SciPy
# installed:
#   python -B python/wasserstein_distribution_comparison/wasserstein_distribution_comparison.py
#
# Requirements:
# - Python 3
# - NumPy with numpy.random.default_rng
# - SciPy with scipy.stats.wasserstein_distance accepting value weights

import numpy as np
from scipy.stats import wasserstein_distance


def normalize(values, weights):
    values = np.asarray(values, dtype=float)
    weights = np.asarray(weights, dtype=float)
    order = np.argsort(values)
    return values[order], weights[order] / weights.sum()


def wp(x, a, y, b, p):
    """Compute the order-p Wasserstein distance between 1-D discrete distributions from their quantile functions."""
    x, a = normalize(x, a)
    y, b = normalize(y, b)
    ca, cb = np.cumsum(a), np.cumsum(b)
    qs = np.unique(np.concatenate([ca, cb]))
    qx = x[np.clip(np.searchsorted(ca, qs, side="left"), 0, len(x) - 1)]
    qy = y[np.clip(np.searchsorted(cb, qs, side="left"), 0, len(y) - 1)]
    widths = np.diff(np.concatenate([[0.0], qs]))
    return np.sum(widths * np.abs(qx - qy) ** p) ** (1 / p)


def moments(x, a):
    x, a = normalize(x, a)
    m = np.sum(a * x)
    return m, np.sqrt(np.sum(a * (x - m) ** 2))


def empirical(samples):
    values, counts = np.unique(samples, return_counts=True)
    return values, counts


rng = np.random.default_rng(0)
TOL = 1e-9

# Check that wp with p=1 matches SciPy's W1
diff = 0.0
for _ in range(2000):
    x, y = rng.random(5), rng.random(4)
    a, b = rng.random(5), rng.random(4)
    diff = max(diff, abs(wp(x, a, y, b, 1) - wasserstein_distance(x, y, a, b)))
print(f"Max |wp(p=1) - SciPy W1| over 2000 cases: {diff:.1e}")

# Compare distributions that share the mean or the variance
A = ([80], [1])
B = ([50, 110], [1, 1])
C = ([60, 100], [1, 1])
D = ([40, 80, 120], [1, 6, 1])
for name, P, Q in [("A vs B", A, B), ("C vs D", C, D)]:
    (m0, s0), (m1, s1) = moments(*P), moments(*Q)
    print(f"{name}: mean {m0:.0f} / {m1:.0f}, variance {s0**2:.0f} / {s1**2:.0f}, "
          f"W1 = {wp(*P, *Q, 1):.1f}, W2 = {wp(*P, *Q, 2):.1f}")

# Check |dm| <= W1 and W2^2 >= dm^2 + ds^2
ok = True
for _ in range(2000):
    x, y = rng.random(5), rng.random(4)
    a, b = rng.random(5), rng.random(4)
    (m0, s0), (m1, s1) = moments(x, a), moments(y, b)
    ok &= abs(m1 - m0) <= wp(x, a, y, b, 1) + TOL
    ok &= wp(x, a, y, b, 2) ** 2 >= (m1 - m0) ** 2 + (s1 - s0) ** 2 - TOL
print(f"|dm| <= W1 and W2^2 >= dm^2 + ds^2 hold in all 2000 cases: {ok}")

# Detect a difference from estimated distributions with known true distributions
for label, P, Q in [("C vs D", C, D), ("C vs C", C, C)]:
    for n in [100, 1000, 10000]:
        hat0 = empirical(rng.choice(P[0], n, p=np.asarray(P[1]) / sum(P[1])))
        hat1 = empirical(rng.choice(Q[0], n, p=np.asarray(Q[1]) / sum(Q[1])))
        w_hat = wp(*hat0, *hat1, 1)
        e_sum = wp(*hat0, *P, 1) + wp(*hat1, *Q, 1)
        print(f"{label}, n = {n}: estimated W1 = {w_hat:.3f}, "
              f"error bound e0 + e1 = {e_sum:.3f}, "
              f"difference detected: {w_hat > e_sum + TOL}")

# Detect a difference in standard deviation using errors measured by W2
for label, P, Q in [("A vs B", A, B), ("C vs D", C, D)]:
    hat0 = empirical(rng.choice(P[0], 1000, p=np.asarray(P[1]) / sum(P[1])))
    hat1 = empirical(rng.choice(Q[0], 1000, p=np.asarray(Q[1]) / sum(Q[1])))
    ds_hat = abs(moments(*hat1)[1] - moments(*hat0)[1])
    e2_sum = wp(*hat0, *P, 2) + wp(*hat1, *Q, 2)
    print(f"{label}, n = 1000: estimated |s1 - s0| = {ds_hat:.3f}, "
          f"error bound e0 + e1 by W2 = {e2_sum:.3f}, "
          f"difference detected: {ds_hat > e2_sum + TOL}")

# W1 shrinks while the variance diverges
for t in [0.1, 0.01, 0.001]:
    X = ([0, t ** -2], [1 - t ** 3, t ** 3])
    m, s = moments(*X)
    print(f"theta = {t}: mean {m:.3f}, variance {s**2:.6f}, "
          f"W1 = {wp(*X, [0], [1], 1):.3f}, W2 = {wp(*X, [0], [1], 2):.3f}")

# On a common bounded interval [0, 1], W2^2 <= (b - a) W1
ok = all(
    wp(x, a, y, b, 2) ** 2 <= 1.0 * wp(x, a, y, b, 1) + TOL
    for x, y, a, b in (
        (rng.random(5), rng.random(4), rng.random(5), rng.random(4))
        for _ in range(2000)
    )
)
print(f"W2^2 <= (b - a) W1 on [0, 1] holds in all 2000 cases: {ok}")
