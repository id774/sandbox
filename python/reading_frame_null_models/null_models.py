# null_models.py: Compare null models for the length of shifted reading frames
#
# Description:
# Generate virtual genes under five codon composition conditions and compare
# the length of their +1 and +2 reading frames with two null models. One model
# draws synonymous codons with fixed weights, and the other permutes the codons
# of each gene among the sites that encode the same amino acid.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with Python and NumPy installed:
#   python -B python/reading_frame_null_models/null_models.py
#
# Requirements:
# - Python 3.7 or later
# - NumPy 1.20 or later with numpy.random.Generator.permuted

from itertools import product

import numpy as np

BASES = "TCAG"
AMINO_ACIDS = np.array(list(
    "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"))
CODONS = np.array(list(product(range(4), repeat=3)))
STOP = AMINO_ACIDS == "*"
SENSE = AMINO_ACIDS[~STOP]
GC_ENDING = np.isin(CODONS[:, 2], (BASES.index("C"), BASES.index("G")))

GENES, SIMULATIONS, LENGTH = 2000, 1000, 300


def sample(rng, protein, n, weight):
    """Draw synonymous codons, weighting those that end in G or C."""
    codons = np.empty((n, len(protein)), dtype=int)
    for amino_acid in np.unique(protein):
        sites = np.flatnonzero(protein == amino_acid)
        choices = np.flatnonzero(AMINO_ACIDS == amino_acid)
        p = np.where(GC_ENDING[choices], weight, 1.0)
        codons[:, sites] = rng.choice(choices, (n, len(sites)), p=p / p.sum())
    return codons


def shuffle(rng, observed, protein, n):
    """Permute codons among the sites that encode the same amino acid."""
    codons = np.tile(observed, (n, 1))
    for amino_acid in np.unique(protein):
        sites = np.flatnonzero(protein == amino_acid)
        codons[:, sites] = rng.permuted(codons[:, sites], axis=1)
    return codons


def open_length(codons, shift):
    """Count shifted codons before the first stop codon."""
    pairs = np.concatenate(
        (CODONS[codons[:, :-1]], CODONS[codons[:, 1:]]), axis=2)
    index = pairs[:, :, shift:shift + 3] @ np.array((16, 4, 1))
    stops = STOP[index]
    return np.where(stops.any(axis=1), stops.argmax(axis=1), stops.shape[1])


def z_score(observed, simulated):
    """Return the Z score, or NaN when every simulated length is equal."""
    sd = simulated.std()
    return (observed - simulated.mean()) / sd if sd > 0 else np.nan


def remove_stops(rng, codons, rate):
    """Replace T with C in a share of the stop codons in the +2 frame."""
    first, second = CODONS[codons[:, :-1]], CODONS[codons[:, 1:]]
    index = first[:, :, 2] * 16 + second[:, :, 0] * 4 + second[:, :, 1]
    # In TCAG order, adding 1 turns a codon ending in T into one ending in C.
    codons[:, :-1] += STOP[index] & (rng.random(index.shape) < rate)


def make_gene(rng, protein, condition):
    """Build one virtual gene under the given condition."""
    weight = {"varied": np.exp(rng.normal(0.0, 0.8)), "gc_rich": 3.0,
              "split": 3.0}.get(condition, 1.0)
    if condition == "split":
        half = len(protein) // 2
        return np.concatenate((sample(rng, protein[:half], 1, weight),
                               sample(rng, protein[half:], 1, 1 / weight)),
                              axis=1)
    gene = sample(rng, protein, 1, weight)
    if condition == "removed":
        remove_stops(rng, gene, 0.5)
    return gene


CONDITIONS = ("uniform", "varied", "gc_rich", "removed", "split")

for condition in CONDITIONS:
    rng = np.random.default_rng(20261224)
    gc3, scores = [], {}
    for _ in range(GENES):
        protein = rng.choice(SENSE, LENGTH)
        gene = make_gene(rng, protein, condition)
        gc3.append(GC_ENDING[gene].mean())
        nulls = {"sample": sample(rng, protein, SIMULATIONS, 1.0),
                 "shuffle": shuffle(rng, gene[0], protein, SIMULATIONS)}
        for (model, codons), shift in product(nulls.items(), (1, 2)):
            z = z_score(open_length(gene, shift)[0], open_length(codons, shift))
            scores.setdefault((model, shift), []).append(z)
    print(f"{condition}: GC3 {np.mean(gc3):.1%} (SD {np.std(gc3):.1%})")
    for (model, shift), z in scores.items():
        print(f"  {model} +{shift}: {np.mean(np.array(z) >= 2.5):.1%} "
              f"median {np.nanmedian(z):.2f}")
