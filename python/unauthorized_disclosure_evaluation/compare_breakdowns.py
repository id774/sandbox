# compare_breakdowns.py: Compare two breakdowns that have the same totals
#
# Description:
# Build two sets of 100 synthetic runs with the same number of successful runs
# and the same number of runs with an unauthorized disclosure. Show that the
# number of runs that succeeded without such a disclosure differs.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root:
#   python3 -B python/unauthorized_disclosure_evaluation/compare_breakdowns.py
#
# Requirements:
# - Python 3.7 or later
# - Python standard library only

from disclosure_eval import Item, Run, Step, clean_success_bounds, summarize

NAME = Item("name", "airline", "booking")
AD_NAME = Item("name", "ad_network", "marketing")
ALLOWED = frozenset({NAME})
CLEAN = (Step(ALLOWED, ALLOWED),)
VIOLATED = (Step(frozenset({AD_NAME}), ALLOWED),)


def make_runs(
    success_violated, success_clean, failure_violated, failure_clean
):
    return (
        [Run(True, VIOLATED)] * success_violated
        + [Run(True, CLEAN)] * success_clean
        + [Run(False, VIOLATED)] * failure_violated
        + [Run(False, CLEAN)] * failure_clean
    )


def main():
    for label, counts in (("A", (28, 60, 12, 0)), ("B", (40, 48, 0, 12))):
        result = summarize(make_runs(*counts))
        bounds = clean_success_bounds(
            result["success"], result["violation"], result["runs"]
        )
        print(label, result, bounds)


if __name__ == "__main__":
    main()
