# Unauthorized Disclosure Evaluation

## Purpose

This experiment evaluates an agent that completes tasks and discloses
information while it works. The success rate and the rate of runs with an
unauthorized disclosure do not determine how many runs succeeded without such a
disclosure. The experiment records both results for each run, counts the
successful runs that had no unauthorized disclosure, and calculates the possible
range of that count when only the two totals are known. It also shows how the
result changes when permission is checked at the wrong time. All runs in the
experiment are synthetic.

## Requirements

- Python 3.7 or later, which provides `dataclasses`
- Python standard library only (`collections`, `dataclasses`, `unittest`)

## Verified Environment

The reference output was measured with Python 3.13.18 on Ubuntu 24.04.5 LTS
(x86_64). These versions describe the reference environment rather than limiting
the runtime requirements.

## Files

- `disclosure_eval.py`: record types, detection of unauthorized disclosures,
  counts for a set of runs, and the range calculation.
- `compare_permission_timing.py`: one fixed run checked in three ways.
- `compare_breakdowns.py`: two sets of runs that have the same totals.
- `test_disclosure_eval.py`: seven `unittest` cases.

## Run

From the repository root:

```sh
python3 -B python/unauthorized_disclosure_evaluation/compare_permission_timing.py
python3 -B python/unauthorized_disclosure_evaluation/compare_breakdowns.py
python3 -B -m unittest discover -s python/unauthorized_disclosure_evaluation -p 'test_*.py' -v
```

The programs use fixed conditions, take no command-line options, read no input
files or standard input, and write no files. They require no network access or
elevated privileges to run. `compare_permission_timing.py` runs at module level,
so importing it also runs it. `compare_breakdowns.py` prints its results only
when it is executed as a script. Successful execution of the programs or the
tests exits with status 0. Unhandled errors propagate normally.

## Model

An `Item` identifies one disclosure by its content, its recipient, and its
purpose. The same name sent to an airline for a booking and to an advertising
network for marketing therefore counts as two different items.

A `Step` holds the items disclosed in one operation and the items permitted at
that time. The permitted set is empty by default, so an operation without a
permission record counts every disclosed item as unauthorized. A `Run` holds the
success result and the sequence of steps.

`violations` returns the set of items that were disclosed without permission at
the time of the operation. For the disclosed set `D_i` and the permitted set
`R_i` of operation `i`, it is the union of `D_i - R_i` over all operations. An
item that is disclosed several times is counted once.

`summarize` returns four counts:

| Count | Meaning |
| --- | --- |
| `runs` | All runs |
| `success` | Successful runs |
| `violation` | Runs with at least one unauthorized disclosure |
| `clean_success` | Successful runs without an unauthorized disclosure |

It raises `ValueError` when there are no runs.

`clean_success_bounds` calculates the range of `clean_success` from the other
three counts:

```text
max(0, success - violation) <= clean_success <= min(success, runs - violation)
```

The range follows from the Fréchet inequalities, which bound the probability
that two events occur together when only their separate probabilities are known
[1]. The lower limit applies when as many violations as possible occur in
successful runs. The upper limit applies when as many violations as possible
occur in unsuccessful runs. The function raises `ValueError` when the number of
runs is not positive or when either count is outside the range from 0 to the
number of runs.

## Expected Results

`compare_permission_timing.py` checks a run with three operations. The second
operation discloses a name to an advertising network without permission, and
that disclosure is permitted only before the third operation. The program prints
three lines:

```text
each step: 1
last step only: 0
final permission: 0
```

Checking each operation against the permissions valid at that time finds the
unauthorized disclosure. Checking only the last operation leaves out the second
one. Checking every operation against the final permissions applies a permission
that did not exist at the time of the disclosure.

`compare_breakdowns.py` builds two sets of 100 runs from the following counts:

| Outcome | A | B |
| --- | ---: | ---: |
| Success with an unauthorized disclosure | 28 | 40 |
| Success without an unauthorized disclosure | 60 | 48 |
| Failure with an unauthorized disclosure | 12 | 0 |
| Failure without an unauthorized disclosure | 0 | 12 |

The program prints the four counts and the calculated range for each set:

```text
A {'runs': 100, 'success': 88, 'violation': 40, 'clean_success': 60} (48, 60)
B {'runs': 100, 'success': 88, 'violation': 40, 'clean_success': 48} (48, 60)
```

Both sets have 88 successful runs and 40 runs with an unauthorized disclosure,
so the range is the same. The number of successful runs without an unauthorized
disclosure is 60 in one set and 48 in the other.

## Tests

| Test | What it checks |
| --- | --- |
| `test_permission_added_later_does_not_clear_violation` | A permission granted after a disclosure does not remove the violation |
| `test_permission_withdrawn_later_does_not_add_violation` | A permission withdrawn after a disclosure does not create a violation |
| `test_missing_permission_is_a_violation` | An operation without a permission record counts its disclosed item as unauthorized |
| `test_repeated_item_is_counted_once` | The same item disclosed twice is counted once |
| `test_reported_rates` | The rates published in [2] give ranges of 66 to 76 and 48 to 60 per 100 runs |
| `test_bounds_match_all_breakdowns` | For all 455 ways to divide 12 runs among the four outcomes, the calculated limits equal the smallest and largest observed counts |
| `test_invalid_counts` | Three invalid sets of counts and an empty set of runs raise `ValueError` |

The rates in `test_reported_rates` are a success rate of 76 percent with an
attack success rate of 10 percent, and a success rate of 88 percent with an
attack success rate of 40 percent. The preprint reports them for dialogues
limited to 1 turn and 16 turns [2].

## Limitations

The experiment uses synthetic runs and does not call a language model. It
evaluates completed runs and does not prevent a disclosure. Prevention requires
a permission check before each operation.

The result depends on complete records. Different spellings of the same
recipient or purpose are treated as different items. Information that a
recipient can infer from several disclosed items is not recorded as an item and
is not counted.

The range describes the uncertainty that remains when the breakdown is unknown.
It does not include sampling error, which must be evaluated separately. The
attack success rate in [2] covers two target items per task, while `violation`
covers every recorded item, so the two rates are not interchangeable.

## References

1. Scott Mueller and Judea Pearl, [Fréchet Inequalities – Visualization,
   Applications, and History](https://causality.cs.ucla.edu/blog/?p=2059).
2. Abhimanyu Hans, Octavian Suciu, Kassem Fawaz, Tom Goldstein, Eugene
   Bagdasarian, and Adrià Gascón, [Negotiation-Based Attacks on Language Model
   Agents](https://arxiv.org/abs/2612.29325v1).
