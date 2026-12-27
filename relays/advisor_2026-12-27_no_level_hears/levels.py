#!/usr/bin/env python3
"""Which levels tell a history from its mirror or its reverse? A second computation beside main's (B2124, section 4), by orbits and not by forms.

For each N every matrix over the remainders by N with determinant 1 and with determinant - 1 is put into its orbit under conjugation, once by the moves l, r and the exchange, and once
by l and r alone. Then: is the reverse (the transpose) in the orbit of the matrix, and is the mirror (both rows and both columns exchanged)? Expected before the run (by the proof on
the page): with the exchange always yes; without it the mirror is lost at N only if 4 divides N or a prime p = 3 mod 4 does, and at an odd prime only for matrices whose
discriminant t^2 - 4 det is divisible by p. Python alone, about a minute."""
import sys


def orbits(N, det, exchange):
    ms = [(a, b, c, d) for a in range(N) for b in range(N) for c in range(N) for d in range(N) if (a * d - b * c - det) % N == 0]
    up = {m: m for m in ms}
    def find(m):
        while up[m] != m: up[m] = up[up[m]]; m = up[m]
        return m
    for a, b, c, d in ms:
        near = [((a + c) % N, (b + d - a - c) % N, c, (d - c) % N), ((a - b) % N, b, (a + c - b - d) % N, (b + d) % N)]      # l M l^-1 and r M r^-1
        if exchange: near.append((d, c, b, a))
        for n in near: up[find((a, b, c, d))] = find(n)
    return ms, find


def main():
    bad = 0
    print(" N   with the exchange: reverse lost, mirror lost | without: reverse lost, mirror lost (det 1; det -1) | lost where p does not divide the discriminant")
    for N in range(2, 17):
        row = []
        for exchange in (True, False):
            for det in (1, -1):
                ms, find = orbits(N, det, exchange)
                rev = [m for m in ms if find(m) != find((m[0], m[2], m[1], m[3]))]; mir = [m for m in ms if find(m) != find((m[3], m[2], m[1], m[0]))]
                row.append((len(rev), len(mir), mir))
        hears = any(r[1] for r in row[2:]); want = N % 4 == 0 or any(p % 4 == 3 and N % p == 0 for p in (3, 7, 11))
        outside = sum(((m[0] + m[3]) ** 2 - 4 * det) % N != 0 for det, r in zip((1, -1), row[2:]) for m in r[2]) if N in (3, 7, 11) else "-"
        ok = not any(r[0] or r[1] for r in row[:2]) and hears == want and outside in (0, "-"); bad += not ok
        print("%2d   %d, %d; %d, %d | %d, %d; %d, %d | %s   %s" % (N, *row[0][:2], *row[1][:2], *row[2][:2], *row[3][:2], outside, "as expected" if ok else "NOT AS EXPECTED"))
    print("rows not as expected:", bad); return 1 if bad else 0


if __name__ == "__main__": sys.exit(main())
