"""Checks for ONE_ALGEBRA.md (SM seat, for M104): matter as one field of one hand in the even half of the exterior algebra of the history's three directions and the five places together. Exact (integers). No value is compared with a measured one.
python3 one_algebra.py"""
import collections
import itertools
import numpy as np


def algebra(n):
    """the exterior algebra of n directions: subsets as bit masks, e_i wedge and its transpose as signed maps"""
    def wedge(i, s): return None if s >> i & 1 else (s | 1 << i, -1 if bin(s & ((1 << i) - 1)).count("1") % 2 else 1)
    def cut(i, s): return None if not s >> i & 1 else (s ^ 1 << i, -1 if bin(s & ((1 << i) - 1)).count("1") % 2 else 1)
    return wedge, cut


deg = lambda s: bin(s).count("1"); D3 = 0b111                                                                  # directions 0, 1, 2; places 3 .. 3 + N - 1
def places(s): return s >> 3
def dirs(s): return s & D3
# 1. the same states: left-handed on even forms and right-handed on odd forms, both with the even half of the five for index; a right-handed field in a representation is a left-handed one in its conjugate, and the conjugate of a k-form of the five is a (5 - k)-form
for N in (3, 4, 5, 6, 7):
    full = (1 << N) - 1; two = collections.Counter()
    for f in range(8):
        for k in range(1 << N):
            if deg(k) % 2 == 0: two[(f, k) if deg(f) % 2 == 0 else (f, full ^ k)] += 1
    one = collections.Counter((dirs(s), places(s)) for s in range(1 << (3 + N)) if deg(s) % 2 == 0); print("1. %d places: two rules give %d states, one rule %d; the same: %s" % (N, sum(two.values()), sum(one.values()), two == one))
# 2. the wave equation for the one field: psi (d + d*) psi, the places paired to the top form. For a field of one hand the matrix has to be symmetric (in momentum p: M(p) transposed = M(-p), with i p for a difference), and to square to p p
def pairing(N):
    full = (1 << N) - 1; B = {}
    for k in range(1 << N):
        l = full ^ k; sign = 1
        for i in range(N):
            if l >> i & 1: sign *= -1 if bin(k >> (i + 1)).count("1") % 2 else 1                             # k wedge l against the top form
        B[(k, l)] = sign
    return B
def matrix(N, p):
    wedge, cut = algebra(3); B = pairing(N); st = [s for s in range(1 << (3 + N)) if deg(s) % 2 == 0]; ix = {s: i for i, s in enumerate(st)}; M = np.zeros((len(st),) * 2, dtype=complex); ok = True
    for s in st:
        f, k = dirs(s), places(s)
        for i in range(3):
            for op, c in ((wedge, 1j * p[i]), (cut, -1j * p[i])):
                r = op(i, f)
                if r:
                    g, sg = r; l = ((1 << N) - 1) ^ k; t = g | l << 3
                    if t in ix: M[ix[t], ix[s]] += c * sg * B[(k, l)]
                    else: ok = False
    return M, ok
for N in (4, 5, 7):
    p = np.array([3, -5, 2]); M, ok = matrix(N, p); Mm, _ = matrix(N, -p); q = p @ p; sym = np.allclose(M.T, Mm)
    print("2. %d places: the pairing stays inside the even half: %s; M(p)^T = M(-p): %s; M^+ M = p p: %s (size %d)" % (N, ok, sym, np.allclose(M.conj().T @ M, q * np.eye(len(M))), len(M)))
# 3. what stands on the closed space of three ticks: constants left alone by the half-turns of the fibre and by T (minus one on the three directions, nothing on the places); and with the half-turn h (minus one on two places) in its two versions
sgn = lambda f, flips: (-1) ** sum(f >> i & 1 for i in flips); st = [s for s in range(256) if deg(s) % 2 == 0]
stand = [s for s in st if sgn(dirs(s), (1, 2)) == 1 and sgn(dirs(s), (0, 2)) == 1 and sgn(dirs(s), (0, 1, 2)) == 1]; print("3. constants that stand:", len(stand), "all without a direction:", all(dirs(s) == 0 for s in stand), "| degrees on the five:", dict(collections.Counter(deg(places(s)) for s in stand)))
print("   without the rule of the even half (all 256):", dict(collections.Counter(("even" if deg(places(s)) % 2 == 0 else "odd") + " on the five" for s in range(256) if sgn(dirs(s), (1, 2)) == 1 and sgn(dirs(s), (0, 2)) == 1 and sgn(dirs(s), (0, 1, 2)) == 1)), "- each with its opposite, no net hand")
par = lambda s: sum(places(s) >> i & 1 for i in (3, 4)) % 2; print("   under h: even", sum(1 for s in stand if par(s) == 0), ", odd", sum(1 for s in stand if par(s) == 1))
