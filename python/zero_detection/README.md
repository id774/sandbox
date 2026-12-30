# Zero Detection

## Purpose

This experiment calculates what can be reported about the occurrence rate of an
anomaly when a check detects nothing. A result of zero detections gives an upper
limit of the rate and does not show that the rate is zero. The limit depends on
the number of checks and on the sensitivity, which is the probability that the
check detects an anomaly that is present.

The program estimates the sensitivity from a test in which known anomalies are
injected, and it includes the uncertainty of that estimate in the upper limit.
It also calculates how many checks are needed to show that the rate is at or
below a target. A second program checks the calculation and simulates how often
a limit is wrong when the sensitivity is omitted.

## Requirements

- Python 3.7 or later
- SciPy 1.7.0 or later, for `scipy.stats.binomtest`
- NumPy 1.17 or later, for `numpy.random.default_rng` in
  `check_zero_detection.py`

NumPy and SciPy are the only third-party dependencies. Install them in a
separate Python environment using the normal Python package installation
mechanism.

## Verified Environment

The reference output was measured on Ubuntu 24.04.5 LTS (x86_64) with two
combinations, which produced identical output:

- Python 3.8.20, NumPy 1.17.3, and SciPy 1.7.0
- Python 3.13.18, NumPy 2.5.3, and SciPy 1.18.1

These versions describe the reference environments rather than limiting the
runtime requirements.

## Files

- `zero_detection.py`: the lower limit of the sensitivity, the upper limit of
  the occurrence rate, the required number of checks, and an example for five
  injection test results.
- `check_zero_detection.py`: the comparison with closed forms and boundary
  conditions, the simulation, and the error rate of the whole procedure.

## Run

From the repository root in an environment with NumPy and SciPy installed:

```sh
python -B python/zero_detection/zero_detection.py
python -B python/zero_detection/check_zero_detection.py
```

The programs use fixed conditions, take no command-line options, read no input
files or standard input, and write no files. They require no network access or
elevated privileges to run. The simulation uses a fixed random seed. Importing
either file does not print the output. Successful execution exits with status 0.
In `check_zero_detection.py`, a comparison that fails raises an
`AssertionError`. Running it with the `-O` option removes these comparisons.
Unhandled errors, including a missing NumPy or SciPy installation, propagate
normally.

## Model

The checks are independent, and the occurrence rate and the sensitivity are the
same for every check. The probability of zero detections in `n` checks is:

```text
P(X = 0) = (1 - p * s) ** n
```

| Symbol | Meaning |
| --- | --- |
| `X` | Number of detections |
| `n` | Number of checks |
| `p` | Occurrence rate, the probability that one check contains an anomaly |
| `s` | Sensitivity, the probability that an existing anomaly is detected |
| `a` | Allowed error rate |

The error rate is the probability of zero detections when the occurrence rate is
higher than the reported upper limit. Setting the probability of zero detections
equal to `a` gives the upper limit of the rate:

```text
p_upper = (1 - a ** (1 / n)) / s
```

`rate_upper` returns 1 when this value exceeds 1 or when the sensitivity is 0.
To keep the upper limit at or below a target rate `t`, the number of checks must
satisfy:

```text
n >= log(a) / log(1 - t * s)
```

`required_n` returns the smallest integer that satisfies this condition. It
raises a `ValueError` when the sensitivity is 0.

`sensitivity_lower` calculates the one-sided Clopper-Pearson lower confidence
limit from the number of injected anomalies and the number of detections. When
all `m` injected anomalies are detected, the limit equals `a ** (1 / m)`.

The default settings allow an error rate of 0.025 for the lower limit of the
sensitivity and 0.025 for the upper limit of the occurrence rate. The error rate
of the whole procedure is therefore at most 0.05.

## Conditions

`zero_detection.py` uses 1,000 checks and a target rate of 0.1 percent. The
injection test results are 5 of 5, 20 of 20, 100 of 100, 18 of 20, and 90 of 100
detected anomalies.

`check_zero_detection.py` uses 1,000 checks, an allowed error rate of 0.05, a
random seed of 42, and 2,000,000 trials for each simulated condition. The actual
sensitivities are 100, 50, and 10 percent. For each sensitivity, the simulation
sets the occurrence rate to one of two upper limits:

| Label | Sensitivity used to calculate the upper limit |
| --- | --- |
| `known` | The actual sensitivity |
| `omitted` | 100 percent, regardless of the actual sensitivity |

The error rate of the whole procedure is calculated without simulation. The
calculation covers 5, 20, and 100 injected anomalies and sensitivities from 1 to
100 percent in steps of 1 percent.

## Expected Results

`zero_detection.py` prints five lines:

```text
5/5: sensitivity>=47.8% rate<=0.770% required_n=7713
20/20: sensitivity>=83.2% rate<=0.443% required_n=4435
100/100: sensitivity>=96.4% rate<=0.382% required_n=3826
18/20: sensitivity>=68.3% rate<=0.539% required_n=5400
90/100: sensitivity>=82.4% rate<=0.447% required_n=4477
```

Each line shows the detected and injected anomalies, the lower limit of the
sensitivity, the upper limit of the occurrence rate after zero detections in
1,000 checks, and the number of checks needed for the target rate. The results
of 18 of 20 and 90 of 100 have the same detection ratio, but the larger test
gives a higher lower limit.

`check_zero_detection.py` prints seven lines:

```text
known   sensitivity=100% rate=0.299% zero=4.98% missed=0.00
known   sensitivity= 50% rate=0.598% zero=5.00% missed=3.01
known   sensitivity= 10% rate=2.991% zero=5.00% missed=26.99
omitted sensitivity=100% rate=0.299% zero=4.99% missed=0.00
omitted sensitivity= 50% rate=0.299% zero=22.34% missed=1.50
omitted sensitivity= 10% rate=0.299% zero=74.15% missed=2.69
worst_overall_error=2.18%
```

`rate` is the simulated occurrence rate, `zero` is the proportion of trials with
zero detections, and `missed` is the mean number of undetected anomalies in
those trials.

In the `known` lines, `zero` is close to the allowed error rate of 5 percent.
With a sensitivity of 50 percent, the trials with zero detections still contain
about three anomalies on average. In the `omitted` lines, `zero` exceeds 5
percent when the actual sensitivity is below 100 percent. The last line is the
largest error rate found for the whole procedure. It is less than half of the
allowed 5 percent, so the calculated upper limits are conservative.

NumPy does not guarantee random-stream compatibility between versions, so `zero`
and `missed` are reference values rather than universal compatibility criteria.
The other printed values do not depend on the random stream.

## Limitations

The simulated anomalies are synthetic, and the results do not describe a
particular checking tool or system. The upper limit applies only to anomalies of
the same kind as the injected ones, and only while the checking rules and the
processing before the check remain unchanged after the injection test.

When anomalies occur in groups, or when repeated checks of the same input always
return the same result, counting every check as independent makes the upper
limit too low. The number of independent units must be used instead.

The experiment covers results with zero detections. It does not calculate an
interval for one or more detections, estimate the number of missed anomalies in
data that has already been checked, or correct for false detections. The
functions do not validate the number of checks, the counts of the injection
test, or the target rate.
