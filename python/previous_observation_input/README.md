# Previous Observation Input

## Purpose

This experiment examines whether adding the previous observation to the input
improves a prediction of the next observation when a system has a variable that
cannot be observed. Two systems with the same current observation can have
different next observations because their hidden variables differ. The previous
observation can supply the missing information.

The program fits linear predictions with one or two consecutive observations by
least squares and compares their errors on series that were not used for
fitting. It repeats the comparison for several levels of observation noise and
also evaluates a prediction whose coefficients are fixed to the values derived
from the model.

## Requirements

- Python 3.6 or later, for formatted string literals
- NumPy with `numpy.random.default_rng`

NumPy is the only direct third-party dependency. In a separate Python
environment outside the repository, install it with:

```sh
python -m pip install numpy
```

## Verified Environment

The reference output was measured with Python 3.13.18 and NumPy 2.5.3 on Ubuntu
24.04.5 LTS (x86_64). On the same machine, Python 3.12.3 with NumPy 1.26.4
produced identical output. Python 3.8.20 with NumPy 1.17.5 differed only in the
last two values of the row for two points under `Errors without observation
noise`, where both values stayed below `1e-15`. These versions describe the
tested environments rather than limiting the runtime requirements.

## Files

- `two_point_input.py`: the simulation, the input construction, the
  least-squares comparisons, the rank check, and the text output.

## Run

From the repository root in the prepared environment:

```sh
python -B python/previous_observation_input/two_point_input.py
```

The program uses fixed conditions, takes no command-line options, reads no input
files or standard input, and writes no files. It requires no network access or
elevated privileges to run. Importing the file does not run the comparison.
Successful execution exits with status 0. Without observation noise, the program
asserts that the fitted two-point coefficients match the derived values within
`1e-12` and that the largest prediction error is below `1e-12`. A failed
assertion and other unhandled errors, including a missing NumPy installation,
propagate normally.

## Model

The observed value `x` and the hidden variable `y` are scalars. They are updated
together at each time step:

```text
x[t + 1] = A * x[t] + B * y[t]
y[t + 1] = D * y[t]
```

| Symbol | Meaning |
| --- | --- |
| `A` | Effect of the observed value on its next value |
| `B` | Effect of the hidden variable on the next observed value |
| `D` | Fraction of the hidden variable that remains after one update |

The first equation at the previous time gives `B * y[t - 1]` as
`x[t] - A * x[t - 1]`. Substituting this into the next update removes the hidden
variable:

```text
x[t + 1] = (A + D) * x[t] - A * D * x[t - 1]
```

Without observation noise, two consecutive observations therefore determine the
next one. A deterministic prediction that receives only the current observation
must return the same value for every series with that observation. When two such
series have different next values `p` and `q`, the larger of the two errors is
at least `abs(p - q) / 2`.

When independent noise with standard deviation `sigma` is added to each
observation and the two coefficients are fixed to the derived values, the
standard deviation of the prediction error caused by the noise is:

```text
sigma * sqrt((A + D)**2 + (A * D)**2)
```

For the coefficients below, the factor is about 1.846.

## Conditions

| Quantity | Value |
| --- | --- |
| `A`, `B`, `D` | 0.8, 0.5, 0.9 |
| Training series and test series | 1,000 each |
| Updates in each series | 10 |
| Predictions from each series | 9 |
| Initial `x` and `y` | Uniform on [-1, 1) |
| Observation noise | Normal with mean 0 |
| Standard deviation of the noise | 0, 0.01, 0.05, 0.1, 0.2 |
| Random seed | 42 |

Both input types predict the observations from time 2 onward, so their errors
are measured on the same targets. The program uses one random generator for all
random values, in the order in which the source draws them.

In the comparison with noise, the fitted coefficients are estimated from noisy
training observations. The test inputs are also noisy, and the prediction errors
are measured against the test observations before noise is added. The error
measure is the root mean square of the prediction errors.

## Expected Results

The program prints 23 lines, including three blank lines. The following is the
measured reference output for the environment with Python 3.13.18 and NumPy
2.5.3.

```text
== Two series with the same first observation ==
t  y0=0   y0=1   bound
0  1.000  1.000  0.0000
1  0.800  1.300  0.2500
2  0.640  1.490  0.4250
3  0.512  1.597  0.5425

== Errors without observation noise ==
points  coefficients        max error  rmse
1       [1.0100]            5.02e-01   1.03e-01
2       [ 1.7000 -0.7200]   4.44e-16   9.67e-17

== RMSE with observation noise ==
sigma  one point  two points  two points, fixed  fitted pair
0.00   0.1026     0.0000      0.0000             1.700, -0.720
0.01   0.1030     0.0184      0.0185             1.687, -0.707
0.05   0.1153     0.0858      0.0937             1.470, -0.487
0.10   0.1427     0.1404      0.1844             1.115, -0.132
0.20   0.2191     0.2079      0.3687             0.740, 0.226

== Two-point input fitted to a single series ==
y0=0  rank=1  coefficients=0.3122, 0.3902
y0=1  rank=2  coefficients=1.7000, -0.7200
```

The first section shows two series that start from the same observation. The
`bound` column is half of their difference, which is the smallest possible value
of the larger error at that time for a prediction that receives only the first
observation.

The second section shows that the one-point prediction has a root mean square
error of about 0.103 even though its input contains no noise. The two-point
prediction recovers the derived coefficients 1.7 and -0.72, and its error is at
the level of floating-point rounding.

The third section shows the effect of noise. The columns `one point` and
`two points` use fitted coefficients, `two points, fixed` uses 1.7 and -0.72,
and `fitted pair` lists the coefficients of the `two points` column. The
two-point prediction with fitted coefficients has a smaller error than the
one-point prediction at every listed noise level, but the difference is only
0.0023 at a standard deviation of 0.1. At 0.1 and 0.2, the prediction with fixed
coefficients has a larger error than the one-point prediction. The fitted
coefficients differ more from the derived values as the noise increases, so they
should not be read as the coefficients of the model.

The last section fits the two-point input to one series without noise. When the
initial hidden variable is 0, each observation is 0.8 times the previous one, so
the two input columns are proportional and the rank is 1. The least-squares
function then returns the solution with the smallest norm without raising an
error, and the coefficients differ from the derived values.

NumPy does not guarantee random-stream compatibility between versions, so the
values in the comparisons that use random series are reference values. The two
errors at the level of rounding can also differ between versions of NumPy.

## Limitations

The coefficients, initial values, and noise levels are assumptions and not
measurements of a real system. The comparison covers one linear system with one
hidden variable, constant coefficients, and independent normal noise. A system
with more hidden variables or changing coefficients can need a different input.

The program measures one-step predictions and does not feed a prediction into
the next one. It compares inputs of one and two observations only. The rank
check detects proportional input columns in data without noise. With observation
noise, nearly proportional columns usually have rank 2, so the rank alone does
not show that the coefficients are reliable.
