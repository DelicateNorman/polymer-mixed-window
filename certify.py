# SPDX-License-Identifier: Apache-2.0
"""Integer checks for the two force calibrations in the adsorption note."""

from fractions import Fraction as Q
from pathlib import Path
import subprocess
import sys

DIR = Path(__file__).resolve().parent
steps = (1, 1j, -1, -1j)


def need(good, msg):
    if not good:
        raise ValueError(msg)


def words(n, word=(), z=0, visited=frozenset([0])):
    if not n:
        yield word
        return
    for i, u in enumerate(steps):
        if z + u not in visited:
            yield from words(n - 1, word + (i,), z + u, visited | {z + u})


def memory(y, h, U, depth=80):
    need(
        isinstance(y, Q) and y >= 1 and isinstance(U, Q) and U > 0 and h >= 2,
        "parameters",
    )
    p, q = y.numerator, y.denominator
    matrix = [p * q, p * p, p * q, q * q]
    keys = {w: i for i, w in enumerate(words(h - 1))}
    edges = [(keys[w[:-1]], keys[w[1:]], matrix[w[-1]]) for w in words(h)]
    v = [1] * len(keys)
    for j in range(depth):
        u = [0] * len(keys)
        for a, b, c in edges:
            u[a] += c * v[b]
        if all(x * U.denominator <= z * p * q * U.numerator for x, z in zip(u, v)):
            print("upper", y, U, "memory", h, len(keys), "states", j, "iterations")
            return
        v = u
    raise ValueError("upper not certified")


def data(exe):
    raw = subprocess.check_output([str(Path(exe).resolve()), "22"])
    need(raw == (DIR / "bridges.txt").read_bytes(), "enumerator mismatch")
    return [tuple(map(int, line.split())) for line in raw.splitlines()]


def renewal(y, L, table):
    need(isinstance(y, Q) and y >= 1 and isinstance(L, Q) and L > 0, "inputs")
    z = sum(c * y**h / L**n for n, h, c in table)
    need(z > 1, "insufficient bridges")
    print("lower", y, L, "renewal excess", float(z - 1))


x, y = Q(9, 4), Q(7, 2)
L1, U1 = Q("3.86858"), Q("6.81173")
U2, L2 = Q("5.18861"), Q("14.11834")
H = Q("2.6413")
A, B = Q("2.6373"), Q("2.6390")


def separate(lo, hi, p, d):
    need(1 < lo <= hi <= 3 and 0 < 2 * p < d, "separator")
    need(L1**d > U1**p * hi ** (d - p), "lower window not certified")
    need(U2**d < L2**p * lo ** (d - p), "gap not certified")
    print("separator", p, d, lo, hi)


def verify(exe):
    table = data(exe)
    renewal(x, L1, table)
    renewal(y * y, L2, table)
    memory(x * x, 8, U1)
    memory(y, 8, U2)
    need(U1 * U2 < L1 * L2, "cross slope")
    separate(H, H, 315, 782)
    separate(A, B, 48, 119)
    print("CONDITIONAL comparisons only; no new bound on mu")


if __name__ == "__main__":
    need(len(sys.argv) == 2, "expected path to compiled bridges.cpp")
    verify(sys.argv[1])
