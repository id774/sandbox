# test_self_correction.py: Test self-correction transition calculations
#
# Description:
# Check the transition counts, the estimated rates, the break-even accuracy,
# the exact p-values, and the adoption decisions with five unittest cases.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with NumPy and SciPy installed:
#   python -B -m unittest discover -s python/self_correction -p 'test_*.py' -v
#
# Requirements:
# - Python 3.7 or later
# - NumPy and SciPy 1.7.0 or later, which self_correction.py imports

import unittest
from math import comb

from self_correction import Transitions, boundary, estimate, judge, tally


class SelfCorrectionTest(unittest.TestCase):
    def test_example_of_100_questions(self):
        p, q, r = estimate(Transitions(68, 12, 8, 12))
        self.assertAlmostEqual(p, 0.80)
        self.assertAlmostEqual(q, 0.40)
        self.assertAlmostEqual(r, 0.15)
        self.assertAlmostEqual(boundary(q, r), 8 / 11)
        self.assertAlmostEqual(p * (1 - r) + (1 - p) * q, 0.76)

    def test_tally_pairs_results_by_id(self):
        before = {"a": True, "b": True, "c": False, "d": False}
        after = {"d": False, "c": True, "b": False, "a": True}
        self.assertEqual(tally(before, after), Transitions(1, 1, 1, 1))
        with self.assertRaises(ValueError):
            tally(before, {"a": True})

    def test_rates_without_denominator(self):
        self.assertEqual(estimate(Transitions(9, 1, 0, 0)), (1.0, None, 0.1))
        self.assertIsNone(boundary(None, 0.1))
        self.assertIsNone(boundary(0.0, 0.0))
        self.assertEqual(boundary(0.4, 0.0), 1.0)

    def test_p_value_matches_binomial_sum(self):
        for fixed, broken in ((8, 12), (16, 24), (40, 60), (80, 120)):
            n = fixed + broken
            tail = sum(comb(n, k) for k in range(min(fixed, broken) + 1))
            self.assertAlmostEqual(judge(fixed, broken)[0], 2 * tail / 2**n)

    def test_decisions(self):
        self.assertEqual(judge(8, 12)[1], "hold")
        self.assertEqual(judge(80, 120)[1], "reject")
        self.assertEqual(judge(120, 80)[1], "adopt")
        self.assertEqual(judge(0, 0), (1.0, "hold"))


if __name__ == "__main__":
    unittest.main()
