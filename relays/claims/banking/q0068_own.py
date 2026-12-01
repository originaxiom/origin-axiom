#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0068: an own recomputation of the claim card's part A from its definitions alone,
sharing nothing with the producer's code. Derivation only: no value is compared with a measured one.
  A1 for every odd prime 3 <= p <= 251 and every d | p - 1: on the principal-series sector of one character of exact order d
     (realised on the p + 1 lines of F_p^2), the kernels of W - phi^2 and W - phi^-2, W = W_{6,omega} = sum_j C^j (L + R) C^-j
     acting by (T_g f)(v) = f(g^-1 v); numerically by singular values, the gap reported;
  A2 exactly over Z (python-flint): dim ker_Q(W^2 - 3W + I) on Rays(p) minus on P^1(F_p), p = 5, 7, 23, 31;
  B, C what the card leaves undefined.
    python3 relays/claims/banking/q0068_own.py               the decisive run
    python3 relays/claims/banking/q0068_own.py --control     the failing control: R replaced by L in W
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
import numpy as np
import flint
from sympy import primerange, divisors, totient, primitive_root

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


def mm(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]))
def minv(A):                                    # det 1
    return ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))


L = ((1, 1), (0, 1)); R = ((1, 0), (1, 1))
RR = L if CONTROL else R
C = mm(L, minv(R))
MOVES = []
Cj = ((1, 0), (0, 1))
for j in range(3):
    for X in (L, RR):
        MOVES.append(mm(mm(Cj, X), minv(Cj)))
    Cj = mm(C, Cj)
INV = [minv(g) for g in MOVES]
PHI2 = (3 + 5 ** 0.5) / 2


def act(M, v, p):
    return ((M[0][0] * v[0] + M[0][1] * v[1]) % p, (M[1][0] * v[0] + M[1][1] * v[1]) % p)


def sector_W(p, d):
    g = primitive_root(p)
    log = {}
    x = 1
    for k in range(p - 1):
        log[x] = k; x = x * g % p
    chi = lambda lam: np.exp(2j * np.pi * (log[lam] % d) / d)
    reps = [(1, b) for b in range(p)] + [(0, 1)]
    def where(v):
        if v[0] % p:
            lam = v[0] % p
            return v[1] * pow(lam, -1, p) % p, lam
        return p, v[1] % p
    W = np.zeros((p + 1, p + 1), dtype=complex)
    for i, r in enumerate(reps):
        for gi in INV:
            j, lam = where(act(gi, r, p))
            W[i, j] += chi(lam)
    return W, chi(p - 1)                        # chi(-1)


hits, gap = [], np.inf
for p in primerange(3, 252):
    for d in divisors(p - 1):
        W, sgn = sector_W(p, d)
        ks = []
        for lam in (PHI2, 1 / PHI2):
            s = np.linalg.svd(W - lam * np.eye(p + 1), compute_uv=False)
            k = int((s < 1e-7 * s[0]).sum())
            nz = s[s >= 1e-7 * s[0]]
            if k:
                gap = min(gap, nz.min() / max(s[-1], 1e-300))
            ks.append(k)
        if ks[0] or ks[1]:
            hits.append((int(p), int(d), ks[0], ks[1], int(totient(d)), "even" if abs(sgn - 1) < 1e-9 else "odd"))
quad = sorted({h[0] for h in hits if h[1] == 2})
pure = sorted({h[0] for h in hits if h[5] == "even" and h[1] > 1})
show("A1 sectors with a golden kernel (p, d, k_phi^2, k_phi^-2, phi(d), parity):", hits, True)
print("least ratio of a non-zero to a zero singular value over the kernels found: %.1e (not decisive)" % gap)
show("A1 d = 2 golden primes; even non-trivial (ray) golden primes; the d at p = 31:",
     (quad, pure, sorted(h[1] for h in hits if h[0] == 31 and h[5] == "even")),
     quad == [5] and pure == [5, 31])


def exact_dim(p, pts, key):
    ix = {q: i for i, q in enumerate(pts)}
    n = len(pts)
    W = [[0] * n for _ in range(n)]
    for i, q in enumerate(pts):
        for g in MOVES:
            W[ix[key(act(g, q, p))]][i] += 1
    Wm = flint.fmpz_mat(W)
    A = Wm * Wm - 3 * Wm + flint.fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])
    return n - A.rank()


diff = []
for p in (5, 7, 23, 31):
    vecs = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
    rays = sorted({min(v, ((-v[0]) % p, (-v[1]) % p)) for v in vecs})
    rk = lambda v: min(v, ((-v[0]) % p, (-v[1]) % p))
    lines = [(1, b) for b in range(p)] + [(0, 1)]
    lk = lambda v: (1, v[1] * pow(v[0], -1, p) % p) if v[0] % p else (0, 1)
    diff.append(exact_dim(p, rays, rk) - exact_dim(p, lines, lk))
show("A2 dim ker_Q(W^2 - 3W + I) on Rays(p) minus on P^1(F_p), p = 5, 7, 23, 31 (exact):", diff, diff == [4, 0, 0, 8])
show("B, C recomputable from the card:", "False; undefined on the card: L and R on (Z/N Z)^3, the rotation C there, the "
     "sectors H_0 and H_1 (so d_0, d_1), the six-move weave W_6, the bipartite orbit O_243^- and the mod-81 base "
     "polynomial (named, not written into the definitions or pinned to a file at a stated commit)", True)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
