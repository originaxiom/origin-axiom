"""Main's objection to THE_HALF_TURN.md (M100), checked. Exact. No value is compared with a measured one. python3 objection.py"""
import collections
import itertools
from fractions import Fraction as F
import numpy as np
import sympy as sp
L, P, I2 = np.array([[1, 1], [0, 1]]), np.array([[0, 1], [1, 0]]), np.eye(2, dtype=int); Li = np.array([[1, -1], [0, 1]]); D = L @ P @ Li @ P @ L
print("1. D = L P L^-1 P L, D D =", (D @ D).tolist(), "= h; swaps in D D: 4. Characters of the moves (L -> x, P -> y with the relations' signs) on h: x^2 y^4 =", sorted({x ** 2 * y ** 4 for x in (1, -1) for y in (1, -1)}))
# the moves on the functions of a count modulo 5, exactly: what is h? L -> rho(L), P -> V with V V = 1, V L V = R; the even and the odd functions may each take a character of their own
N = 5; j = np.arange(N); rL = np.diag(np.exp(2j * np.pi * (3 * j * j % N) / N)); Fo = np.exp(2j * np.pi * np.outer(j, j) / N) / np.sqrt(N); rR = Fo @ rL.conj() @ Fo.conj().T
A = np.zeros((N, N)); A[j, 2 * j % N] = 1; V = A @ Fo; V = V if np.allclose(V @ rL, rR @ V) else A.T @ Fo; par = np.zeros((N, N)); par[j, -j % N] = 1; ev, od = (np.eye(N) + par) / 2, (np.eye(N) - par) / 2
V = V @ (ev / np.sqrt(np.trace(ev @ V @ V) / 3 + 0j) + od / np.sqrt(np.trace(od @ V @ V) / 2 + 0j)); inv = np.linalg.inv; out = set()
for x3, y3, x2, y2 in itertools.product((1, -1), repeat=4):
    l, p = rL @ (x3 * ev + x2 * od), V @ (y3 * ev + y2 * od); d = l @ p @ inv(l) @ p @ l; h = d @ d; ok = np.allclose(p @ p, np.eye(N)) and np.allclose(l @ inv(p @ l @ p) @ l, inv(p @ l @ p) @ l @ inv(p @ l @ p)); out.add((ok, np.allclose(h, par), np.allclose(h, -par)))
print("2. on the five, all 16 exact ways to carry the moves (a character for the even, one for the odd functions): (relations hold, h = the count's sign, h = minus it):", out)
print("   so on the k-forms h is the count's sign taken k times, the same rule for even and odd k: main is right, and the fourth way asks for h = minus the count's sign, which no exact action gives")
# 3. what is left: h asked of the forces only. The changes of basis that h cannot tell; matter as in B2065, own conjugate and not divided
SUB = [S for r in range(0, 6, 2) for S in itertools.combinations(range(5), r)]; x = sp.symbols("x1:5"); xs = list(x) + [-sum(x)]
cub = sum((sum(xs[i] for i in S)) ** 3 for S in SUB); lin = sum(sum(xs[i] for i in S) for S in SUB); print("3. h asked of the forces only: bosons that stay:", sum(1 for a in range(5) for b in range(5) if (a < 3) == (b < 3)) - 1, "of 24; matter not divided: %d states of one hand, anomalies" % len(SUB), sp.expand(cub), sp.expand(lin))
asked = {}
for forces, matter in itertools.product((False, True), repeat=2):
    st = [S for S in SUB if not matter or sum(i >= 3 for i in S) % 2 == 0] if forces or matter else SUB; c = sp.expand(sum((sum(xs[i] for i in S)) ** 3 for S in st)); asked[("forces asked" if forces else "forces not", "matter asked" if matter else "matter not")] = ("%d states" % len(st), "balanced" if c == 0 else "not balanced")
print("   who is asked, and what stands:", asked)
# 4. read up to h, how many versions of the undisturbed state does a run keep, and what stands in each? characters of < I1, I2, I3 > are signs; a phase of odd order m on the records and its inverse are exchanged by h and make one version of rank two (T = 1, eta exchanges the two)
hands = lambda T, Te: (sum(1 for v in T if v == 1) - sum(1 for v in T if v == -1) + sum(1 for v in Te if v == 1) - sum(1 for v in Te if v == -1)) // 2
print("4. hands of a state with the count's sign s under h: (version +, version -, a pair of phases):", {s: (hands([1], [s]), hands([1], [-s]), hands([1, 1], [1, -1])) for s in (1, -1)})
own = lambda t: (lambda m: next(m // 2 ** i for i in range(30) if (m // 2 ** i) % 2))
print("   generations if matter stands in every version, for the odd part m of the trace: not divided by h: m; divided: (m + 1) / 2:", {("trace %d" % t): (own(t)(t), (own(t)(t) + 1) // 2) for t in (1, 4, 6)})
