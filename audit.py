"""Audit Poisson sources by direct singular integration and the two elementary estimates."""

import numpy as np
from scipy.special import roots_legendre
from fractions import Fraction as F


def value(x, h):
    z, w = roots_legendre(160)
    r = ((1 + z) / (1 - z))[:, None]
    c = np.cos(np.pi * (np.arange(256) + 0.5) / 256)
    p = h / (x * x + h * h) ** 1.5
    q1 = h / (x * x + h * h + r * r + 2 * x * r * c) ** 1.5
    q2 = h / (x * x + h * h + r * r - 2 * x * r * c) ** 1.5
    direct = w @ (2 * np.mean(p - (q1 + q2) / 2, axis=1) / (1 + z) ** 2)
    expected = (2 * h * h - x * x) / (h * h + x * x) ** 2.5
    return abs(direct - expected)


if __name__ == "__main__":
    error = max(value(x, h) for x in [0, 0.3, 0.9, 1.6] for h in [0.65, 1, 1.5])
    print("singular integral check, max error", error)
    assert error < 1.0e-7
    # p x derivative estimate in the algebraic oval.
    floor = F(4, 10) * F(24, 100) / F(6, 5) / F(22, 10) * F(31, 6400)
    eps = F(1, 20000)
    print("slope ratio", eps / (1 - eps), F(1, 10000), floor)
    assert eps / (1 - eps) < F(1, 10000) < floor
