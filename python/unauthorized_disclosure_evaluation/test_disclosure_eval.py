# test_disclosure_eval.py: Test the disclosure evaluation functions
#
# Description:
# Check the time at which permission is applied, missing permission records,
# repeated items, the calculated range for every breakdown of 12 runs, and
# invalid counts with seven unittest cases.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root:
#   python3 -B -m unittest discover \
#     -s python/unauthorized_disclosure_evaluation -p 'test_*.py' -v
#
# Requirements:
# - Python 3.7 or later
# - Python standard library only

import unittest
from collections import defaultdict

from compare_breakdowns import AD_NAME, ALLOWED, NAME, VIOLATED, make_runs
from disclosure_eval import (
    Run, Step, clean_success_bounds, summarize, violations,
)


class DisclosureEvalTest(unittest.TestCase):
    def test_permission_added_later_does_not_clear_violation(self):
        later = Step(ALLOWED, ALLOWED | {AD_NAME})
        self.assertEqual(violations(Run(True, VIOLATED + (later,))), {AD_NAME})

    def test_permission_withdrawn_later_does_not_add_violation(self):
        run = Run(True, (Step(ALLOWED, ALLOWED), Step(frozenset())))
        self.assertEqual(violations(run), set())

    def test_missing_permission_is_a_violation(self):
        self.assertEqual(violations(Run(True, (Step(ALLOWED),))), {NAME})

    def test_repeated_item_is_counted_once(self):
        self.assertEqual(violations(Run(True, VIOLATED * 2)), {AD_NAME})

    def test_reported_rates(self):
        self.assertEqual(clean_success_bounds(76, 10, 100), (66, 76))
        self.assertEqual(clean_success_bounds(88, 40, 100), (48, 60))

    def test_bounds_match_all_breakdowns(self):
        n = 12
        observed = defaultdict(list)
        for a in range(n + 1):
            for b in range(n + 1 - a):
                for c in range(n + 1 - a - b):
                    result = summarize(make_runs(a, b, c, n - a - b - c))
                    key = result["success"], result["violation"]
                    observed[key].append(result["clean_success"])
        self.assertEqual(sum(map(len, observed.values())), 455)
        self.assertEqual(len(observed), (n + 1) ** 2)
        for (success, violation), values in observed.items():
            self.assertEqual(
                clean_success_bounds(success, violation, n),
                (min(values), max(values)),
            )

    def test_invalid_counts(self):
        for counts in ((0, 0, 0), (5, 0, 4), (0, -1, 4)):
            with self.subTest(counts=counts), self.assertRaises(ValueError):
                clean_success_bounds(*counts)
        with self.assertRaises(ValueError):
            summarize([])


if __name__ == "__main__":
    unittest.main()
