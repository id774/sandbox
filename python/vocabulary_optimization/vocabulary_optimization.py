# vocabulary_optimization.py: Compare vocabulary selection by token count
#
# Description:
# Compare exhaustive, frequency-based, and greedy vocabulary selection
# using minimum-token segmentation and a lower bound on the optimal cost.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
#   python3 -B python/vocabulary_optimization/vocabulary_optimization.py
#
# Requirements:
# - Python 3.8 or later (math.comb)
# - Python standard library only (itertools, math, and fractions)
#
# Exit Status:
# - 0: All sixteen checks pass.
# - Nonzero: An unhandled error, including a failed check.

from itertools import combinations, product
from math import comb
from fractions import Fraction


CASES = (
    ("A", ("abab", "abac"), ("ab", "ba", "ac"), 1,
     (8, 5, 5, 5, 4)),
    ("B", ("abcd", "abcd", "abcd", "bc"), ("ab", "bc", "cd"), 2,
     (14, 8, 10, 10, 7)),
    ("C", ("aaaa", "bcdef"), ("aa", "bcdef"), 1,
     (9, 5, 7, 5, 2)),
)


def min_tokenization(text, vocabulary):
    tokens = sorted(set(vocabulary))
    if "" in tokens:
        raise ValueError("empty token")
    n = len(text)
    cost = [n + 1] * (n + 1)
    previous = [None] * (n + 1)
    cost[0] = 0
    for i in range(1, n + 1):
        for token in tokens:
            j = i - len(token)
            if j >= 0 and text.startswith(token, j, i):
                if cost[j] + 1 < cost[i]:
                    cost[i] = cost[j] + 1
                    previous[i] = token
    if cost[n] == n + 1:
        raise ValueError("no valid segmentation")
    result = []
    i = n
    while i:
        token = previous[i]
        result.append(token)
        i -= len(token)
    return tuple(reversed(result))


def corpus_cost(corpus, base, selected):
    vocabulary = base | set(selected)
    return sum(len(min_tokenization(x, vocabulary)) for x in corpus)


def count_occurrences(corpus, token):
    if not token:
        raise ValueError("empty token")
    return sum(
        x.startswith(token, i)
        for x in corpus
        for i in range(len(x) - len(token) + 1)
    )


def exhaustive_selection(corpus, base, candidates, k):
    best = None
    evaluated = 0
    for selected in combinations(sorted(candidates), k):
        score = corpus_cost(corpus, base, selected)
        evaluated += 1
        if best is None or score < best[0]:
            best = (score, selected)
    return best[1], best[0], evaluated


def frequency_selection(corpus, candidates, k):
    ranked = sorted(candidates,
                    key=lambda t: (-count_occurrences(corpus, t), t))
    return tuple(sorted(ranked[:k]))


def greedy_selection(corpus, base, candidates, k):
    selected = set()
    remaining = set(candidates)
    for _ in range(k):
        current = corpus_cost(corpus, base, selected)
        token = min(remaining, key=lambda t: (
            -(current - corpus_cost(corpus, base, selected | {t})), t
        ))
        selected.add(token)
        remaining.remove(token)
    return tuple(sorted(selected))


def lower_bound(corpus, base, candidates):
    maximum = max(map(len, base | set(candidates)))
    return sum((len(x) + maximum - 1) // maximum for x in corpus)


def evaluate(corpus, candidates, k):
    base = set("".join(corpus))
    candidates = tuple(candidates)
    if not base:
        raise ValueError("corpus must contain a nonempty string")
    if (len(set(candidates)) != len(candidates)
            or any(len(t) < 2 or not any(t in x for x in corpus)
                   for t in candidates)
            or not 0 <= k <= len(candidates)):
        raise ValueError("invalid candidates or budget")
    exact, optimum, evaluated = exhaustive_selection(
        corpus, base, candidates, k)
    frequency = frequency_selection(corpus, candidates, k)
    greedy = greedy_selection(corpus, base, candidates, k)
    scores = (corpus_cost(corpus, base, ()), optimum,
              corpus_cost(corpus, base, frequency),
              corpus_cost(corpus, base, greedy),
              lower_bound(corpus, base, candidates))
    return base, (exact, frequency, greedy), scores, evaluated


def brute_force_cost(text, vocabulary):
    if not text:
        return 0
    best = len(text) + 1
    for cuts in product((False, True), repeat=len(text) - 1):
        positions = [0] + [i + 1 for i, cut in enumerate(cuts) if cut]
        positions.append(len(text))
        parts = [text[a:b] for a, b in zip(positions, positions[1:])]
        if all(t in vocabulary for t in parts):
            best = min(best, len(parts))
    return best


def run_validation(results):
    def check(identifier, condition):
        if not condition:
            raise AssertionError(identifier)
        passed.append(identifier)

    passed = []
    check("V01", min_tokenization("abab", {"a", "b"}) == tuple("abab"))
    check("V02", min_tokenization("", {"a"}) == ())
    check("V03", min_tokenization("abab", {"a", "b", "ab"}) == ("ab", "ab"))
    partitions = []
    for case, result in zip(CASES, results):
        _, corpus, candidates, k, _ = case
        base, selections, _, _ = result
        for selected in selections:
            vocabulary = base | set(selected)
            for x in corpus:
                partitions.append((x, vocabulary, min_tokenization(x, vocabulary)))
    check("V04", all("".join(parts) == x for x, _, parts in partitions))
    check("V05", all(set(parts) <= v for _, v, parts in partitions))
    check("V06", all(len(parts) == brute_force_cost(x, v)
                     for x, v, parts in partitions))
    check("V07", count_occurrences(("aaaa",), "aa") == 3)
    check("V08", all(len(s) == case[3] and set(s) <= set(case[2])
                     for case, result in zip(CASES, results) for s in result[1]))
    check("V09", all(result[3] == comb(len(case[2]), case[3])
                     for case, result in zip(CASES, results)))
    for identifier, case, result in zip(("V10", "V11", "V12"), CASES, results):
        check(identifier, result[2] == case[4])
    check("V13", all(0 < r[2][4] <= r[2][1] for r in results))
    check("V14", all(1 <= Fraction(u, optimum) <= Fraction(u, bound)
                     for _, _, (_, optimum, f, g, bound), _ in results
                     for u in (f, g)))
    tie = evaluate(("ab", "cd"), ("cd", "ab"), 1)
    check("V15", tie[1] == (("ab",),) * 3)
    zero = evaluate(("abab",), ("ab",), 0)
    check("V16", zero[1] == ((), (), ()) and zero[2][:4] == (4, 4, 4, 4))
    return passed


def main():
    results = [evaluate(corpus, candidates, k)
               for _, corpus, candidates, k, _ in CASES]
    passed = run_validation(results)
    print("case method vocabulary cost ratio upper gap evaluated")
    for case, result in zip(CASES, results):
        name = case[0]
        _, selections, (baseline, optimum, f, g, bound), evaluated = result
        print(f"{name} baseline={baseline} lower={bound}")
        for method, selection, cost in zip(
                ("exact", "frequency", "greedy"), selections, (optimum, f, g)):
            count = str(evaluated) if method == "exact" else "-"
            print(f"{name} {method} {','.join(selection)} {cost} "
                  f"{cost / optimum:.4f} {cost / bound:.4f} "
                  f"{cost - optimum} {count}")
    print(f"Validation: {len(passed)}/16 PASS")


if __name__ == "__main__":
    main()
