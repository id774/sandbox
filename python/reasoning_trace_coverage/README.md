# Reasoning Trace Coverage

## Purpose

This experiment simulates collecting training data for reasoning by keeping
only the traces whose final answers are correct. Problems are grouped into
difficulty tiers by their per-attempt success probability. For each tier, the
experiment measures the fraction of problems that yield at least one accepted
trace and the number of accepted traces. It compares a uniform trial budget
with allocation by the expected gain in coverage, and it uses a step-level
model to compare regenerating whole traces with regenerating from an
intermediate step of a failed trace under the same budget of generated steps.

## Requirements

- Python 3
- NumPy with `numpy.random.default_rng` and `Generator.binomial` accepting
  array arguments

NumPy is the only direct third-party dependency. The program also uses the
standard library module `heapq`.

## Verified Environment

The reference output was measured with Python 3.13.18 and NumPy 2.5.3 on
Linux (x86_64). These versions describe the reference environment rather than
limiting the runtime requirements.

## Run

From the repository root in an environment with NumPy installed:

```sh
python -B python/reasoning_trace_coverage/reasoning_trace_coverage.py
```

The program uses fixed conditions, takes no command-line options, reads no
input files or standard input, and writes no files. It requires no network
access or elevated privileges to run. The experiments run when the file is
executed as a script and not when it is imported. Successful execution exits
with status 0. Unhandled errors, including a missing NumPy installation,
propagate normally. The run took about 20 seconds in the reference
environment, most of it in the third experiment.

## Model and Experiment

A problem is solved in one attempt with probability `p`. Attempts are
independent, so a problem that receives `k` attempts yields at least one
accepted trace with probability `1 - (1 - p)**k`. Coverage is the fraction of
problems with at least one accepted trace. The number of accepted traces is
the total number of successful attempts.

The first two experiments use eight difficulty tiers with success
probabilities 0.9, 0.5, 0.2, 0.1, 0.05, 0.02, 0.01, and 0.001. Each tier
contains 250 problems, for 2,000 problems in total. Each condition is repeated
100 times and the results are averaged. The number of successful attempts for
each problem is drawn with `Generator.binomial`.

`experiment1` gives every problem 8 attempts and then 64 attempts. For each
tier it prints the theoretical coverage, the measured coverage, the mean
number of accepted traces, and the tier's share of all accepted traces. It
then compares the mean of the per-problem coverage `1 - (1 - p)**8` with the
value obtained by substituting the mean success probability. The substituted
value overstates coverage because `1 - (1 - p)**k` is concave in `p`.

`experiment2` fixes the total budget at 16,000 attempts, an average of 8 per
problem. The gain from one more attempt on a problem that already has `j`
attempts is `p * (1 - p)**j`. Because this gain does not increase with `j`,
`greedy_allocation` assigns attempts one at a time to the largest gain and
maximizes the expected number of covered problems for the budget. The program
compares four methods:

| Method | Allocation |
| --- | --- |
| `uniform` | 8 attempts for every problem |
| `oracle` | Greedy allocation using the true `p` |
| `oracle_floor` | 4 attempts for every problem, then greedy allocation of the remaining 8,000 attempts using the true `p` |
| `estimated` | 4 pilot attempts for every problem, then greedy allocation of the remaining 8,000 attempts to problems with no pilot success, using the estimate `(s + 1) / (m + 2)` with `s` pilot successes out of `m = 4` |

`experiment3` models a trace as 8 steps. The final answer is wrong if any step
fails. One step, at a uniformly random position, is hard and succeeds with
probability 0.5, 0.1, 0.02, or 0.005. The other steps succeed with probability
0.98. Each problem has a budget of 64 generated steps, equal to 8 whole
traces. `restart` generates up to 8 whole traces. `research` generates one
whole trace and, if it fails, repeatedly chooses a branch step and regenerates
the trace from that step to the end while the budget allows. The branch step
maximizes `(1 - q) + noise`, where `q` is the step's success probability and
the noise is normal with standard deviation `sigma` of 0, 0.1, 0.3, or 1.0.
The steps before the branch step are reused from the failed trace, so a retry
succeeds only if those steps contain no error. Each condition uses 250
problems and is repeated 100 times.

The program initializes one NumPy random generator with seed 42 and uses it
for all random values in the order of the experiments.

## Expected Results

The program prints 39 lines. The following is the measured reference output
for the environment above.

```text
## Experiment 1: uniform allocation
k=8 total_paths=3561 total_coverage=0.4966
p	theory	measured	paths	path_share
0.9	1.0000	1.0000	1799.8	0.5054
0.5	0.9961	0.9962	1001.4	0.2812
0.2	0.8322	0.8334	398.7	0.1120
0.1	0.5695	0.5712	198.9	0.0559
0.05	0.3366	0.3383	100.4	0.0282
0.02	0.1492	0.1498	40.3	0.0113
0.01	0.0773	0.0761	19.7	0.0055
0.001	0.0080	0.0082	2.1	0.0006
k=64 total_paths=28499 total_coverage=0.7777
p	theory	measured	paths	path_share
0.9	1.0000	1.0000	14400.7	0.5053
0.5	1.0000	1.0000	7998.1	0.2806
0.2	1.0000	1.0000	3212.1	0.1127
0.1	0.9988	0.9988	1596.2	0.0560
0.05	0.9625	0.9630	796.8	0.0280
0.02	0.7255	0.7214	317.9	0.0112
0.01	0.4744	0.4776	161.7	0.0057
0.001	0.0620	0.0606	15.7	0.0005
mean_p=0.22263 coverage_from_mean_p=0.8666 mean_of_coverage=0.4961
## Experiment 2: allocation under budget 16000
oracle_trials_per_problem_by_tier: [2, 5, 11, 17, 21, 8, 0, 0]
floor_trials_per_problem_by_tier: [4, 5, 11, 15, 17, 4, 4, 4]
uniform: total_coverage=0.4960 total_paths=3562
  coverage_by_tier: 1.0000 0.9956 0.8315 0.5712 0.3329 0.1506 0.0777 0.0082
oracle: total_coverage=0.5654 total_paths=2354
  coverage_by_tier: 0.9898 0.9699 0.9142 0.8341 0.6652 0.1496 0.0000 0.0000
oracle_floor: total_coverage=0.5476 total_paths=2690
  coverage_by_tier: 1.0000 0.9699 0.9141 0.7965 0.5800 0.0765 0.0404 0.0034
estimated: total_coverage=0.5416 total_paths=2214
  coverage_by_tier: 1.0000 0.9996 0.9144 0.6832 0.4301 0.1985 0.0979 0.0094
## Experiment 3: step-level toy model, step budget 64
hard_q	p_trace	restart	research_s0.0	research_s0.1	research_s0.3	research_s1.0
0.5	0.4341	0.9889	0.9316	0.9285	0.9647	0.9484
0.1	0.0868	0.5131	0.6904	0.6831	0.6700	0.5445
0.02	0.0174	0.1283	0.2628	0.2637	0.2481	0.1586
0.005	0.0043	0.0352	0.0794	0.0807	0.0734	0.0415
```

With uniform allocation, the measured coverage differs from the theoretical
coverage by less than 0.005 in every tier. Raising the attempts from 8 to 64
multiplies the accepted traces by 8.0 and raises total coverage from 0.4966 to
0.7777. The tier with `p = 0.001` reaches only 0.0606, and the tier with
`p = 0.9` still supplies 50.5 percent of the accepted traces. Substituting the
mean success probability 0.2226 gives a coverage of 0.8666, while the mean of
the per-problem coverage is 0.4961.

With the same budget, allocation by expected gain raises total coverage from
0.4960 to 0.5654. It assigns no attempts to the tiers with `p = 0.01` and
`p = 0.001` and reduces the accepted traces from 3562 to 2354. The floor of 4
attempts keeps those tiers above 0 but below uniform allocation. Pilot-based
allocation reaches 0.5416 and keeps the two hardest tiers slightly above
uniform allocation, because every problem without a pilot success receives
the same estimate of 1/6.

In the step-level model, `research` with `sigma` 0 covers 1.3 to 2.3 times as
many problems as `restart` when the trace success probability is 0.0868 or
lower. With `sigma` 1.0, the advantage shrinks to between 0.006 and 0.031.
When the trace success probability is 0.4341, `research` covers fewer
problems than `restart`. A branch step chosen after an earlier error in the
failed trace reuses that error in every retry.

NumPy does not guarantee random-stream compatibility between versions, so the
measured values are reference values rather than universal compatibility
criteria. The theoretical coverage values, the trial allocations, and the
mean-probability line do not depend on the random stream.

## Limitations

The experiment uses supplied probabilities, not measurements of language
models. It treats attempts as independent Bernoulli trials with a fixed
success probability. The success probability of an actual model depends on
the model, the sampling temperature, and the prompt, and it changes with
training. A problem with success probability 0 is never covered by any
allocation of attempts. Coverage counts problems with a correct final answer
and does not check whether the intermediate reasoning is correct. The
step-level model treats step errors as independent and uses the true step
success probabilities, with added noise, as the signal for choosing a branch
step. It does not model guidance by a reference answer or the generation of
distinct alternative steps, so its results do not correspond numerically to
results obtained with language models.

## Files

- `reasoning_trace_coverage.py`: the three experiments and their text output.
