# differential_privacy_clipping.py: Optimize private mean clipping thresholds
#
# Description:
# Compute the expected squared error of a clipped mean released with Laplace
# noise, select grid-optimal clipping thresholds for three input
# distributions, and compare the analytical error with a seeded Monte Carlo
# simulation.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with Python and NumPy installed:
#   python -B python/differential_privacy_clipping/differential_privacy_clipping.py
#
# Requirements:
# - Python 3
# - NumPy with numpy.random.default_rng

import numpy as np

B = 100.0
EPSILON = 1.0
TRIALS = 100_000
BATCH = 500
P = 0.001
GRID = np.arange(1, 10_001) / 100


def sample_distribution(rng, name, shape):
    if name == "C":
        return rng.uniform(0, B, size=shape)
    x = rng.uniform(0, 1, size=shape)
    if name == "B":
        x[rng.random(shape) < P] = B
    return x


def clipping_moments(name, c):
    a = B if name == "C" else 1.0
    t = np.maximum(a - c, 0)
    m1 = t**2 / (2 * a)
    m2 = t**3 / (3 * a)
    if name == "B":
        t = np.maximum(B - c, 0)
        m1 = (1 - P) * m1 + P * t
        m2 = (1 - P) * m2 + P * t**2
    return m1, m2


def laplace_scale(n, c, epsilon):
    return c / (n * epsilon)


def theoretical_mse(name, n, c, epsilon):
    m1, m2 = clipping_moments(name, c)
    clip = m1**2 + (m2 - m1**2) / n
    noise = 2 * laplace_scale(n, c, epsilon)**2
    return clip, noise, clip + noise


def private_mean(rng, x, c, epsilon):
    n = x.shape[-1]
    return np.minimum(x, c).mean(axis=-1) + rng.laplace(
        0, laplace_scale(n, c, epsilon), size=x.shape[:-1]
    )


def find_optimal_threshold(name, n, epsilon):
    _, _, mse = theoretical_mse(name, n, GRID, epsilon)
    return float(GRID[np.argmin(mse)])


def simulate_mse(rng, name, n, thresholds, epsilon):
    losses = np.empty((len(thresholds), TRIALS))
    for start in range(0, TRIALS, BATCH):
        stop = min(start + BATCH, TRIALS)
        x = sample_distribution(rng, name, (stop - start, n))
        mean = x.mean(axis=1)
        for i, c in enumerate(thresholds):
            y = private_mean(rng, x, c, epsilon)
            losses[i, start:stop] = (y - mean)**2
    return losses.mean(axis=1), losses.std(axis=1, ddof=1) / np.sqrt(TRIALS)


def main():
    rng = np.random.default_rng(42)
    n = 1000
    print("distribution c clip noise theory measured se z")
    for name, representative in [("A", 0.5), ("B", 25.0), ("C", 50.0)]:
        best = find_optimal_threshold(name, n, EPSILON)
        thresholds = [B, best, representative]
        measured, se = simulate_mse(rng, name, n, thresholds, EPSILON)
        for c, observed, error in zip(thresholds, measured, se):
            clip, noise, theory = theoretical_mse(name, n, c, EPSILON)
            z = (observed - theory) / error
            print(f"{name} {c:.2f} {clip:.6e} {noise:.6e} "
                  f"{theory:.6e} {observed:.6e} {error:.6e} {z:+.3f}")
    print("n distribution c theory")
    for n in (100, 1000, 10000):
        for name in ("A", "B", "C"):
            c = find_optimal_threshold(name, n, EPSILON)
            _, _, mse = theoretical_mse(name, n, c, EPSILON)
            print(f"{n} {name} {c:.2f} {mse:.6e}")


if __name__ == "__main__":
    main()
