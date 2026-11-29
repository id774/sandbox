# Phase Transport Consistency

## Purpose

Check whether phase transport on a finite connected graph admits a
path-independent assignment of vertex phases. Reconstruct phases along a
spanning tree and evaluate the residuals on non-tree edges without
enumerating every closed walk.

Compare local plaquette consistency with global consistency on a periodic
grid whose horizontal boundary carries a nontrivial phase.

## Requirements

- Python 3.7 or later.
- Python standard library only (`cmath`, `collections`, and `unittest`).
- No additional packages, input files, network access, elevated privileges,
  or command-line arguments are required.

Python 3.7 is the minimum version because the experiment relies on
dictionary insertion order, which became a language guarantee in Python 3.7.

## Verified Environment

The fixed experiment and its 14 unit tests were verified with Python 3.13.5
on Linux x86_64.

The minimum Python version is determined from language and standard library
requirements. Execution with Python 3.7 has not been verified.

## Run

From `python/phase_transport`:

```sh
python3 -B phase_transport.py
python3 -B -m unittest -v test_phase_transport
```

Expected standard output from the demonstration:

```text
triangle: H=1, non_tree=1, max=0.000e+00, ok=True
broken triangle: H=-1, non_tree=1, max=2.000e+00, ok=False
twisted=False: plaquettes=16/16, Hx=1, Hy=1, non_tree=17, max=0.000e+00, ok=True
twisted=True: plaquettes=16/16, Hx=-1, Hy=1, non_tree=17, max=2.000e+00, ok=False
```

The demonstration exits with status 0 when all four cases are executed.
An inconsistent graph is an expected experimental result, not a process
failure. The `unittest` command runs 14 tests and exits with status 0 when
all pass. Test details and `OK` are reported on standard error.

Importing either Python module does not execute the demonstration or the
test runner.

## Graph and Phase Model

The input is a finite simple undirected graph with hashable vertices.
Each undirected edge is supplied in one direction with a finite complex
phase. Duplicate vertices are collapsed into a single vertex.

The phase must have magnitude 1 within an absolute tolerance of `1e-12`.
The implementation normalizes accepted phases to unit magnitude and stores
the reverse edge with the complex conjugate of its phase.

For an edge from `u` to `v` with phase `h`, a consistent vertex assignment
satisfies `s[v] = h * s[u]`. In exact arithmetic, such an assignment exists
if and only if the phase product along every closed walk is 1.

Breadth-first search reconstructs the vertex phases from a selected root.
The default initial phase is 1. Each vertex discovered by the search
contributes one spanning tree edge.

The residual on a non-tree edge is `abs(s[v] - h * s[u])`. For a connected
graph with `N` vertices and `M` undirected edges, the number of non-tree
edges is `M - N + 1`.

The consistency check returns a Boolean result, the maximum residual,
and a dictionary of residuals indexed by directed edge pairs. The
maximum residual is 0 when the dictionary is empty. A graph is accepted
when the maximum residual is at most `1e-12`.

The adjacency construction, breadth-first search, and residual check use
O(N + M) time and space under the assumption of average constant-time
dictionary and set operations.

## Fixed Experiments

The triangle uses vertices A, B, and C. The phases on A to B and B to C
are both `1j`. The phase on A to C is -1 for the consistent case and 1
for the inconsistent case.

The periodic grid uses 16 vertices arranged in a 4 by 4 lattice. It has
32 undirected edges and 17 non-tree edges.

The regular grid assigns phase 1 to every edge. The twisted grid assigns
phase -1 to the four horizontal edges that cross from x = 3 to x = 0.
All remaining edges carry phase 1.

Each plaquette traverses a unit square, including squares crossing a
periodic boundary. The horizontal and vertical winding products follow
the corresponding coordinate directions once around the grid.

| Case | Plaquettes | Horizontal winding | Vertical winding | Maximum residual | Consistent |
| --- | ---: | ---: | ---: | ---: | --- |
| Regular grid | 16/16 | 1 | 1 | 0 | Yes |
| Twisted grid | 16/16 | -1 | 1 | 2 | No |

The twisted grid passes every plaquette check but fails the global
consistency check.

## Validation

The test module contains the following 14 fixed cases.

| ID | Check | Expected result |
| --- | --- | --- |
| V01 | Consistent triangle | Cycle product 1, maximum residual 0, accepted |
| V02 | Inconsistent triangle | Cycle product -1, maximum residual 2, rejected |
| V03 | Tree | No non-tree edges, maximum residual 0, accepted |
| V04 | Regular grid | All plaquette and winding products 1, 17 non-tree edges, maximum residual 0 |
| V05 | Twisted plaquettes | All 16 products equal 1 |
| V06 | Horizontal winding | Product -1 |
| V07 | Vertical winding | Product 1 |
| V08 | Twisted global consistency | 17 non-tree edges, maximum residual 2, rejected |
| V09 | Initial phase change | Identical residual keys and differences at most `1e-12` |
| V10 | Gauge transformation | Identical residual keys and product and residual differences at most `1e-12` |
| V11 | Complex phases | Maximum residual at most `1e-12`, accepted |
| V12 | Disconnected graph | `ValueError` |
| V13 | Non-unit phase | `ValueError` |
| V14 | Non-finite phase | `ValueError` for both NaN and infinity inputs |

The initial-phase test uses `cmath.exp(0.3j)`. The gauge transformation
uses `cmath.exp(0.17j * k)` for the vertex enumeration index `k`.

The arbitrary complex-phase case uses `cmath.exp(0.23j)` and
`cmath.exp(-0.91j)` on two edges, with their product on the direct edge.

The gauge transformation preserves adjacency iteration order so that
the breadth-first search selects the same spanning tree before and
after transformation.

## Limitations

The experiment uses finite, simple, undirected graphs with scalar
unit-complex phases. It does not implement noncommutative phase
transport.

Input phases accepted within the tolerance are normalized before
calculation. Numerical acceptance therefore describes consistency of
the normalized input within the fixed tolerance.

Floating-point multiplication can accumulate rounding error along
long paths. Inconsistencies smaller than the tolerance may be accepted.
The tolerance is not an exact-arithmetic guarantee for arbitrary graph
sizes.

The residuals of an inconsistent graph can depend on the selected
spanning tree. Comparisons of individual residuals use the same root
and adjacency traversal order.

The periodic grid example demonstrates the distinction between local
closed-walk checks and global phase consistency. It does not establish
the locality of a physical field theory or construct a fermion
integration measure.

The experiment performs no intentional file writes or network operations
and has no external input or random data.

## Files

- `phase_transport.py`: graph construction, phase transport, consistency
  checking, gauge transformation, and the fixed demonstration.
- `test_phase_transport.py`: 14 standard-library unit tests.
