#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0092 (fam3-v1-high-01): a second computation in other code, by other means.

The card's definitions line is visible in this seat's copy; its effect line is partly masked. This script checks four
of its claims: the SL(2, Z) algebra and the picks, the register law on Weil(N, r), the bundle law on
O_{3^k} (x) Weil(N, r), and the mod-243 structure A_243, K_27. It imports nothing of the producer's and reads no file
of theirs. Weil matrices are in floating point (numpy); the point maps and groups are exact.

THE DEFINITIONS USED (the card's definitions line). L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]], S = [[0, 1], [-1, 0]],
C = S^-1 L^-1, P = [[0, 1], [1, 0]], sigma = L P, g = L^-1 R^2. A tick T in {L R, (L R)^-1, R L} picks K in
{C, C^-1} with tr(T K) = -1 and sgn((T K)_21) = sgn(K_21). Weil(N, r): z = e^(2 pi i/N), h = (N + 1)/2,
G = sum_b z^(-r h b^2), rho(L) = diag(z^(r h j^2)), rho(S)_ac = z^(r a c)/G, rho(R) = rho(S) rho(L)^dag rho(S)^dag,
C_3 = rho(S)^dag rho(L)^dag = rho(C); rho(T) is the product of rho(L), rho(R) and inverses as T is of L, R.
Pi_q(K) = (I + w^-q K + w^-2q K^2)/3, d_q = tr Pi_q, X = d_1 - d_2, Y(T) = Im tr(T (Pi_1 + Pi_2)), w = e^(2 pi i/3).
Points: O_{3^k} = <p_L, p_R>-orbit of (3, 3, 3) mod 3^k, p_L(x, y, z) = (x, z, xz - y), p_R(x, y, z) = (z, y, yz - x);
a product of matrices maps to the composition of point maps in the same order, the right one acting first, so
p_C = p_L o p_R^-1, p_{L R} = p_L o p_R, and so on. On the bundle, K_tot = p_K (x) K_fiber and T_tot = p_T (x) T_fiber,
and every trace factors as tr(p (x) A) = |Fix(p)| tr(A). A_243 = ker(G_5 -> G_3), the elements of
G_5 = <p_L, p_R> on O_243 that fix every point mod 27; K_27 = the group of the commutators [p_C, a], a in A_243.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if all of:
  V1. C has order 3 and trace -1; sigma = L P = P R and sigma^2 = L R; g has order 4, g (L R) g^-1 = (L R)^-1 and
      g C g^-1 = [[-5, -3], [7, 4]]; the picks are L R -> C, (L R)^-1 -> C^-1, R L -> C^-1, each unique, with
      tr(T K^-1) = -2 for the unpicked one.
  V2. For every odd N from 3 to 45 and N = 63, 81, 243, and r = +1, -1: |G|^2 = N, C_3^3 = I, the d_q are integers,
      and for each of the three ticks with its picked K, sqrt(3) X Y(T) = -2 when 3 | N and 0 when 3 does not divide N,
      within 1e-8.
  V3. On O_{3^k}, k = 2..6: |O_9| = 8 and |O_{3^k}| = 8 * 3^(2k - 4) for k >= 3; F_k = |Fix(p_C)| is 2 at k = 2 and 3
      for k = 3..6; for each tick with its picked K, |Fix(p_T o p_K)| = F_k; and for N in {3, 9, 15, 27, 5, 7, 13, 25},
      r = +-1, the bundle's X = F_k X_reg and Y(T) = F_k Y_reg(T), so sqrt(3) X Y(T) is -8 at k = 2 and -18 at k = 3..6
      when 3 | N, and 0 when 3 does not divide N, within 1e-8.
  V4. On O_243: |A_243| = 243; K_27 has order 27 and is normal in G_5; it acts freely, with 216 orbits; the image of
      A_243 on those orbits is a group of order 3 central in the image of G_5; and with z_3 one of its generators,
      p_C o z_3^s and p_{L R} o p_C o z_3^s (s = 0, 1, 2) each fix 3 of the 216 orbits, so their traces on the deck
      sectors B_0, B_1, B_2 are 3, 0, 0.
  Any one failing is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
This seat's readings: the masked level set of the card's bundle runs is replaced by the set in V3, and its register
levels by the set in V2 (more levels than the card's 14); T_fiber = rho(T) for the same tick.

PRIOR, by hand, before the run: V1 holds (worked for L R and C by hand); F_6 = 3, since this seat's Q0083 check found
3 points of O_729 fixed by the rotation (y, z, x), which the card says p_C is conjugate to; no prior on V2 to V4.

NOT CHECKED HERE: the 216-dimensional renaming operators J_P_216, U_g_216 and r -> -r and the sign laws under them
(their stated identities, J^2 = I and J L J^-1 = R, hold by construction); the Householder scrambling; the card's
own level set and its counts of runs; the |Fix| of the unpicked K (masked); the mismatched control p_(y,z,x) (x) C_3
and the Weil(5), Weil(13) fibre-prime controls as the card frames them; the countercheck; the card's controls.

    python3 relays/chat1_2026-11-29_peer_q0092/q0092_check.py            # the check; exits 0, prints the verdict
    python3 relays/chat1_2026-11-29_peer_q0092/q0092_check.py --control  # one input made wrong per part; exits 1
"""
import cmath
import math
import random
import sys

import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup

CONTROL = "--control" in sys.argv
W = cmath.exp(2j * math.pi / 3)


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- V1: SL(2, Z)
def mm(A, B):
    return [[A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
            [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]]


def inv(A):
    d = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return [[A[1][1] * d, -A[0][1] * d], [-A[1][0] * d, A[0][0] * d]]


def tr(A):
    return A[0][0] + A[1][1]


def order(A):
    I, M = [[1, 0], [0, 1]], A
    for k in range(1, 13):
        if M == I:
            return k
        M = mm(M, A)
    return None


Lm, Rm, Sm, Pm = [[1, 1], [0, 1]], [[1, 0], [1, 1]], [[0, 1], [-1, 0]], [[0, 1], [1, 0]]
Cm = mm(inv(Sm), inv(Lm))
LR, RL = mm(Lm, Rm), mm(Rm, Lm)
TICKS = {"LR": LR, "(LR)^-1": inv(LR), "RL": RL}


def pick(T, C):
    hits = [(nm, K) for nm, K in (("C", C), ("C^-1", inv(C)))
            if tr(mm(T, K)) == -1 and (mm(T, K)[1][0] > 0) == (K[1][0] > 0)]
    return hits


def v1():
    C = inv(Cm) if CONTROL else Cm                             # wrong on purpose in the control: C^-1 for C
    sig = mm(Lm, Pm)
    g = mm(inv(Lm), mm(Rm, Rm))
    ok = order(C) == 3 and tr(C) == -1 and sig == mm(Pm, Rm) and mm(sig, sig) == LR and order(g) == 4
    ok = ok and mm(mm(g, LR), inv(g)) == inv(LR) and mm(mm(g, C), inv(g)) == [[-5, -3], [7, 4]]
    want = {"LR": "C", "(LR)^-1": "C^-1", "RL": "C^-1"}
    picks = {}
    for nm, T in TICKS.items():
        h = pick(T, C)
        picks[nm] = [x for x, _ in h]
        other = inv(h[0][1]) if len(h) == 1 else None
        ok = ok and len(h) == 1 and h[0][0] == want[nm] and other is not None and tr(mm(T, other)) == -2
    print("  C = %s, order %s; g = %s, order %s; picks %s" % (C, order(C), g, order(g), picks), flush=True)
    say("V1 the SL(2, Z) algebra and the three picks: %s" % ok)
    return ok


# ---------------------------------------------------------------- the register Weil(N, r)
def weil(N, r):
    z = cmath.exp(2j * math.pi / N)
    h = (N + 1) // 2
    j = np.arange(N)
    G = sum(z ** ((-r * h * b * b) % N) for b in range(N))
    rL = np.diag([z ** ((r * h * x * x) % N) for x in j])
    rS = np.array([[z ** ((r * a * c) % N) for c in j] for a in j]) / G
    rR = rS @ rL.conj().T @ rS.conj().T
    C3 = rS.conj().T @ rL.conj().T
    return G, rL, rS, rR, C3


def fiber_ops(N, r):
    G, rL, rS, rR, C3 = weil(N, r)
    T = {"LR": rL @ rR, "(LR)^-1": np.linalg.inv(rL @ rR), "RL": rR @ rL}
    K = {"C": C3, "C^-1": np.linalg.inv(C3)}
    return G, C3, T, K


def projs(K, sign=1):
    I = np.eye(K.shape[0])
    K2 = K @ K
    return {q: (I + W ** (-sign * q) * K + W ** (-2 * sign * q) * K2) / 3 for q in (1, 2)}


def reg_XY(T, K):
    Pi = projs(K, -1 if CONTROL else 1)                         # wrong on purpose in the control: w^+q for w^-q
    d = {q: np.trace(Pi[q]) for q in (1, 2)}
    X = d[1] - d[2]
    Y = np.trace(T @ (Pi[1] + Pi[2])).imag
    return d, X, Y


PICKED = {"LR": "C", "(LR)^-1": "C^-1", "RL": "C^-1"}


def v2():
    levels = list(range(3, 46, 2)) + [63, 81, 243]
    ok = True
    bad = []
    for N in levels:
        for r in (1, -1):
            G, C3, T, K = fiber_ops(N, r)
            gnorm = abs(abs(G) ** 2 - N) < 1e-8
            c3 = np.max(np.abs(np.linalg.matrix_power(C3, 3) - np.eye(N))) < 1e-8
            vals = []
            for t in TICKS:
                d, X, Y = reg_XY(T[t], K[PICKED[t]])
                integ = all(abs(v.imag) < 1e-8 and abs(v.real - round(v.real)) < 1e-8 for v in d.values())
                law = -2 if N % 3 == 0 else 0
                p = math.sqrt(3) * X.real * Y
                vals.append(round(p, 9))
                good = gnorm and c3 and integ and abs(p - law) < 1e-8
                ok = ok and good
                if not good:
                    bad.append((N, r, t))
            if N in (3, 5, 9, 27, 243):
                print("  N = %d, r = %+d: |G|^2 = N %s, C_3^3 = I %s, sqrt3 X Y over the ticks %s"
                      % (N, r, gnorm, c3, vals), flush=True)
    print("  register runs: %d levels x 2 signs x 3 ticks; failing %s" % (len(levels), bad[:6]), flush=True)
    say("V2 sqrt(3) X Y(T) = -2 when 3 | N and 0 otherwise, on %d levels, both signs, all ticks: %s"
        % (len(levels), ok))
    return ok


# ---------------------------------------------------------------- the base O_{3^k}
def maps(M):
    pL = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % M)        # noqa: E731
    pR = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % M)        # noqa: E731
    pLi = lambda v: (v[0], (v[0] * v[1] - v[2]) % M, v[1])       # noqa: E731
    pRi = lambda v: ((v[0] * v[1] - v[2]) % M, v[1], v[0])       # noqa: E731
    return pL, pR, pLi, pRi


def comp(*fs):
    """comp(f, g)(v) = f(g(v)): the right one acts first."""
    def h(v):
        for f in reversed(fs):
            v = f(v)
        return v
    return h


def base(k):
    M = 3 ** k
    pL, pR, pLi, pRi = maps(M)
    S, st = {(3 % M, 3 % M, 3 % M)}, [(3 % M, 3 % M, 3 % M)]
    while st:
        u = st.pop()
        for f in (pL, pR, pLi, pRi):
            w = f(u)
            if w not in S:
                S.add(w)
                st.append(w)
    pts = sorted(S)
    pC = comp(pL, pRi)
    if CONTROL:
        pC = lambda v: v                                         # noqa: E731  wrong on purpose: p_C read as 1
    pCi = comp(pR, pLi)
    pT = {"LR": comp(pL, pR), "(LR)^-1": comp(pRi, pLi), "RL": comp(pR, pL)}
    pK = {"C": pC, "C^-1": pCi}
    return M, pts, pT, pK


def fix(f, pts):
    return sum(1 for v in pts if f(v) == v)


def base_counts(pts, pT, pK):
    """|Fix| of p_K^a and of p_T o p_K^a, a = 0, 1, 2 (a = 0: all points, and p_T alone)."""
    return {"K": [len(pts), fix(pK, pts), fix(comp(pK, pK), pts)],
            "TK": [fix(pT, pts), fix(comp(pT, pK), pts), fix(comp(pT, pK, pK), pts)]}


def bundle_XY(bc, Tf, Kf):
    """X and Y(T) of p_K (x) K_f and p_T (x) T_f, through tr(p (x) A) = |Fix(p)| tr(A)."""
    K2 = Kf @ Kf
    trK = {0: bc["K"][0] * Kf.shape[0], 1: bc["K"][1] * np.trace(Kf), 2: bc["K"][2] * np.trace(K2)}
    d = {q: sum(W ** (-q * a) * trK[a] for a in range(3)) / 3 for q in (1, 2)}
    X = d[1] - d[2]
    TK = {0: bc["TK"][0] * np.trace(Tf), 1: bc["TK"][1] * np.trace(Tf @ Kf), 2: bc["TK"][2] * np.trace(Tf @ K2)}
    Y = sum((W ** (-a) + W ** (-2 * a)) * TK[a] for a in range(3)).imag / 3
    return X.real, Y


def v3():
    Ns = [3, 9, 15, 27, 5, 7, 13, 25]
    fibre = {(N, r): fiber_ops(N, r) for N in Ns for r in (1, -1)}
    ok = True
    for k in range(2, 7):
        M, pts, pT, pK = base(k)
        size_ok = len(pts) == (8 if k == 2 else 8 * 3 ** (2 * k - 4))
        F = fix(pK["C"], pts)
        F_ok = F == (2 if k == 2 else 3)
        fixes = {t: fix(comp(pT[t], pK[PICKED[t]]), pts) for t in TICKS}
        unp = {t: fix(comp(pT[t], pK["C" if PICKED[t] == "C^-1" else "C^-1"]), pts) for t in TICKS}
        fx_ok = all(v == F for v in fixes.values())
        prods, lin = [], True
        bcs = {t: base_counts(pts, pT[t], pK[PICKED[t]]) for t in TICKS}
        for (N, r), (G, C3, T, K) in fibre.items():
            for t in TICKS:
                Kf = K[PICKED[t]]
                Xb, Yb = bundle_XY(bcs[t], T[t], Kf)
                d, Xr, Yr = reg_XY(T[t], Kf)
                lin = lin and abs(Xb - F * Xr.real) < 1e-8 and abs(Yb - F * Yr) < 1e-8
                law = (-8 if k == 2 else -18) if N % 3 == 0 else 0
                p = math.sqrt(3) * Xb * Yb
                prods.append(round(p, 8))
                ok = ok and abs(p - law) < 1e-8
        ok = ok and size_ok and F_ok and fx_ok and lin
        print("  k = %d: |O| = %d (%s), F_k = %d, |Fix(p_T o p_K)| %s, unpicked %s; X, Y carry F_k %s; sqrt3 X Y "
              "values %s" % (k, len(pts), size_ok, F, fixes, unp, lin, sorted(set(prods))), flush=True)
    say("V3 F_k = 2, 3, 3, 3, 3 and sqrt(3) X Y = -8 at k = 2, -18 at k = 3..6 when 3 | N, 0 otherwise: %s" % ok)
    return ok


# ---------------------------------------------------------------- V4: A_243 and K_27 on O_243
def v4():
    M, pts, pT, pK = base(5)
    idx = {v: i for i, v in enumerate(pts)}
    pL, pR, pLi, pRi = maps(M)
    perm = lambda f: [idx[f(v)] for v in pts]                     # noqa: E731
    PL, PR = Permutation(perm(pL)), Permutation(perm(pR))
    G5 = PermutationGroup([PL, PR])
    low = 81 if CONTROL else 27                                    # wrong on purpose in the control: mod 81 for 27
    lowtw = base(4 if CONTROL else 3)
    lidx = {v: i for i, v in enumerate(lowtw[1])}
    lpL, lpR, _, _ = maps(lowtw[0])
    Glow = PermutationGroup([Permutation([lidx[f(v)] for v in lowtw[1]]) for f in (lpL, lpR)])
    target = G5.order() // Glow.order()
    red = [tuple(c % low for c in v) for v in pts]
    blocks = {}
    for i, b in enumerate(red):
        blocks.setdefault(b, []).append(i)
    random.seed(20261129)
    try:
        from sympy.core.random import seed as sympy_seed
        sympy_seed(20261129)
    except ImportError:
        pass
    # A = elements of G_5 fixing every block; generated by powers g^e, e the order of g's image on the blocks
    bl_index = {b: n for n, b in enumerate(blocks)}
    rep = [members[0] for members in blocks.values()]
    gens, A = [], PermutationGroup([Permutation(list(range(len(pts))))])
    for _ in range(300):
        g = G5.random_pr()
        arr = g.array_form
        img = [bl_index[red[arr[i]]] for i in rep]
        e = Permutation(img).order()
        h = g ** e
        if not h.is_Identity and not A.contains(h):
            gens.append(h)
            A = PermutationGroup(gens)
        if A.order() == target:
            break
    elems = list(A.generate())
    pc = Permutation(perm(pK["C"]))
    comms = [pc * a * ~pc * ~a for a in elems]
    K = PermutationGroup(comms)
    plrc = Permutation(perm(comp(pT["LR"], pK["C"])))
    K2 = PermutationGroup([plrc * a * ~plrc * ~a for a in elems])
    normal = K.is_normal(G5)
    same = K.order() == K2.order() and all(K.contains(x) for x in K2.generators)
    orbits = K.orbits()
    free = all(len(o) == K.order() for o in orbits)
    oid = {}
    for n, o in enumerate(orbits):
        for i in o:
            oid[i] = n
    def induced(p):
        arr = p.array_form
        return Permutation([oid[arr[next(iter(o))]] for o in orbits])
    Aimg = PermutationGroup([induced(a) for a in A.generators])
    Gimg = [induced(PL), induced(PR)]
    central = all(x * y == y * x for x in Aimg.generators for y in Gimg)
    z3 = next((x for x in Aimg.generators if not x.is_Identity), None)
    counts = {}
    for name, p in (("p_C", pc), ("p_LR o p_C", plrc)):
        ip = induced(p)
        fx = [sum(1 for i, j in enumerate((ip * z3 ** s).array_form) if i == j) for s in range(3)] if z3 else []
        trB = [round((sum(W ** (-q * s) * fx[s] for s in range(3)) / 3).real, 9) for q in range(3)] if fx else []
        counts[name] = (fx, trB)
    ok = A.order() == 243 and K.order() == 27 and normal and same and free and len(orbits) == 216 and \
        Aimg.order() == 3 and central and all(v == ([3, 3, 3], [3.0, 0.0, 0.0]) for v in counts.values())
    print("  |G_5| = %d, |A| = %d, |K_27| = %d, normal %s, the same from p_LR o p_C %s, free %s, orbits %d, image of A "
          "of order %d, central %s; fixed counts and deck traces %s"
          % (G5.order(), A.order(), K.order(), normal, same, free, len(orbits), Aimg.order(), central, counts),
          flush=True)
    say("V4 |A_243| = 243, K_27 normal of order 27 with 216 free orbits, central Z_3, traces 3, 0, 0: %s" % ok)
    return ok


def main():
    r = {"V1": v1(), "V2": v2(), "V3": v3(), "V4": v4()}
    if CONTROL:
        caught = not any(r.values())
        print("CONTROL: the checks %s the errors made on purpose (V1-V4 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (V1-V4): %s; failing: %s"
        % (all(r.values()), [k for k, v in r.items() if not v]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
