# Translation and mRNA Decay Reversal

## Purpose

This experiment examines how the effect of an intervention on protein
production can change sign over time. The intervention increases both the
translation rate of each mRNA molecule and the decay rate of the mRNA. Protein
production rises immediately because each mRNA molecule is translated faster.
It falls later because the amount of mRNA decreases. The program uses a
closed-form expression to calculate the time at which the production rate
returns to its value before the intervention, and it compares this time with
numerical integration. It also locates the later time at which the protein level
returns to its initial value.

## Requirements

- Python 3.6 or later, for f-strings
- SciPy 1.4.0 or later, for the `DOP853` method of
  `scipy.integrate.solve_ivp`

SciPy is the only direct third-party dependency.

## Verified Environment

The reference output was measured with Python 3.13.18 and SciPy 1.18.1 on Ubuntu
24.04.5 LTS (x86_64). These versions describe the reference environment rather
than limiting the runtime requirements.

## Run

From the repository root in an environment with SciPy installed:

```sh
python -B python/translation_decay_reversal/translation_decay_reversal.py
```

The program uses fixed conditions, takes no command-line options, reads no input
files or standard input, and writes no files. It requires no network access or
elevated privileges to run. The calculations run when the file is executed as a
script and also when it is imported. Successful execution exits with status 0.
Unhandled errors, including a missing SciPy installation, propagate normally.
The run took about one second in the reference environment.

## Model

Before the intervention, the amounts of mRNA and protein are constant. At time 0
the translation rate per mRNA molecule is multiplied by `a`, and the mRNA decay
rate is multiplied by `b`. The supply rate of mRNA and the protein decay rate do
not change. Let `m`, `j`, and `p` be the amount of mRNA, the protein production
rate, and the protein level, each divided by its value before the intervention.
The balance equations are:

```text
dm/dt = delta * (1 - b * m)
j     = a * m
dp/dt = delta_p * (j - p)
m(0)  = p(0) = 1
```

Here `delta` is the mRNA decay rate before the intervention, and `delta_p` is
the protein decay rate. Solving the first equation gives the production rate:

```text
j(t) = a * (1/b + (1 - 1/b) * exp(-b * delta * t))
```

The production rate starts at `a` and approaches `a / b`. When `1 < a < b`, it
starts above 1 and ends below 1. The time at which it falls to a given `level`
between `a / b` and `a` is:

```text
t(level) = ln(a * (b - 1) / (level * b - a)) / (b * delta)
```

Setting `level` to 1 gives the time at which the effect on the production rate
changes sign. The protein level changes sign later. At the reversal of the
production rate, all earlier production was above its initial rate, so the
protein level is still above 1. The accumulated excess production is the
integral of `j - 1` from time 0. When this integral returns to zero, the
protein level is already below 1, because protein decay removes a larger
fraction of the early excess than of the later deficit. The reversal of the
protein level therefore lies between these two times.

The program uses `a = 2`, `b = 3`, `delta = 0.5` per hour, and `delta_p = 0.1`
per hour. It integrates the equations for `m`, `p`, and the accumulated excess
with `solve_ivp`, and it detects each downward crossing as an event. The maximum
step is 0.05 hours, which is shorter than every reported time. The levels 1.2
and 0.8 represent a measurement that can detect a change of 20% or more.

## Expected Results

The program prints eight lines. The following is the measured reference output
for the environment above. `h` stands for hours.

```text
rate reversal (formula)     0.9242 h
rate reversal (integration) 0.9242 h
protein reversal            2.4399 h
excess returns to zero      2.6138 h
peak protein level          1.0337
rate falls to 1.2           0.6109 h
rate falls to 0.8           1.5351 h
protein falls to 0.8        11.6761 h
```

The formula and the integration give the same reversal time to four decimal
places. The protein level returns to its initial value at 2.4399 hours, which is
between the reversal of the production rate and the time at which the
accumulated excess returns to zero.

With a detection limit of 20%, the increase in the production rate can be
detected until 0.6109 hours, and the decrease can be detected from 1.5351 hours.
A measurement between these times detects neither. The protein level never rises
by more than 3.4%, so the same detection limit misses its increase entirely, and
its decrease can be detected only from 11.6761 hours.

## Limitations

The values of `a`, `b`, `delta`, and `delta_p` are assumptions and not
measurements of a particular gene or cell. The model applies the changes at time
0 without a delay, keeps the supply rate of mRNA constant, and uses first-order
decay. It does not include dilution by cell growth. If the translation rate
rises gradually or the supply of mRNA changes, the closed-form expression no
longer applies.

The functions are written for `1 < a < b`. `rate_crossing_time` requires `level`
to be greater than `a / b` and less than `a`. `simulate` applies `level` to both
the production rate and the protein level, so `level` must be greater than
`a / b` and less than the peak protein level. Every crossing must also occur
before `t_end`. If a crossing does not occur, `simulate` raises an `IndexError`.

## Files

- `translation_decay_reversal.py`: closed-form reversal time, numerical
  integration, and text output.
