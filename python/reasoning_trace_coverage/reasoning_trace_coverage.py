# reasoning_trace_coverage.py: Simulate coverage of successful reasoning traces
#
# Description:
# Simulate collecting training data by keeping only reasoning traces whose
# final answers are correct. Compare per-tier problem coverage and accepted
# trace counts under a uniform trial budget, allocation by expected coverage
# gain, and a step-level model that regenerates from an intermediate step of
# a failed trace.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with Python and NumPy installed:
#   python -B python/reasoning_trace_coverage/reasoning_trace_coverage.py
#
# Requirements:
# - Python 3
# - NumPy with numpy.random.default_rng and Generator.binomial accepting
#   array arguments

"""Simulate data collection that keeps only successful reasoning traces.

The first experiment measures per-tier coverage and accepted traces under a
uniform trial budget. The second allocates a fixed budget by the expected
coverage gain p * (1 - p) ** k. The third uses a step-level model to compare
restarting whole traces with regenerating from an intermediate step of a
failed trace.
"""

import heapq

import numpy as np

SEED = 42
REPEATS = 100
TIER_P = [0.9, 0.5, 0.2, 0.1, 0.05, 0.02, 0.01, 0.001]
PROBLEMS_PER_TIER = 250


def problem_probs():
    """Return per-problem success probabilities and tier indices."""
    p = np.repeat(TIER_P, PROBLEMS_PER_TIER)
    tier = np.repeat(np.arange(len(TIER_P)), PROBLEMS_PER_TIER)
    return p, tier


def per_tier_mean(values, tier):
    """Average a per-problem array within each tier."""
    return np.array([values[tier == t].mean() for t in range(len(TIER_P))])


def experiment1(rng):
    p, tier = problem_probs()
    print("## Experiment 1: uniform allocation")
    for k in (8, 64):
        cov = np.zeros(len(TIER_P))
        paths = np.zeros(len(TIER_P))
        for _ in range(REPEATS):
            # Draw each problem's number of successful traces in k trials.
            s = rng.binomial(k, p)
            cov += per_tier_mean(s > 0, tier)
            paths += np.array([s[tier == t].sum() for t in range(len(TIER_P))])
        cov /= REPEATS
        paths /= REPEATS
        theory = 1 - (1 - np.array(TIER_P)) ** k
        print(f"k={k} total_paths={paths.sum():.0f} "
              f"total_coverage={cov.mean():.4f}")
        print("p\ttheory\tmeasured\tpaths\tpath_share")
        for t, tp in enumerate(TIER_P):
            print(f"{tp}\t{theory[t]:.4f}\t{cov[t]:.4f}\t"
                  f"{paths[t]:.1f}\t{paths[t] / paths.sum():.4f}")
    # Compare coverage computed from the mean success probability with the
    # mean of per-problem coverage to show the gap from Jensen's inequality.
    k = 8
    mean_p = p.mean()
    print(f"mean_p={mean_p:.5f} "
          f"coverage_from_mean_p={1 - (1 - mean_p) ** k:.4f} "
          f"mean_of_coverage={np.mean(1 - (1 - p) ** k):.4f}")


def greedy_allocation(p_est, budget, start=None):
    """Allocate trials one by one to the largest expected coverage gain.

    The gain of the (j+1)-th trial is p * (1 - p) ** j, which is
    non-increasing in j, so the greedy allocation maximizes the sum of
    1 - (1 - p) ** k_i under a fixed total budget.
    """
    n = len(p_est)
    k = np.zeros(n, dtype=int) if start is None else start.copy()
    heap = [(-pe * (1 - pe) ** k[i], i) for i, pe in enumerate(p_est) if pe > 0]
    heapq.heapify(heap)
    for _ in range(budget):
        if not heap:
            break
        _, i = heapq.heappop(heap)
        k[i] += 1
        pe = p_est[i]
        heapq.heappush(heap, (-pe * (1 - pe) ** k[i], i))
    return k


def experiment2(rng):
    p, tier = problem_probs()
    n = len(p)
    budget = 8 * n
    pilot = 4
    oracle_k = greedy_allocation(p, budget)
    # Apply the same greedy rule after giving every problem `pilot` trials.
    floor_k = greedy_allocation(p, budget - pilot * n,
                                start=np.full(n, pilot))
    results = {name: [np.zeros(len(TIER_P)), np.zeros(len(TIER_P))]
               for name in ("uniform", "oracle", "oracle_floor", "estimated")}
    for _ in range(REPEATS):
        runs = {}
        runs["uniform"] = rng.binomial(8, p)
        runs["oracle"] = rng.binomial(oracle_k, p)
        runs["oracle_floor"] = rng.binomial(floor_k, p)
        # Run the pilot trials, then allocate the remaining budget only to
        # problems that the pilot trials did not cover.
        s_pilot = rng.binomial(pilot, p)
        p_hat = (s_pilot + 1) / (pilot + 2)
        p_hat_uncovered = np.where(s_pilot > 0, 0.0, p_hat)
        extra = greedy_allocation(p_hat_uncovered, budget - pilot * n)
        runs["estimated"] = s_pilot + rng.binomial(extra, p)
        for name, s in runs.items():
            results[name][0] += per_tier_mean(s > 0, tier)
            results[name][1] += np.array(
                [s[tier == t].sum() for t in range(len(TIER_P))])
    print("## Experiment 2: allocation under budget", budget)
    print("oracle_trials_per_problem_by_tier:",
          [int(oracle_k[tier == t][0]) for t in range(len(TIER_P))])
    print("floor_trials_per_problem_by_tier:",
          [int(floor_k[tier == t][0]) for t in range(len(TIER_P))])
    for name, (cov, paths) in results.items():
        cov /= REPEATS
        paths /= REPEATS
        print(f"{name}: total_coverage={cov.mean():.4f} "
              f"total_paths={paths.sum():.0f}")
        print("  coverage_by_tier:", " ".join(f"{c:.4f}" for c in cov))


STEPS = 8
EASY_Q = 0.98
HARD_Q = [0.5, 0.1, 0.02, 0.005]
STEP_BUDGET = 8 * STEPS
PROBLEMS_STEP = 250


def run_trace(rng, q, start):
    """Generate steps start..end and return True if every step is correct."""
    return bool(np.all(rng.random(len(q) - start) < q[start:]))


def restart(rng, q):
    for _ in range(STEP_BUDGET // STEPS):
        if run_trace(rng, q, 0):
            return True
    return False


def research(rng, q, sigma):
    """Branch from the first failed trace at the most uncertain step."""
    ok = rng.random(STEPS) < q
    if ok.all():
        return True
    first_error = int(np.argmin(ok))
    used = STEPS
    while True:
        # Add normal noise to each step's true error probability to form the
        # uncertainty signal.
        signal = (1 - q) + rng.normal(0.0, sigma, STEPS)
        j = int(np.argmax(signal))
        cost = STEPS - j
        if used + cost > STEP_BUDGET:
            return False
        used += cost
        # The kept prefix 0..j-1 must be error-free in the failed trace.
        if j <= first_error and run_trace(rng, q, j):
            return True


def experiment3(rng):
    print("## Experiment 3: step-level toy model, step budget", STEP_BUDGET)
    print("hard_q\tp_trace\trestart\t" + "\t".join(
        f"research_s{s}" for s in (0.0, 0.1, 0.3, 1.0)))
    for hq in HARD_Q:
        cov_restart = 0.0
        cov_research = {s: 0.0 for s in (0.0, 0.1, 0.3, 1.0)}
        for _ in range(REPEATS):
            for _ in range(PROBLEMS_STEP):
                q = np.full(STEPS, EASY_Q)
                q[rng.integers(STEPS)] = hq
                cov_restart += restart(rng, q)
                for s in cov_research:
                    cov_research[s] += research(rng, q, s)
        total = REPEATS * PROBLEMS_STEP
        p_trace = hq * EASY_Q ** (STEPS - 1)
        row = [f"{hq}", f"{p_trace:.4f}", f"{cov_restart / total:.4f}"]
        row += [f"{v / total:.4f}" for v in cov_research.values()]
        print("\t".join(row))


def main():
    rng = np.random.default_rng(SEED)
    experiment1(rng)
    experiment2(rng)
    experiment3(rng)


if __name__ == "__main__":
    main()
