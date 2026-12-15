# Relativistic Aberration and Two-Focus Projection

## Purpose

Compare the direction map obtained by a Lorentz transformation with the
map obtained from ray intersections on a stationary prolate spheroid. Measure
numerical agreement, the correspondence between the Doppler factor and the
ratio of distances to the two foci, and the accuracy of a finite-difference
solid angle calculation. Evaluate the effect of geometric scale on directions
and a theoretical signal travel time bound.

## Requirements

- Python 3
- NumPy
- Python assertions enabled. Do not use `-O` or `-OO`.

NumPy is the only direct third-party dependency. In an isolated Python
environment outside the repository, install it if necessary:

```sh
python -m pip install numpy
```

## Verified Environment

The reference output was verified with Python 3.13.5 and NumPy 2.3.5 on
Linux x86_64. These versions describe the reference run, not pinned
execution requirements.

## Run

From the repository root in the prepared environment:

```sh
python -B python/relativistic_aberration/aberration_check.py
```

The program takes no command-line options, uses no random numbers or input
files, reads no standard input, and writes no output files. It requires no
network access or elevated privileges to run. Importing the module defines
its constants and functions without running the experiment or printing its
results. With assertions enabled, a successful run exits with status 0. A
failed assertion or an unhandled exception, including a missing NumPy
installation, results in a nonzero exit status. There is no fallback.

## Model and Experiment

The input unit vector points toward the light source, opposite to the light
propagation direction. The boost is along the positive x axis. The function
`lorentz_aberration` applies a Lorentz matrix to the normalized four-vector
`(1, -nx, -ny, -nz)`. It returns the transformed source direction and Doppler
factor `D = gamma * (1 + beta * nx)`, where `beta = v / c` and
`gamma = 1 / sqrt((1 - beta) * (1 + beta))`.

The projection model uses a spheroid with semi-major axis `a`, eccentricity
`e = beta / (1 + sqrt((1 - beta) * (1 + beta)))`, semi-minor axis
`b = a * sqrt((1 - e) * (1 + e))`, and foci at `(a * e, 0, 0)` and
`(-a * e, 0, 0)`. It finds a screen point by solving the quadratic for the
ray starting at the first focus. The second focus views the point. It
returns the unit direction from the second focus and the distance ratio
`r2 / r1`. Here `r1` and `r2` are the distances from the respective foci
to the screen point. The positive root of `A*r*r + B*r + C = 0` is computed
using `-2*C / (B + sqrt(B*B - 4*A*C))` where `B > 0` in the stable path,
and the ordinary quadratic formula otherwise. The ordinary formula alone
is also evaluated for comparison.

The relation `beta = 2*e / (1 + e*e)` gives the same analytic direction map
for both models, with `r2 / r1 = D` and `dOmega_out / dOmega_in = 1 / D**2`.
These are mathematical correspondences, not a claim that the static screen
changes the frequency of light by itself.

For each of `float32` and `float64`, the input grid has 181 uniformly spaced
direction cosines from -1 to 1 and 360 uniformly spaced azimuths from 0 to
2*pi, excluding the upper azimuth endpoint. It produces 65,160 vectors of
shape `(65160, 3)`, including repeated directions at the two poles. The
semi-major axis is 1 m in the first two experiments. The speed ratios are
0, 0.1, 0.5, 0.8, 0.9, 0.99, 0.999, and 0.999999.

The central difference for the direction cosine of the projected direction
uses the 179 interior direction cosines and zero azimuth. It divides the
output difference by the actual difference between the rounded input
endpoints and compares the result with `1 / D**2` from the Lorentz model.
The speed ratios are 0.8, 0.99, and 0.999999, and the nominal step sizes are
0.01, 0.001, 0.0001, and 0.00001 for each numerical type.

The scale comparison fixes `beta = 0.8`, corresponding to `e = 0.5`, and uses
`float64` with semi-major axes of 0.1, 1, 10, and 100 m. Each projected
direction is compared with the result for 1 m. The response time bound is
`2*a*(1+e)/c`, where `c = 299792458` m/s. This bound assumes a signal travels
from the observer to the projector, then from the projector to the screen,
and finally from the screen to the observer, at speeds no greater than `c`,
with nonnegative processing delays. It is a calculated lower bound for that
specified causal path, not a measured device latency.

## Expected Results

The output contains 48 lines: the environment line, the metric header,
eight direction comparison rows, one machine epsilon row, and twelve
Jacobian rows for each numerical type, followed by four scale rows. The
following fields describe each direction comparison row:

| Field | Meaning |
| --- | --- |
| `max_vec` | Maximum Euclidean difference between the direction vectors. |
| `rms_vec` | Root mean square of the Euclidean differences. |
| `max_rad` | Maximum angle between the directions in radians, using `atan2` of the cross-product norm and the dot product. |
| `norm` | Maximum deviation of either output vector norm from 1. |
| `residual` | Maximum absolute residual of the spheroid equation at the calculated intersections. |
| `distance` | Maximum absolute relative deviation of `r1 + r2` from `2*a`. |
| `D_rel` | Maximum absolute deviation of `(r2/r1)/D` from 1. |
| `naive_rad` | Maximum angle in radians against the ordinary quadratic formula result. |

The `epsilon` rows give `numpy.finfo(dtype).eps`. Each `J` row gives the
numerical type, speed ratio, nominal step size, and maximum absolute relative
error of the central difference against `1 / D**2`. Each `scale` row gives
the semi-major axis in meters, maximum angular difference in radians, and
response time lower bound in nanoseconds.

Reference output:

```text
Python 3.13.5, NumPy 2.3.5, Linux x86_64
dtype beta max_vec rms_vec max_rad norm residual distance D_rel naive_rad
float32 0 1.712e-07 4.616e-08 6.664e-08 1.192e-07 3.576e-07 1.788e-07 0.000e+00 6.664e-08
float32 0.1 2.598e-07 6.973e-08 1.536e-07 1.788e-07 4.768e-07 2.384e-07 2.384e-07 1.536e-07
float32 0.5 2.476e-07 7.472e-08 2.128e-07 1.788e-07 5.960e-07 2.384e-07 2.980e-07 2.128e-07
float32 0.8 5.588e-07 1.811e-07 5.579e-07 2.980e-07 5.364e-07 2.384e-07 5.364e-07 5.579e-07
float32 0.9 8.286e-07 1.864e-07 7.445e-07 4.768e-07 6.557e-07 2.384e-07 7.749e-07 7.445e-07
float32 0.99 9.636e-07 1.014e-07 8.796e-07 3.576e-07 4.768e-07 1.192e-07 5.960e-07 8.796e-07
float32 0.999 4.171e-06 4.012e-07 1.688e-06 3.815e-06 4.768e-07 1.192e-07 2.551e-05 1.688e-06
float32 0.999999 5.259e-06 4.954e-07 2.760e-07 5.305e-06 1.192e-07 1.192e-07 2.820e-02 2.760e-07
epsilon 1.192e-07
J float32 0.8 1e-02 1.470e-03
J float32 0.8 1e-03 5.183e-04
J float32 0.8 1e-04 4.147e-03
J float32 0.8 1e-05 3.992e-02
J float32 0.99 1e-02 2.857e-01
J float32 0.99 1e-03 7.778e-03
J float32 0.99 1e-04 8.246e-02
J float32 0.99 1e-05 5.019e-01
J float32 0.999999 1e-02 6.560e+00
J float32 0.999999 1e-03 4.490e+01
J float32 0.999999 1e-04 2.089e+02
J float32 0.999999 1e-05 8.907e+02
float64 0 3.189e-16 8.129e-17 1.241e-16 2.220e-16 6.661e-16 3.331e-16 0.000e+00 1.241e-16
float64 0.1 4.041e-16 1.217e-16 2.544e-16 3.331e-16 8.882e-16 4.441e-16 4.441e-16 2.544e-16
float64 0.5 5.551e-16 1.821e-16 3.389e-16 4.441e-16 1.110e-15 4.441e-16 5.551e-16 3.402e-16
float64 0.8 6.486e-16 1.512e-16 6.224e-16 3.331e-16 8.882e-16 4.441e-16 6.661e-16 6.224e-16
float64 0.9 9.058e-16 2.241e-16 8.587e-16 4.441e-16 9.992e-16 4.441e-16 8.882e-16 8.587e-16
float64 0.99 3.806e-15 4.572e-16 3.307e-15 1.776e-15 1.110e-15 2.220e-16 4.219e-15 3.307e-15
float64 0.999 1.238e-14 1.193e-15 4.866e-15 1.144e-14 9.992e-16 2.220e-16 7.938e-14 4.866e-15
float64 0.999999 5.993e-16 1.075e-16 2.375e-16 5.551e-16 2.220e-16 2.220e-16 2.467e-12 2.375e-16
epsilon 2.220e-16
J float64 0.8 1e-02 1.469e-03
J float64 0.8 1e-03 1.467e-05
J float64 0.8 1e-04 1.467e-07
J float64 0.8 1e-05 1.466e-09
J float64 0.99 1e-02 2.858e-01
J float64 0.99 1e-03 2.227e-03
J float64 0.99 1e-04 2.222e-05
J float64 0.99 1e-05 2.222e-07
J float64 0.999999 1e-02 4.259e+00
J float64 0.999999 1e-03 8.165e-03
J float64 0.999999 1e-04 8.099e-05
J float64 0.999999 1e-05 1.396e-05
scale 0.1 7.811e-16 1.000692
scale 1 0.000e+00 10.006923
scale 10 6.674e-16 100.069229
scale 100 7.243e-16 1000.692286
```

The embedded assertion checks finiteness of the eight direction metrics in
each of the 16 direction comparison rows. The other printed errors are
measurements, not pass/fail decisions enforced by the program. For example,
at beta 0.8 the reference maximum angular differences are 5.579e-7 rad for
`float32` and 6.224e-16 rad for `float64`. At beta 0.999999, the `float32`
reference distance-ratio relative error is 2.820e-2 despite the small angular
error. At beta 0.8, reducing the central-difference step by a factor of ten
in the first part of the `float64` sequence reduces its maximum relative
error by about a factor of 100. The `float32` error increases again at the
smallest step. The scale comparison preserves directions to numerical
precision while the calculated time bound increases linearly with scale.

Floating-point errors may vary with the interpreter, NumPy build, numerical
libraries, and platform. The reference values show the measurements from
one environment. They are not universal accuracy limits.

## Limitations

The grid includes duplicate pole directions, so its RMS error is not a
continuous integral over the sphere. It may miss rapid changes between grid
points near the backward pole at high speeds. The comparison measures
numerical agreement on a finite set of inputs and does not prove analytic
equivalence for every direction. It also does not establish a uniform
accuracy guarantee near the speed of light. The projection uses an ideal
screen and does not model actual emission, reflection, radiance control,
optics, or device latency. The response time bound is specific to the
assumed causal path, not to all possible control architectures.

## References

- Toshiyuki Shimono, [Relativistic aberration by two-focus projection on a stationary spheroidal screen](https://arxiv.org/abs/2612.04406). The geometric model is based on the mathematical correspondence discussed in this work. The numerical implementation here is independent.

## Files

- `aberration_check.py`: fixed direction grid, independent direction maps,
  numerical comparisons, and evaluation of the response time bound.
