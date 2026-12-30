# Growth Identification

## Purpose

This experiment examines whether the source of growth can be identified from
observations. A capacity can grow because external support adds to it or because
the output of each period adds to it. Models with different shares of these two
sources can produce the same observations while the support continues.

The program stops the external support and compares the growth that remains. It
then recovers the coefficients of the model from growth rates and shows which
observations are required. It also shows how the difference between two resource
levels affects the error of an estimate when the growth rates contain
measurement errors.

## Requirements

- Python 3.6 or later, for formatted string literals
- NumPy

NumPy is the only third-party dependency. Install it in a separate Python
environment using the normal Python package installation mechanism.

## Verified Environment

The reference output was measured on Ubuntu 24.04.5 LTS (x86_64) with two
combinations, which produced identical output:

- Python 3.12.3 and NumPy 2.3.5
- Python 3.13.18 and NumPy 2.6.0

These versions describe the reference environments rather than limiting the
runtime requirements.

## Files

- `growth_identification.py`: the capacity model, the three growth models, the
  recovery of the coefficients, the error comparison, and the text output.

## Run

From the repository root in an environment with NumPy installed:

```sh
python -B python/growth_identification/growth_identification.py
```

The program uses fixed conditions, takes no command-line options, reads no input
files or standard input, and writes no files. It requires no network access or
elevated privileges to run. The conditions are evaluated when the file is
executed as a script and not when it is imported. Successful execution exits
with status 0. The program compares its results with the expected values, and a
comparison that fails raises an `AssertionError`. Unhandled errors, including a
missing NumPy installation, propagate normally.

## Model

The output of a period is the product of the capacity and the resources. The
capacity of the next period consists of the capacity that remains, the capacity
added by external support, and the capacity formed from the output:

```text
Y[t]     = B[t] * R[t]
B[t + 1] = (1 - delta) * B[t] + I[t] + eta * Y[t]
```

| Symbol | Meaning |
| --- | --- |
| `Y` | Output of the period |
| `B` | Capacity, defined as the output per unit of resource |
| `R` | Resources used in the period |
| `I` | Capacity added by external support |
| `delta` | Depreciation rate, the fraction of capacity lost in each period |
| `eta` | Self-reinforcement coefficient, the capacity formed per unit of output |

The growth rate of the capacity follows from these equations:

```text
g = eta * R - delta + I / B
```

While `I` is unknown, different pairs of `eta` and `I` give the same growth
rate. After the support stops, `I` is zero and the growth rate is
`eta * R - delta`.

If `delta` is known, one growth rate gives `eta = (g + delta) / R`. If `delta`
is also unknown, the growth rates `g1` and `g2` at two resource levels `R1` and
`R2` give two linear equations:

```text
[g1]   [R1  -1] [eta  ]
[g2] = [R2  -1] [delta]
```

The matrix has rank 2 exactly when `R1` and `R2` are different. With one
resource level the rank is 1, and only the difference `eta * R - delta` can be
determined.

If each measured growth rate has an error of at most `e`, the error of the
estimated `eta` is at most `2 * e / abs(R2 - R1)`. The bound is reached when the
two errors have opposite signs and the maximum size.

## Conditions

The initial capacity is 1 in every calculation.

In the first part, the resources are 1 and the depreciation rate is 0. Each
model grows by 10 percent per period until time 5. The external support then
stops, and the calculation continues until time 10.

| Model | `eta` | External support before time 5 |
| --- | --- | --- |
| External | 0 | 0.10 times the capacity |
| Mixed | 0.04 | 0.06 times the capacity |
| Self-reinforcing | 0.10 | None |

The remaining parts use `eta = 0.08` and `delta = 0.03` without external
support:

- The second part recovers `eta` from the growth rate at a resource level of 1
  with `delta` known.
- The third part compares one resource level with two. With the resources fixed
  at 1, it also calculates the growth rate for `eta = 0.10` and `delta = 0.05`.
  It then recovers both coefficients from resource levels of 1 and 2.
- The fourth part sets the first resource level to 1 and increases the second
  level by 0.01, 0.1, 0.5, and 1. It subtracts 0.001 from the first growth rate
  and adds 0.001 to the second.

## Expected Results

The program prints ten lines. The following is the measured reference output for
the environments above.

```text
eta=0.00: B5=1.61051, g=0.00000, B10=1.61051
eta=0.04: B5=1.61051, g=0.04000, B10=1.95943
eta=0.10: B5=1.61051, g=0.10000, B10=2.59374
Known delta: eta=0.08000
Fixed R: rank=1, g=0.05000, alternative g=0.05000
Varied R: rank=2, eta=0.08000, delta=0.03000
R gap=0.01: eta=0.28000, error=0.20000
R gap=0.10: eta=0.10000, error=0.02000
R gap=0.50: eta=0.08400, error=0.00400
R gap=1.00: eta=0.08200, error=0.00200
```

In the first three lines, `B5` and `B10` are the capacities at times 5 and 10,
and `g` is the growth rate directly after the support stops. The three models
have the same capacity at time 5. Their growth rates then equal their values of
`eta`.

With a known depreciation rate, one growth rate is enough to recover `eta`. With
the resources fixed at 1, two different pairs of coefficients give the same
growth rate of 0.05, so this observation cannot separate them. Two resource
levels recover both coefficients.

In the last four lines, `error` is the difference between the estimated and the
actual value of `eta`. It equals the bound of 0.002 divided by the difference
between the resource levels. A difference of 0.01 satisfies the rank condition,
but the estimate is 0.28 instead of 0.08.

## Limitations

The coefficients, resources, and measurement errors are assumptions and not
measurements of an organization or another real system. The model assumes that
output is proportional to resources, that `eta` and `delta` are constant, and
that they do not depend on the resource level or change when the support stops.
It also assumes that the effect of the support ends as soon as the support
stops.

Growth rates at two resource levels always fit a straight line, so they cannot
show whether the coefficients depend on the resource level. Detecting a growth
rate that is not a linear function of the resources requires at least three
levels. The program does not implement this check.

The fourth part shows the largest error for the given error size. It does not
estimate the distribution of random errors. The functions do not validate their
input. `growth_rate` starts from a capacity of 1 and calculates one period.
