# spectral_reconstruction.py: Compare spectral reflectance reconstruction accuracy
#
# Description:
# Compare the rank, nullity, and noise amplification of observation matrices
# under three illumination conditions with the same total intensity.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with Python and NumPy installed:
#   python -B python/spectral_reconstruction/spectral_reconstruction.py
#
# Requirements:
# - Python 3
# - NumPy
#
# Verified Environment:
# Tested with Python 3.13.5 and NumPy 2.3.5.

import numpy as np

M = np.array([
    [1.0, 0.0, 0.0, 1.0],
    [0.0, 1.0, 0.0, 1.0],
    [0.0, 0.0, 1.0, 1.0],
])
r = np.array([0.6, 0.6, 0.6, 0.2])
eta = 1e-3
n = M.shape[1]

for label, alpha in [("A", 0.0), ("B", 0.01), ("C", 1.0)]:
    e = 4.0 / (4.0 + alpha) * np.array(
        [1.0, 1.0, 1.0, 1.0 + alpha]
    )
    A = np.vstack([M, M * e])
    rank = np.linalg.matrix_rank(A)
    u, s, _ = np.linalg.svd(A, full_matrices=False)

    y = A @ r
    estimate = np.linalg.lstsq(A, y, rcond=None)[0]
    error = np.linalg.norm(estimate - r)

    print(f"{label}: rank={rank}, nullity={n - rank}")
    print(f"  sigma_min={s[-1]:.6e}")
    print(f"  noiseless_error={error:.6e}")

    if rank == n:
        noise = eta * u[:, -1]
        noisy_estimate = np.linalg.lstsq(
            A, y + noise, rcond=None
        )[0]
        noisy_error = np.linalg.norm(noisy_estimate - r)
        print(f"  noisy_error={noisy_error:.6e}")
        print(f"  error_bound={eta / s[-1]:.6e}")
