# Spectral Reflectance Reconstruction

## Purpose

This experiment compares the identifiability and numerical stability of
spectral reflectance reconstruction under different illumination spectra.
It measures the rank, nullity, smallest singular value, and reconstruction
error of a fixed four-wavelength, three-channel linear observation model.

## Requirements

- Python 3
- NumPy

NumPy is the only direct third-party dependency. In a separate Python
environment outside the repository, install it with:

```sh
python -m pip install numpy
```

## Verified Environment

Tested with Python 3.13.5 and NumPy 2.3.5.

## Run

From the repository root in the prepared environment:

```sh
python -B python/spectral_reconstruction/spectral_reconstruction.py
```

The script uses fixed inputs, takes no command-line options, reads no input
files or standard input, and writes no files. It requires no network access
or elevated privileges to run. Successful execution exits with status 0.
Errors, including a missing NumPy installation, propagate normally.

## Model and Experiment

The three rows of `M` measure the first, second, and third wavelength
components, respectively, together with the fourth component. The true
reflectance vector is `(0.6, 0.6, 0.6, 0.2)`. The base illumination has
unit intensity at each wavelength. For each value of `alpha`, the second
illumination is `4 / (4 + alpha)` times `(1, 1, 1, 1 + alpha)`. Both
illuminations therefore have a total intensity of 4. The combined matrix
`A` stacks `M` and `M * e`, giving six observations of four unknowns.

| Case | alpha | Relative intensity of the fourth wavelength |
| --- | ---: | --- |
| A | 0 | Unchanged |
| B | 0.01 | Increased by 1% |
| C | 1 | Increased by 100% |

The script computes the numerical rank and nullity, uses singular value
decomposition to obtain the smallest singular value, and solves the
unconstrained least-squares problem with `numpy.linalg.lstsq`. For a matrix
of full column rank, it adds noise of norm `0.001` along the left singular
vector corresponding to the smallest singular value. This direction attains
the error bound `0.001 / sigma_min` in exact arithmetic. The rank-deficient
case reports only the noiseless reconstruction error.

## Expected Results

The output below summarizes the numerical results rounded to six decimal
places. The script prints values in scientific notation with six digits
after the decimal point in the mantissa. A zero in the table represents a
value that is zero in exact arithmetic or within numerical rounding error.

| Case | Rank | Nullity | Smallest singular value | Noiseless error | Noisy error | Error bound |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 3 | 1 | 0 | 0.800000 | Not applicable | Not applicable |
| B | 4 | 0 | 0.006093 | 0 | 0.164117 | 0.164117 |
| C | 4 | 0 | 0.397325 | 0 | 0.002517 | 0.002517 |

The output has three lines for A and five lines each for B and C. Values
that are theoretically zero may appear as small nonzero numbers because of
floating-point arithmetic. Their exact printed values can depend on the
numerical library and BLAS or LAPACK implementation.

Case A retains a one-dimensional null space. Its minimum-norm solution is
`(0.2, 0.2, 0.2, 0.6)`, with reconstruction error `0.8`. Cases B and C
both have full column rank, but the worst-case noise amplification of C is
about one sixty-fifth of that of B. With a noise bound of `0.001` and an
allowed reconstruction error of `0.01`, the smallest singular value must
be at least `0.1` to guarantee that accuracy. Only C meets both the rank
and accuracy requirements among these three conditions.

## Limitations

The model uses hypothetical sensor sensitivities, known illumination spectra,
and additive noise. It does not measure a real optical instrument or model
intensity-dependent noise, calibration error, fluorescence, or constraints
on the estimated reflectance. The numerical results apply to the fixed
model and do not establish the accuracy of a physical measurement system.

## Files

- `spectral_reconstruction.py`: fixed observation matrices, least-squares
  reconstruction, singular values, and formatted numerical results.
