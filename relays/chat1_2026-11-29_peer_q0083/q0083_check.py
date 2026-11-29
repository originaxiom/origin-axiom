#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0083 (fam3-v1-high-02, refiling Q0066): a second computation in other code.

Q0083 refiles Q0066 with its definitions written out. This seat's note on Q0066 checked two of its five parts on its
own readings; this script goes further on the refiled text: the step kernels' structure at k = 3, 4, 5, the rate law
on the card's own seeds, the mod-243 ceiling of the new modes, and the sector dimensions at mod 729. It imports
nothing of the producer's and reads no file of theirs (parts of this seat's Q0066 script are rewritten here).

THE DEFINITIONS USED. L(x, y, z) = (x, z, xz - y) and R(x, y, z) = (z, y, yz - x) mod 3^k (the producer's formulas, as
its refile of Q0064 writes them; this card names L and R without writing them out); C = R^-1 L, which is the rotation
(y, z, x). O_{3^k} = the <L^+-1, R^+-1>-orbit of (3, 3, 3) mod 3^k; G_k = <L, R> as permutations of O_{3^k};
K_k = ker(G_k -> G_(k-1)), through the reduction O_{3^k} -> O_{3^(k-1)}. The card does not define X; this seat reads
it as X = C L C^-1, (x, y, z) -> (y, yz - x, z), which with L and R makes the six moves closed under conjugation by C.
W_6 = L + R + X + L^-1 + R^-1 + X^-1 acting on functions. Seeds: mod 27 and 81, (3, 3, 3), M = 3 and 9; mod 125,
(0, 5, 5 r_5) with r_5 = 7 (7^2 = -1 mod 25), M = 5; mod 625, the same seed (the card gives none of its own; it lies on
the surface mod 625), M = 25; mod 343, (7, 14, 7 r_7) with r_7 the least solution of r^2 - 14 r + 5 = 0 mod 49, M = 7.
The objects there are the seeds' <L, R, C>-orbits. "Top non-trivial eigenvalue" is read as the largest below 6.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if all of:
  U1. |G_2| = 24 and |K_k| = 3^2, 3^2, 3^3 for k = 3, 4, 5, each K_k abelian of exponent 3, so the step F_3-ranks are
      2, 2, 3; and the card's seven ranks have prefix sums [2, 4, 7, 14, 21, 28, 40], so |G_9| = 24 * 3^40.
  U2. On each of the five seeds' orbits, every move keeps the orbit, W_6's top eigenvalue is 6, and its largest
      eigenvalue below 6 equals 2 sqrt(5 + 4 cos(pi/M)) within 1e-9.
  U3. On O_243, the largest eigenvalue of W_6 on the functions orthogonal to those pulled back from O_81 is
      5.67208641029 within 1e-9, and below 5.91904400495 = 2 sqrt(5 + 4 cos(pi/9)).
  U4. O_729 has 52 488 points, and C's sectors there have dimensions 17 498 (neutral) and 17 495 (each charged one).
  Any one failing is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
Information lines: the orbit sizes, the number of C-fixed points at mod 729, and the kernels' generators' orders.

PRIOR, by hand, before the run: U1 holds (a referee's scratch check on this seat's Q0066 note found K_3 to K_5
elementary abelian); U2 holds (this seat's Q0066 check found the law at M = 3, 5, 7, 9, 25 on other orbits over the
common point); U4 holds if C fixes exactly 3 points of O_729; no prior on U3.

NOT CHECKED HERE: the ranks d_6 to d_9 and the degree-2 fields at k = 9 (the card's Hensel-jet method is not rebuilt
here, and a full permutation-group computation at k = 6 does not fit this machine); the Clifford spans and the
character halving beyond the sector dimensions; the 2I leaves and chi_12; the quadrature on X_omega (the Dolbeault
norms, g_{4,+}, the overlap ratios and the collar bound); the card's controls.

    python3 relays/chat1_2026-11-29_peer_q0083/q0083_check.py            # the check; exits 0, prints the verdict
    python3 relays/chat1_2026-11-29_peer_q0083/q0083_check.py --control  # one input made wrong per part; exits 1
"""
import math
import random
import sys

import numpy as np
import scipy.sparse as sps
from scipy.sparse.linalg import eigsh
from sympy.combinatorics import Permutation, PermutationGroup

CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


def moves(N):
    """L, R, X and their inverses mod N, as maps on triples."""
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N)          # noqa: E731
    R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N)          # noqa: E731
    X = lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2])          # noqa: E731
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1])         # noqa: E731
    Ri = lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0])         # noqa: E731
    Xi = lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2])         # noqa: E731
    return {"L": L, "R": R, "X": X, "Li": Li, "Ri": Ri, "Xi": Xi}


def C_(v):
    return (v[1], v[2], v[0])


def orbit(start, fs):
    S, st = {start}, [start]
    while st:
        u = st.pop()
        for f in fs:
            w = f(u)
            if w not in S:
                S.add(w)
                st.append(w)
    return sorted(S)


# ---------------------------------------------------------------- U1: the step kernels
def level(k):
    N = 3 ** k
    mv = moves(N)
    pts = orbit((3 % N, 3 % N, 3 % N), [mv["L"], mv["R"], mv["Li"], mv["Ri"]])
    idx = {v: i for i, v in enumerate(pts)}
    gens = ["L", "L"] if CONTROL else ["L", "R"]                 # wrong on purpose in the control: R left out
    perms = [[idx[mv[g](v)] for v in pts] for g in gens]
    return N, pts, idx, perms


def kernel_check(k, rng):
    Nk, pts, idx, perms = level(k)
    Nl, lpts, lidx, lperms = level(k - 1)
    red = [lidx[tuple(c % Nl for c in v)] for v in pts]          # the reduction O_{3^k} -> O_{3^(k-1)}
    G = PermutationGroup([Permutation(p) for p in perms])
    H = PermutationGroup([Permutation(p) for p in lperms])
    target = G.order() // H.order()
    gens = []
    K = PermutationGroup([Permutation(list(range(len(pts))))])
    tries = 0
    while K.order() < target and tries < 400:
        tries += 1
        g = G.random_pr()
        arr = g.array_form
        # the image of g on O_{3^(k-1)}: v -> red(g(any lift of v))
        lift = {}
        for i, r in enumerate(red):
            lift.setdefault(r, i)
        img = [red[arr[lift[r]]] for r in range(len(lpts))]
        e = Permutation(img).order()
        h = g ** e
        if not h.is_Identity:
            gens.append(h)
            K = PermutationGroup(gens)
    abel = K.is_abelian
    exp3 = all((x ** 3).is_Identity for x in gens)
    kfixes = all(red[x.array_form[i]] == red[i] for x in gens for i in range(len(pts)))
    order = K.order()
    e3 = round(math.log(order, 3)) if order > 1 else 0
    print("  k = %d: |G_k| = %d, |G_(k-1)| = %d, |K_k| = %d (target %d), generators %d (orders %s), abelian %s, "
          "exponent 3 %s, acting fibrewise %s" % (k, G.order(), H.order(), order, target, len(gens),
                                                  sorted({x.order() for x in gens}), abel, exp3, kfixes), flush=True)
    ok = order == target and 3 ** e3 == order and abel and exp3 and kfixes
    return ok, e3, G.order(), H.order()


def u1():
    rng = random.Random(20261129)
    random.seed(20261129)
    try:                                                             # sympy's own random source, for repeatable runs
        from sympy.core.random import seed as sympy_seed
        sympy_seed(20261129)
    except ImportError:
        pass
    res = {k: kernel_check(k, rng) for k in (3, 4, 5)}
    g2 = res[3][3]
    d = [res[k][1] for k in (3, 4, 5)]
    ranks = [2, 2, 3, 7, 7, 7, 12]
    pref = [sum(ranks[:i + 1]) for i in range(7)]
    ok = g2 == 24 and all(res[k][0] for k in (3, 4, 5)) and d == [2, 2, 3] and pref == [2, 4, 7, 14, 21, 28, 40]
    say("U1 |G_2| = %d; K_3, K_4, K_5 elementary abelian of ranks %s; the card's prefix sums %s, |G_9| = 24 * 3^%d: %s"
        % (g2, d, pref, pref[-1], ok))
    return ok


# ---------------------------------------------------------------- U2 and U3: W_6
def w6_matrix(pts, mv):
    idx = {v: i for i, v in enumerate(pts)}
    rows, cols = [], []
    for v in pts:
        for g in ("L", "R", "X", "Li", "Ri", "Xi"):
            w = mv[g](v)
            if w not in idx:
                return None
            rows.append(idx[w])
            cols.append(idx[v])
    n = len(pts)
    return sps.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(n, n))


def top_two(W):
    n = W.shape[0]
    if n <= 3000:
        ev = np.linalg.eigvalsh(W.toarray())
    else:
        ev = eigsh(W, k=10, which="LA", tol=1e-13, return_eigenvectors=False,
                   v0=np.ones(n) / math.sqrt(n) + 1e-3 * np.cos(np.arange(n)))
    ev = np.sort(ev)[::-1]
    return float(ev[0]), float(max(e for e in ev if e < 6 - 1e-9))


def u2():
    r7 = min(r for r in range(49) if (r * r - 14 * r + 5) % 49 == 0)
    cases = [(27, (3, 3, 3), 3), (81, (3, 3, 3), 9), (125, (0, 5, 35), 5), (625, (0, 5, 35), 25),
             (343, (7, 14, 7 * r7), 7)]
    ok = True
    for N, seed, M in cases:
        mv = moves(N)
        on = (seed[0] ** 2 + seed[1] ** 2 + seed[2] ** 2 - seed[0] * seed[1] * seed[2]) % N == 0
        pts = orbit(seed, [mv["L"], mv["R"], C_])
        W = w6_matrix(pts, mv)
        if W is None:
            print("  mod %d: a move leaves the orbit" % N, flush=True)
            ok = False
            continue
        sym = abs(W - W.T).sum() == 0
        top, below = top_two(W)
        Mx = M + 1 if CONTROL else M                              # wrong on purpose in the control: M + 1 for M
        law = 2 * math.sqrt(5 + 4 * math.cos(math.pi / Mx))
        good = on and sym and abs(top - 6) < 1e-9 and abs(below - law) < 1e-9
        ok = ok and good
        print("  mod %d: seed %s on the surface %s, orbit %d points, symmetric %s, top %.11f, below 6 %.11f, law at "
              "M = %d %.11f: %s" % (N, seed, on, len(pts), sym, top, below, M, law, good), flush=True)
    say("U2 on the five seeds' orbits the largest eigenvalue below 6 is 2 sqrt(5 + 4 cos(pi/M)), M = 3, 9, 5, 25, 7: %s"
        % ok)
    return ok


def u3():
    N, Nl = 243, (27 if CONTROL else 81)                           # wrong on purpose in the control: O_27 for O_81
    mv = moves(N)
    pts = orbit((3, 3, 3), [mv["L"], mv["R"], mv["Li"], mv["Ri"]])
    W = w6_matrix(pts, mv)
    fib = {}
    for i, v in enumerate(pts):
        fib.setdefault(tuple(c % Nl for c in v), []).append(i)
    cols = []
    for members in fib.values():
        m = len(members)
        for j in range(1, m):                                       # Helmert contrasts within the fibre
            c = np.zeros(len(pts))
            c[members[:j]] = 1.0
            c[members[j]] = -j
            cols.append(c / math.sqrt(j * j + j))
    B = np.array(cols).T
    A = B.T @ (W @ B)
    ev = np.linalg.eigvalsh((A + A.T) / 2)
    top = float(ev.max())
    ref = 2 * math.sqrt(5 + 4 * math.cos(math.pi / 9))
    ok = len(pts) == 5832 and abs(top - 5.67208641029) < 1e-9 and top < ref and abs(ref - 5.91904400495) < 1e-9
    print("  mod 243: %d points, %d fibres over mod %d, new modes %d, their top %.11f; 2 sqrt(5 + 4 cos(pi/9)) = %.11f"
          % (len(pts), len(fib), Nl, B.shape[1], top, ref), flush=True)
    say("U3 the new modes at mod 243 top at 5.67208641029, below 5.91904400495: %s" % ok)
    return ok


# ---------------------------------------------------------------- U4: C's sectors at mod 729
def u4():
    N = 729
    mv = moves(N)
    pts = orbit((3, 3, 3), [mv["L"], mv["R"], mv["Li"], mv["Ri"]])
    S = set(pts)
    cmap = mv["L"] if CONTROL else C_                              # wrong on purpose in the control: L for C
    keeps = all(cmap(v) in S for v in pts)
    fixed = sum(1 for v in pts if cmap(v) == v)
    n = len(pts)
    # C^3 = 1 on points, so C-orbits have size 1 or 3; neutral = number of C-orbits, each charged = (n - fixed)/3
    d_neu, d_chg = (n + 2 * fixed) // 3, (n - fixed) // 3
    c3 = all(C_(C_(C_(v))) == v for v in pts)
    ok = n == 52488 and keeps and c3 and (d_neu, d_chg) == (17498, 17495)
    print("  mod 729: %d points; C keeps the orbit %s, C^3 = 1 %s; C-fixed points %d; sectors %d, %d"
          % (n, keeps, c3, fixed, d_neu, d_chg), flush=True)
    say("U4 at mod 729 the sectors have dimensions 17 498 and 17 495: %s" % ok)
    return ok


def main():
    r = {"U1": u1(), "U2": u2(), "U3": u3(), "U4": u4()}
    if CONTROL:
        caught = not any(r.values())
        print("CONTROL: the checks %s the errors made on purpose (U1-U4 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (U1-U4): %s; failing: %s"
        % (all(r.values()), [k for k, v in r.items() if not v]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
