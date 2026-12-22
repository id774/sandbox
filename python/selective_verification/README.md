# Selective Verification

## Purpose

This experiment measures how accepting or withholding generated answer
candidates changes the fraction of answered inputs and the error rate among
accepted answers. It compares five fixed acceptance policies, estimates
sampling error, and selects a score threshold subject to a maximum conditional
error rate and a minimum coverage requirement.

## Requirements

- Python 3
- NumPy with `numpy.random.default_rng`, `Generator.beta`, and array operations

NumPy is the only direct third-party dependency. Install it in a separate
Python environment using the normal Python package installation mechanism. No
input data, credentials, additional testing framework, or network access is
required.

## Verified Environment

The reference output below was obtained with Python 3.13.5 and NumPy 2.3.5 on
Linux. These values identify the measured environment, not minimum supported
versions. NumPy does not guarantee preservation of random streams across
versions.

## Files

- `selective_verification.py`: five policies, theoretical and sampled rates,
  sampling error, and threshold selection.

## Run

From the repository root in an environment with NumPy installed:

```sh
python -B python/selective_verification/selective_verification.py
```

The program accepts no command-line arguments and reads neither files nor
standard input. It generates all candidates and scores in memory, prints nine
lines of results, writes no files, and does not access the network. Importing
the module does not run the experiment. Successful execution exits with status
0. Unhandled failures, including a missing NumPy installation, exit nonzero
using standard Python behavior.

## Model

For one candidate per input, `correct` identifies whether the candidate is
correct and `accepted` whether it is presented. The generated error probability
is `p=0.20`. A correct candidate is accepted with conditional probability `a`,
and an incorrect one with conditional probability `b`. The probability of
presenting a correct answer is `(1-p)*a`, and that of presenting an incorrect
answer is `p*b`. Coverage is `C=(1-p)*a+p*b`. The conditional error rate among
presented answers is `R=p*b/C` when `C>0`. When `C=0`, the conditional rate is
undefined (`nan`). For `0<p<1`, accepting at least one answer and improving the
conditional rate below `p` are equivalent to `a>b`.

## Fixed acceptance conditions

| Case | Correct acceptance `a` | Error acceptance `b` | Theory coverage | Theory conditional error |
| --- | ---: | ---: | ---: | ---: |
| `none` | 1.00 | 1.00 | 1.0000 | 0.2000 |
| `indiscriminate` | 0.80 | 0.80 | 0.8000 | 0.2000 |
| `A` | 0.90 | 0.20 | 0.7600 | 0.0526 |
| `B` | 0.70 | 0.05 | 0.5700 | 0.0175 |
| `adverse` | 0.50 | 0.80 | 0.5600 | 0.2857 |

`compare()` generates 100,000 candidate labels and one shared uniform random
array using seed 42. All five policies use the same labels and random draws.
Only their acceptance probabilities change. `observed()` counts accepted and
rejected correct and incorrect candidates, returning coverage, unconditional
error probability, conditional error rate, and empirical `a` and `b`. The
theoretical values are calculated independently of random draws.

## Sampling error

`sample_error()` evaluates policy A at sample sizes 1,000, 10,000, and 100,000.
It repeats each sample size for seeds 0 through 99. It prints the mean absolute
error and the 95th percentile of the absolute error between observed
conditional error and its theoretical value. These are differences in
probabilities, not percentages. Larger samples reduce the observed errors in
this run, but no monotonic guarantee applies to individual draws.

## Score thresholds and acceptance criteria

`threshold_sweep()` generates 100,000 labels with seed 42. Correct candidates
receive independent `Beta(8, 2)` scores and incorrect ones `Beta(2, 8)` scores.
A candidate is accepted when its score is at least the threshold. The program
tests 101 thresholds from 0.00 to 1.00 inclusive in increments of 0.01. A
threshold is eligible when coverage is at least 0.70 and the conditional error
rate is finite and at most 0.06. The eligible threshold with the greatest
measured coverage is selected. If none qualifies, the program prints `No
eligible threshold`. The function returns every tested threshold and its
metrics, including eligibility.

## Reference output

The following is the observed stdout in the verified environment. The printed
columns `C`, `E`, and `R` are coverage, unconditional error probability, and
conditional error rate. `theory` gives the corresponding analytical values,
while `a_hat` and `b_hat` are empirical acceptance probabilities.

```text
none            C=1.0000 E=0.1992 R=0.1992 theory=(1.0000,0.2000,0.2000) a_hat=1.0000 b_hat=1.0000
indiscriminate  C=0.8002 E=0.1594 R=0.1992 theory=(0.8000,0.1600,0.2000) a_hat=0.8002 b_hat=0.8002
A               C=0.7607 E=0.0406 R=0.0534 theory=(0.7600,0.0400,0.0526) a_hat=0.8992 b_hat=0.2039
B               C=0.5704 E=0.0100 R=0.0175 theory=(0.5700,0.0100,0.0175) a_hat=0.6998 b_hat=0.0502
adverse         C=0.5609 E=0.1594 R=0.2842 theory=(0.5600,0.1600,0.2857) a_hat=0.5014 b_hat=0.8002
n=  1000 mean_absolute_error=0.00582 p95_absolute_error=0.01388
n= 10000 mean_absolute_error=0.00205 p95_absolute_error=0.00445
n=100000 mean_absolute_error=0.00062 p95_absolute_error=0.00151
threshold=0.27 coverage=0.8513 risk=0.0596 a_hat=0.9998 b_hat=0.2545
```

## Verification

Successful execution prints five policy lines, three sampling-error lines, and
one selected-threshold line with empty standard error and status 0. For the
reported conditions, the theoretical coverage and conditional error values in
the table must hold at the displayed precision. Observed random quantities are
reference values for the verified environment. Small differences on other NumPy
versions are not themselves errors.

Independent checks should confirm that an all-rejected sample has coverage zero
and conditional error `nan`, that fully accepted samples have coverage 1 and a
conditional error equal to the generated error fraction, that the `a>b` cases
improve conditional risk, and that every selected threshold satisfies the
stated acceptance constraints. Tests must also confirm that the module import
produces no output and no files are created.

## Limitations

This is a synthetic probability experiment. The `correct` labels are generated
from a known model. No real language-model responses, DOI lookup, trained
verifier, or calibrated production score is evaluated. The selected threshold
is assessed on the same synthetic sample used for selection and does not
establish performance on new inputs. Independent evaluation data and
uncertainty bounds are required before asserting an operational error limit.
Changes in input distributions, label quality, acceptance probabilities, or
score distributions can change the results. In particular, fixing `a=0.90` and
`b=0.20` while increasing `p` to 0.40 yields coverage 0.62 and conditional
error about 0.1290, which fails the example acceptance limits.
