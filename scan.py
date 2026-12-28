"""Periodic FFT diagnostic for the static criterion. Not a continuum certificate."""

import numpy as np
from scipy.integrate import quad
from scipy.fft import rfft2, irfft2


def obstacle(x, y, a):
    if a == 1:
        return np.maximum(1 - np.hypot(x, y), 0)
    # Distance to an ellipse by the normal-foot parameter; handle the medial axis.
    X, Y = np.broadcast_arrays(np.abs(x), np.abs(y))
    lo = np.zeros_like(X)
    hi = np.ones_like(X)
    for _ in range(48):
        p = (lo + hi) / 2
        test = (a * X / (a * a - p)) ** 2 + (Y / (1 - p)) ** 2
        lo = np.where(test < 1, p, lo)
        hi = np.where(test < 1, hi, p)
    d = lo * np.hypot(X / (a * a - lo), Y / (1 - lo))
    cut = (Y == 0) & (a * X <= a * a - 1)
    return np.where(cut, np.sqrt(np.maximum(1 - X**2 / (a * a - 1), 0)), d)


def disk_center(h):
    # Unit gradient cap. Disk response at r=0 obtained by integrating the current.
    r0 = 1 / np.cosh(h)

    def integrand(theta):
        return 2 / np.pi * r0 * np.cos(theta) * np.arctan(np.tanh(h) * np.tan(theta))

    return 1 - r0 + quad(integrand, 0, np.pi / 2)[0]


def scan(a, N=256):
    h = 8 / N
    xy = (np.arange(N) - N // 2) * h
    x, y = xy[None, :], xy[:, None]
    d = obstacle(x, y, a)
    op = (
        2
        * np.pi
        * np.hypot(np.fft.rfftfreq(N, h)[None, :], np.fft.fftfreq(N, h)[:, None])
    )
    tau = 0.99 / op.max()
    loads = [0, 0.25, 0.5, 1.0, 2.0, 3.0]
    vals = [np.zeros_like(d)]

    def project(g):
        return np.clip(g, 0, d)

    def field(g):
        return irfft2(op * rfft2(g))

    for load in loads[1:]:
        u = vals[-1]
        z = u
        for k in range(300):
            r = project(z + tau * (load - field(z)))
            z = r + (k / (k + 3)) * (r - u)
            u = r
        vals.append(u)
        defect = np.max(abs(project(u + tau * (load - field(u))) - u)) / tau
        if a == 1:
            exact = disk_center(load)
            print("disk", N, load, u[N // 2, N // 2], exact, defect)
            assert abs(u[N // 2, N // 2] - exact) < 0.04
    best = (0,)
    for i in range(1, len(loads)):
        for j in range(i):
            v = d - 2 * vals[i] + 2 * vals[j]
            for p, q in ((0, 1), (1, 0), (1, 1), (1, 2), (2, 1), (1, 3), (3, 1)):
                slopes = abs(v - np.roll(v, (p, q), (0, 1))) / (h * np.hypot(p, q))
                r, s = np.unravel_index(np.argmax(slopes), slopes.shape)
                best = max(
                    best,
                    (
                        float(slopes[r, s]),
                        loads[i],
                        loads[j],
                        p,
                        q,
                        float(xy[s]),
                        float(xy[r]),
                    ),
                )
    print("largest sampled slope", a, N, best, flush=True)


if __name__ == "__main__":
    for N in (192, 320):
        for a in (1, 1.25, 2.0, 3.0):
            scan(a, N)
