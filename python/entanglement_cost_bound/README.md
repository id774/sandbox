# Entanglement Cost Lower Bound

## Purpose

This experiment calculates a lower bound on the entanglement needed to prepare
a quantum state shared by two sites. The only input is the two-qubit density
matrix of each pair that has one qubit at each site, so the density matrix of
the whole state is not required. The program calculates the preparation cost of
every pair, selects pairs that share no qubit so that the sum of their costs is
as large as possible, and compares the sum with the exact cost of pure states.
It also shows why pairs that share a qubit must not be added together and why a
bound of zero does not mean that a state can be prepared without entanglement.

## Requirements

- Python 3.6 or later, for f-strings
- NumPy 1.17 or later, for `numpy.random.default_rng`
- SciPy 1.4.0 or later, for the `maximize` argument of
  `scipy.optimize.linear_sum_assignment`

NumPy and SciPy are the only direct third-party dependencies. The program
checks its results with `assert` statements, so run it without the `-O` or
`-OO` option.

## Verified Environment

The reference output was measured with Python 3.13.18, NumPy 2.5.3, and SciPy
1.18.1 on Ubuntu 24.04.5 LTS (x86_64). These versions describe the reference
environment rather than limiting the runtime requirements.

## Files

- `entanglement_bound.py`: pair costs, pair selection, exact costs of pure
  states, and the fixed cases described below.

## Run

From the repository root in an environment with NumPy and SciPy installed:

```sh
python -B python/entanglement_cost_bound/entanglement_bound.py
```

The program uses fixed conditions, takes no command-line options, reads no
input files or standard input, and writes no files. It requires no network
access or elevated privileges to run. The calculations run when the file is
executed as a script and not when it is imported. Successful execution exits
with status 0. A failed assertion and any other unhandled error, including a
missing NumPy or SciPy installation, produce a nonzero exit status. The run
took about one second in the reference environment.

## Model

Sites A and B can operate on their own qubits and exchange classical messages.
Entanglement between the sites cannot be created by these operations alone. A
Bell pair is a maximally entangled state of two qubits, and the entanglement of
one Bell pair is one ebit. The entanglement cost `E_C` of a state is the
smallest number of Bell pairs consumed per copy when many copies are prepared
and the preparation error approaches zero as the number of copies grows.

For a pure state, the entanglement of formation `E_F` is the entropy, in bits,
of the density matrix at one site. For a mixed state, it is the smallest average
of that entropy over all ways to write the state as a mixture of pure states.
The entanglement cost is the limit of `E_F` for `n` copies divided by `n` [1].

For two qubits, `E_F` has a closed form in terms of the concurrence `C` [2]:

```text
E_F = h((1 + sqrt(1 - C**2)) / 2)
h(p) = -p * log2(p) - (1 - p) * log2(1 - p)
C = max(0, l1 - l2 - l3 - l4)
```

The values `l1` to `l4`, in descending order, are the square roots of the
eigenvalues of `rho * Y * conj(rho) * Y`, where `Y` is the tensor product of two
Pauli Y matrices. The program writes `rho` as `R * R^dagger` and uses the
singular values of `R^T * Y * R`, which are the same four numbers. This avoids
taking square roots of eigenvalues that should be zero but contain rounding
errors.

If one qubit is taken from each site, `E_F` of the whole state is at least `E_F`
of that pair plus `E_F` of the remaining qubits [3]. This holds even when the
pair is correlated with the remaining qubits. Applying the inequality repeatedly
gives a lower bound on `E_C` of the whole state:

```text
E_C(whole state) >= sum of E_F over pairs that share no qubit
```

Once a pair has been taken out, its two qubits are no longer part of the
remaining state. The inequality therefore gives no bound for a sum that uses the
same qubit twice.

Finding the largest bound is an assignment problem in which each qubit belongs
to at most one selected pair. `linear_sum_assignment` selects as many pairs as
the smaller site has qubits. Because every cost is nonnegative, adding a pair
never lowers the sum, so this selection also reaches the largest sum over all
sets of pairs that share no qubit.

## Cases

The pair costs and the pair selection use only the density matrices of the
pairs. For small states, the program derives these matrices from a state vector
so that it can also calculate the exact cost.

| Output label | State | What it shows |
| --- | --- | --- |
| `Bell`, `product`, `rank-4` | Two qubits in a Bell state, in the product state 01, and in a mixture of these two states and the maximally mixed state with weights 0.4, 0.4, and 0.2 | Concurrence and cost of a single pair |
| `20 qubits` | Ten independent entangled pairs, matched in a random order, given only as 100 density matrices | The bound without a state vector of the whole system |
| `crossed` | Two entangled pairs that connect the first qubit of A with the second qubit of B and the second qubit of A with the first qubit of B | The effect of pair selection |
| `W` | Three qubits in an equal superposition of the states with exactly one qubit equal to 1, with one qubit at A and two at B | The result of adding pairs that share a qubit |
| `GHZ` | Four qubits in an equal superposition of all zeros and all ones, with two qubits at each site | A positive cost with a bound of zero |
| `random states` | 2,000 random pure states with two qubits at each site | The bound compared with the exact cost |
| `GHZ and mixture` | The GHZ state and an equal classical mixture of all zeros and all ones | Two states with the same pair density matrices and different costs |

For each state with a comparison, `all_pairs` is the sum over all pairs,
`same_index` is the sum over pairs with equal indices, `bound` is the sum over
the selected pairs, `exact` is the exact cost, and `pairs` lists the selected
pairs with indices starting at 1. For the random states, `min_margin` is the
smallest value of the exact cost minus the bound. All costs are in ebits. The
exact cost of a pure state is the entropy of the density matrix at one site [4].

The program asserts that the bound does not exceed the exact cost by more than
`1e-9` for the `crossed`, `W`, `GHZ`, and random states. It also asserts that
the selection finds all ten entangled pairs in the `20 qubits` case. The random
number generator uses seed 42.

## Expected Results

The program prints nine lines. The following is the measured reference output
for the environment above.

```text
Bell: concurrence=1.0000 cost=1.0000
product: concurrence=0.0000 cost=0.0000
rank-4: concurrence=0.1000 cost=0.0253
20 qubits: bound=6.9030 exact=6.9030 input_bytes=25600
crossed: all_pairs=1.1909 same_index=0.0000 bound=1.1909 exact=1.1909 pairs=[(1, 2), (2, 1)]
W: all_pairs=1.1001 same_index=0.5500 bound=0.5500 exact=0.9183 pairs=[(1, 1)]
GHZ: all_pairs=0.0000 same_index=0.0000 bound=0.0000 exact=1.0000 pairs=[(1, 1), (2, 2)]
random states: trials=2000 min_margin=0.4097
GHZ and mixture: max_pair_difference=1.1e-16 x_product=1.0 and 0.0
```

In the `crossed` case, pairs with equal indices give 0, while the selected pairs
reach the exact cost. In the `W` case, the two pairs share the qubit at A, and
their sum of 1.1001 exceeds the exact cost of 0.9183. The bound uses only one of
them and stays below the exact cost.

In the `GHZ` case, every pair has a cost of 0, but the exact cost is 1 ebit. The
last line shows that the GHZ state and the classical mixture have the same pair
density matrices up to rounding error. The mixture can be prepared from shared
random bits and costs 0, so no method that uses only the pair density matrices
can give a positive bound for the GHZ state. `x_product` is the expected product
of the X measurement results of all four qubits. It is 1 for the GHZ state and 0
for the mixture, so this additional measurement distinguishes them.

Some details of the output can change with the library versions. In the `W` and
`GHZ` cases, different selections have the same sum, so `pairs` can list another
selection, such as `[(1, 2)]` for `W`. NumPy does not guarantee random-stream
compatibility between versions, which affects the costs in the `20 qubits` case
and the value of `min_margin`. The value of `max_pair_difference` is a rounding
error. The other values do not depend on these factors.

## Limitations

The inequality for the whole state comes from a preprint. The comparison with
random states checks the implementation and does not prove the inequality.

The bound applies to pairs of single qubits. It does not cover systems with
three or more levels. The program calculates exact costs only for pure states
and for the independent pairs in the `20 qubits` case.

A bound of zero does not show that a state has no entanglement across the two
sites. `x_product` distinguishes the two states compared here, but it is not a
general test for entanglement because some product states also give the value 1.

The program does not estimate density matrices from measurement data. Estimation
errors can raise the calculated cost of a pair above its true cost, and the sum
can then exceed the true cost of the whole state. A bound for measured data
needs a lower confidence limit for every pair that holds for all pairs at the
same time.

## References

1. Patrick M. Hayden, Michal Horodecki, and Barbara M. Terhal, [The asymptotic
   entanglement cost of preparing a quantum
   state](https://arxiv.org/abs/quant-ph/0008134).
2. William K. Wootters, [Entanglement of Formation of an Arbitrary State of Two
   Qubits](https://arxiv.org/abs/quant-ph/9709029).
3. Dong-Dong Dong, Xue-Ke Song, Liu Ye, Gerardo Adesso, and Dong Wang,
   [Entanglement Cost of an Arbitrary State of Two
   Qubits](https://arxiv.org/abs/2611.40180). The implementation here is
   independent.
4. Charles H. Bennett, Herbert J. Bernstein, Sandu Popescu, and Benjamin
   Schumacher, [Concentrating Partial Entanglement by Local
   Operations](https://arxiv.org/abs/quant-ph/9511030).
