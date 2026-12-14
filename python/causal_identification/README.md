# Causal Identification

## Purpose

This experiment compares two linear Gaussian causal models that generate the
same joint observational distribution but respond differently to interventions.
It distinguishes estimation of observational regression coefficients from
identification of causal effects under specified model assumptions.

## Requirements

- Python 3
- NumPy with `numpy.random.default_rng`

NumPy is the only direct third-party dependency. In a separate Python
environment outside the repository, install it with:

```sh
python -m pip install numpy
```

## Verified Environment

The reference output was measured with Python 3.13.5 and NumPy 2.3.5 on
Linux (x86_64). These versions describe the reference environment rather
than limiting the runtime requirements.

## Run

From the repository root in the prepared environment:

```sh
python -B python/causal_identification/causal_identification.py
```

The program uses fixed conditions, takes no command-line options, reads no
input files or standard input, and writes no files. It requires no network
access or elevated privileges to run. Importing the module does not execute
the experiment. Successful execution exits with status 0. Unhandled errors,
including a missing NumPy installation, propagate normally.

## Model and Experiment

The exogenous variables `Z`, `ex`, and `ey` are independent standard normal
variables. Model A generates `X = ex` and `Y = 0.8 * X + 0.6 * ey`.
Model B generates `X = sqrt(0.8) * Z + sqrt(0.2) * ex` and
`Y = sqrt(0.8) * Z + sqrt(0.2) * ey`.

Both observational distributions are bivariate normal with zero means,
unit variances, and covariance 0.8. Both have correlation 0.8, population
regression slope 0.8, and coefficient of determination 0.64. This follows
from the structural equations and the equality of their mean vectors and
covariance matrices, not from the numerical proximity of sample statistics.

An intervention replaces the equation for X with a fixed value. In model A,
Y has mean 0.8 times that value and variance 0.36. In model B, Y retains its
original distribution with mean 0 and variance 1. Both models have the same
observational conditional distribution of Y given X, with conditional mean
0.8 times X and conditional variance 0.36.

The program initializes one NumPy random generator with seed 42 and runs
sample sizes 100, 10,000, and 1,000,000 in that order. For each sample size,
it runs model A followed by model B. Each model generates a fresh
observational sample, then independent intervention samples at -2, 0, and 2,
in that order. Each sample has the specified size. The intervention effect
is estimated by dividing the difference of the means at 2 and -2 by 4.
Its estimated standard error is the square root of the sum of the two
unbiased variances divided by the sample size, then divided by 4. The
normal-approximation 95% confidence interval uses 1.96 standard errors.

## Expected Results

The program prints three groups of 11 lines, with numerical fields rounded
to five decimal places. Each `obs` row gives the X and Y means, X and Y
unbiased variances, unbiased covariance, correlation, regression slope, and
coefficient of determination. Each `do` row gives the intervention mean,
unbiased variance, and standard error of the mean. Each `effect` row gives
the estimated effect, its standard error, and the lower and upper endpoints
of its confidence interval.

The following is the measured reference output for the environment above.

```text
n=100
A obs -0.05027 -0.04659 0.60323 0.80048 0.52572 0.75655 0.87150 0.57236
A do(-2) -1.63740 0.37784 0.06147
A do(+0) 0.06149 0.36936 0.06078
A do(+2) 1.57307 0.35568 0.05964
A effect 0.80262 0.02141 0.76065 0.84458
B obs -0.13170 -0.06459 1.09716 0.95201 0.79860 0.78141 0.72789 0.61059
B do(-2) -0.09960 1.00356 0.10018
B do(+0) 0.03347 0.72155 0.08494
B do(+2) -0.07115 1.08006 0.10393
B effect 0.00711 0.03609 -0.06362 0.07784
n=10000
A obs -0.01051 0.00585 1.01539 1.00380 0.80721 0.79956 0.79498 0.63929
A do(-2) -1.58842 0.36217 0.00602
A do(+0) -0.00578 0.36335 0.00603
A do(+2) 1.58694 0.35477 0.00596
A effect 0.79384 0.00212 0.78969 0.79799
B obs -0.00515 -0.01154 0.99658 0.99021 0.78931 0.79456 0.79202 0.63133
B do(-2) -0.01850 1.00409 0.01002
B do(+0) -0.00277 0.99669 0.00998
B do(+2) -0.00323 1.00359 0.01002
B effect 0.00382 0.00354 -0.00313 0.01076
n=1000000
A obs 0.00096 0.00103 0.99906 0.99977 0.79951 0.79998 0.80026 0.63996
A do(-2) -1.59895 0.35964 0.00060
A do(+0) 0.00020 0.35975 0.00060
A do(+2) 1.60063 0.35931 0.00060
A effect 0.79989 0.00021 0.79948 0.80031
B obs -0.00044 -0.00086 1.00282 1.00061 0.80187 0.80050 0.79961 0.64080
B do(-2) -0.00078 0.99900 0.00100
B do(+0) 0.00066 1.00114 0.00100
B do(+2) -0.00140 0.99928 0.00100
B effect -0.00015 0.00035 -0.00085 0.00054
```

The population regression slopes are 0.8 for both models, whereas the
intervention effects are 0.8 for model A and 0 for model B. The largest
sample illustrates the difference between these effects. A confidence
interval need not contain the true value on every run. For example, the
10,000-sample interval for model A excludes 0.8 in the reference output.

NumPy does not guarantee random-stream compatibility between versions.
Floating-point calculations can also depend on numerical libraries. Exact
sample results are reference values, not universal compatibility criteria.

## Limitations

The experiment uses known hypothetical models and ideal interventions.
It does not infer an arbitrary causal graph from data or measure a real
service. Observational equivalence is established analytically. Simulated
responses illustrate identification between the two specified candidates
under the assumed intervention. Sampling error and the validity of an
actual intervention must be evaluated separately in practical applications.

## Files

- `causal_identification.py`: the two models, seeded sampling, observational
  statistics, intervention effects, and formatted output.
