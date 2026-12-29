# Check Cost Limit

## Purpose

This experiment decides whether to add a check that selects which answers of a
language model to verify. In a verification, the model reviews an answer or
solves the question again, and the result becomes the final answer. A check
examines each answer first, for example through a confidence score or the
agreement between repeated answers, and flags the questions to verify.

The program compares four policies by the expected error rate plus cost. It
calculates the check cost below which verifying only the flagged questions has a
lower total than both stopping without verification and verifying every
question. It confirms this limit with a backward calculation and shows how the
number of evaluated questions affects the decision. All answers in the
experiment are synthetic.

## Requirements

- Python 3.6 or later, for formatted string literals
- NumPy with `numpy.random.default_rng`

NumPy is the only third-party dependency. Install it in a separate Python
environment using the normal Python package installation mechanism.

## Verified Environment

The reference output was measured with Python 3.13.18 and NumPy 2.5.3 on Ubuntu
24.04.5 LTS (x86_64). These versions describe the reference environment rather
than limiting the runtime requirements.

## Files

- `check_cost_limit.py`: counts from evaluation records, the cost limit, the
  four policies, the backward calculation, the bootstrap decision, and the
  synthetic conditions.

## Run

From the repository root in an environment with NumPy installed:

```sh
python -B python/check_cost_limit/check_cost_limit.py
```

The program uses fixed conditions, takes no command-line options, reads no input
files or standard input, and writes no files. It requires no network access or
elevated privileges to run. The conditions are evaluated when the file is
executed as a script and not when it is imported. Successful execution exits
with status 0. Unhandled errors, including a missing NumPy installation,
propagate normally. The run took about five seconds in the environment above.

## Model

The model uses six quantities. Costs are expressed on a scale where one wrong
answer costs 1.

| Symbol | Meaning |
| --- | --- |
| `e` | Error rate before verification |
| `s` | Fraction of questions that the check flags |
| `g1` | Net gain of verifying the flagged questions |
| `g0` | Net gain of verifying the questions that are not flagged |
| `v` | Cost of verifying one question |
| `c` | Cost of checking one question |

The net gain of a group is the number of answers that change from wrong to
correct, minus the number that change from correct to wrong, divided by the
number of questions in the group. `policy_totals` returns the total of each
policy:

| Policy | Expected error rate plus cost |
| --- | --- |
| `stop` | `e` |
| `verify all` | `e - s * g1 - (1 - s) * g0 + v` |
| `check and stop` | `e + c` |
| `verify flagged` | `e - s * g1 + c + s * v` |

Verifying only the flagged questions has a lower total than `stop` and
`verify all` when `c` is below the following limit, which `cost_limit` returns:

```text
limit = min(s * (g1 - v), (1 - s) * (v - g0))
```

The first term is the reduction in the total from verifying the flagged
questions. The second term is the reduction from not verifying the others. When
both groups contain questions, the limit is positive exactly when `g0 < v < g1`.
If `g0` is greater than `g1`, invert the check results before counting so that
the group with the greater net gain is flagged.

### Evaluation records

`count_changes` takes three sequences of equal length in the same question
order:

| Argument | Value for each question |
| --- | --- |
| `flagged` | 1 if the check flags the question, and 0 otherwise |
| `before` | 1 if the answer before verification is correct, and 0 if it is wrong |
| `after` | 1 if the answer after verification is correct, and 0 if it is wrong |

The evaluation must verify every question, including the questions that are not
flagged. Otherwise `g0` cannot be calculated. The function returns a table with
two rows and three columns. The rows contain the questions that are not flagged
and the flagged questions. The columns contain the answers that change from
correct to wrong, the answers whose correctness does not change, and the answers
that change from wrong to correct. The other functions accept a table of counts
or a table of proportions.

### Backward calculation

`check_is_optimal` does not use the limit. It first chooses between stopping and
verifying for each group after the check. It then compares the total of that
plan with the lower total of the two policies without a check.

### Decision from an evaluation

`limit_interval` resamples the six counts 1,000 times from a multinomial
distribution with the observed proportions. It returns the 2.5th and 97.5th
percentiles of the limit as a 95% percentile bootstrap interval. `decide`
compares the check cost with this interval:

| Decision | Condition |
| --- | --- |
| `adopt` | The check cost is below the lower end |
| `reject` | The check cost is above the upper end |
| `hold` | The check cost is within the interval |

## Conditions

Half of the questions have a high repair rate, and the other half have a low
repair rate. The repair rate is the probability that verification corrects a
wrong answer. Within each half, the check result is independent of the change in
correctness. The accuracy before verification is 80 percent in both halves, so
the check cannot separate them by their current accuracy.

| Quantity | Value |
| --- | --- |
| Error rate before verification | 0.20 |
| Repair rate | 0.90 in one half and 0.10 in the other |
| Probability that a correct answer becomes wrong | 0.025 |
| Cost of verifying one question | 0.06 |
| Cost of checking one question | 0.01 |
| Random seed | 42 |

A pair such as `(0.8, 0.2)` in the output describes a check that flags 80
percent of the questions with the high repair rate and 20 percent of the others.
The program evaluates the following conditions:

- The first part compares the policies for four checks with different accuracy.
- The second part changes the cost of verifying one question from 0.02 to 0.14
  for the check described by `(0.8, 0.2)`.
- The third part compares the limit with the backward calculation for 10,000
  random conditions. The first fraction of each pair is never lower than the
  second. The cost of verifying one question is between 0 and 0.20, and the cost
  of checking one question is between 0 and 0.05.
- The fourth part draws 1,000 evaluations for each of four evaluation sizes and
  two checks. It counts the decisions and the evaluations in which comparing the
  check cost with the calculated limit, without an interval, gives the wrong
  choice.

## Expected Results

The program prints 23 lines. The following is the measured reference output for
the environment above.

```text
Policies at each check accuracy
(1.0, 0.0) gain [-0.    0.16] limit +0.030 {'stop': '0.200', 'verify all': '0.180', 'check and stop': '0.210', 'verify flagged': '0.160'}
(0.8, 0.2) gain [0.032 0.128] limit +0.014 {'stop': '0.200', 'verify all': '0.180', 'check and stop': '0.210', 'verify flagged': '0.176'}
(0.7, 0.3) gain [0.048 0.112] limit +0.006 {'stop': '0.200', 'verify all': '0.180', 'check and stop': '0.210', 'verify flagged': '0.184'}
(0.6, 0.4) gain [0.064 0.096] limit -0.002 {'stop': '0.200', 'verify all': '0.180', 'check and stop': '0.210', 'verify flagged': '0.192'}
Limits at each verification cost
0.02 -0.006 False
0.04 +0.004 False
0.06 +0.014 True
0.08 +0.024 True
0.10 +0.014 True
0.12 +0.004 False
0.14 -0.006 False
Mismatches 0 of 10000, check chosen in 594
Decisions at each evaluation size
(0.8, 0.2) 200 wrong 45.6% {'adopt': 16, 'hold': 964, 'reject': 20}
(0.8, 0.2) 1000 wrong 24.9% {'adopt': 88, 'hold': 910, 'reject': 2}
(0.8, 0.2) 5000 wrong 7.4% {'adopt': 332, 'hold': 667, 'reject': 1}
(0.8, 0.2) 20000 wrong 0.0% {'adopt': 841, 'hold': 159, 'reject': 0}
(0.7, 0.3) 200 wrong 33.0% {'adopt': 2, 'hold': 924, 'reject': 74}
(0.7, 0.3) 1000 wrong 25.8% {'adopt': 3, 'hold': 896, 'reject': 101}
(0.7, 0.3) 5000 wrong 6.8% {'adopt': 0, 'hold': 723, 'reject': 277}
(0.7, 0.3) 20000 wrong 0.3% {'adopt': 0, 'hold': 217, 'reject': 783}
```

In the first part, `gain` lists `g0` and `g1`. The value `-0.` is zero with a
negative sign that results from floating-point rounding. Verifying only the
flagged questions has the lowest total for the two most accurate checks. For
`(0.7, 0.3)` and `(0.6, 0.4)`, verifying every question has a lower total. The
policy `check and stop` always has a higher total than `stop`, so a comparison
of these two policies alone would reject every check.

In the second part, each line contains the cost of verifying one question, the
limit, and whether the check cost of 0.01 is below the limit. Verifying only the
flagged questions has the lowest total for the values 0.06, 0.08, and 0.10.
Verifying every question has the lowest total for lower values, and stopping has
the lowest total for higher values.

The limit and the backward calculation agree in all 10,000 conditions of the
third part.

In the fourth part, the check cost and the limit differ by 0.004 for both
checks. With 1,000 questions, the comparison without an interval gives the wrong
choice in about 25 percent of the evaluations, and about 90 percent of the
decisions with the interval are `hold`.

NumPy does not guarantee random-stream compatibility between versions, so the
number of conditions that select the check in the third part and all values in
the fourth part are reference values rather than universal compatibility
criteria. The first two parts and the agreement in the third part do not depend
on the random stream.

## Limitations

The conditions are assumptions and not measurements of a language model. The net
gains of an actual model depend on the model, the prompt, the questions, and the
grading rules, so they must be measured again when any of these change.

The model assumes that the check only selects questions and does not change the
result of verifying a question. It covers one check and at most one verification
for each question, with costs that are not negative and that can be added to the
error rate. It does not cover latency limits. If the cost of verification
differs between the two groups, the first term of the limit needs the average
cost for the flagged questions, and the second term needs the average cost for
the others. The program does not implement this case.

The bootstrap treats the evaluated questions as independent samples from one
distribution. The interval may contain the true limit with a probability other
than 95 percent, and `decide` does not guarantee an upper bound on the
probability of a wrong decision. Repeating the decision while adding questions
also affects that probability. If a threshold determines which questions are
flagged, choose the threshold with data that is separate from the data used for
the decision.

The functions do not validate their input. `count_changes` expects only the
values 0 and 1, and the calculations require at least one question.
