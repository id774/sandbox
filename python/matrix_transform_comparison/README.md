# Matrix Transform Comparison

## Purpose

Compare two ways to compute the same dense linear transform: an explicit
matrix-vector product and a shared sum for `I + 11^T`. Compare a direct
unnormalized discrete Fourier transform (DFT) with NumPy's FFT as a second
example of sharing intermediate results.

## Requirements

- Python 3
- NumPy

Use an isolated Python environment outside the repository and install the
single direct dependency if needed:

```sh
python -m pip install numpy
```

## Verified Environment

The reference output below was verified with Python 3.13.5, NumPy 2.3.5,
and `OPENBLAS_NUM_THREADS=1`.

## Run

From the repository root:

```sh
OPENBLAS_NUM_THREADS=1 python -B python/matrix_transform_comparison/matrix_check.py
```

Run without Python's optimization option (`-O`), which disables assertions.
The script uses no command-line arguments, input files, network access, or
privileged operations. It creates no output files. It prints the runtime and
library versions followed by one row per input size. Each row gives the size,
the shared-sum and FFT comparison results, and their maximum absolute errors.
On success, the process exits with status 0. A failed comparison raises
`AssertionError` and results in a nonzero exit status.

Reference output:

```text
Python 3.13.5, NumPy 2.3.5
  16 True  True  3.331e-16 1.776e-15
  64 True  True  3.553e-15 8.748e-15
 256 True  True  1.066e-14 3.178e-14
1024 True  True  2.842e-14 1.168e-13
```

The reported floating-point errors can vary with the interpreter, NumPy build,
BLAS library, and platform. The acceptance condition is that both comparisons
pass at every input size, rather than exact agreement with the printed errors.

## Model and checks

- A single `np.random.default_rng(42)` generates inputs in order for sizes
  16, 64, 256, and 1024. Real inputs use `float64`, and the DFT inputs use
  `complex128`.
- The dense matrix has 2 on its diagonal and 1 elsewhere. The direct product
  is compared with `x + np.sum(x)`.
- The DFT matrix uses negative complex exponentials with integer phase
  products reduced modulo the input size. The direct product is compared
  with `np.fft.fft(z)` using its default normalization.
- Each comparison uses `np.allclose` with `rtol=1e-10` and `atol=1e-10`.
  There are eight comparisons in total.

## Operation counts

The following arithmetic counts assume a direct implementation that counts
multiplication by 1 as an operation. The shared-sum implementation uses
`2*N-1` additions rather than `2*N*N-N` arithmetic operations.

| N | Direct arithmetic operations | Shared-sum additions | Ratio |
| ---: | ---: | ---: | ---: |
| 16 | 496 | 31 | 16 |
| 64 | 8128 | 127 | 64 |
| 256 | 130816 | 511 | 256 |
| 1024 | 2096128 | 2047 | 1024 |

For a binary linear gate of the form `a*u + b*v`, the direct DFT construction
uses `N*(N-1)` gates. A classical radix-2 FFT construction uses `N*log2(N)`
gates when N is a power of two.

| N | Direct DFT gates | Radix-2 FFT gates |
| ---: | ---: | ---: |
| 16 | 240 | 64 |
| 64 | 4032 | 384 |
| 256 | 65280 | 2048 |
| 1024 | 1047552 | 10240 |

## Limitations

The checks cover fixed finite inputs and demonstrate numerical agreement
within the stated tolerances. They do not establish mathematical equivalence
for every input, prove a lower bound on the minimum gate count, or measure
execution time or NumPy's internal operation counts. The gate counts describe
the specified mathematical constructions, not the actual FFT implementation
used by NumPy. This experiment does not implement newer theoretical Fourier
transform circuits.

## Files

- `matrix_check.py`: fixed input generation, numerical comparisons, and
  formatted error output.
