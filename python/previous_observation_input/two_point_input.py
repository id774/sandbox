# two_point_input.py: Compare one-point and two-point inputs for prediction
#
# Description:
# Predict the next observation of a two-variable linear system when one
# variable cannot be observed. Fit linear predictions that use the current
# observation alone or together with the previous one, compare their errors
# with and without observation noise, and report the matrix rank for a single
# training series.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with Python and NumPy installed:
#   python -B python/previous_observation_input/two_point_input.py
#
# Requirements:
# - Python 3.6 or later, for formatted string literals
# - NumPy with numpy.random.default_rng

import numpy as np

A = 0.8
B = 0.5
D = 0.9
SEED = 42
SERIES = 1000
STEPS = 10
NOISE_LEVELS = (0.0, 0.01, 0.05, 0.1, 0.2)
EXACT = np.array([A + D, -A * D])


def simulate(x, y, steps):
    """Return the observed values, with one row for each series."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    observed = [x]
    for _ in range(steps):
        x, y = A * x + B * y, D * y
        observed.append(x)
    return np.stack(observed, axis=1)


def inputs(observed, points):
    """Return input rows built from one or two consecutive observations."""
    # Both input types use the same target times so that their errors
    # are compared on the same set of predictions.
    current = observed[:, 1:-1].ravel()
    previous = observed[:, :-2].ravel()
    columns = [current, previous][:points]
    return np.column_stack(columns)


def targets(observed):
    """Return the observation that follows each input row."""
    return observed[:, 2:].ravel()


def rmse(error):
    """Return the root mean square of the prediction errors."""
    return np.sqrt(np.mean(error ** 2))


def compare_two_series():
    """Show two series that share the same first observation."""
    first, second = simulate([1.0, 1.0], [0.0, 1.0], 3)
    print("== Two series with the same first observation ==")
    print("t  y0=0   y0=1   bound")
    for t, (p, q) in enumerate(zip(first, second)):
        print(f"{t}  {p:.3f}  {q:.3f}  {abs(p - q) / 2:.4f}")


def compare_inputs(train, test):
    """Fit both input types without noise and compare their errors."""
    print("\n== Errors without observation noise ==")
    print("points  coefficients        max error  rmse")
    for points in (1, 2):
        coef = np.linalg.lstsq(inputs(train, points), targets(train),
                               rcond=None)[0]
        error = inputs(test, points) @ coef - targets(test)
        text = np.array2string(coef, precision=4, floatmode="fixed")
        print(f"{points}       {text:18}  {np.abs(error).max():.2e}   "
              f"{rmse(error):.2e}")
        if points == 2:
            assert np.allclose(coef, EXACT, rtol=0, atol=1e-12)
            assert np.abs(error).max() < 1e-12


def compare_noise(rng, train, test):
    """Compare the errors for each level of observation noise."""
    print("\n== RMSE with observation noise ==")
    print("sigma  one point  two points  two points, fixed  fitted pair")
    for sigma in NOISE_LEVELS:
        noisy_train = train + sigma * rng.standard_normal(train.shape)
        noisy_test = test + sigma * rng.standard_normal(test.shape)
        errors = []
        for points in (1, 2):
            coef = np.linalg.lstsq(inputs(noisy_train, points),
                                   targets(noisy_train), rcond=None)[0]
            errors.append(rmse(inputs(noisy_test, points) @ coef
                               - targets(test)))
        fixed = rmse(inputs(noisy_test, 2) @ EXACT - targets(test))
        print(f"{sigma:.2f}   {errors[0]:.4f}     {errors[1]:.4f}      "
              f"{fixed:.4f}             {coef[0]:.3f}, {coef[1]:.3f}")


def check_rank():
    """Fit the two-point input to a single series and report the rank."""
    print("\n== Two-point input fitted to a single series ==")
    for y0 in (0.0, 1.0):
        series = simulate([1.0], [y0], STEPS)
        coef, _, rank, _ = np.linalg.lstsq(inputs(series, 2),
                                           targets(series), rcond=None)
        print(f"y0={y0:.0f}  rank={rank}  "
              f"coefficients={coef[0]:.4f}, {coef[1]:.4f}")


def main():
    """Run all comparisons with fixed random numbers."""
    rng = np.random.default_rng(SEED)
    train = simulate(*rng.uniform(-1, 1, (2, SERIES)), STEPS)
    test = simulate(*rng.uniform(-1, 1, (2, SERIES)), STEPS)
    compare_two_series()
    compare_inputs(train, test)
    compare_noise(rng, train, test)
    check_rank()


if __name__ == "__main__":
    main()
