# Vocabulary Selection Optimization

## Purpose

This standalone experiment compares vocabulary selection methods under a fixed
budget for additional tokens. It measures minimum token counts for a fixed
candidate set, compares heuristic solutions with an exhaustive optimum, and
computes an upper bound on the approximation ratio from a lower bound.

## Requirements

- Python 3.8 or later, as required by `math.comb()`.
- Python standard library only (`itertools`, `math`, and `fractions`).
- No external packages, input files, network access, or elevated privileges.

## Verified Environment

The reference output was reproduced with Python 3.13.5 on Debian GNU/Linux
13.3 (trixie), x86_64. Execution on Python 3.8 itself was not verified.

## Run

From the repository root:

```sh
python3 -B python/vocabulary_optimization/vocabulary_optimization.py
```

The program uses fixed inputs and accepts no configurable command-line options.
It does not read standard input or files, write data files, use randomness, or
make network requests. Importing the module does not run the experiment. It
prints the comparison and a validation summary to standard output after all
sixteen checks pass. A failed check raises `AssertionError` with its check ID
before the comparison is printed. Unhandled errors exit nonzero.

## Model and Experiment

The base vocabulary contains every character in the corpus. The candidate set
contains distinct substrings of length at least two occurring in the corpus.
The corpus must contain at least one nonempty string. Repeated strings count
separately. The budget K is between zero and the number of candidates.

For a selected set S, the cost C(S) is the sum of minimum token counts for
independent segmentations of the input strings using the base vocabulary and
S. Dynamic programming computes each minimum and reconstructs a segmentation.
The exhaustive method evaluates every K-element candidate subset, which is
sufficient because adding tokens cannot increase the minimum cost. The frequency
method ranks overlapping substring occurrences. The greedy method repeatedly
selects a token with the largest reduction in the current corpus cost. All
selection ties are resolved in lexicographic order.

| Case | Corpus | Candidates | K |
| --- | --- | --- | ---: |
| A | `abab`, `abac` | `ab`, `ba`, `ac` | 1 |
| B | `abcd`, `abcd`, `abcd`, `bc` | `ab`, `bc`, `cd` | 2 |
| C | `aaaa`, `bcdef` | `aa`, `bcdef` | 1 |

Let M be the maximum token length over the base vocabulary and all candidates.
The sum of the ceilings of each string length divided by M is a positive lower
bound L on the optimum C*. For a feasible solution with cost U, the actual
ratio U/C* is at most U/L. This last bound does not require knowing C*.

## Expected Results

```text
case method vocabulary cost ratio upper gap evaluated
A baseline=8 lower=4
A exact ab 5 1.0000 1.2500 0 3
A frequency ab 5 1.0000 1.2500 0 -
A greedy ab 5 1.0000 1.2500 0 -
B baseline=14 lower=7
B exact ab,cd 8 1.0000 1.1429 0 3
B frequency ab,bc 10 1.2500 1.4286 2 -
B greedy ab,bc 10 1.2500 1.4286 2 -
C baseline=9 lower=2
C exact bcdef 5 1.0000 2.5000 0 2
C frequency aa 7 1.4000 3.5000 2 -
C greedy bcdef 5 1.0000 2.5000 0 -
Validation: 16/16 PASS
```

The `cost` column is the total minimum token count, `ratio` is U/C*, `upper`
is U/L, and `gap` is U minus C*. The `evaluated` column counts subsets
examined by exhaustive search. A hyphen means that no count is printed for
that method. Ratios are displayed to four decimal places. For a strict 10%
quality threshold, the lower-bound certificate uses the integer comparison
`10 * U <= 11 * L`, rather than a rounded display value.

Case A demonstrates reuse across strings. In case B, selecting `bc` first
prevents either overlapping candidate from improving the remaining cost.
Choosing `ab` and `cd` instead achieves the exhaustive optimum. Case C shows
that occurrence frequency alone misses the larger saving from a longer token.
Even the optimal greedy solution in case C has a loose upper bound of 2.5.

## Validation

The program includes the following executable checks. No separate test runner
or third-party test framework is required.

| ID | Check | Expected result |
| --- | --- | --- |
| V01 | Base vocabulary only on `abab` | Four individual character tokens |
| V02 | Empty input string | Empty token tuple |
| V03 | Minimum segmentation of `abab` with `ab` available | `ab`, `ab` |
| V04 | Join every computed segmentation in all three cases | Original input string |
| V05 | Check every token in these segmentations | Member of the corresponding vocabulary |
| V06 | Enumerate every partition of each string for those vocabularies | Same minimum count as dynamic programming |
| V07 | Count overlapping `aa` occurrences in `aaaa` | 3 |
| V08 | Check every selected set | Exactly K distinct candidates |
| V09 | Count exhaustive evaluations for each case | Binomial coefficient for the candidate count and K |
| V10 | Case A baseline, optimum, frequency, greedy, lower bound | `(8, 5, 5, 5, 4)` |
| V11 | Case B baseline, optimum, frequency, greedy, lower bound | `(14, 8, 10, 10, 7)` |
| V12 | Case C baseline, optimum, frequency, greedy, lower bound | `(9, 5, 7, 5, 2)` |
| V13 | Compare positive lower bounds with optima | `0 < L <= C*` in each case |
| V14 | Compare both heuristic ratios using exact fractions | `1 <= U/C* <= U/L` in each case |
| V15 | Tie with corpus `ab`, `cd`, candidates `cd`, `ab`, K = 1 | All methods choose `ab` |
| V16 | Zero budget with corpus `abab` and candidate `ab` | Empty selected sets and four tokens for every method |

V06 enumerates the possible cuts between characters independently of the
minimum-token dynamic program. V14 compares exact rational numbers rather
than the rounded values printed in the output.

## Limitations

The exhaustive optimum is relative to the supplied finite candidate set.
The observed ratios are specific to these inputs, not worst-case guarantees
for either heuristic. The length-based lower bound ignores candidate
availability at particular positions and the budget, so it can be loose.
Exhaustive subset search grows combinatorially. The experiment concerns direct
segmentation, not BPE merge order, dictionary storage costs, runtime benchmarks,
or language-model accuracy.
