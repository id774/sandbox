# stop_codons.py: Count shifted-frame stop codons removable by silent changes
#
# Description:
# Enumerate every ordered pair of sense codons in the standard genetic code
# whose +1 or +2 reading frame contains a stop codon. Count the pairs in which
# one base substitution removes the stop codon while both original amino acids
# stay the same, and the pairs in which a transition is enough.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root:
#   python -B python/reading_frame_null_models/stop_codons.py
#
# Requirements:
# - Python 3.6 or later

from itertools import product

BASES = "TCAG"
AMINO_ACIDS = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CODE = dict(zip(map("".join, product(BASES, repeat=3)), AMINO_ACIDS))
SENSE = [codon for codon, amino_acid in CODE.items() if amino_acid != "*"]
TRANSITIONS = {"TC", "CT", "AG", "GA"}


def silent_removals(first, second, shift):
    """Return substitutions that remove the stop and keep both amino acids."""
    pair = first + second
    changes = []
    for i in range(shift, shift + 3):
        for base in BASES.replace(pair[i], ""):
            new = pair[:i] + base + pair[i + 1:]
            keeps_protein = (CODE[new[:3]] == CODE[first]
                             and CODE[new[3:]] == CODE[second])
            if keeps_protein and CODE[new[shift:shift + 3]] != "*":
                changes.append(pair[i] + base)
    return changes


for shift in (1, 2):
    total = removable = by_transition = 0
    for first, second in product(SENSE, repeat=2):
        if CODE[(first + second)[shift:shift + 3]] != "*":
            continue
        changes = silent_removals(first, second, shift)
        total += 1
        removable += bool(changes)
        by_transition += any(change in TRANSITIONS for change in changes)
    print(f"+{shift}: {total} {removable} {by_transition}")
