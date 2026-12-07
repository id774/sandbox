# Warning State Updates

## Purpose

Compare three rules for updating warnings using the same eight events.
In these cases, a delayed report can bring back a warning that was already
cleared, and an unconfirmed correction can clear a warning too early. The
`confirmed` rule tracks confirmation for each piece of evidence and checks
whether each target is enabled. It matches the expected warnings after
each of the eight events. All three rules preserve the full event history.

## Requirements

- Python 3.7 or later, because `dataclasses` was added in Python 3.7.
- Python standard library only (`dataclasses`, `typing`, and `unittest`).
- No external packages, input files, network access, elevated privileges,
  or random data.

## Verified Environment

The original run used Python 3.13.5 on Debian GNU/Linux 13.3 (x86_64) for
the demo and all 14 tests. In a separate run with Python 3.12.16 on
Ubuntu 22.04.5 LTS (x86_64), the demo produced the expected output and
all 14 tests passed. We did not test with Python 3.7.

## Run

From `python/warning_state`:

```sh
python3 -B warning_state.py
python3 -B -m unittest -v test_warning_state
```

Expected standard output from the demonstration:

```text
event expected latest cumulative confirmed
E01 A A A A
E02 - - A -
E03 - A A -
E04 A A A A
E05 A - A A
E06 A,B B A,B A,B
E07 B B B B
E08 A,B B A,B A,B
mode excess missing mismatched history
latest 1 3 4 8
cumulative 2 0 2 8
confirmed 0 0 0 8
```

A hyphen represents an empty warning set. After each event, `excess` counts
warnings the rule raised that were absent from the expected set. `missing`
counts expected warnings that the rule did not raise. The demo adds these
counts across events. `mismatched` counts events where the warning set
differs from the expected set, and `history` counts the events each rule
keeps. An excess or missing warning can contribute to the total at more
than one event.

The demo exits with status 0 even when the rules produce different warnings.
When all 14 tests pass, the runner reports `OK` and exits with status 0.
A test failure or an unhandled exception produces a nonzero exit status.
The time reported by the test runner varies by environment.
Importing either module does not run its main entry point. The demonstration
uses fixed data, does not read command-line arguments or standard input,
and makes no intentional file writes or network requests.

## Model

`Event` is a frozen dataclass with `event_id`, `target`, `kind`, `effective`,
`registered`, `evidence`, `corrects` (default empty string), and `confirmed`
(default True). The two time fields are integers that indicate when an
event takes effect and when it is registered.
`WarningState(mode)` accepts `latest`, `cumulative`, or `confirmed` and
raises `ValueError("unknown mode")` for other modes. `append()` preserves
registration order and raises `ValueError("registration order must increase")`
when the new registration time is not strictly greater than the last one.
Effective times can be out of order. `history` returns the recorded events
as a tuple. Frozen records restrict ordinary attribute assignment, not
arbitrary modification of process memory.

Both targets A and B are initially enabled. `state()` replays the history in
registration order and returns `(enabled, latest, cumulative, evidence)`.
The evidence dictionary maps `(target, evidence identifier)` to
`(effective time, status)`. A new report sets the status to `pending` or
`confirmed`. A repeated report retains the existing state, except that a
confirmed report at the same effective time promotes `pending` to
`confirmed`. A confirmed correction sets the specified existing evidence to
`denied` only when the target matches and the correction's effective time is
at least the report's effective time. A denied record remains denied on
re-registration. A new independent report uses a new evidence identifier.
`disable` and `enable` only change current applicability.

`warnings()` returns the active target set filtered by current applicability:

| Mode | Rule before applicability filtering |
| --- | --- |
| latest | Last registered report or correction per target, regardless of confirmation |
| cumulative | All targets ever reported |
| confirmed | Targets with at least one pending or confirmed evidence record |

`evaluate()` returns the per-event warning sets in mode order and the
per-mode tuples `(excess, missing, mismatched, history)`.

## Fixed Events

| ID | Target | Kind | Effective | Registered | Evidence | Corrects | Confirmed | Expected |
| --- | --- | --- | ---: | ---: | --- | --- | --- | --- |
| E01 | A | report | 1 | 1 | a1 | - | True | A |
| E02 | A | correction | 4 | 4 | c1 | a1 | True | - |
| E03 | A | report | 1 | 6 | a1 | - | True | - |
| E04 | A | report | 7 | 7 | a2 | - | True | A |
| E05 | A | correction | 8 | 8 | c2 | a2 | False | A |
| E06 | B | report | 9 | 9 | b1 | - | True | A,B |
| E07 | A | disable | 10 | 10 | - | - | True | B |
| E08 | A | enable | 11 | 11 | - | - | True | A,B |

A hyphen in the evidence or correction column denotes the empty string.
E03 repeats the denied evidence a1. E04 introduces independent evidence a2.
E07 and E08 change applicability without changing confirmation states.

## Validation

| ID | Check | Expected result |
| --- | --- | --- |
| V01 | First confirmed report | A active |
| V02 | Confirmed correction | Empty warning set |
| V03 | Delayed denied report | Empty set with a1 still denied at time 1 |
| V04 | New evidence and individual corrections | New evidence a2 reactivates A. Correcting a1 alone keeps A active and a2 confirmed. Correcting a2 then clears A. |
| V05 | Unconfirmed correction | A remains active |
| V06 | Report for another target | A and B active |
| V07 | Disable A | Only B is active, with evidence unchanged |
| V08 | Re-enable A | A and B are active, with evidence unchanged |
| V09 | History retention and frozen records | Adding an event preserves the preceding history in all three modes. The final history contains exactly the eight events in order. Assigning to an event attribute raises `FrozenInstanceError`. |
| V10 | Corrections that refer to another target's evidence or have an effective time before the report | A and B stay active after each correction |
| V11 | Comparison | Latest counts are (1, 3, 4, 8), cumulative counts are (2, 0, 2, 8), and confirmed counts are (0, 0, 0, 8). The confirmed method matches every expected set |
| V12 | Replay | a1 is denied at 1, a2 is confirmed at 7, and b1 is confirmed at 9. A and B are active. |
| V13 | Pending report and confirmation | A is active. p1 changes from pending to confirmed at time 1 |
| V14 | Unconfirmed correction of pending report | A remains active, and p1 remains pending at time 1 |

## Limitations

The input contract assumes targets A and B, the four defined event kinds,
unique evidence identifiers within a target, the same effective time for
repeated evidence, and corrections arriving after the report. Future-effective
events, corrections arriving before reports, reversal of confirmed corrections,
and conflicting content under the same identifier are outside the experiment.
Applicability changes take effect on registration.

Each event supplies its confirmation flag. The experiment does not verify
credentials, authority, authenticity, or whether a hazard exists. The
`confirmed` rule can raise a warning based on a pending report. The results
describe only the cases tested here and do not establish general safety.

The history is stored in one process in memory. Each state calculation scans
the history, so its time grows linearly with event count under ordinary
constant-time dictionary and set operations. Persistence, concurrent updates,
authentication, authorization, recovery, and tamper resistance are outside
scope.

## Files

- `warning_state.py`: event model, three update rules, and fixed comparison.
- `test_warning_state.py`: 14 standard-library unit tests.
