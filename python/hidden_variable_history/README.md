# Hidden Variable History

## Purpose

This experiment examines how many past observations are needed to predict the
next value of a system when one of its variables cannot be observed. The hidden
variable affects the next observation, so the current observation alone does not
determine it. Past observations can supply the missing information.

The program compares two methods. Truncation keeps a fixed number of past
observations and omits the older ones. Restoration calculates the hidden
variable from the current observation and the one before it. The program
calculates a sufficient history length for truncation from an error bound and
measures the largest prediction error of both methods.

## Requirements

- Python 3.6 or later, for formatted string literals

The program uses no third-party packages and no standard library modules.

## Verified Environment

The reference output was measured on Ubuntu 24.04.5 LTS (x86_64) with two
Python versions, which produced identical output:

- Python 3.8.20
- Python 3.13.18

These versions describe the reference environments rather than limiting the
runtime requirements.

## Files

- `hidden_variable_history.py`: the simulation, the error bounds, the two
  prediction methods, the error comparison, and the text output.

## Run

From the repository root:

```sh
python -B python/hidden_variable_history/hidden_variable_history.py
```

The program uses fixed conditions, takes no command-line options, reads no input
files or standard input, and writes no files. It requires no network access or
elevated privileges to run. Importing the file does not run the comparison.
Successful execution exits with status 0. The program does not compare its
output with expected values. Unhandled errors propagate normally.

## Model

The observed value `x` and the hidden variable `y` are scalars. They are updated
together at each time step:

```text
x[t + 1] = A * x[t] + B * y[t]
y[t + 1] = J * x[t] + D * y[t]
```

| Symbol | Meaning |
| --- | --- |
| `A` | Effect of the observed value on its next value |
| `B` | Effect of the hidden variable on the next observed value |
| `J` | Effect of the observed value on the next hidden variable |
| `D` | Fraction of the hidden variable that remains after one update |

Substituting the second equation into the first repeatedly removes `y[t]` and
leaves its initial value and the past observations:

```text
x[t + 1] = A * x[t] + B * D**t * y[0]
           + sum(B * D**k * J * x[t - 1 - k] for k = 0, ..., t - 1)
```

### Truncation

Truncation omits the term with `y[0]` and keeps only the terms of the sum with
`k < K`. With `0 < D < 1` and `abs(x[t]) <= R` at every time, the omitted parts
have these bounds:

```text
initial term: abs(B * y[0]) * D**t
history term: abs(B * J) * R * D**K / (1 - D)
```

Each bound is kept at or below half of the tolerance, so their sum does not
exceed the tolerance. The first bound gives the earliest time at which the
initial term can be omitted. The second bound gives a sufficient number of past
observations `K`.

### Restoration

If `B` is not zero, the first equation gives the previous hidden variable, and
the second equation then gives the current one:

```text
y[t - 1] = (x[t] - A * x[t - 1]) / B
y[t]     = J * x[t - 1] + D * y[t - 1]
```

This method uses one past observation and omits no term.

## Conditions

| Quantity | Value |
| --- | --- |
| `A`, `B`, `J`, `D` | 0.8, 0.5, -0.56, 0.9 |
| Initial `x` and `y` | 1, 1 |
| Number of updates | 5,000 |
| Tolerance of the prediction error | 0.01 |
| Bound `R` of the observed values | 1.32 |

With these coefficients, the update matrix of the whole system has a pair of
complex eigenvalues with absolute value 1. The observed values therefore
oscillate without decaying, with an amplitude of about 1.3152, which is below
`R`. The old observations continue to matter during the whole calculation.

Every prediction is made one step ahead from the exact observations. All errors
are measured from the first time at which both bounds are satisfied to the last
update.

## Expected Results

The program prints ten lines. The following is the measured reference output for
the environments above.

```text
max |x|=1.3152
initial term: t>=44
history term: K=63
truncation K=0: error=0.695934
truncation K=10: error=0.242657
truncation K=20: error=0.084609
truncation K=40: error=0.010287
truncation K=63: error=0.000912
smallest K within tolerance: 41
restoration: error=2.2e-16
```

The first line shows the largest absolute observed value. The next two lines
show the earliest time and the number of past observations obtained from the
bounds. Each `error` is the largest absolute difference between the predicted
and the actual next value from time 63 onward.

Truncation with 40 past observations exceeds the tolerance, and 41 are enough
for this trajectory. The bounds require 63 because they reserve half of the
tolerance for the initial term and add the absolute values of terms that partly
cancel each other. The length of 63 also holds for other trajectories of this
system whose observed values stay within `R` and whose initial hidden variable
is at most 1 in absolute value.

Restoration needs one past observation, and its error is at the level of
floating-point rounding.

## Limitations

The coefficients and initial values are assumptions and not measurements of a
real system. The comparison covers one linear system with one hidden variable,
constant and known coefficients, and observations without errors. A system with
more hidden variables can need more past observations for restoration. The
program does not evaluate such systems or the effect of observation errors.

The program measures one-step predictions and does not feed a prediction into
the next one, so it does not show how errors accumulate over several predicted
steps. The functions do not validate their input. Restoration requires a nonzero
`B`, and `smallest_exponent` requires `D` to be between 0 and 1.
