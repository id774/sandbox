# SGD Batch Size Mean Squared Error

## Purpose

This experiment examines how the batch size of stochastic gradient descent
(SGD) affects the final error when the total number of samples used for
training is fixed. A larger batch reduces the variance of each gradient
estimate, but it also reduces the number of updates. On a one-dimensional
quadratic objective, the mean squared error after the last update has a closed
form with two terms: the part of the initial error that remains after the
updates and the part accumulated from gradient noise. The program computes
both terms for each batch size, checks the closed form against a seeded Monte
Carlo simulation, and repeats the calculation with the learning rate scaled in
proportion to the batch size.

## Requirements

- Python 3.6 or later, for f-strings and underscores in numeric literals
- NumPy 1.17 or later, for `numpy.random.default_rng`

NumPy is the only direct third-party dependency.

## Verified Environment

The reference output was measured with Python 3.13.18 and NumPy 2.5.3 on
Ubuntu 24.04.5 LTS (x86_64). These versions describe the reference environment
rather than limiting the runtime requirements.

## Run

From the repository root in an environment with NumPy installed:

```sh
python -B python/sgd_batch_size_mse/sgd_batch_size_mse.py
```

The program uses fixed conditions, takes no command-line options, reads no
input files or standard input, and writes no files. It requires no network
access or elevated privileges to run. The experiment runs when the file is
executed as a script and not when it is imported. Successful execution exits
with status 0. Unhandled errors, including a missing NumPy installation,
propagate normally. The run took about 1.5 seconds in the reference
environment.

## Model and Experiment

The objective is `f(z) = a * (z - z_star)**2 / 2` with curvature `a = 1`. Each
update uses the gradient estimate `g_k = a * (z_k - z_star) + xi_k`, where the
noise `xi_k` has mean 0 given the current state. The noise of one sample has
standard deviation `sigma = 1`, and the noise of different samples is
independent, so the mean of `m` sample gradients has noise variance
`sigma**2 / m`. With the error `e_k = z_k - z_star` and learning rate `eta`,
the update `z_{k+1} = z_k - eta * g_k` becomes:

```text
e_{k+1} = q * e_k - eta * xi_k,   q = 1 - eta * a
```

The total number of samples is fixed at `N = 256`, so a batch size `m` gives
`K = N / m` updates. Squaring the recurrence and taking expectations removes
the cross term, because the noise has mean 0 given the current error. After
`K` updates from the initial error `e_0 = 1`, the mean squared error is:

```text
E[e_K**2] = q**(2K) * e_0**2 + (eta**2 * sigma**2 / m) * (1 - q**(2K)) / (1 - q**2)
```

The first term is printed as `bias` and is the part of the initial error that
remains. The second term is printed as `noise` and is the error accumulated
from gradient noise. `MSE` is their sum. The error converges only when the
absolute value of `q` is less than 1, which requires `0 < eta * a < 2`. Within
that range, increasing the batch size increases `bias`, because the exponent
`2K` becomes smaller, and decreases `noise`, because both the factor `1 / m`
and the factor `1 - q**(2K)` become smaller.

The first table uses `eta = 0.1` for the batch sizes 1, 2, 4, and so on up to
256. For each batch size, the Monte Carlo column runs 200,000 independent SGD
sequences as one NumPy array and reports the mean of the squared final error.
For Gaussian noise, the mean of `m` sample noises has the same distribution as
one normal variate with standard deviation `sigma / sqrt(m)`, so the program
draws one such variate per sequence and update. One random generator with
seed 0 serves all simulations, which run in increasing order of `m`.

The second table uses the closed form only. It sets `eta = 0.1 * m / 8` for
the batch sizes 8 through 256, so that `eta / m` stays equal to its value at
`m = 8`. A batch size whose learning rate gives `eta * a >= 2` is reported as
unstable.

## Expected Results

The output has 20 lines. The first table has a title line, a header line, and
nine rows. A blank line follows. The second table has a title line, a header
line, and six rows. The following is the measured reference output for the
environment above.

```text
fixed learning rate eta = 0.1
   m    K      bias     noise       MSE  Monte Carlo
   1  256  0.000000  0.052632  0.052632     0.052660
   2  128  0.000000  0.026316  0.026316     0.026468
   4   64  0.000001  0.013158  0.013159     0.013161
   8   32  0.001179  0.006571  0.007750     0.007735
  16   16  0.034337  0.003177  0.037513     0.037496
  32    8  0.185302  0.001340  0.186642     0.186606
  64    4  0.430467  0.000468  0.430936     0.430954
 128    2  0.656100  0.000141  0.656241     0.656162
 256    1  0.810000  0.000039  0.810039     0.810028

learning rate proportional to m, eta = 0.1 * m / 8
   m    K    eta  eta*A      bias     noise       MSE
   8   32   0.10   0.10  0.001179  0.006571  0.007750
  16   16   0.20   0.20  0.000792  0.006939  0.007731
  32    8   0.40   0.40  0.000282  0.007810  0.008092
  64    4   0.80   0.80  0.000003  0.010417  0.010419
 128    2   1.60   1.60  0.129600  0.027200  0.156800
 256    1   3.20   3.20  unstable because eta*A >= 2
```

Every Monte Carlo value lies within 0.6% of the closed-form `MSE`. With a
fixed learning rate, the smallest `MSE` is 0.007750 at `m = 8`. For batch sizes
up to 4, at least 64 updates reduce `bias` below 0.000002, and `MSE` halves
each time the batch size doubles. Increasing the batch size from 8 to 16
lowers `noise` from 0.006571 to 0.003177, while `bias` rises from 0.001179 to
0.034337, so `MSE` grows by a factor of about 4.84.

With a fixed learning rate, doubling the batch size halves `K`, so the new
`bias` is `q**K * e_0**2`, which equals the square root of the current `bias`
multiplied by `|e_0|`. The new `noise` equals the current `noise` divided by
`2 * (1 + q**K)`. When `0 < eta * a <= 1`, the reduction in `noise` is at
least half and less than three quarters of the current `noise`. Doubling
therefore lowers `MSE` when the increase in `bias` is less than half of the
current `noise`, and it raises `MSE` when the increase is at least three
quarters of the current `noise`. At `m = 4`, the increase of 0.001178 is below
half of the current `noise`, 0.006579. At `m = 8`, the increase of 0.033158
exceeds three quarters of the current `noise`, 0.004928.

When the learning rate grows in proportion to the batch size, `MSE` at
`m = 16` is 0.007731, close to the 0.007750 at `m = 8`, and it stays within
5% of that value up to `m = 32`. As `K` grows, `noise` approaches
`eta * sigma**2 / (m * a * (2 - eta * a))`. Keeping `eta / m` constant leaves
only the factor `1 / (2 - eta * a)`, which raises `noise` to 0.010417 at
`m = 64`. At `m = 128`, `eta * a = 1.6` gives `q = -0.6`, and with only two
updates `bias` also remains at 0.129600. At `m = 256`, `eta * a = 3.2`
violates the convergence condition.

NumPy does not guarantee random-stream compatibility between versions. The
Monte Carlo column is a reference value, not a universal compatibility
criterion. All other columns come from the closed form and do not depend on
random numbers.

## Limitations

The experiment uses a one-dimensional quadratic objective with constant
curvature, noise whose variance does not depend on the state and stays
constant across updates, and a constant learning rate. In a
multidimensional objective, each direction has its own `q`, and the largest
curvature limits the learning rate. A learning rate schedule changes `q` at
every update, so the closed form no longer applies, although the recurrence
for the expected squared error still does. The experiment evaluates the error
of the objective at the final point. It does not model generalization or a
fixed cost per update, such as communication between devices. The results
describe this model and do not correspond numerically to the training of
neural networks.

## Files

- `sgd_batch_size_mse.py`: closed-form error terms, Monte Carlo simulation,
  and text output for both tables.
