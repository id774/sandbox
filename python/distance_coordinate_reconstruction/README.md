# Distance Coordinate Reconstruction

## Purpose

Compare distance preservation under rotation and reflection, reconstruct a
two-dimensional relative configuration from pairwise Euclidean distances using
classical multidimensional scaling (MDS), and recover original coordinates from
known point correspondences using orthogonal Procrustes alignment. Show why two
matched points leave a reflection ambiguity when reflections are permitted.

## Requirements

- Python 3.6 or later for f-string syntax.
- NumPy compatible with the selected interpreter. NumPy is the only direct
  third-party dependency.
- No external data, files, command-line arguments, network access, or privileged
  operations are required.

Install the direct dependency in an isolated Python environment if it is not
present:

```sh
python -m pip install numpy
```

## Verified Environment

The reference output was measured with Python 3.13.5, NumPy 2.3.5, and `float64`
arrays. This is a verified environment, not a restriction to these versions.
Floating-point rounding and valid choices of eigenvectors and singular vectors
can produce different numerical results across builds and platforms.
Underdetermined alignments can return different valid coordinate configurations.

## Run

From the repository root:

```sh
python -B python/distance_coordinate_reconstruction/distance_coordinate_reconstruction.py
```

The program has fixed inputs and prints eleven result lines to standard output.
It creates no files and does not access external resources. Successful execution
exits with status 0. An unhandled computation error exits nonzero. There is no
command-line interface beyond direct interpreter execution.

## Model and Calculations

The four points are (0, 0), (3, 0), (0, 4), and (2, 3). The first transform
rotates by 30 degrees and translates by (5, -2). The second reflects the
coordinates across the vertical axis before applying the same rotation and
translation.

- `distances` computes all pairwise Euclidean distances, and the printed error
  is the largest absolute elementwise difference from the original distance
  matrix.
- `classical_mds` double-centers squared distances and reconstructs two
  coordinates per point from the two largest eigenvalues and their eigenvectors.
- `align` estimates an orthogonal transformation by singular value decomposition
  of the centered anchor cross-product. It permits reflections by default and
  can restrict the result to a proper rotation.
- `coordinate_rmse` computes the square root of the mean squared Euclidean
  displacement per point.
- One, two, and three matched anchors are compared. A second valid configuration
  is constructed by reflecting all points across the line through the first two
  anchors.

The inputs are deterministic and use no random sampling. A small coordinate RMSE
from one estimated alignment does not demonstrate uniqueness when only two
anchors are known and reflections are allowed. Three non-collinear anchors
remove that ambiguity under the specified exact two-dimensional distance model.

## Reference Output

The following output was measured in the verified environment:

```text
rotation: distance_error=8.882e-16
reflection: distance_error=4.441e-16
mds_distance_error=8.882e-16
aligned_rmse=5.551e-16
anchors=1: rmse=3.351569
anchors=2: rmse=0.000000
anchors=3: rmse=0.000000
two_anchors_rotation_only_rmse=3.354e-16
two_anchors_reflection_allowed_rmse=0.000000
alternative_anchor_error=0.0
alternative_max_displacement=8.0
```

The small nonzero errors in the distance-preservation and uniquely determined
alignment results are floating-point roundoff. The whole-configuration RMSE
values for one anchor and reflection-permitted two-anchor alignments describe
particular valid configurations returned in the verified environment. Other
valid configurations can produce substantially different RMSE values while
matching the known anchors and preserving all pairwise distances. These
underdetermined RMSE values are illustrative results rather than numerical
acceptance bounds.

## Verification

Compile the source with Python's parser or `ast.parse` and run the command
above. The accepted results are:

- All eleven numerical results are finite and nonnegative.
- `rotation`, `reflection`, `mds_distance_error`, and `aligned_rmse` are at most
  `1e-12`.
- For the one-anchor alignment and both reflection-permitted two-anchor
  alignments, the maximum absolute coordinate error at the known anchors and the
  maximum absolute difference between the original and reconstructed pairwise
  distance matrices are each at most `1e-12`.
- The whole-configuration RMSE values for `anchors=1`, `anchors=2`, and
  `two_anchors_reflection_allowed_rmse` are illustrative results. No fixed RMSE
  value or upper bound is required for these underdetermined alignments beyond
  finiteness and nonnegativity.
- `anchors=3` is at most `1e-5`.
- `two_anchors_rotation_only_rmse` is at most `1e-12`.
- `alternative_anchor_error` is `0.0` within `1e-12`, and
  `alternative_max_displacement` is `8.0` within `1e-12`. The alternative
  configuration also preserves all pairwise distances within `1e-12`.
- The program prints exactly eleven lines in the documented order, produces no
  standard error, and exits with status 0.

No test framework or separate test file is required. The verification checks the
console output and directly evaluates the returned coordinate configurations
using the existing alignment and distance functions. The underdetermined
alignments are also checked with alternative valid eigenvector and singular
vector signs to ensure that the acceptance criteria do not depend on an
arbitrary decomposition choice.

## Limitations

The model assumes exact Euclidean distances for all pairs of four labeled points
in two dimensions. It does not examine noisy or missing distances, rounding of
published distances, ambiguous point identities, or external constraints that
may resolve reflected configurations. Alignment with one or two anchors can
return a low-error candidate without proving uniqueness. The computation
illustrates a finite instance and does not itself prove all geometric uniqueness
results.

## Files

- `distance_coordinate_reconstruction.py`: fixed distance-preservation, MDS
  reconstruction, Procrustes alignment, and anchor-ambiguity experiment.
