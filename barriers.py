"""Ball checker for a static violation in an elliptic Bean film."""

import argparse
from fractions import Fraction
import json
from flint import arb, ctx


def need(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def number(x):
    if type(x) not in [int, str]:
        raise ValueError("integer or rational string required")
    return arb(str(Fraction(x)))


def dot(x, y):
    return sum(i * j for i, j in zip(x, y, strict=True))


def square(x):
    return x * x


def norm2(p):
    return square(p[0]) + square(p[1])


def inside(p, a):
    return square(p[0] / a) + square(p[1])


def barrier(data, a):
    gap = number(data["gap"])
    need(gap > 0, "positive vertical shift")
    terms = []
    for row in data["terms"]:
        c, h, x, y = map(number, row)
        need(c > 0 and h > 0 and inside((x, y), a) < 1, "bad source")
        terms.append((c, h, x, y))

    def calc(p, sign):
        value = sign * gap
        gx = gy = field = arb(0)
        for c, h, x, y in terms:
            X, Y = p[0] - x, p[1] - y
            r = norm2((X, Y))
            d = h * h + r
            if not d > 0:
                return None
            w = c / (d * d * d.sqrt())
            value += h * w * d
            gx -= 3 * h * X * w
            gy -= 3 * h * Y * w
            field += (2 * h * h - r) * w
        return value, gx, gy, field

    return calc


def circle(k, n):
    angle = arb.pi() * 2 * k / n
    return angle.cos(), angle.sin()


def support(p, u, a):
    return norm2((a * u[0], u[1])).sqrt() - dot(p, u)


def certify_pair(block, a, depth, directions):
    H = number(block["load"])
    if H == 0:
        return H, lambda p: arb(0), lambda p: arb(0)
    need(H > 0, "positive load or exact zero")
    L = barrier(block["lower"], a)
    U = barrier(block["upper"], a)
    count = 0

    def visit(x, y, r, j):
        nonlocal count
        count += 1
        p = (x + arb(0, r.upper()), y + arb(0, r.upper()))
        radial = inside(p, a)
        if radial > 1:
            return
        low, high = L(p, -1), U(p, 1)
        if low and high:
            lower_value, gx, gy, f = low
            u, _, _, v = high
            lower_ok = lower_value < 0 or (radial < 1 and norm2((gx, gy)) < 1 and f < H)
            upper_ok = v > H or any(u > support(p, d, a) for d in directions)
            if lower_ok and upper_ok:
                return
        need(j > 0, "unresolved barrier box")
        for i in (-1, 1):
            for k in (-1, 1):
                visit(x + i * r / 2, y + k * r / 2, r / 2, j - 1)

    visit(arb(0), arb(0), a, depth)
    print("barrier boxes", count, "load", H.str(9))
    return H, lambda p: L(p, -1)[0].max(arb(0)), lambda p: U(p, 1)[0]


def verify(data, bounds_only):
    a = number(data["aspect"])
    need(a > 1, "semiaxes a>1 and 1 required")
    P, Q = (tuple(map(number, data[k])) for k in ("P", "Q"))
    need(
        len(P) == len(Q) == 2 and inside(P, a) < 1 and inside(Q, a) < 1,
        "interior points required",
    )
    n = data["directions"]
    depth = data["depth"]
    need(
        type(n) is int and type(depth) is int and n >= 4 and depth >= 0,
        "invalid subdivisions",
    )
    dirs = [circle(i, n) for i in range(n)]
    b, Lb, Ub = certify_pair(data["b"], a, depth, dirs)
    c, Lc, Uc = certify_pair(data["c"], a, depth, dirs)
    need(b > c, "require b > c")
    for k, z in (("P", P), ("Q", Q)):
        print(
            k,
            "b bounds",
            Lb(z).str(8),
            Ub(z).str(8),
            "c bounds",
            Lc(z).str(8),
            Uc(z).str(8),
        )
    if bounds_only:
        print("only barriers checked; no memory violation certified")
        return
    r = number(data["inner"])
    need(r > 0, "positive inner radius")
    for i in range(n):
        nx, ny = circle(arb(i).union(arb(i + 1)), n)
        need(inside((P[0] + r * nx, P[1] + r * ny), a) < 1, "inner disk not certified")
    upper = min(support(Q, d, a).upper() for d in dirs)
    length = norm2((P[0] - Q[0], P[1] - Q[1])).sqrt()
    gain = r - upper - 2 * (Ub(P) - Lc(P)) + 2 * (Lb(Q) - Uc(Q)) - length
    need(gain > 0, "no certified strict excess")
    print("certified static violation; excess at least", gain.lower().str(10))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    p.add_argument("--bounds-only", action="store_true")
    p.add_argument("--bits", type=int, default=128)
    args = p.parse_args()
    need(args.bits >= 64, "precision")
    ctx.prec = args.bits
    with open(args.file) as f:
        verify(json.load(f), args.bounds_only)
