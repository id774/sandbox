# matrix_check.py: Compare direct and structured linear transforms
#
# Description:
# Compare dense matrix multiplication with a shared sum and direct DFT with
# NumPy FFT for four fixed input sizes. Check both results within numerical
# tolerances and report the maximum absolute errors.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root:
#   OPENBLAS_NUM_THREADS=1 python -B python/matrix_transform_comparison/matrix_check.py
#
# Requirements:
# Python 3
# NumPy
#
# Verified Environment:
# Tested with Python 3.13.5 and NumPy 2.3.5.

import platform
import numpy as np

print(f"Python {platform.python_version()}, NumPy {np.__version__}")
rng = np.random.default_rng(42)
for n in (16, 64, 256, 1024):
    x = rng.standard_normal(n).astype(np.float64)
    a = np.eye(n) + np.ones((n, n), dtype=np.float64)
    direct = a @ x
    shared = x + np.sum(x)

    z = (rng.standard_normal(n) + 1j * rng.standard_normal(n)).astype(np.complex128)
    k = np.arange(n, dtype=np.int64)
    phase = (np.outer(k, k) % n) / n
    f = np.exp(-2j * np.pi * phase)
    dft = f @ z
    fft = np.fft.fft(z)

    shared_ok = np.allclose(direct, shared, rtol=1e-10, atol=1e-10)
    fft_ok = np.allclose(dft, fft, rtol=1e-10, atol=1e-10)
    assert shared_ok and fft_ok
    print(f"{n:4d} {shared_ok!s:5s} {fft_ok!s:5s} "
          f"{np.max(np.abs(direct - shared)):.3e} "
          f"{np.max(np.abs(dft - fft)):.3e}")
