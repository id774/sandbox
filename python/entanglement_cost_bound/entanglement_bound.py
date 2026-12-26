# entanglement_bound.py: Compute a lower bound on the entanglement cost
#
# Description:
# Calculate the entanglement of formation of every qubit pair across two sites
# from its two-qubit density matrix, and select pairs that share no qubit so
# that the sum is the largest lower bound on the entanglement cost of the whole
# state. Compare the bound with the exact cost of pure states, and show a state
# whose cost is positive although the bound is zero.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with NumPy and SciPy installed:
#   python -B python/entanglement_cost_bound/entanglement_bound.py
#
# Requirements:
# - Python 3.6 or later
# - NumPy 1.17 or later, which provides numpy.random.default_rng
# - SciPy 1.4.0 or later, which provides the maximize argument of
#   scipy.optimize.linear_sum_assignment
# - Assertions enabled, without the -O or -OO option

import numpy as np
from scipy.optimize import linear_sum_assignment

SPIN_FLIP = np.fliplr(np.diag([-1.0, 1.0, 1.0, -1.0]))
TOL = 1e-9
SEED = 42


def binary_entropy(p):
    """Return the entropy in bits of a two-outcome distribution."""
    return float(sum(-x * np.log2(x) for x in (p, 1.0 - p) if x > 0.0))


def concurrence(rho):
    """Return the concurrence of a two-qubit density matrix."""
    values, vectors = np.linalg.eigh(rho)
    # Rounding can make a zero eigenvalue slightly negative.
    root = vectors * np.sqrt(np.clip(values, 0.0, None))
    # Singular values avoid the square root of rounded zero eigenvalues.
    lam = np.linalg.svd(root.T @ SPIN_FLIP @ root, compute_uv=False)
    return float(min(1.0, max(0.0, lam[0] - lam[1:].sum())))


def pair_cost(rho):
    """Return the entanglement of formation of a two-qubit state in ebits."""
    c = concurrence(rho)
    return binary_entropy((1.0 + np.sqrt(1.0 - c * c)) / 2.0)


def weight_matrix(pair_states):
    """Return the cost of every pair from an (m, k, 4, 4) array of states."""
    return np.array([[pair_cost(rho) for rho in row] for row in pair_states])


def best_pairs(weights):
    """Return the largest sum over pairs that share no qubit, and the pairs."""
    rows, cols = linear_sum_assignment(weights, maximize=True)
    pairs = [(int(i) + 1, int(j) + 1) for i, j in zip(rows, cols)]
    return float(weights[rows, cols].sum()), pairs


def superpose(terms, qubits):
    """Build a state vector from {bit string: probability}."""
    psi = np.zeros(2**qubits, dtype=complex)
    for bits, prob in terms.items():
        psi[int(bits, 2)] = np.sqrt(prob)
    return psi


def pair_states_of(psi, m, k):
    """Return the reduced states of all pairs between m and k qubits."""
    tensor = psi.reshape((2,) * (m + k))
    states = np.empty((m, k, 4, 4), dtype=complex)
    for i in range(m):
        for j in range(k):
            block = np.moveaxis(tensor, (i, m + j), (0, 1)).reshape(4, -1)
            states[i, j] = block @ block.conj().T
    return states


def bound_without_global_state(size=10):
    """Bound the cost of 20 qubits from 100 two-qubit states only."""
    rng = np.random.default_rng(SEED)
    partner = rng.permutation(size)
    probs = rng.uniform(0.5, 1.0, size)
    local = [np.diag([p, 1.0 - p]) for p in probs]
    states = np.empty((size, size, 4, 4), dtype=complex)
    for i in range(size):
        for j in range(size):
            if partner[i] == j:
                v = superpose({"00": probs[i], "11": 1.0 - probs[i]}, 2)
                states[i, j] = np.outer(v, v.conj())
            else:
                owner = int(np.flatnonzero(partner == j)[0])
                states[i, j] = np.kron(local[i], local[owner])
    bound, pairs = best_pairs(weight_matrix(states))
    exact = sum(binary_entropy(p) for p in probs)
    assert pairs == [(i + 1, int(partner[i]) + 1) for i in range(size)]
    print(f"20 qubits: bound={bound:.4f} exact={exact:.4f} "
          f"input_bytes={states.nbytes}")


def exact_cost(psi, m, k):
    """Return the entropy of side A, the exact cost of a pure state."""
    s = np.linalg.svd(psi.reshape(2**m, 2**k), compute_uv=False)
    probs = s**2
    probs = probs[probs > 0.0]
    return float(-(probs * np.log2(probs)).sum())


def report(name, psi, m, k):
    """Print the pair sums, the bound, and the exact cost of a pure state."""
    weights = weight_matrix(pair_states_of(psi, m, k))
    bound, pairs = best_pairs(weights)
    exact = exact_cost(psi, m, k)
    assert bound <= exact + TOL
    print(f"{name}: all_pairs={weights.sum():.4f} "
          f"same_index={np.trace(weights):.4f} "
          f"bound={bound:.4f} exact={exact:.4f} pairs={pairs}")


def check_random_states(trials=2000):
    """Compare the bound with the exact cost for random pure states."""
    rng = np.random.default_rng(SEED)
    margins = []
    for _ in range(trials):
        psi = rng.normal(size=16) + 1j * rng.normal(size=16)
        psi /= np.linalg.norm(psi)
        bound, _ = best_pairs(weight_matrix(pair_states_of(psi, 2, 2)))
        margins.append(exact_cost(psi, 2, 2) - bound)
    assert min(margins) >= -TOL
    print(f"random states: trials={trials} min_margin={min(margins):.4f}")


def compare_ghz_with_mixture():
    """Compare all two-qubit states of GHZ and of its classical mixture."""
    ghz = superpose({"0000": 0.5, "1111": 0.5}, 4)
    zeros = superpose({"0000": 1.0}, 4)
    ones = superpose({"1111": 1.0}, 4)
    difference = 0.0
    for i in range(4):
        for j in range(i + 1, 4):
            blocks = [np.moveaxis(v.reshape((2,) * 4), (i, j), (0, 1))
                      .reshape(4, -1) for v in (ghz, zeros, ones)]
            pure, zero, one = (b @ b.conj().T for b in blocks)
            mixed = 0.5 * zero + 0.5 * one
            difference = max(difference, np.abs(pure - mixed).max())
    # Reversing the vector applies X to every qubit.
    x_ghz = np.vdot(ghz, ghz[::-1]).real
    x_mixture = 0.5 * (np.vdot(zeros, zeros[::-1]).real
                       + np.vdot(ones, ones[::-1]).real)
    print(f"GHZ and mixture: max_pair_difference={difference:.1e} "
          f"x_product={x_ghz:.1f} and {x_mixture:.1f}")


def main():
    bell = superpose({"00": 0.5, "11": 0.5}, 2)
    product = superpose({"01": 1.0}, 2)
    rank4 = (0.4 * np.outer(bell, bell.conj())
             + 0.4 * np.outer(product, product.conj()) + np.eye(4) / 20)
    for name, rho in (("Bell", np.outer(bell, bell.conj())),
                      ("product", np.outer(product, product.conj())),
                      ("rank-4", rank4)):
        print(f"{name}: concurrence={concurrence(rho):.4f} "
              f"cost={pair_cost(rho):.4f}")

    bound_without_global_state()

    # Qubits are ordered A1 A2 B1 B2. A1-B2 and A2-B1 are entangled.
    crossed = superpose({"0000": 0.9 * 0.8, "0110": 0.9 * 0.2,
                         "1001": 0.1 * 0.8, "1111": 0.1 * 0.2}, 4)
    report("crossed", crossed, 2, 2)
    # Qubits are ordered A1 B1 B2.
    w_state = superpose({"100": 1 / 3, "010": 1 / 3, "001": 1 / 3}, 3)
    report("W", w_state, 1, 2)
    report("GHZ", superpose({"0000": 0.5, "1111": 0.5}, 4), 2, 2)

    check_random_states()
    compare_ghz_with_mixture()


if __name__ == "__main__":
    main()
