# Cross-Domain Prediction

## Purpose

This experiment compares cross-task prediction under shared linear
representations, confounding alone, and task-specific representations.
It examines whether adjusting for an observed confounder separates the
contribution of a candidate shared feature from the confounder's contribution.

## Requirements

- Python 3
- NumPy with `numpy.random.default_rng`

NumPy is the only direct third-party dependency. In a separate Python
environment outside the repository, install it with:

```sh
python -m pip install numpy
```

## Verified Environment

The reference output was measured with Python 3.13.5 and NumPy 2.3.5.
These versions describe the reference environment rather than limiting the
runtime requirements.

## Run

From the repository root in the prepared environment:

```sh
python -B python/cross_domain_prediction/cross_domain_prediction.py
```

The program uses fixed conditions, defines no command-line options, reads
no input files or standard input, and writes no files. It requires no network
access or elevated privileges to run. Importing the module does not execute
the experiment. Successful execution exits with status 0. Unhandled errors,
including a missing NumPy installation, propagate normally.

## Model and Experiment

For each task, the variables `c`, `u`, `z`, and `noise` are independent
standard normal variables. The candidate shared feature is defined as
`x = rho * c + sqrt(1 - rho**2) * u`. The response is
`y = beta * x + c + delta * z + sigma * noise`. The correlation `rho` is 0.8,
and the noise scale `sigma` is 0.5. The task-specific coefficient `delta` is
0.5 for task A and -0.5 for task B.

| Condition | Beta A | Beta B |
| --- | ---: | ---: |
| `shared` | 1 | 1 |
| `confounded` | 0 | 0 |
| `task_specific` | 1 | -1 |

Each condition starts a fresh NumPy random generator with seed 42. The
program generates 2,000 training observations for A, then B, followed by
2,000 evaluation observations for A, then B. Resetting the seed makes the
explanatory variables and noise samples common across conditions. Within
a condition, the four samples are generated separately in that order.
The arrays use double-precision floating-point values.

All models include an intercept and use `numpy.linalg.lstsq` on the training
data of the source task. The evaluation data are independent of the training
data. The fitted coefficients remain fixed when evaluating either task.

| Model | Predictors | Evaluation |
| --- | --- | --- |
| `X` | x | Within-task and cross-task |
| `C` | c | Within-task and cross-task |
| `XC` | x, c | Within-task and cross-task |
| `XCZ` | x, c, z | Within-task only |

The population slope for `X` is `beta + rho`, while the coefficient of x in
`XC` is `beta` under the specified independence assumptions. Since `rho`
is strictly between -1 and 1, the population covariance matrix of x and c
is nonsingular. The task-specific feature has no assumed correspondence
across tasks, so `XCZ` is evaluated only within its source task.

## Expected Results

The first line records the Python and NumPy versions. Each condition begins
with a blank line and the condition name. For each source task, the program
prints the two fitted slopes `beta_X` and `beta_XC`, followed by the scores
for target A and then target B. A score row gives the mean squared error
(MSE), coefficient of determination R2, and Pearson correlation, in that
order. R2 is one minus MSE divided by the population-form sample variance
of the evaluation response. A negative R2 indicates an error greater than
that of the evaluation mean baseline. Each `delta` row gives MSE(C) minus
MSE(XC), calculated before rounding. All numerical fields are printed to four
decimal places.

The following is the measured reference output for the environment above.

```text
Python 3.13.5, NumPy 2.3.5

shared
A beta_X=1.8356 beta_XC=1.0791
A->A X   0.8646 0.7891 0.8889
A->A C   0.8566 0.7910 0.8897
A->A XC  0.4988 0.8783 0.9374
A->A XCZ 0.2382 0.9419 0.9707
delta=0.3578
A->B X   0.8834 0.7831 0.8854
A->B C   0.8632 0.7880 0.8880
A->B XC  0.4954 0.8783 0.9373
delta=0.3678
B beta_X=1.8040 beta_XC=0.9854
B->A X   0.8610 0.7900 0.8889
B->A C   0.8588 0.7905 0.8897
B->A XC  0.4954 0.8792 0.9377
delta=0.3634
B->B X   0.8803 0.7838 0.8854
B->B C   0.8641 0.7878 0.8880
B->B XC  0.4926 0.8790 0.9376
B->B XCZ 0.2486 0.9390 0.9691
delta=0.3716

confounded
A beta_X=0.8356 beta_XC=0.0791
A->A X   0.8646 0.4164 0.6475
A->A C   0.4957 0.6654 0.8160
A->A XC  0.4988 0.6633 0.8147
A->A XCZ 0.2382 0.8392 0.9164
delta=-0.0031
A->B X   0.8834 0.4135 0.6447
A->B C   0.4926 0.6729 0.8205
A->B XC  0.4954 0.6711 0.8194
delta=-0.0027
B beta_X=0.8040 beta_XC=-0.0146
B->A X   0.8610 0.4188 0.6475
B->A C   0.4954 0.6656 0.8160
B->A XC  0.4954 0.6656 0.8160
delta=0.0001
B->B X   0.8803 0.4155 0.6447
B->B C   0.4925 0.6730 0.8205
B->B XC  0.4926 0.6730 0.8205
B->B XCZ 0.2486 0.8350 0.9140
delta=-0.0000

task_specific
A beta_X=1.8356 beta_XC=1.0791
A->A X   0.8646 0.7891 0.8889
A->A C   0.8566 0.7910 0.8897
A->A XC  0.4988 0.8783 0.9374
A->A XCZ 0.2382 0.9419 0.9707
delta=0.3578
A->B X   5.0092 -4.4338 -0.2127
A->B C   3.4570 -2.7500 0.2312
A->B XC  4.6184 -4.0099 -0.0043
delta=-1.1614
B beta_X=-0.1960 beta_XC=-1.0146
B->A X   4.8829 -0.1912 -0.8889
B->A C   3.4524 0.1578 0.8897
B->A XC  4.6092 -0.1244 -0.0216
delta=-1.1568
B->B X   0.8803 0.0451 0.2127
B->B C   0.8734 0.0526 0.2312
B->B XC  0.4926 0.4657 0.6828
B->B XCZ 0.2486 0.7304 0.8547
delta=0.3808
```

In the shared condition, adjustment retains positive slopes near one in both
tasks. The cross-task MSE reduction from adding x is near 0.36, the
population value of `1 - rho**2`. In the confounded condition, cross-task
prediction with X has positive R2, but the adjusted slopes and incremental
MSE reductions are near zero. In the task-specific condition, adjustment
reveals opposite slope signs, and transferring XC increases MSE relative to
C in both directions. These comparisons concern fixed model coefficients
rather than refitting on the target data.

NumPy does not guarantee random-stream compatibility between versions.
Floating-point calculations can also depend on numerical libraries. Exact
sample results are reference values, not universal compatibility criteria.

## Limitations

The experiment uses a known linear data-generating model, an observed
confounder, common feature scales, independent errors, and fixed sample
sizes and seed. It does not establish causal effects or statistical
significance for arbitrary data, identify unobserved confounders, or test
neural measurements. Changes in feature scales, distributions, error
variances, or collinearity can affect the interpretation of coefficients
and prediction scores. A single seed does not characterize the sampling
distribution of the estimates.

## Files

- `cross_domain_prediction.py`: synthetic sampling, regression fitting,
  within-task and cross-task evaluation, and formatted scores.
