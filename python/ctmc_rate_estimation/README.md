# Two-State CTMC Rate Estimation

## Purpose

This standalone Python experiment demonstrates why stationary failure occupancy
alone cannot identify both transition rates of a two-state continuous-time
Markov chain (CTMC). It compares analytical values and seeded estimates, and
recovers failure and recovery rates using mean failure holding time.

## Requirements

- Python 3.8 or later (minimum required by the unparenthesized starred return
  expression in the source. Execution on the minimum version is not verified).
- Python standard library only (`math` and `random`).
- No external packages, credentials, input files, network access, or elevated
  privileges.

## Verified Environment

The reference output was recorded with Python 3.13.5 on Debian GNU/Linux 13
(trixie), x86_64. Two validation runs with Python 3.12.16 on Ubuntu 22.04.5 LTS
(x86_64) reproduced it byte for byte and passed all ten checks.

## Run

From the repository root:

```sh
python3 -B python/ctmc_rate_estimation/ctmc_rate_estimation.py
```

The script takes no command-line options, reads no input files or standard
input, and writes no data files. It prints three numerical rows and ten
check results to standard output. It exits with status 0 if all checks pass
and status 1 if any check fails. Invalid inputs to the applicable helper
functions raise `ValueError` as implemented in the source. Other unhandled
errors are not suppressed. Importing the module does not run the experiment.

## Model and Experiment

State A is normal and state B is failed. The constant positive rate `k_in`
controls A-to-B transitions and `k_out` controls B-to-A transitions. Rates
have units of inverse time. The stationary probability of failure is
`p = k_in / (k_in + k_out)` and the mean failure holding time is
`tau_b = 1 / k_out`. The ratio `k_in / k_out = p / (1 - p)` is invariant
under common positive scaling of the rates. For `0 < p < 1` and positive
finite `tau_b`, the rates are recovered as
`k_in = p / ((1 - p) * tau_b)` and `k_out = 1 / tau_b`.

| Case | k_in | k_out | Stationary failure occupancy | Mean failure holding time |
| --- | ---: | ---: | ---: | ---: |
| A | 1 | 4 | 0.2 | 0.25 |
| B | 2 | 4 | 1/3 | 0.25 |
| C | 1 | 2 | 1/3 | 0.50 |

Each case starts a fresh `random.Random(42)` and generates 100,000 complete
cycles, each consisting of a normal holding time followed by a failure
holding time, drawn with `expovariate(k_in)` and `expovariate(k_out)` in that
order. The cumulative normal and failure times are `T_A` and `T_B`.
The estimated occupancy is `T_B / (T_A + T_B)` and the estimated mean failure
holding time is `T_B / n`, where `n` is the cycle count. The recovered rates
are equivalent to `n / T_A` and `n / T_B`. Cases B and C share the same
random stream and differ by a common rate scaling, so their sampled
occupancies agree while their mean holding times differ by a factor of two.

## Expected Results

```text
case p_theory p_est tau_theory tau_est k_in_est k_out_est
A 0.200000 0.200769 0.250000 0.251158 1.000177 3.981564
B 0.333333 0.334400 0.250000 0.251158 2.000353 3.981564
C 0.333333 0.334400 0.500000 0.502315 1.000177 1.990782
V01 PASS
V02 PASS
V03 PASS
V04 PASS
V05 PASS
V06 PASS
V07 PASS
V08 PASS
V09 PASS
V10 PASS
```

The columns are the case, theoretical and estimated failure occupancy,
theoretical and estimated mean failure holding time, and the estimated
failure and recovery rates. The numerical columns are printed to six decimal
places. The checks compare unrounded values.

## Validation

The program contains its own ten executable checks. No separate test runner
or third-party test framework is required.

| ID | Check | Expected result |
| --- | --- | --- |
| V01 | Case A stationary occupancy | 0.2 |
| V02 | Cases B and C stationary occupancy | Both 1/3 |
| V03 | Scale both rates by 3 | Stationary occupancy unchanged in all cases |
| V04 | Cases B and C mean failure holding times | 0.25 and 0.50 |
| V05 | Recover rates from analytical values | Both rates match the input in all cases |
| V06 | Estimated occupancy | Absolute error at most 0.01 in all cases |
| V07 | Estimated mean failure holding time | Relative error at most 2% in all cases |
| V08 | Both estimated rates | Relative error at most 2% in all cases |
| V09 | Eight invalid occupancy or holding-time inputs | `ValueError` for all eight |
| V10 | Repeat the simulation with identical conditions and seed | Exact equality of all estimated tuples |

V01 through V05 use absolute tolerance `1e-12` and zero relative tolerance.
V09 checks occupancy values 0, 1, -0.1, 1.1, and NaN with holding time 1,
and holding times 0, -1, and infinity with occupancy 0.5. V10 repeats the
simulation within the same process. A separate invocation with the same
interpreter also reproduces the reference output.

## Limitations

This is a hypothetical two-state model with constant positive rates and
complete cycles, not an analysis of production failure logs. The estimates
are subject to sampling variation. Cases share a random stream and are not
independent samples. The tolerances diagnose the specified seed and sample
size, not an error bound for arbitrary rates, seeds, or observation lengths.
Fixed-duration observation, right censoring, time-varying rates, uncertainty
intervals, and diagnosis of individual failures are outside the executable
experiment. No operational monitoring or log collection is implemented.
