# hidden_variable_history.py: Compare histories that replace a hidden variable
#
# Description:
# Predict the next value of a two-variable linear system when one variable
# cannot be observed. Calculate how many past observations are sufficient when
# older ones are omitted, and compare the largest prediction errors with those
# obtained by restoring the hidden variable from two consecutive observations.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root:
#   python -B python/hidden_variable_history/hidden_variable_history.py
#
# Requirements:
# - Python 3.6 or later, for formatted string literals

A, B, J, D = 0.8, 0.5, -0.56, 0.9
INITIAL_X, INITIAL_Y = 1.0, 1.0
STEPS = 5000
TOLERANCE = 0.01
X_BOUND = 1.32


def simulate():
    """Return the observed values generated with the internal variable."""
    observed = [INITIAL_X]
    x, y = INITIAL_X, INITIAL_Y
    for _ in range(STEPS):
        x, y = A * x + B * y, J * x + D * y
        observed.append(x)
    return observed


def smallest_exponent(scale, limit):
    """Return the smallest n such that scale * D**n does not exceed limit."""
    n = 0
    while scale * D ** n > limit:
        n += 1
    return n


def truncated_prediction(observed, t, length):
    """Predict the next value from a finite number of past values."""
    history = sum(B * D ** k * J * observed[t - 1 - k]
                  for k in range(length))
    return A * observed[t] + history


def restored_prediction(observed, t):
    """Predict the next value by restoring the internal variable."""
    previous_y = (observed[t] - A * observed[t - 1]) / B
    current_y = J * observed[t - 1] + D * previous_y
    return A * observed[t] + B * current_y


def main():
    observed = simulate()
    # Assign half of the tolerance to each omitted term.
    limit = TOLERANCE / 2
    initial_time = smallest_exponent(abs(B * INITIAL_Y), limit)
    history_scale = abs(B * J) * X_BOUND / (1 - D)
    length = smallest_exponent(history_scale, limit)
    # Compare every method at the same times.
    times = range(max(initial_time, length), STEPS)

    def largest_error(predict):
        return max(abs(observed[t + 1] - predict(t)) for t in times)

    def truncation_error(k):
        return largest_error(lambda t: truncated_prediction(observed, t, k))

    print(f"max |x|={max(map(abs, observed)):.4f}")
    print(f"initial term: t>={initial_time}")
    print(f"history term: K={length}")
    for k in (0, 10, 20, 40, length):
        print(f"truncation K={k}: error={truncation_error(k):.6f}")
    smallest = next(k for k in range(length + 1)
                    if truncation_error(k) <= TOLERANCE)
    print(f"smallest K within tolerance: {smallest}")
    restored = largest_error(lambda t: restored_prediction(observed, t))
    print(f"restoration: error={restored:.1e}")


if __name__ == "__main__":
    main()
