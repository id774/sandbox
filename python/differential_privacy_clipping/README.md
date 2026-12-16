# Differential Privacy Clipping Threshold

## Purpose

This experiment selects a clipping threshold for releasing a sample mean with
the Laplace mechanism under pure differential privacy. With the privacy
parameter fixed, it compares the squared errors caused by clipping and by
noise for three input distributions. It also checks the analytical expected
error against a seeded Monte Carlo simulation.

## Requirements

- Python 3
- NumPy with `numpy.random.default_rng`

NumPy is the only direct third-party dependency. In a separate Python
environment outside the repository, install it with:

```sh
python -m pip install numpy
```

## Verified Environment

The reference output was measured with Python 3.13.5 and NumPy 2.3.5 on
Debian GNU/Linux 13 (trixie) for x86_64. These versions describe the
reference environment rather than limiting the runtime requirements.

## Run

From the repository root in the prepared environment:

```sh
python -B python/differential_privacy_clipping/differential_privacy_clipping.py
```

The program uses fixed parameters, defines no command-line options, reads no
input files or standard input, and writes no files. It requires no network
access or elevated privileges to run. Importing the module does not execute
the experiment. Successful execution exits with status 0. Unhandled errors,
including a missing NumPy installation, propagate normally.

## Model and Experiment

Each dataset holds `n` measurements, one per person, and every measurement
lies in the range from 0 to `B = 100`. Two datasets are adjacent when exactly
one measurement is replaced. For a threshold `c` with `0 < c <= B`, each
measurement `x` is replaced by `min(x, c)`. The mean of the clipped values
then has global sensitivity `c / n`. The program adds Laplace noise with
scale `c / (n * epsilon)` to that mean, where `epsilon = 1`. Because each
threshold is fixed independently of the data, every threshold gives the same
`epsilon`-differential privacy guarantee.

The error is measured against the unclipped sample mean. Let `m1(c)` and
`m2(c)` be the first and second moments of `max(X - c, 0)` for a single
measurement `X`. The expected squared error over the data and the noise is:

```text
R(c) = m1(c)**2 + (m2(c) - m1(c)**2) / n + 2 * c**2 / (n * epsilon)**2
```

The first two terms come from clipping and appear as `clip` in the output.
The last term is the noise variance and appears as `noise`. The three input
distributions are:

| Distribution | Measurement |
| --- | --- |
| `A` | Uniform on [0, 1] |
| `B` | Uniform on [0, 1] with probability 0.999, and 100 with probability 0.001 |
| `C` | Uniform on [0, 100] |

For a uniform distribution on [0, a], the moments are
`m1(c) = max(a - c, 0)**2 / (2 * a)` and
`m2(c) = max(a - c, 0)**3 / (3 * a)`. Distribution `B` combines the moments
of its uniform part and of the point mass at 100 in the proportions 0.999 and
0.001.

The optimal threshold minimizes `R(c)` over the 10,000 grid values 0.01,
0.02, and so on up to 100. The search uses the analytical expression and no
random numbers.

For `n = 1000`, the program simulates each distribution with three
thresholds: 100, which applies no clipping, the grid optimum, and a
representative threshold of 0.5 for `A`, 25 for `B`, and 50 for `C`. One
random generator with seed 42 serves all simulations, which run in the order
`A`, `B`, `C`. Each distribution uses 100,000 trials, generated in batches of
500 datasets. The three thresholds share each dataset, and each threshold
draws its own noise. The measured mean squared error (MSE) is the average
squared error over the trials. Its standard error is the sample standard
deviation with one degree of freedom removed, divided by the square root of
the number of trials. The value `z` is the measured MSE minus the
theoretical MSE, divided by the standard error.

The program then reports the grid optimum and its theoretical MSE for each
distribution at `n` values of 100, 1,000, and 10,000.

## Expected Results

The output has 20 lines in two parts. The first header line precedes nine
simulation rows, three thresholds for each distribution. The second header
line, `n distribution c theory`, precedes nine rows for the sample-size
comparison. Thresholds are printed with two decimal places,
the other numerical fields in exponent notation with six digits after the
decimal point, and `z` with a sign and three decimal places.

The following is the measured reference output for the environment above.

```text
distribution c clip noise theory measured se z
A 100.00 0.000000e+00 2.000000e-02 2.000000e-02 2.000407e-02 1.419200e-04 +0.029
A 0.99 2.830833e-09 1.960200e-06 1.963031e-06 1.942438e-06 1.349577e-08 -1.526
A 0.50 1.565104e-02 5.000000e-07 1.565154e-02 1.565022e-02 4.071531e-06 -0.325
B 100.00 0.000000e+00 2.000000e-02 2.000000e-02 2.010547e-02 1.431778e-04 +0.737
B 49.99 4.999499e-03 4.998000e-03 9.997499e-03 9.990835e-03 5.392789e-05 -0.124
B 25.00 1.124437e-02 1.250000e-03 1.249437e-02 1.238176e-02 6.355927e-05 -1.772
C 100.00 0.000000e+00 2.000000e-02 2.000000e-02 1.988640e-02 1.412632e-04 -0.804
C 98.45 1.565688e-04 1.938481e-02 1.954137e-02 1.972254e-02 1.392531e-04 +1.301
C 50.00 1.565104e+02 5.000000e-03 1.565154e+02 1.564794e+02 4.076487e-02 -0.883
n distribution c theory
100 A 0.93 1.800658e-04
100 B 5.21 1.041756e-01
100 C 93.10 1.800573e+00
1000 A 0.99 1.963031e-06
1000 B 49.99 9.997499e-03
1000 C 98.45 1.954137e-02
10000 A 1.00 2.000000e-08
10000 B 98.21 1.964283e-04
10000 C 99.66 1.989895e-04
```

All nine measured MSE values lie within 1.8 standard errors of the
theoretical values. At `n = 1000`, the grid optima are 0.99, 49.99, and 98.45
for `A`, `B`, and `C`. Relative to no clipping, the optimum reduces the
theoretical MSE by a factor of about 10,188 for `A`, by about 50% for `B`, and
by about 2.3% for `C`. For `B`, a threshold of 1 or more clips only the
values of 100, so `R(c)` is a quadratic function of `c` with its continuous
minimum near 49.9875, consistent with the grid optimum. As `n` grows, the
noise variance shrinks with the square of `n` while the squared clipping bias
does not change, so the optimum moves toward the upper bound. For `B`, it
rises from 5.21 at `n = 100` to 98.21 at `n = 10000`.

NumPy does not guarantee random-stream compatibility between versions.
Floating-point calculations can also depend on numerical libraries. The
simulated values are reference values, not universal compatibility criteria.
The analytical values and grid optima do not depend on random numbers.

## Limitations

The experiment assumes one measurement per person, a fixed and public sample
size, and synthetic input distributions chosen before any sensitive data are
seen. The privacy guarantee holds for every input in the permitted range,
while the optimality of a threshold holds only for the assumed distribution.
Choosing the threshold from the sensitive data, such as its maximum or a
quantile, makes the noise scale depend on the data and breaks the pure
differential privacy guarantee unless a separate private selection mechanism
and its privacy cost are included. Repeated releases from the same data
consume additional privacy budget under composition. The guarantee assumes
exact arithmetic and continuous distributions. The floating-point
calculations and the NumPy generator are not a verified production
mechanism, and the fixed seed serves only reproducibility. The simulation
checks the MSE expression, not the privacy guarantee itself. Grid optima can
differ from continuous optima by up to the grid spacing.

## Files

- `differential_privacy_clipping.py`: analytical expected error, grid search
  for clipping thresholds, Monte Carlo simulation, and formatted output.
