# growth_identification.py: Identify the sources of growth by intervention
#
# Description:
# Build three models with the same growth before external support stops and
# compare their growth afterward. Recover the self-reinforcement coefficient
# when the depreciation rate is known, and recover both coefficients from the
# growth rates at two resource levels. Show how the difference between the
# resource levels affects the estimation error caused by measurement errors.
# All values are assumptions, and the measurement errors are fixed.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with NumPy installed:
#   python -B python/growth_identification/growth_identification.py
#
# Requirements:
# - Python 3.6 or later, for formatted string literals
# - NumPy

import numpy as np


def simulate(eta, delta, resources, external):
    """Return the capacity at each observation time."""
    capacity = np.ones(len(resources) + 1)
    for t, resource in enumerate(resources):
        output = capacity[t] * resource
        capacity[t + 1] = (
            (1 - delta) * capacity[t] + external[t] + eta * output
        )
    return capacity


def growth_rate(eta, delta, resource):
    """Measure growth from two consecutive capacities without support."""
    capacity = simulate(eta, delta, [resource], [0.0])
    return capacity[1] / capacity[0] - 1


def main():
    stop = 5
    end = 10
    resources = np.ones(end)
    baseline = 1.1 ** np.arange(stop + 1)

    for eta in (0.0, 0.04, 0.10):
        # Keep the pre-intervention trajectory identical in all models.
        external = np.zeros(end)
        external[:stop] = (0.1 - eta) * baseline[:-1]
        capacity = simulate(eta, 0.0, resources, external)
        np.testing.assert_allclose(capacity[:stop + 1], baseline)
        np.testing.assert_allclose(
            capacity[stop:], baseline[-1] * (1 + eta) ** np.arange(6)
        )
        rate = capacity[stop + 1] / capacity[stop] - 1
        print(f"eta={eta:.2f}: B5={capacity[stop]:.5f}, "
              f"g={rate:.5f}, B10={capacity[end]:.5f}")

    eta, delta = 0.08, 0.03
    g1 = growth_rate(eta, delta, 1.0)
    g2 = growth_rate(eta, delta, 2.0)
    recovered_eta = g1 + delta
    np.testing.assert_allclose(recovered_eta, eta)
    print(f"Known delta: eta={recovered_eta:.5f}")

    fixed = np.array([[1.0, -1.0], [1.0, -1.0]])
    varied = np.array([[1.0, -1.0], [2.0, -1.0]])
    fixed_rank = np.linalg.matrix_rank(fixed)
    varied_rank = np.linalg.matrix_rank(varied)
    if fixed_rank != 1 or varied_rank != 2:
        raise AssertionError("Unexpected matrix rank.")
    alternative = growth_rate(0.10, 0.05, 1.0)
    np.testing.assert_allclose(alternative, g1)
    print(f"Fixed R: rank={fixed_rank}, g={g1:.5f}, "
          f"alternative g={alternative:.5f}")

    estimated = np.linalg.solve(varied, [g1, g2])
    np.testing.assert_allclose(estimated, [eta, delta])
    print(f"Varied R: rank={varied_rank}, "
          f"eta={estimated[0]:.5f}, delta={estimated[1]:.5f}")

    # Apply opposite measurement errors to the two growth rates.
    for gap in (0.01, 0.1, 0.5, 1.0):
        resource2 = 1.0 + gap
        measured1 = g1 - 0.001
        measured2 = growth_rate(eta, delta, resource2) + 0.001
        estimate = (measured2 - measured1) / gap
        error = estimate - eta
        np.testing.assert_allclose(error, 0.002 / gap)
        print(f"R gap={gap:.2f}: eta={estimate:.5f}, "
              f"error={error:.5f}")


if __name__ == "__main__":
    main()
