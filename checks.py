# SPDX-License-Identifier: Apache-2.0
"""Independent bridge counts by renewal; rejection and automaton checks."""

from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import sys
from certify import need, words, separate, renewal, memory, DIR


def read(file):
    c = Counter()
    for line in Path(file).read_text().splitlines():
        n, h, k = map(int, line.split())
        need(1 <= h <= n <= 22 and 1 <= k <= 4**n and not c[n, h], "table")
        c[n, h] = k
    return c


def recover(B):
    irred = Counter()
    for n in range(1, 23):
        for h in range(1, n + 1):
            irred[n, h] = B[n, h] - sum(
                v * B[n - m, h - i] for (m, i), v in irred.items() if m < n and i < h
            )
    return irred


def nonintersection():
    # Independent zero-displacement substring test on short words.
    from itertools import product

    moves = (1, 1j, -1, -1j)
    for k in (7, 8):
        actual = set(words(k))
        for w in product(range(4), repeat=k):
            good = all(
                sum(moves[x] for x in w[i:j]) != 0
                for i in range(k)
                for j in range(i + 2, k + 1, 2)
            )
            need((w in actual) == good, "word membership")
        print("words", k, len(actual))


B = read(sys.argv[1])
irred = read(DIR / "bridges.txt")
need(recover(B) == irred, "renewal mismatch")
print(
    len(irred),
    "nonzero coefficients; length 22 totals",
    sum(B[22, h] for h in range(1, 23)),
    sum(irred[22, h] for h in range(1, 23)),
)
nonintersection()

bad = [
    (renewal, (Q(9, 4), Q(4), [(n, h, c) for (n, h), c in irred.items()])),
    (memory, (Q(7, 2), 8, Q(5), 20)),
    (separate, (Q("2.64"), Q("2.64"), 48, 119)),
    (separate, (Q("2.63"), Q("2.63"), 48, 119)),
    (separate, (Q("2.638"), Q("2.638"), 1, 2)),
    (separate, (Q(2), Q(3), 0, 10)),
]
for fn, args in bad:
    try:
        fn(*args)
    except ValueError as e:
        print("rejected", e)
        continue
    raise ValueError("accepted invalid test")
