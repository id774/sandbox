# Warning Threshold Comparison

## Purpose

Compare warning activation and release decisions based on asymmetric error
losses and switching costs. The experiment measures state transitions,
accumulated expected error loss, and total expected loss for a fixed sequence.
It also checks the limits of one-step minimization and the effect of mandatory
state constraints.

## Requirements

- Python 3.1 or later, the language-level minimum for automatic positional
  field numbering in `str.format()`. See the [Python documentation](https://docs.python.org/3.12/library/string.html).
- Built-in Python functionality only. No external packages, input files,
  random data, network access, or elevated privileges.

## Verified Environment

| Item | Value |
| --- | --- |
| OS | Debian GNU/Linux 13 (trixie) |
| Architecture | x86_64 |
| Python | 3.13.5 |

The reference output and all eleven checks were reproduced in this environment.
Python 3.1 is a specification-based lower bound, not a tested runtime.

## Run

From the repository root:

```sh
python3 -B python/warning_threshold/warning_threshold.py
```

The program accepts no configurable command-line options and reads no standard
input or files. It prints the validation summary and fixed comparison to
standard output after the built-in checks succeed. Successful execution exits
with status 0. A failed check raises `AssertionError` with its check ID before
the comparison is printed. Other unhandled errors also exit nonzero. Importing
the module does not run the experiment. The program writes no data files.

## Model and Experiment

State 0 is an inactive warning and state 1 is an active warning. The probability
`p` in the mathematical model is the probability that a warning is needed,
independent of the warning state selected for the current update. The loss of
a false negative is 9 and the loss of a false positive is 1. Correct decisions
have zero error loss. The same nonnegative cost `c` applies to both activation
and release. Retaining the state incurs no switching cost.

For probability `p` in [0, 1], the expected error losses are `R(0) = 9*p` and
`R(1) = 1-p`. The one-step objective for state `k` given previous state `prev`
is `R(k) + c*abs(k-prev)`. The activation threshold is `(1+c)/10` and the
release threshold is `(1-c)/10`. Activate only above the activation threshold,
release only below the release threshold, and retain the previous state at
both boundaries and between them. Thresholds outside [0, 1] are evaluated by
the same strict inequalities. At `c = 0`, both thresholds equal 0.1.

The implementation uses integer percentages `q = 100*p` and costs
`C = 100*c`. Expected losses are scaled by 100. `risk(p, state)` returns the
scaled error loss, where the argument `p` is the integer percentage `q`.
`choose(p, previous, cost, allowed=(0, 1))` compares `10*q - 100` with `C`
and `-C`, where the argument `cost` is the scaled cost `C`. A nonempty allowed-state tuple containing only
one distinct binary state selects that state directly after input checks.
The function raises `ValueError` for a probability outside 0 through 100, a
nonbinary previous state, a negative cost, an empty allowed-state tuple, or
an allowed state outside 0 and 1. The experiment assumes integer inputs.

`simulate(probabilities, decision_cost, evaluation_cost)` starts at state 0,
updates in input order with both states allowed, and returns the state list,
switch count, scaled cumulative error loss, scaled cumulative switching cost,
and scaled total expected loss. The evaluation cost is independent of the
cost used to decide each update. All examples use the following fixed data.

| Parameter | Value |
| --- | --- |
| False-negative loss | 9 |
| False-positive loss | 1 |
| Scale | 100 |
| Initial state | 0 |
| Input percentages | 2, 9, 11, 9, 11, 9, 12, 16, 13, 8, 4 |
| Decision costs (scaled) | 0, 20, 50, 100, 200 |
| Evaluation cost (scaled) | 50 |
| Constant-probability example | 14, 14, 14 (decision and evaluation cost 50) |

## Expected Results

```text
V01-V11: PASS
cost states switches error switching total
0.00 00101011100 6 8.06 3.00 11.06
0.20 00000001110 2 8.66 1.00 9.66
0.50 00000001110 2 8.66 1.00 9.66
1.00 00000000000 0 9.36 0.00 9.36
2.00 00000000000 0 9.36 0.00 9.36
three updates: 3.78 3.08
```

The `cost` column gives the decision cost in unscaled units. `states` is the
binary sequence in update order. The other columns give the switch count,
expected error loss, switching cost, and their total. Losses and costs are
printed with two decimal places. The single-threshold comparison and the
0.50 decision-cost case use the same evaluation cost. The latter reduces
switches from six to two and total expected loss from 11.06 to 9.66, while
increasing expected error loss from 8.06 to 8.66. Activation and release in
the final excursion are each one update later than in the single-threshold
case. Decision costs 1.00 and 2.00 keep state 0 throughout this sequence.

For three successive probabilities of 0.14, one-step minimization retains
state 0 and incurs total expected loss 3.78. Activating immediately and
retaining state 1 costs 3.08 if the three updates are known in advance and
there is no terminal charge. This example distinguishes one-step decisions
from cumulative-loss minimization.

## Validation

The script contains all eleven executable checks. There is no separate test
runner or test framework. The final check uses direct objective minimization
as an independent comparison for the threshold rule.

| ID | Check | Expected result |
| --- | --- | --- |
| V01 | Zero decision cost for all 101 probabilities and both previous states | Single threshold of 10%, retaining the previous state at equality |
| V02 | Activation at 14%, 15%, 16% with a cost of 50 | 0, 0, 1 |
| V03 | Release at 4%, 5%, 6% with a cost of 50 | 0, 1, 1 |
| V04 | Both previous states at 5% through 15% with a cost of 50 | Retain previous state |
| V05 | Probabilities 0 and 100 for both previous states with a cost of 50 | 0 and 1 respectively |
| V06 | Previous state 1, with costs 100 and 200 across all 101 probabilities | Always retain 1 |
| V07 | Previous state 0, with costs 900 and 1000 across all 101 probabilities | Always retain 0 |
| V08 | Fixed sequence, decision costs 0 and 50, evaluation cost 50 | Exact states, switches, scaled errors, switching costs, totals as specified in Expected Results |
| V09 | Singleton allowed states and empty tuple | Forced state is selected in all four cases. An empty tuple raises `ValueError` |
| V10 | Three probabilities of 14% with a cost of 50 | Scaled totals 378 and 308 |
| V11 | Costs 0, 20, 50, 100, 200, 900, 1000 across 101 probabilities, both previous states, and allowed tuples (0,), (1,), (0, 1) | Exact match to direct minimization in all 4,242 combinations |

For V11 the reference rule minimizes scaled expected error loss plus scaled
switching cost over the allowed states, preferring the previous state when
losses are equal. All comparisons use integer arithmetic.

## Limitations

The fixed probabilities and loss coefficients are hypothetical. The experiment
neither estimates probabilities nor measures real warning or failure counts.
It assumes equal costs for activation and release and integer input at the
specified scale. The relative update delays are not measured detection or
recovery delays. Mandatory constraints are provided as allowed states for
individual calls to `choose()`. Determining their authority and resolving
conflicts are outside the experiment. The fixed-series simulation allows both
states at every update. One-step optimality does not establish optimality over
a future sequence. No production monitoring, notification, persistence, or
long-horizon optimization is implemented.
