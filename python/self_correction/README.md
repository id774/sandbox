# Self-Correction Transitions

## Purpose

This experiment evaluates how one self-correction pass changes the accuracy of
answers produced by a language model. In a self-correction pass, the model
reviews its own answers and rewrites the ones that it judges to be wrong. The
experiment counts how each answer moves between correct and wrong, estimates
the transition rates, and calculates the initial accuracy at which the pass
neither raises nor lowers the expected accuracy. It then applies an exact
binomial test to decide whether to adopt the pass, and it compares the
decisions across evaluation sizes. All answers in the experiment are synthetic.

## Requirements

- Python 3.7 or later
- NumPy with `numpy.random.default_rng` and `Generator.multinomial`
- SciPy 1.7.0 or later, which provides `scipy.stats.binomtest`

NumPy and SciPy are the only third-party dependencies. Install them in a
separate Python environment using the normal Python package installation
mechanism. The tests use the standard library module `unittest`.

## Verified Environment

The reference output was measured with Python 3.13.18, NumPy 2.5.3, and SciPy
1.18.1 on Ubuntu 24.04.5 LTS (x86_64). These versions describe the reference
environment rather than limiting the runtime requirements.

## Files

- `self_correction.py`: transition counts, rate estimates, the break-even
  accuracy, the adoption decision, and the two simulations.
- `test_self_correction.py`: five `unittest` cases.

## Run

From the repository root in an environment with NumPy and SciPy installed:

```sh
python -B python/self_correction/self_correction.py
python -B -m unittest discover -s python/self_correction -p 'test_*.py' -v
```

The program uses fixed conditions, takes no command-line options, reads no
input files or standard input, and writes no files. It requires no network
access or elevated privileges to run. The simulations run when the file is
executed as a script and not when it is imported. Successful execution of the
program or the tests exits with status 0. Unhandled errors, including a missing
NumPy or SciPy installation, propagate normally.

## Model

The model uses three probabilities:

| Symbol | Meaning |
| --- | --- |
| `p` | Probability that an answer is correct before the pass |
| `q` | Probability that a wrong answer becomes correct |
| `r` | Probability that a correct answer becomes wrong |

The expected accuracy after the pass is `p * (1 - r) + (1 - p) * q`, so the
expected change is `(1 - p) * q - p * r`. When `q + r` is positive, the change
is positive exactly when `p` is less than `q / (q + r)`. This value is the
break-even accuracy, and `boundary` returns it.

`tally` takes two dictionaries that map question IDs to Boolean correctness
values, one for the answers before the pass and one for the answers after it.
It raises `ValueError` when the two sets of question IDs differ. The result is a
`Transitions` object with four counts:

| Count | Before | After |
| --- | --- | --- |
| `kept` | Correct | Correct |
| `broken` | Correct | Wrong |
| `fixed` | Wrong | Correct |
| `missed` | Wrong | Wrong |

`estimate` returns the estimates of `p`, `q`, and `r` from these counts. It
returns `None` for a rate whose denominator is zero. `boundary` returns `None`
when either rate is unavailable or when both rates are zero.

## Adoption Decision

Questions whose correctness does not change have no effect on the difference
in accuracy, so `judge` uses only the `fixed` and `broken` counts. If the pass
has no effect on accuracy, a changed question is equally likely to be fixed or
broken. `judge` therefore applies a two-sided exact binomial test with success
probability 0.5 and a significance level of 0.05.

| Decision | Condition |
| --- | --- |
| `adopt` | The p-value is less than 0.05 and `fixed` is greater than `broken` |
| `reject` | The p-value is less than 0.05 and `broken` is greater than `fixed` |
| `hold` | The p-value is at least 0.05, or no question changed |

## Simulations

Both simulations use `q = 0.40` and `r = 0.15`, which give a break-even accuracy
of about 0.7273. Each simulation creates its own NumPy random generator with
seed 42 and draws the four counts from a multinomial distribution.

`compare_initial_accuracy` draws one set of 100,000 questions for each of five
initial accuracies: 0.50, 0.60, the break-even accuracy, 0.80, and 0.90. It
prints the theoretical accuracy after the pass and the simulated accuracies
before and after it.

`compare_sample_size` fixes the initial accuracy at 0.80, where the pass lowers
the expected accuracy to 0.76. For 100, 200, 500, and 1,000 questions, it prints
the decision for the expected `fixed` and `broken` counts. It then repeats the
evaluation 10,000 times and prints the fraction of repetitions that led to each
decision.

## Expected Results

The program prints 10 lines. The following is the measured reference output for
the environment above.

```text
boundary=0.7273
p=0.5000 theory=0.6250 before=0.4970 after=0.6223
p=0.6000 theory=0.6700 before=0.6006 after=0.6711
p=0.7273 theory=0.7273 before=0.7261 after=0.7268
p=0.8000 theory=0.7600 before=0.7980 after=0.7590
p=0.9000 theory=0.8050 before=0.8992 after=0.8048
n=100 fixed=8 broken=12 p_value=0.5034 decision=hold rates={'adopt': 0.0009, 'hold': 0.9011, 'reject': 0.098}
n=200 fixed=16 broken=24 p_value=0.2682 decision=hold rates={'adopt': 0.0004, 'hold': 0.8042, 'reject': 0.1954}
n=500 fixed=40 broken=60 p_value=0.0569 decision=hold rates={'adopt': 0.0, 'hold': 0.5177, 'reject': 0.4823}
n=1000 fixed=80 broken=120 p_value=0.0057 decision=reject rates={'adopt': 0.0, 'hold': 0.1983, 'reject': 0.8017}
```

The expected accuracy rises when the initial accuracy is 0.50 or 0.60 and falls
when it is 0.80 or 0.90. At the break-even accuracy, it does not change.

The pass lowers the expected accuracy by 0.04 in every evaluation of the second
simulation. With 100 questions, 90.11 percent of the repetitions still end in
`hold` and 9.8 percent end in `reject`. With 1,000 questions, 80.17 percent end
in `reject`. An evaluation with 100 questions is therefore too small to detect
this decrease reliably.

NumPy does not guarantee random-stream compatibility between versions, so the
simulated accuracies and the decision rates are reference values rather than
universal compatibility criteria. The break-even accuracy, the theoretical
accuracies, the expected counts, the p-values, and the decisions for the
expected counts do not depend on the random stream.

## Tests

| Test | What it checks |
| --- | --- |
| `test_example_of_100_questions` | Counts of 68, 12, 8, and 12 give `p = 0.80`, `q = 0.40`, `r = 0.15`, a break-even accuracy of 8/11, and an accuracy of 0.76 after the pass |
| `test_tally_pairs_results_by_id` | Results are paired by question ID regardless of order, and different ID sets raise `ValueError` |
| `test_rates_without_denominator` | Rates without a denominator and undefined break-even accuracies are `None`, and `r = 0` gives a break-even accuracy of 1 |
| `test_p_value_matches_binomial_sum` | The p-values match direct sums of binomial coefficients for four pairs of counts |
| `test_decisions` | The three decisions and the case with no changed question return the expected results |

## Limitations

The experiment uses supplied probabilities, not measurements of language
models. The rates `q` and `r` of an actual model depend on the model, the
revision prompt, and the questions, so they must be estimated again when any of
these change. Applying the break-even accuracy to a question set with a
different initial accuracy assumes that `q` and `r` stay the same.

The test treats questions as independent. Groups of related questions, such as
several questions about one passage, can make the probability of a wrong
decision higher than the significance level suggests. Adding questions and
repeating the test until the p-value falls below 0.05 can also raise that
probability above 0.05. Grading errors change the transition counts directly.

The model covers a single pass. It does not cover repeated passes, the cost or
the latency of the pass, or the selection of one answer from several
candidates.
