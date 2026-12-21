# distance_coordinate_reconstruction.py: Recover two-dimensional coordinates from pairwise distances
#
# Description:
# Compare pairwise distances under rotation and reflection, reconstruct a
# relative configuration with classical MDS, and align it with known point
# coordinates to examine when the absolute configuration is unique.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root:
#   python -B python/distance_coordinate_reconstruction/distance_coordinate_reconstruction.py
#
# Requirements:
# - Python 3.6 or later for f-string syntax
# - NumPy compatible with the chosen Python interpreter

import numpy as np

np.set_printoptions(precision=6, suppress=True)

original = np.array([
    [0.0, 0.0],
    [3.0, 0.0],
    [0.0, 4.0],
    [2.0, 3.0],
])


def distances(points):
    return np.linalg.norm(points[:, None, :] - points[None, :, :], axis=2)


angle = np.deg2rad(30.0)
rotation = np.array([
    [np.cos(angle), -np.sin(angle)],
    [np.sin(angle), np.cos(angle)],
])
reflection = np.diag([-1.0, 1.0])
translation = np.array([5.0, -2.0])

rotated = original @ rotation + translation
mirrored = original @ reflection @ rotation + translation
reference_distances = distances(original)

for name, points in (("rotation", rotated), ("reflection", mirrored)):
    error = np.max(np.abs(reference_distances - distances(points)))
    print(f"{name}: distance_error={error:.3e}")

def classical_mds(distance_matrix):
    n = distance_matrix.shape[0]
    centering = np.eye(n) - np.ones((n, n)) / n
    gram = -0.5 * centering @ (distance_matrix ** 2) @ centering
    eigenvalues, eigenvectors = np.linalg.eigh(gram)
    order = np.argsort(eigenvalues)[::-1]
    eigenvalues = eigenvalues[order]
    eigenvectors = eigenvectors[:, order]
    return eigenvectors[:, :2] * np.sqrt(np.maximum(eigenvalues[:2], 0.0))


relative = classical_mds(reference_distances)
relative_error = np.max(np.abs(distances(relative) - reference_distances))
print(f"mds_distance_error={relative_error:.3e}")

def align(source, target, anchor_indices, allow_reflection=True):
    indices = np.asarray(anchor_indices)
    source_anchors = source[indices]
    target_anchors = target[indices]
    source_mean = source_anchors.mean(axis=0)
    target_mean = target_anchors.mean(axis=0)
    centered_source = source_anchors - source_mean
    centered_target = target_anchors - target_mean
    u, _, vt = np.linalg.svd(centered_source.T @ centered_target)
    correction = np.eye(2)
    if not allow_reflection:
        correction[-1, -1] = np.linalg.det(u @ vt)
    transform = u @ correction @ vt
    return (source - source_mean) @ transform + target_mean


def coordinate_rmse(expected, actual):
    return np.sqrt(np.mean(np.sum((expected - actual) ** 2, axis=1)))


aligned = align(relative, original, [0, 1, 2])
print(f"aligned_rmse={coordinate_rmse(original, aligned):.3e}")

for indices in ([0], [0, 1], [0, 1, 2]):
    candidate = align(relative, original, indices)
    error = coordinate_rmse(original, candidate)
    print(f"anchors={len(indices)}: rmse={error:.6f}")

proper = align(rotated, original, [0, 1], allow_reflection=False)
print(f"two_anchors_rotation_only_rmse={coordinate_rmse(original, proper):.3e}")

reflected = align(mirrored, original, [0, 1], allow_reflection=True)
print(f"two_anchors_reflection_allowed_rmse={coordinate_rmse(original, reflected):.6f}")

# Reflection across the line through the first two known points.
anchor0, anchor1 = original[[0, 1]]
direction = (anchor1 - anchor0) / np.linalg.norm(anchor1 - anchor0)
displacements = original - anchor0
alternative = anchor0 + 2 * np.outer(displacements @ direction, direction) - displacements
print(f"alternative_anchor_error={np.max(np.abs(alternative[:2] - original[:2])):.1f}")
print(f"alternative_max_displacement={np.max(np.linalg.norm(alternative - original, axis=1)):.1f}")
