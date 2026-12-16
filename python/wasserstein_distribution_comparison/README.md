# Wasserstein Distribution Comparison

## Purpose

This experiment compares one-dimensional discrete distributions whose means,
or whose means and variances, agree while the distributions themselves
differ. It measures the differences with the first- and second-order
Wasserstein distances, checks the inequalities that relate these distances to
differences in means and standard deviations, and tests a condition that
detects a difference between two true distributions from estimated
distributions and bounds on their estimation errors.

## Requirements

- Python 3
- NumPy with `numpy.random.default_rng`
- SciPy with `scipy.stats.wasserstein_distance` accepting value weights

NumPy and SciPy are the only direct third-party dependencies. In a separate
Python environment outside the repository, install them with:

```sh
python -m pip install numpy scipy
```

## Verified Environment

The reference output was measured with Python 3.13.18, NumPy 2.5.3, and
SciPy 1.18.1 on Linux (x86_64). These versions describe the reference
environment rather than limiting the runtime requirements.

## Run

From the repository root in the prepared environment:

```sh
python -B python/wasserstein_distribution_comparison/wasserstein_distribution_comparison.py
```

The program uses fixed conditions, takes no command-line options, reads no
input files or standard input, and writes no files. It requires no network
access or elevated privileges to run. The experiment runs at module level, so
importing the module also runs it. Successful execution exits with status 0.
Unhandled errors, including a missing NumPy or SciPy installation, propagate
normally.

## Model and Experiment

A distribution is represented by an array of values and an array of nonnegative
weights proportional to their probabilities. For p >= 1, the order-p Wasserstein
distance between two distributions is the p-th root of the smallest expected
value of `|x - y|**p` over all joint distributions whose marginals are the two
distributions. In one dimension, the p-th power of this distance equals the
integral over `r` from 0 to 1 of `|F0_inv(r) - F1_inv(r)|**p`, where `F0_inv`
and `F1_inv` are the quantile functions. The function `wp` evaluates this
integral exactly for discrete distributions by splitting the interval from 0 to
1 at every cumulative probability of either distribution. On each piece, the
difference between the quantile functions is constant. SciPy's
`wasserstein_distance` computes only the first-order distance, so it serves as a
reference for `wp` with `p = 1`.

The program compares four distributions:

| Distribution | Values and probabilities |
| --- | --- |
| `A` | 80 with probability 1 |
| `B` | 50 and 110, each with probability 1/2 |
| `C` | 60 and 100, each with probability 1/2 |
| `D` | 40 with probability 1/8, 80 with probability 3/4, and 120 with probability 1/8 |

`A` and `B` share the mean 80 but have variances 0 and 900. `C` and `D` share
the mean 80 and the variance 400, but the value 80 has probability 0 in `C`
and 3/4 in `D`.

For any two distributions with means `m0` and `m1` and standard deviations
`s0` and `s1`, the first-order distance bounds the difference in means,
`|m1 - m0| <= W1`. Because the covariance of a coupling cannot exceed
`s0 * s1`, the second-order distance satisfies
`W2**2 >= (m1 - m0)**2 + (s1 - s0)**2`. The program checks both inequalities
on 2,000 random pairs of distributions with five and four values on [0, 1].

The estimation error of a condition is the first-order distance between its
estimated distribution and its true distribution. By the triangle inequality,
if the distance between two estimated distributions exceeds the sum of their
estimation errors, the true distributions differ. When the estimation errors
are measured with the second-order distance, a difference between the
estimated standard deviations that exceeds their sum shows that the true
standard deviations differ. The program draws samples of 100, 1,000, and
10,000 values from each true distribution and compares `C` with `D` and `C`
with an independent sample from `C`. It also compares standard deviations
for `A` with `B` and `C` with `D` at 1,000 values. Each comparison adds the
tolerance `TOL = 1e-9` to the error bound, so that rounding cannot report a
difference at the boundary where both sides are equal.

For `0 < theta < 1`, the distribution that takes 0 with probability
`1 - theta**3` and `theta**-2` with probability `theta**3` has mean `theta`,
variance `theta**-1 - theta**2`, first-order distance `theta` from the point
mass at 0, and second-order distance `theta**-0.5` from it. The program
evaluates theta 0.1, 0.01, and 0.001. As theta decreases, the first-order
distance approaches 0 while the variance and the second-order distance
increase without bound. When all values lie in a common interval [a, b],
`W2**2 <= (b - a) * W1` holds instead. The program checks this inequality on
2,000 random pairs of distributions on [0, 1].

The program initializes one NumPy random generator with seed 0 and uses it for
all random values in the order of the sections in the source.

## Expected Results

The program prints 16 lines. The first line gives the largest absolute
difference between `wp` with `p = 1` and SciPy's result. The next two lines
give the means, variances, and both distances for `A` with `B` and for `C`
with `D`. The fourth line reports whether the two inequalities held in all
cases. The next eight lines give the estimated distance or standard deviation
difference, the error bound, and whether a difference was detected. The last
four lines give the results for the theta family and for the bounded interval.

The following is the measured reference output for the environment above.

```text
Max |wp(p=1) - SciPy W1| over 2000 cases: 2.2e-16
A vs B: mean 80 / 80, variance 0 / 900, W1 = 30.0, W2 = 30.0
C vs D: mean 80 / 80, variance 400 / 400, W1 = 20.0, W2 = 20.0
|dm| <= W1 and W2^2 >= dm^2 + ds^2 hold in all 2000 cases: True
C vs D, n = 100: estimated W1 = 20.000, error bound e0 + e1 = 6.400, difference detected: True
C vs D, n = 1000: estimated W1 = 20.000, error bound e0 + e1 = 1.040, difference detected: True
C vs D, n = 10000: estimated W1 = 20.000, error bound e0 + e1 = 0.496, difference detected: True
C vs C, n = 100: estimated W1 = 0.000, error bound e0 + e1 = 0.800, difference detected: False
C vs C, n = 1000: estimated W1 = 1.480, error bound e0 + e1 = 1.480, difference detected: False
C vs C, n = 10000: estimated W1 = 0.004, error bound e0 + e1 = 0.652, difference detected: False
A vs B, n = 1000: estimated |s1 - s0| = 29.983, error bound e0 + e1 by W2 = 7.823, difference detected: True
C vs D, n = 1000: estimated |s1 - s0| = 0.071, error bound e0 + e1 by W2 = 6.688, difference detected: False
theta = 0.1: mean 0.100, variance 9.990000, W1 = 0.100, W2 = 3.162
theta = 0.01: mean 0.010, variance 99.999900, W1 = 0.010, W2 = 10.000
theta = 0.001: mean 0.001, variance 999.999999, W1 = 0.001, W2 = 31.623
W2^2 <= (b - a) W1 on [0, 1] holds in all 2000 cases: True
```

The comparison of `C` with `D` detects a difference at every sample size even
though the means and variances agree. The comparison of `C` with itself never
detects one, and in the reference output the estimated distance equals the error
bound at 1,000 values. The standard deviation comparison detects the difference
for `A` with `B` and finds none for `C` with `D`, whose true standard deviations
are equal.

NumPy does not guarantee random-stream compatibility between versions.
Floating-point calculations can also depend on numerical libraries. Exact
sample results are reference values, not universal compatibility criteria.
The comparisons of the four fixed distributions and the theta family do not
use the random stream.

## Limitations

The experiment computes estimation errors from known true distributions. With
real measurements the true distribution is unknown, so applying the detection
condition requires an error bound established by other means. Sampling error
decreases as the sample grows, but a systematic bias from the measurement
process does not. The quantile-function method applies only to
one-dimensional distributions, and the experiment does not treat
multidimensional data.

## Files

- `wasserstein_distribution_comparison.py`: the quantile-based Wasserstein
  distance, the fixed and random distribution comparisons, the detection
  simulation, and formatted output.
