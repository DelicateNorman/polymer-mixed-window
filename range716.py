# SPDX-License-Identifier: Apache-2.0
"""Elementary point and interval bounds for the 7/16 pulling location."""

from fractions import Fraction as Q
from math import isqrt
from certify import need


def root(z):
    denom = 10**12
    return Q(isqrt(z.numerator * denom**2 // z.denominator), denom)


def M(x):
    x = Q(x)
    return (1 + x + root(x * x + 6 * x + 1)) / 2


def N(x):
    x = Q(x)
    p = x + 2 + 1 / x
    return (p + root(p * p - 12) + Q(1, 10**12)) / 2


def exclude(left, right, mu, depth=22):
    if N(right) ** 16 < M(left**2) ** 7 * mu**9:
        return 1
    need(depth > 0, "indeterminate")
    mid = (left + right) / 2
    return exclude(left, mid, mu, depth - 1) + exclude(mid, right, mu, depth - 1)


def positive(x, mu):
    need(M(x) ** 16 > N(x * x) ** 7 * mu**9, "no positive comparison")


need(M(24) ** 8 > 2**7 * N(12) ** 8, "secant")
print("negative [4,32]", exclude(Q(4), Q(32), M(1)), "cells")
positive(128, 3)
print("elementary: unique crossing above 4 lies in (32,128)")
print(
    "using published bounds: negative [9/4,59]",
    exclude(Q(9, 4), Q(59), Q("2.625")),
    "cells",
)
positive(65, Q("2.663"))
print("using published bounds: unique crossing above 9/4 lies in (59,65)")
