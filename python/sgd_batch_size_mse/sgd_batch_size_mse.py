# sgd_batch_size_mse.py: Compare SGD batch sizes under a fixed sample budget
#
# Description:
# Compute the closed-form mean squared error of stochastic gradient descent on
# a one-dimensional quadratic objective after N / m updates with batch size m.
# Split the error into the part of the initial error that remains and the part
# accumulated from gradient noise, and check the closed form against a seeded
# Monte Carlo simulation. A second table scales the learning rate in
# proportion to the batch size.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with Python and NumPy installed:
#   python -B python/sgd_batch_size_mse/sgd_batch_size_mse.py
#
# Requirements:
# - Python 3.6 or later
# - NumPy 1.17 or later with numpy.random.default_rng

import numpy as np

N = 256        # total number of samples
E0 = 1.0       # initial error z_0 - z*
A = 1.0        # curvature of the quadratic objective
SIGMA = 1.0    # standard deviation of the noise in one sample gradient
R = 200_000    # number of independent runs for the Monte Carlo estimate
SEED = 0


def closed_form(m, eta):
    """Return the bias term, the noise term, and their sum after N/m updates."""
    k = N // m
    q2 = (1.0 - eta * A) ** 2
    bias = q2**k * E0**2
    noise = (eta**2 * SIGMA**2 / m) * (1.0 - q2**k) / (1.0 - q2)
    return bias, noise, bias + noise


def monte_carlo(m, eta, rng):
    """Run R independent SGD sequences and return the mean squared final error."""
    e = np.full(R, E0)
    for _ in range(N // m):
        # The mean of m sample gradients has noise variance SIGMA**2 / m.
        g = A * e + rng.normal(0.0, SIGMA / np.sqrt(m), R)
        e = e - eta * g
    return np.mean(e**2)


def main():
    rng = np.random.default_rng(SEED)
    divisors = [2**i for i in range(9)]

    print("fixed learning rate eta = 0.1")
    print("   m    K      bias     noise       MSE  Monte Carlo")
    for m in divisors:
        bias, noise, mse = closed_form(m, 0.1)
        mc = monte_carlo(m, 0.1, rng)
        print(f"{m:4d} {N // m:4d} {bias:9.6f} {noise:9.6f} {mse:9.6f} {mc:12.6f}")

    print()
    print("learning rate proportional to m, eta = 0.1 * m / 8")
    print("   m    K    eta  eta*A      bias     noise       MSE")
    for m in divisors[3:]:
        eta = 0.1 * m / 8
        if eta * A >= 2.0:
            print(f"{m:4d} {N // m:4d} {eta:6.2f} {eta * A:6.2f}  unstable because eta*A >= 2")
            continue
        bias, noise, mse = closed_form(m, eta)
        print(f"{m:4d} {N // m:4d} {eta:6.2f} {eta * A:6.2f} {bias:9.6f} {noise:9.6f} {mse:9.6f}")


if __name__ == "__main__":
    main()
