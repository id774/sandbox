# cross_domain_prediction.py: Compare cross-domain prediction under confounding
#
# Description:
# Compare regression coefficients and within-task and cross-task prediction
# errors for shared, confounded, and task-specific linear representations.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
# From the repository root in an environment with Python and NumPy installed:
#   python -B python/cross_domain_prediction/cross_domain_prediction.py
#
# Requirements:
# - Python 3
# - NumPy with numpy.random.default_rng
#
# Verified Environment:
# Tested with Python 3.13.5 and NumPy 2.3.5.

import platform
import numpy as np

N = 2000
RHO = 0.8
SIGMA = 0.5
SEED = 42
CONDITIONS = {
    "shared": (1.0, 1.0),
    "confounded": (0.0, 0.0),
    "task_specific": (1.0, -1.0),
}
MODELS = {"X": (0,), "C": (1,), "XC": (0, 1), "XCZ": (0, 1, 2)}


def sample(rng, beta, delta):
    c, u, z, noise = rng.standard_normal((4, N))
    x = RHO * c + np.sqrt(1 - RHO**2) * u
    y = beta * x + c + delta * z + SIGMA * noise
    return np.column_stack((x, c, z)), y


def design(data, columns):
    return np.column_stack((np.ones(len(data)), data[:, columns]))


def fit(data, y, columns):
    return np.linalg.lstsq(design(data, columns), y, rcond=None)[0]


def evaluate(y, pred):
    mse = np.mean((y - pred)**2)
    r2 = 1 - mse / np.var(y)
    corr = np.corrcoef(y, pred)[0, 1]
    return mse, r2, corr


def main():
    print(f"Python {platform.python_version()}, NumPy {np.__version__}")
    for name, betas in CONDITIONS.items():
        rng = np.random.default_rng(SEED)
        train = [sample(rng, b, d) for b, d in zip(betas, (0.5, -0.5))]
        test = [sample(rng, b, d) for b, d in zip(betas, (0.5, -0.5))]
        print(f"\n{name}")
        for i, (data, y) in enumerate(train):
            weights = {m: fit(data, y, cols) for m, cols in MODELS.items()}
            print(f"{chr(65+i)} beta_X={weights['X'][1]:.4f} beta_XC={weights['XC'][1]:.4f}")
            for j, (target, observed) in enumerate(test):
                scores = {}
                for m, cols in MODELS.items():
                    if m == "XCZ" and i != j:
                        continue
                    pred = design(target, cols) @ weights[m]
                    scores[m] = evaluate(observed, pred)
                    print(f"{chr(65+i)}->{chr(65+j)} {m:3s} " + " ".join(f"{v:.4f}" for v in scores[m]))
                print(f"delta={scores['C'][0]-scores['XC'][0]:.4f}")


if __name__ == "__main__":
    main()
