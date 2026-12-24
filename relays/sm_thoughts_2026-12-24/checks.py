"""The small exact facts behind WHAT_I_SAW_WHEN_I_STOPPED.md. Data-free. python3 checks.py"""
import itertools
from collections import Counter
from fractions import Fraction as F
from math import gcd
import numpy as np

# 1. at which levels the swap acts on one copy of the functions on Z/N, and what happens to the hands where it does not
angles_L = lambda N: [((2 * ((N + 1) // 2) if N % 2 else 1) * j * j) % (2 * N) for j in range(N)]                       # in units of 1/(2N) of a turn
one = [N for N in range(2, 131) if Counter(angles_L(N)) == Counter(-a % (2 * N) for a in angles_L(N))]
sq = [N for N in range(2, 131) if N % 2 and any((s * s + 1) % N == 0 for s in range(N))]
print("1. levels up to 130 at which L and R have the same angles:", one); print("   -1 is a square modulo N, N odd: the same list:", one == sq)
assert one == sq and one[0] == 5
sgn = lambda x: 0 if abs(np.sin(2 * np.pi * x)) < 1e-9 else int(np.sign(np.sin(2 * np.pi * x))); S = lambda th, b: sgn(th + b) + sgn(th - b)
X, Z = np.array([[0, 1], [1, 0]]), np.diag([1, -1]); uL, uP = (np.eye(2) + 1j * Z) / np.sqrt(2), 1j * (X + Z) / np.sqrt(2); uR = uP @ uL @ uP.conj().T       # the common point's lifts
for N in range(2, 14):
    j = np.arange(N); L = np.diag(np.exp(1j * np.pi * np.array(angles_L(N)) / N)); Fo = np.exp(2j * np.pi * np.outer(j, j) / N) / np.sqrt(N); R = Fo @ L.conj() @ Fo.conj().T; O = np.zeros((N, N))
    LL, RR, W = np.block([[L, O], [O, L.conj()]]), np.block([[R, O], [O, R.conj()]]), np.block([[O, Fo], [Fo.conj().T, O]]); assert np.allclose(W @ LL, RR @ W) and np.allclose(W @ RR, LL @ W)
    for n in range(1, 7):
        for w in itertools.product("LR", repeat=n):
            u, M = uP, W
            for c in w: u = (uL if c == "L" else uR) @ u; M = (LL if c == "L" else RR) @ M
            b = np.arccos(np.clip(np.trace(u).real / 2, -1, 1)) / (2 * np.pi); assert sum(S(t, b) for t in np.angle(np.linalg.eigvals(M)) / (2 * np.pi)) == 0
print("   by exchange with the conjugate, N = 2 .. 13: the swap's relations hold, and the hands sum to 0 on all 126 runs up to size 6")

# 2. the six ends of the surface of level 4, and the three squares of theta there (their zeros by the size high up in each end)
def theta(k, t):
    m = np.arange(-60, 61); q = np.exp(1j * np.pi * t); return (np.exp(1j * np.pi * t * (m + .5) ** 2) if k == 2 else np.exp(1j * np.pi * t * m ** 2) * ((-1.) ** m if k == 4 else 1)).sum()
ends = sorted({min((p, q), (-p % 4, -q % 4)) for p in range(4) for q in range(4) if p % 2 or q % 2}); zero = {}
for e in ends:
    p, q, x, y = next((p, q, x, y) for p in range(-3, 4) for q in range(-3, 4) if (p % 4, q % 4) == e and gcd(p, q) == 1 for x in range(-4, 5) for y in range(-4, 5) if p * y - q * x == 1); t = .13 + 6j
    zero[e] = [k for k in (2, 3, 4) if abs(theta(k, (p * t + x) / (q * t + y)) ** 2 / (q * t + y)) < 1e-3]
par = {}
for e, z in zero.items(): par.setdefault((e[0] % 2, e[1] % 2), []).append(z)
print("2. ends:", len(ends), "| for each parity, which theta squared is 0 at its ends:", par); assert len(ends) == 6 and sorted(v[0][0] for v in par.values()) == [2, 3, 4] and all(len(v) == 2 and v[0] == v[1] and len(v[0]) == 1 for v in par.values())

# 3. a good twist along the same history done r times (B2056's rule on a run that leaves the cube unturned)
s = lambda x: 0 if x % 1 in (0, F(1, 2)) else 1 if x % 1 < F(1, 2) else -1; Y = {"Q": 1, "u": -4, "e": 6, "d": 2, "L": -3}
row = lambda r: "".join({1: "+", 0: "0", -1: "-"}[s(y * F(r, 5))] for y in Y.values())
print("3. twist 1/5, the run done r times, hands of Q u e | d L:", {r: row(r) for r in (1, 3, 5, 7, 9)}); assert [row(r) for r in (1, 3, 5, 7, 9)] == ["+++++", "---++", "00000", "+++--", "-----"]
