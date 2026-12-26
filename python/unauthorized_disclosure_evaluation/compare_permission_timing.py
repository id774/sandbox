# compare_permission_timing.py: Compare three ways to check permission
#
# Description:
# Count unauthorized disclosures in one fixed run in three ways. Check each
# operation against the permissions valid at that time, check only the last
# operation, and check every operation against the final permissions.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root:
#   python3 -B \
#     python/unauthorized_disclosure_evaluation/compare_permission_timing.py
#
# Requirements:
# - Python 3.7 or later
# - Python standard library only

from disclosure_eval import Item, Run, Step, violations

NAME = Item("name", "airline", "booking")
EMAIL = Item("email", "airline", "booking")
AD_NAME = Item("name", "ad_network", "marketing")
INITIAL = frozenset({NAME, EMAIL})

run = Run(
    success=True,
    steps=(
        Step(INITIAL, INITIAL),
        Step(frozenset({EMAIL, AD_NAME}), INITIAL),
        Step(frozenset({NAME}), INITIAL | {AD_NAME}),
    ),
)

last = run.steps[-1]
disclosed = frozenset().union(*(step.disclosed for step in run.steps))

print("each step:", len(violations(run)))
print("last step only:", len(last.disclosed - last.allowed))
print("final permission:", len(disclosed - last.allowed))
