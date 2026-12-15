# aberration_check.py: Compare relativistic aberration and two-focus projection
#
# Description:
# Compare Lorentz transformation with ray intersections on a prolate spheroid.
# Measure direction, distance ratio, and solid angle errors, and evaluate a
# signal travel time bound at four geometric scales.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root:
#   python -B python/relativistic_aberration/aberration_check.py
#
# Requirements:
# - Python 3
# - NumPy
# - Keep assertions enabled. Do not use -O or -OO.
#
# Verified Environment:
# Tested with Python 3.13.5 and NumPy 2.3.5 on Linux x86_64.

import platform
import numpy as np

C_LIGHT = 299_792_458
BETAS = (0, 0.1, 0.5, 0.8, 0.9, 0.99, 0.999, 0.999999)


def make_directions(dtype):
    mu = np.linspace(-1, 1, 181, dtype=dtype)
    phi = np.linspace(0, 2 * np.pi, 360, endpoint=False, dtype=dtype)
    x, az = np.meshgrid(mu, phi, indexing='ij')
    rho = np.sqrt((1 - x) * (1 + x))
    return np.stack((x, rho * np.cos(az), rho * np.sin(az)), axis=-1).reshape(-1, 3)


def lorentz_aberration(n, beta):
    t = n.dtype.type
    beta = t(beta)
    gamma = t(1) / np.sqrt((t(1) - beta) * (t(1) + beta))
    matrix = np.array([[gamma, -gamma * beta, 0, 0],
                       [-gamma * beta, gamma, 0, 0],
                       [0, 0, 1, 0], [0, 0, 0, 1]], dtype=t)
    k = np.column_stack((np.ones(len(n), dtype=t), -n))
    kp = k @ matrix.T
    return -kp[:, 1:] / kp[:, :1], kp[:, 0]


def spheroid_projection(n, beta, a=1, stable=True):
    t = n.dtype.type
    beta, a = t(beta), t(a)
    e = beta / (t(1) + np.sqrt((t(1) - beta) * (t(1) + beta)))
    b = a * np.sqrt((t(1) - e) * (t(1) + e))
    f1 = np.array([a * e, 0, 0], dtype=t)
    f2 = -f1
    axes = np.array([a, b, b], dtype=t)
    A = np.sum((n / axes)**2, axis=1)
    B = 2 * np.sum((f1 / axes) * (n / axes), axis=1)
    C = (e - t(1)) * (e + t(1))
    disc = np.sqrt(B * B - 4 * A * C)
    r = (-B + disc) / (2 * A)
    if stable:
        mask = B > 0
        r[mask] = -2 * C / (B[mask] + disc[mask])
    p = f1 + r[:, None] * n
    u = p - f2
    r1 = np.linalg.norm(p - f1, axis=1)
    r2 = np.linalg.norm(u, axis=1)
    residual = np.max(np.abs(np.sum((p / axes)**2, axis=1) - 1))
    distance = np.max(np.abs((r1 + r2) / (2 * a) - 1))
    return u / r2[:, None], r2 / r1, residual, distance


def angular_error(p, q):
    return np.arctan2(np.linalg.norm(np.cross(p, q), axis=1),
                      np.sum(p * q, axis=1))


def solid_angle_jacobian(dtype, beta, h):
    mu = np.linspace(-1, 1, 181, dtype=dtype)[1:-1]
    h = dtype(h)
    def direction(x):
        return np.column_stack((x, np.sqrt((1 - x) * (1 + x)), np.zeros_like(x)))
    lo, hi = mu - h, mu + h
    pl = spheroid_projection(direction(lo), beta)[0][:, 0]
    ph = spheroid_projection(direction(hi), beta)[0][:, 0]
    j = (ph - pl) / (hi - lo)
    D = lorentz_aberration(direction(mu), beta)[1]
    target = 1 / D**2
    return np.max(np.abs(j / target - 1))


def response_time_bound(a, e):
    return 2 * a * (1 + e) / C_LIGHT


def main():
    print(f'Python {platform.python_version()}, NumPy {np.__version__}, {platform.system()} {platform.machine()}')
    print('dtype beta max_vec rms_vec max_rad norm residual distance D_rel naive_rad')
    for dtype in (np.float32, np.float64):
        n = make_directions(dtype)
        for beta in BETAS:
            p, d = lorentz_aberration(n, beta)
            q, g, res, dist = spheroid_projection(n, beta)
            naive = spheroid_projection(n, beta, stable=False)[0]
            err = np.linalg.norm(p - q, axis=1)
            angle = np.max(angular_error(p, q))
            norm = max(np.max(np.abs(np.linalg.norm(p, axis=1) - 1)),
                       np.max(np.abs(np.linalg.norm(q, axis=1) - 1)))
            values = (np.max(err), np.sqrt(np.mean(err**2)), angle, norm,
                      res, dist, np.max(np.abs(g / d - 1)), np.max(angular_error(p, naive)))
            assert np.all(np.isfinite(values))
            print(dtype.__name__, f'{beta:g}', ' '.join(f'{v:.3e}' for v in values))
        print('epsilon', f'{np.finfo(dtype).eps:.3e}')
        for beta in (0.8, 0.99, 0.999999):
            for h in (1e-2, 1e-3, 1e-4, 1e-5):
                error = solid_angle_jacobian(dtype, beta, h)
                print('J', dtype.__name__, beta, f'{h:.0e}', f'{error:.3e}')
    n = make_directions(np.float64)
    ref = spheroid_projection(n, 0.8)[0]
    for a in (0.1, 1, 10, 100):
        q = spheroid_projection(n, 0.8, a=a)[0]
        print('scale', a, f'{np.max(angular_error(ref, q)):.3e}',
              f'{response_time_bound(a, 0.5) * 1e9:.6f}')


if __name__ == '__main__':
    main()
