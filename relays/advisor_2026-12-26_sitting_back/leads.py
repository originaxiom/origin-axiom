"""The four leads of SITTING_BACK.md, tried: see LEADS_TRIED.md. Parts A to C; part D is pushed_open_or_pulled_shut.py. Exact where whole numbers stand. No data. A second."""
import numpy as np
from itertools import product
from math import comb, exp, pi, gamma, sqrt
rng = np.random.default_rng(5)

print("A. HOW MANY COPIES DOES A FIELD OF OWN SPIN j LEAVE ON THREE TICKS?")
def spin(j):                                        # half-turns about x and y as matrices of spin j
    n = int(2 * j + 1); m = np.array([j - k for k in range(n)])
    Jp = np.diag([sqrt(j * (j + 1) - m[k] * (m[k] - 1)) for k in range(n - 1)], 1)
    ex = lambda H: (lambda w, V: V @ np.diag(np.exp(-1j * pi * w)) @ V.conj().T)(*np.linalg.eigh(H))
    return ex((Jp + Jp.T) / 2), ex((Jp - Jp.T) / 2j)
def standing(*spins):                               # what the group made by the two half-turns leaves in a product of spins
    a = b = np.eye(1)
    for j in spins: x, y = spin(j); a, b = np.kron(a, x), np.kron(b, y)
    P = sum(np.linalg.matrix_power(a, i) @ np.linalg.matrix_power(b, k) for i in range(4) for k in range(4)) / 16
    return round(np.trace(P).real)
own = {str(j): standing(.5, j) for j in (.5, 1.5, 2.5, 3.5, 4.5)}
print("   own spin -> copies", own, "| the page's, spin 1/2 and a direction:", standing(.5, .5, 1))
assert list(own.values()) == [1, 2, 3, 4, 5] and standing(.5, .5, 1) == 3

print("B. PARTINGS OF N LETTERS IN WHICH NO LETTER STANDS ALONE, AND WHAT OF MATTER HAS NO PARTNER WITH THE CHARGES FORGOTTEN")
def partitions(n, top=None):
    if n == 0: yield (); return
    for k in range(min(n, top or n), 0, -1):
        for r in partitions(n - k, k): yield (k,) + r
def unpaired(parts):
    R = {}
    for p in product(*[range(a + 1) for a in parts]):
        if sum(p) % 2:
            key = tuple(0 if q == a else q for q, a in zip(p, parts)); R[key] = R.get(key, 0) + 1
    rest = 0
    for key, m in R.items():
        d = int(np.prod([comb(a, q) for q, a in zip(key, parts)])); c = tuple(a - q if q else 0 for q, a in zip(key, parts))
        rest += d * (m % 2) * ((-1) ** sum(key) < 0) if c == key else d * max(0, m - R.get(c, 0))
    return rest
for N in (3, 5, 7):
    print("   N =", N, {"+".join(map(str, p)): unpaired(p) for p in partitions(N) if len(p) > 1 and (N < 7 or len(p) == 2)})
none_alone = {N: ["+".join(map(str, p)) for p in partitions(N) if len(p) > 1 and min(p) > 1] for N in range(2, 10)}
print("   none alone:", none_alone)
assert none_alone[5] == ["3+2"] and [unpaired(p) for p in partitions(5) if len(p) > 1 and min(p) == 1] == [0] * 5

print("C. IF THE TICK TAKES EACH COPY TO THE NEXT, DO THE COPIES MIX?")
P = np.roll(np.eye(3), 1, axis=0); w = np.exp(2j * pi / 3)
def law(charge):                                    # any table of couplings that the tick keeps up to a phase
    M = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    return sum(w ** (-charge * k) * np.linalg.matrix_power(P, k) @ M @ np.linalg.matrix_power(P, k).T for k in range(3)) / 3
def compare(A, B):
    HA, HB = A @ A.conj().T, B @ B.conj().T; C = HA @ HB - HB @ HA
    return np.abs(C).max(), abs(np.linalg.det(C)), np.linalg.eigvalsh(HA)
c, j, s = compare(law(1), law(2)); print("   kept by the tick: not the same basis by %.1e, three different strengths: %s" % (c, np.round(s, 2)))
r = [rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)) for _ in range(2)]
c2, j2, _ = compare(*r); print("   any two tables: %.1f, and a process told from its reverse (determinant) %.1f" % (c2, j2))
assert c < 1e-10 and min(np.diff(s)) > 1e-3 and c2 > 1e-3

