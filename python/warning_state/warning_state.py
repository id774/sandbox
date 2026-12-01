# warning_state.py: Compare warning state updates with delayed reports
#
# Description:
# Compare how three rules update warnings over the same eight events.
# Each rule keeps all reports and corrections in the event history.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
#     From this directory:
#     python3 -B warning_state.py
#
# Requirements:
# - Python 3.7 or later
# - Python standard library only (dataclasses, typing)

from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class Event:
    event_id: str
    target: str
    kind: str
    effective: int
    registered: int
    evidence: str
    corrects: str = ""
    confirmed: bool = True


class WarningState:
    def __init__(self, mode):
        if mode not in ("latest", "cumulative", "confirmed"):
            raise ValueError("unknown mode")
        self.mode = mode
        self._history = []

    @property
    def history(self) -> Tuple[Event, ...]:
        return tuple(self._history)

    def append(self, event):
        if self._history and event.registered <= self._history[-1].registered:
            raise ValueError("registration order must increase")
        self._history.append(event)

    def state(self):
        enabled = {"A": True, "B": True}
        latest = {}
        cumulative = set()
        evidence = {}
        for e in self._history:
            if e.kind in ("disable", "enable"):
                enabled[e.target] = e.kind == "enable"
                continue
            if e.kind == "report":
                latest[e.target] = True
                cumulative.add(e.target)
                key = (e.target, e.evidence)
                if key not in evidence:
                    evidence[key] = (e.effective, "confirmed" if e.confirmed else "pending")
                elif evidence[key] == (e.effective, "pending") and e.confirmed:
                    evidence[key] = (e.effective, "confirmed")
            elif e.kind == "correction":
                latest[e.target] = False
                key = (e.target, e.corrects)
                if e.confirmed and key in evidence:
                    effective, status = evidence[key]
                    if e.effective >= effective:
                        evidence[key] = (effective, "denied")
        return enabled, latest, cumulative, evidence

    def warnings(self):
        enabled, latest, cumulative, evidence = self.state()
        if self.mode == "latest":
            active = {target for target, value in latest.items() if value}
        elif self.mode == "cumulative":
            active = cumulative
        else:
            active = {target for (target, _), (_, status) in evidence.items()
                      if status in ("pending", "confirmed")}
        return {target for target in active if enabled[target]}


EVENTS = (
    Event("E01", "A", "report", 1, 1, "a1"),
    Event("E02", "A", "correction", 4, 4, "c1", "a1"),
    Event("E03", "A", "report", 1, 6, "a1"),
    Event("E04", "A", "report", 7, 7, "a2"),
    Event("E05", "A", "correction", 8, 8, "c2", "a2", False),
    Event("E06", "B", "report", 9, 9, "b1"),
    Event("E07", "A", "disable", 10, 10, ""),
    Event("E08", "A", "enable", 11, 11, ""),
)
EXPECTED = (
    {"A"}, set(), set(), {"A"}, {"A"}, {"A", "B"}, {"B"}, {"A", "B"},
)
MODES = ("latest", "cumulative", "confirmed")


def evaluate():
    models = {mode: WarningState(mode) for mode in MODES}
    counts = {mode: [0, 0, 0] for mode in MODES}
    rows = []
    for event, expected in zip(EVENTS, EXPECTED):
        row = []
        for mode, model in models.items():
            model.append(event)
            actual = model.warnings()
            counts[mode][0] += len(actual - expected)
            counts[mode][1] += len(expected - actual)
            counts[mode][2] += int(actual != expected)
            row.append(actual)
        rows.append(tuple(row))
    return rows, {mode: tuple(counts[mode]) + (len(model.history),)
                  for mode, model in models.items()}


def main():
    rows, counts = evaluate()
    print("event expected latest cumulative confirmed")
    for event, expected, row in zip(EVENTS, EXPECTED, rows):
        values = [",".join(sorted(s)) or "-" for s in (expected,) + row]
        print(event.event_id, *values)
    print("mode excess missing mismatched history")
    for mode in MODES:
        print(mode, *counts[mode])


if __name__ == "__main__":
    main()
