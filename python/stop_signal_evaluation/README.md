# Stop Signal Evaluation

## Purpose

This experiment evaluates a signal for stopping the reasoning of a language
model before it finishes. Such a signal can be a repeated intermediate answer or
a high confidence score. The accuracy at the time of the signal does not show
how many wrong answers further reasoning would correct or how many correct
answers it would change to wrong ones. The program therefore compares two
answers to each question. One is obtained by stopping at the signal, and the
other is obtained by continuing. It estimates both rates of change, calculates
the net value of continuing with a confidence interval, and calculates how many
questions are needed to tell that value from zero. All answers in the experiment
are synthetic.

## Requirements

- Python 3.8 or later, for `statistics.NormalDist`

The program uses only the Python standard library.

## Verified Environment

The reference output was measured with Python 3.13.18 on Ubuntu 24.04.5 LTS
(x86_64). These versions describe the reference environment rather than limiting
the runtime requirements.

## Run

From the repository root:

```sh
python -B python/stop_signal_evaluation/stop_signal_evaluation.py
```

The program uses fixed conditions, takes no command-line options, reads no input
files or standard input, and writes no files. It requires no network access or
elevated privileges to run. The two conditions are evaluated when the file is
executed as a script and not when it is imported. Successful execution exits
with status 0. Unhandled errors propagate normally. The run finishes in less
than one second.

## Model

The evaluation covers only the questions for which the signal appeared. The
model uses four quantities:

| Symbol | Meaning |
| --- | --- |
| `q` | Accuracy of the answers obtained by stopping at the signal |
| `u` | Repair rate, the fraction of wrong answers that become correct when the reasoning continues |
| `v` | Harm rate, the fraction of correct answers that become wrong when the reasoning continues |
| `c` | Additional cost of continuing, on a scale where one wrong answer costs 1 |

Continuing changes the accuracy by `(1 - q) * u - q * v`. The net value of
continuing subtracts the additional cost:

```text
value = (1 - q) * u - q * v - c
```

A positive value favors continuing, and a negative value favors stopping. Two
groups of questions with the same accuracy at the signal can therefore require
opposite choices.

### Estimation from paired records

`summarize` takes a list of rows and the loss per token. Each row describes one
question and contains three values:

| Position | Value |
| --- | --- |
| 1 | 1 if the answer obtained by stopping is correct, and 0 if it is wrong |
| 2 | 1 if the answer obtained by continuing is correct, and 0 if it is wrong |
| 3 | Number of additional tokens used by continuing, excluding the tokens used to detect the signal |

If the reasoning is continued several times from the same point, the second
value is the fraction of correct answers, and the question still occupies one
row. The loss per token converts tokens to the scale on which one wrong answer
costs 1. The function returns a dictionary:

| Key | Value |
| --- | --- |
| `repair` | Estimate of `u`, or `None` when no answer obtained by stopping is wrong |
| `harm` | Estimate of `v`, or `None` when no answer obtained by stopping is correct |
| `value` | Mean over the questions of the change in correctness minus the additional cost |
| `interval` | Lower and upper limits of the 95% confidence interval for `value`, based on a normal approximation |

### Number of questions

`required_questions` takes the fraction of all questions that change from wrong
to correct, the fraction that change from correct to wrong, the additional cost,
and the statistical power. The power is 0.8 by default. With `g` and `l` for the
two fractions, the function rounds the following value up to an integer:

```text
n = (z(0.975) + z(power))^2 * (g + l - (g - l)^2) / (g - l - c)^2
```

Here `z(p)` is the quantile of the standard normal distribution at probability
`p`. The result is the approximate number of questions with a signal needed to
find a net value different from zero with a two-sided test at the 5%
significance level. The formula assumes that every question has the same
additional cost and that the reasoning is continued once for each question.

## Conditions

Both conditions contain 1,000 questions with a signal. Stopping gives 800
correct answers and 200 wrong answers in each condition, so `q` is 0.80.
Continuing uses 6,400 additional tokens for every question, and the cost of
these tokens is 0.02. The number of answers changed by continuing is fixed:

| Condition | Wrong to correct | Correct to wrong | `u` | `v` |
| --- | --- | --- | --- | --- |
| A | 100 | 40 | 0.50 | 0.05 |
| B | 20 | 40 | 0.10 | 0.05 |

## Expected Results

The program prints two lines. The following is the measured reference output for
the environment above. `questions` is the result of `required_questions`.

```text
A: repair=0.50 harm=0.05 value=+0.040 interval=[+0.017, +0.063] questions=670
B: repair=0.10 harm=0.05 value=-0.040 interval=[-0.055, -0.025] questions=293
```

The accuracy at the signal, the harm rate, and the cost are the same in both
conditions. The repair rate alone makes the net value positive in condition A
and negative in condition B. Neither interval contains zero, so 1,000 questions
are enough to favor continuing in condition A and stopping in condition B.

The net values have the same absolute value, but condition A needs about 2.3
times as many questions. Correctness changes for 14% of the questions in
condition A and for 6% in condition B, so the differences vary more in
condition A.

## Limitations

The conditions are assumptions and not measurements of a language model. The
repair and harm rates of an actual model depend on the model, the signal, and
the questions, so they must be measured again when any of these change.

The calculation covers only questions for which the signal appeared. It does not
include the cost of detecting the signal or the fraction of questions for which
the signal appears. Both are needed to decide whether to adopt the stopping
method as a whole.

The interval and the number of questions use a normal approximation and treat
questions as independent. The approximation is less accurate when only a few
answers change. `summarize` needs at least two rows and otherwise raises
`statistics.StatisticsError`. `required_questions` applies only when the net
value differs from zero. When the net value is zero, no finite number of
questions is sufficient. In that case the function raises `ZeroDivisionError` or
returns a very large number, depending on floating-point rounding.

## Files

- `stop_signal_evaluation.py`: paired evaluation, number of questions, the two
  synthetic conditions, and text output.
