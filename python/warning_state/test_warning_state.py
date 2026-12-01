# test_warning_state.py: Verify warning state update rules
#
# Description:
# These 14 unit tests cover delayed reports, corrections, and changes to
# warnings when targets are disabled or re-enabled. They check that all
# three rules keep the full history, that replay restores the warnings and
# evidence states, and that the comparison totals match the expected values.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
#     From this directory:
#     python3 -B -m unittest -v test_warning_state
#
# Requirements:
# - Python 3.7 or later
# - Python standard library only (dataclasses, typing, unittest)

import unittest
from dataclasses import FrozenInstanceError

from warning_state import EVENTS, EXPECTED, Event, WarningState, evaluate


class WarningStateTest(unittest.TestCase):
    def model_at(self, count):
        model = WarningState("confirmed")
        for event in EVENTS[:count]:
            model.append(event)
        return model

    def test_v01_initial(self):
        self.assertEqual(self.model_at(1).warnings(), {"A"})

    def test_v02_correction(self):
        self.assertEqual(self.model_at(2).warnings(), set())

    def test_v03_delayed(self):
        model = self.model_at(2)
        before = model.warnings()
        model.append(EVENTS[2])
        self.assertEqual(model.warnings(), before)
        self.assertEqual(model.state()[3][("A", "a1")], (1, "denied"))

    def test_v04_new_evidence(self):
        self.assertEqual(self.model_at(4).warnings(), {"A"})
        model = self.model_at(1)
        model.append(Event("X", "A", "report", 2, 2, "a2"))
        self.assertEqual(model.warnings(), {"A"})
        model.append(Event("Y", "A", "correction", 3, 3, "cx", "a1"))
        self.assertEqual(model.state()[3][("A", "a1")], (1, "denied"))
        self.assertEqual(model.warnings(), {"A"})
        self.assertEqual(model.state()[3][("A", "a2")], (2, "confirmed"))
        model.append(Event("Z", "A", "correction", 4, 4, "cy", "a2"))
        self.assertEqual(model.state()[3][("A", "a2")], (2, "denied"))
        self.assertEqual(model.warnings(), set())

    def test_v05_unconfirmed_correction(self):
        self.assertEqual(self.model_at(5).warnings(), {"A"})

    def test_v06_other_target(self):
        self.assertEqual(self.model_at(6).warnings(), {"A", "B"})

    def test_v07_disable(self):
        model = self.model_at(6)
        before = model.state()[3]
        model.append(EVENTS[6])
        self.assertEqual(model.warnings(), {"B"})
        self.assertEqual(model.state()[3], before)

    def test_v08_enable(self):
        model = self.model_at(7)
        before = model.state()[3]
        model.append(EVENTS[7])
        self.assertEqual(model.warnings(), {"A", "B"})
        self.assertEqual(model.state()[3], before)

    def test_v09_history(self):
        for mode in ("latest", "cumulative", "confirmed"):
            model = WarningState(mode)
            for event in EVENTS:
                before = model.history
                model.append(event)
                self.assertEqual(model.history, before + (event,))
            self.assertEqual(model.history, EVENTS)
            with self.assertRaises(FrozenInstanceError):
                model.history[0].target = "B"

    def test_v10_wrong_correction(self):
        model = self.model_at(6)
        model.append(Event("X", "A", "correction", 10, 10, "cx", "b1"))
        self.assertEqual(model.warnings(), {"A", "B"})
        model.append(Event("Y", "A", "correction", 6, 11, "cy", "a2"))
        self.assertEqual(model.warnings(), {"A", "B"})

    def test_v11_comparison(self):
        rows, counts = evaluate()
        self.assertEqual(counts, {"latest": (1, 3, 4, 8),
                                  "cumulative": (2, 0, 2, 8),
                                  "confirmed": (0, 0, 0, 8)})
        self.assertEqual(tuple(row[2] for row in rows), EXPECTED)

    def test_v12_replay(self):
        model = self.model_at(8)
        restored = WarningState("confirmed")
        for event in model.history:
            restored.append(event)
        self.assertEqual(restored.state()[3], {("A", "a1"): (1, "denied"),
                                              ("A", "a2"): (7, "confirmed"),
                                              ("B", "b1"): (9, "confirmed")})
        self.assertEqual(restored.warnings(), {"A", "B"})

    def test_v13_pending_report(self):
        model = WarningState("confirmed")
        model.append(Event("X", "A", "report", 1, 1, "p1", confirmed=False))
        self.assertEqual(model.warnings(), {"A"})
        self.assertEqual(model.state()[3][("A", "p1")], (1, "pending"))
        model.append(Event("Y", "A", "report", 1, 2, "p1"))
        self.assertEqual(model.state()[3][("A", "p1")], (1, "confirmed"))
        self.assertEqual(model.warnings(), {"A"})

    def test_v14_pending_correction(self):
        model = WarningState("confirmed")
        model.append(Event("X", "A", "report", 1, 1, "p1", confirmed=False))
        model.append(Event("Y", "A", "correction", 2, 2, "c1", "p1", False))
        self.assertEqual(model.warnings(), {"A"})
        self.assertEqual(model.state()[3][("A", "p1")], (1, "pending"))


if __name__ == "__main__":
    unittest.main()
