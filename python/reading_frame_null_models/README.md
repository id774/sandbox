# Reading Frame Null Models

## Purpose

This experiment examines how the +1 and +2 reading frames of a protein-coding
sequence differ in the stop codons that silent substitutions can remove, and how
the choice of null model affects whether a shifted frame is judged to be
unusually long. Nomura and Dohmae reported that stop codons are avoided more
strongly in the +2 reading frame than in the +1 reading frame in the human
genome. The programs do not test that observation. The first program enumerates
the stop codons that appear in the shifted reading frames and counts how many of
them a single silent substitution can remove. The second program generates
virtual genes with known codon composition and compares two null models for the
length of the shifted reading frames. One model draws synonymous codons with
fixed weights. The other permutes the codons of each gene among the sites that
encode the same amino acid.

## Requirements

- `stop_codons.py`: Python 3.6 or later, for f-strings
- `null_models.py`: Python 3.7 or later and NumPy 1.20 or later, for
  `numpy.random.Generator.permuted`

NumPy is the only direct third-party dependency. `stop_codons.py` uses only the
standard library.

## Verified Environment

The reference output was measured with Python 3.13.18 and NumPy 2.5.3 on
Ubuntu 24.04.5 LTS (x86_64). These versions describe the reference environment
rather than limiting the runtime requirements.

## Run

From the repository root, run the enumeration:

```sh
python -B python/reading_frame_null_models/stop_codons.py
```

In an environment with NumPy installed, run the comparison of null models:

```sh
python -B python/reading_frame_null_models/null_models.py
```

Both programs use fixed conditions, take no command-line options, read no input
files or standard input, and write no files. They require no network access or
elevated privileges to run. The code runs at module level, so importing either
module also runs it. Successful execution exits with status 0. Unhandled
errors, including a missing NumPy installation, propagate normally.
`stop_codons.py` finishes in less than one second. `null_models.py` took about
11 minutes in the reference environment. Reducing `GENES` or `SIMULATIONS`
shortens the run but increases the sampling error of the reported proportions.

## Model and Experiment

The +0 reading frame is the original division of a coding sequence into codons.
The +1 and +2 reading frames start one and two bases later. A codon in a
shifted frame therefore spans two adjacent codons of the +0 frame. Bases are
written in DNA notation, and the stop codons of the standard genetic code are
`TAA`, `TAG`, and `TGA`.

### Enumeration of stop codons

`stop_codons.py` examines all 3,721 ordered pairs of the 61 sense codons. For
each pair with a stop codon in the shifted frame, it tries every single-base
substitution within that stop codon. A substitution counts as a removal when
both original amino acids stay the same and the shifted codon is no longer a
stop codon. A transition is a substitution between T and C or between A and G.

### Virtual genes

`null_models.py` builds 2,000 virtual genes of 300 codons for each condition.
The amino acid sequence of a gene comes from codons drawn uniformly from the 61
sense codons. Synonymous codons are then drawn independently at each site, with
a weight applied to codons that end in G or C. GC3 is the proportion of codons
that end in G or C.

| Condition | Weight of codons ending in G or C | Stop codon removal |
| --- | --- | --- |
| `uniform` | 1 for every gene | None |
| `varied` | Drawn for each gene, with a logarithm that follows a normal distribution with mean 0 and standard deviation 0.8 | None |
| `gc_rich` | 3 for every gene | None |
| `removed` | 1 for every gene | Each stop codon in the +2 frame is removed with probability 0.5 by replacing its first base T with C |
| `split` | 3 in the first half of each gene and 1/3 in the second half | None |

### Null models

The length of a shifted frame is the number of codons before its first stop
codon, counted from the start of the gene. When a shifted frame contains no
stop codon, the length is the number of codons in that frame. Each null model
generates 1,000 sequences for every gene and keeps the amino acid sequence
unchanged.

| Model | Codon composition of the gene | What is randomized |
| --- | --- | --- |
| `sample` | Replaced by equal weights for all synonymous codons | The codon at each site |
| `shuffle` | Kept unchanged | The order of codons among the sites that encode the same amino acid |

The Z score is the length in the gene minus the mean length in the null model,
divided by the standard deviation in the null model. When every simulated
length is equal, the Z score is undefined. Such a gene stays in the denominator
of the reported proportion and does not count as reaching the threshold. The
program creates a new random generator with seed 20261224 for each condition.

## Expected Results

`stop_codons.py` prints two lines. The columns are the number of pairs with a
stop codon in the shifted frame, the number of pairs in which one silent
substitution removes it, and the number in which a transition is enough.

```text
+1: 192 150 48
+2: 192 192 192
```

`null_models.py` prints 25 lines, five for each condition. The first line gives
the mean and the standard deviation of GC3 over the genes. The other lines give
the proportion of genes with a Z score of at least 2.5 and the median Z score
for each null model and frame. The following is the measured reference output
for the environment above.

```text
uniform: GC3 50.8% (SD 2.9%)
  sample +1: 2.4% median -0.33
  sample +2: 2.9% median -0.28
  shuffle +1: 2.9% median -0.32
  shuffle +2: 3.0% median -0.27
varied: GC3 51.1% (SD 17.3%)
  sample +1: 2.9% median -0.32
  sample +2: 7.6% median -0.24
  shuffle +1: 2.9% median -0.32
  shuffle +2: 3.0% median -0.25
gc_rich: GC3 75.1% (SD 2.5%)
  sample +1: 5.4% median -0.09
  sample +2: 19.2% median 0.44
  shuffle +1: 2.6% median -0.30
  shuffle +2: 2.5% median -0.30
removed: GC3 53.4% (SD 2.9%)
  sample +1: 2.8% median -0.30
  sample +2: 18.9% median 0.43
  shuffle +1: 2.5% median -0.29
  shuffle +2: 15.0% median 0.25
split: GC3 51.0% (SD 2.5%)
  sample +1: 5.2% median -0.10
  sample +2: 18.8% median 0.42
  shuffle +1: 5.4% median -0.12
  shuffle +2: 17.7% median 0.41
```

In the +2 frame, the first base of every stop codon is the third base of the
preceding codon. That base is always T, and replacing it with C never changes
the amino acid in the standard genetic code. All 192 stop codons in the +2
frame can therefore be removed by a transition. In the +1 frame, 42 stop codons
cannot be removed by any single silent substitution.

With the `sample` model, a difference in base composition alone raises the
proportion in the +2 frame from 2.9% under `uniform` to 7.6% under `varied` and
19.2% under `gc_rich`, although no stop codon was removed in these conditions.
With the `shuffle` model, the proportions for these three conditions stay
between 2.5% and 3.0% in both frames.

The `shuffle` model still detects the removal of stop codons. Under `removed`,
15.0% of the genes reach the threshold in the +2 frame, compared with 18.9% with
the `sample` model. Under `split`, the `shuffle` model gives 17.7% in the +2
frame without any removal. The length of a frame is counted from the start of
the gene. The first half of each gene has fewer codons that end in T, so stop
codons are less frequent near the start of the +2 frame. Permuting codons across
the whole gene does not preserve this difference between the two halves. The
increase therefore depends on the first half having the higher GC3. If the first
half had the lower GC3, the +2 frame would tend to be shorter than in the
permuted sequences. The program does not include that arrangement.

The proportions under `uniform` lie between 2.4% and 3.0%, while a normal
distribution exceeds its mean by 2.5 standard deviations with a probability of
about 0.6%. The distribution of lengths has a long upper tail, so the threshold
does not correspond to the normal probability.

NumPy does not guarantee random-stream compatibility between versions. The
output of `null_models.py` is a reference value rather than a universal
compatibility criterion. The output of `stop_codons.py` does not depend on
random numbers.

## Limitations

The enumeration counts every pair of codons equally and does not reflect how
often each pair occurs in actual genes. The virtual genes do not reproduce the
amino acid composition, gene lengths, codon usage, or GC3 distribution of any
organism. The equal weights of the `sample` model stand in for an average codon
usage and are not measured frequencies. The reported proportions show how each
null model responds to known conditions and do not estimate proportions in a
genome. A frame that both models identify as unusually long can result from the
removal of stop codons or from a GC3 that is higher near the start of the gene
than in the rest of it. The length of a frame provides evidence about the
sequence only and does not show that the frame is translated or that its product
has a function.

## References

- Andrzej Elzanowski and Jim Ostell, [The Genetic Codes](https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi).
  Both programs use the amino acid assignments of the standard code, listed
  there as translation table 1.
- Yuhta Nomura and Naoshi Dohmae, [+2 reading frame plasticity and sequence repurposing drive functional overlapping gene birth in human and other animal genomes](https://doi.org/10.1093/molbev/msag304).
  This work compares the lengths of shifted frames in human genes with randomly
  drawn synonymous codons and reports proportions for a Z score threshold of
  2.5. The implementation and the virtual genes here are independent.
- Timothy E. Schlub et al., [A Simple Method to Detect Candidate Overlapping Genes in Viruses Using Single Genome Sequences](https://doi.org/10.1093/molbev/msy155).
  This work combines a codon permutation test with a synonymous mutation test.
  The permutation here is restricted to sites that encode the same amino acid.

## Files

- `stop_codons.py`: enumeration of stop codons in the shifted frames and the
  silent substitutions that remove them.
- `null_models.py`: virtual genes, both null models, Z scores, and text output.
