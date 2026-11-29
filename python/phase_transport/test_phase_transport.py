# test_phase_transport.py: Verify phase transport consistency
#
# Description:
#   Check cycle products, spanning tree residuals, periodic boundary twists,
#   gauge invariance, numerical tolerance, and invalid input rejection.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
#   From this directory:
#     python3 -B -m unittest -v test_phase_transport
#
# Requirements:
#   - Python 3.7 or later
#   - Python standard library only (cmath, unittest)

import cmath
import unittest

from phase_transport import (
    TOL, build_adjacency, build_periodic_grid, check_consistency,
    cycle_product, gauge_transform, plaquette_products, triangle,
    winding_products,
)


class PhaseTransportTest(unittest.TestCase):
    def test_v01_consistent_triangle(self):
        adj = triangle()
        self.assertEqual(cycle_product(adj, "ABCA"), 1)
        ok, maximum, _ = check_consistency(adj, "A")
        self.assertTrue(ok)
        self.assertEqual(maximum, 0)

    def test_v02_broken_triangle(self):
        adj = triangle(False)
        self.assertEqual(cycle_product(adj, "ABCA"), -1)
        ok, maximum, _ = check_consistency(adj, "A")
        self.assertFalse(ok)
        self.assertEqual(maximum, 2)

    def test_v03_tree(self):
        adj = build_adjacency("ABC", [("A", "B", 1j), ("B", "C", 1j)])
        self.assertEqual(check_consistency(adj, "A"), (True, 0, {}))

    def test_v04_regular_grid(self):
        adj = build_periodic_grid()
        self.assertEqual(plaquette_products(adj, 4), [1] * 16)
        self.assertEqual(winding_products(adj, 4), (1, 1))
        ok, maximum, residuals = check_consistency(adj, (0, 0))
        self.assertTrue(ok)
        self.assertEqual(maximum, 0)
        self.assertEqual(len(residuals), 17)

    def test_v05_twisted_plaquettes(self):
        self.assertEqual(plaquette_products(build_periodic_grid(twisted=True), 4),
                         [1] * 16)

    def test_v06_horizontal_winding(self):
        self.assertEqual(winding_products(build_periodic_grid(twisted=True), 4)[0], -1)

    def test_v07_vertical_winding(self):
        self.assertEqual(winding_products(build_periodic_grid(twisted=True), 4)[1], 1)

    def test_v08_twisted_global(self):
        adj = build_periodic_grid(twisted=True)
        ok, maximum, residuals = check_consistency(adj, (0, 0))
        self.assertFalse(ok)
        self.assertEqual(maximum, 2)
        self.assertEqual(len(residuals), 17)

    def test_v09_initial_phase(self):
        adj = triangle(False)
        _, _, a = check_consistency(adj, "A")
        _, _, b = check_consistency(adj, "A", cmath.exp(0.3j))
        self.assertEqual(a.keys(), b.keys())
        for edge in a:
            self.assertLessEqual(abs(a[edge] - b[edge]), TOL)

    def test_v10_gauge(self):
        adj = build_periodic_grid(twisted=True)
        gauge = {v: cmath.exp(0.17j * k) for k, v in enumerate(adj)}
        changed = gauge_transform(adj, gauge)
        for x, y in zip(plaquette_products(adj, 4), plaquette_products(changed, 4)):
            self.assertLessEqual(abs(x - y), TOL)
        for x, y in zip(winding_products(adj, 4), winding_products(changed, 4)):
            self.assertLessEqual(abs(x - y), TOL)
        _, _, a = check_consistency(adj, (0, 0))
        _, _, b = check_consistency(changed, (0, 0))
        self.assertEqual(a.keys(), b.keys())
        for edge in a:
            self.assertLessEqual(abs(a[edge] - b[edge]), TOL)

    def test_v11_complex_phases(self):
        a, b = cmath.exp(0.23j), cmath.exp(-0.91j)
        adj = build_adjacency("ABC", [("A", "B", a), ("B", "C", b), ("A", "C", a * b)])
        ok, maximum, _ = check_consistency(adj, "A")
        self.assertTrue(ok)
        self.assertLessEqual(maximum, TOL)

    def test_v12_disconnected(self):
        adj = build_adjacency("ABC", [("A", "B", 1)])
        with self.assertRaisesRegex(ValueError, "disconnected"):
            check_consistency(adj, "A")

    def test_v13_non_unit(self):
        with self.assertRaises(ValueError):
            build_adjacency("AB", [("A", "B", 2)])

    def test_v14_non_finite(self):
        for h in (complex(float("nan"), 0), complex(0, float("inf"))):
            with self.subTest(h=h), self.assertRaises(ValueError):
                build_adjacency("AB", [("A", "B", h)])


if __name__ == "__main__":
    unittest.main()
