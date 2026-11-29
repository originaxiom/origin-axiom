#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0111 (fam3-v1-high-03; it refiles Q0073): a second computation in other
code, by other means. It imports nothing of the producer's and reads no file of theirs.

    python3 relays/chat1_2026-11-29_peer_q0111/q0111_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-11-29_peer_q0111/q0111_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-11-29_peer_q0111/q0111_check.py --plant U3   # one plant alone (U1-U7); exits 1 if caught

WHAT THIS SEAT KNEW BEFORE. Its check of Q0073 (relays/chat1_2026-11-29_peer_q0073/, PEER_Q0073 fault) found that
Q0073's K_p and X as written did not give its numbers; post hoc there, with X = C L C^-1, K' = C K and r from 0,
B_1 gave [3, 0, 18, 0, 162, 0, 1458], B_{1,1} and B_{1,2} the card's vectors, the duality held, and B_{0,1} had
Delta_4 = 36 with unmatched spectra x^2 (x^2 - 6) and (x^2 - 3)^2. It knew |G_k| from its check of Q0066. It has
never computed the theta series, the Gram matrices, or any Jarlskog value.

THE DEFINITIONS USED: the refiled card's, as this seat's masked copy shows them. Products act right to left
((g2 g1)(v) = g2(g1(v))). C(x, y, z) = (y, z, x), sigma(x, y, z) = (y, x, xy - z) on triples mod 3^k; O = the orbit of
omega = (3, 3, 3); G_k = <C, sigma> as permutations of O. L = sigma C^-1, R = sigma C, X = C sigma C,
W_6 = L + R + L^-1 + R^-1 + X + X^-1. K_p = the element of G_5 with K_p(3, 3, 3) = (3, 3, 3) and
K_p(3, 3, 6) = (165, 84, 6) mod 243, found by a search over the pair's orbit. B_j = Ind_<C>^G_k(psi_j),
psi_j(C^a) = w^(j a), at mod 27 and 81; B_{j,m} = Ind_H_5^G_5(psi_{j,m}), psi_{j,m}(C^a K_p^b) = w^(j a + m b), at
mod 243; g e_v = psi(t_g(v)^-1 g t_v) e_g(v); w = e^(2 pi i/3). Sector q: C's eigenvalue w^q.
Delta_r = Tr_{q=1}(W_6^r) - Tr_{q=2}(W_6^r) for r = 0, ..., 6 (seven terms, as the card's vectors have; the card's
range is masked here), exact in Z[w]. The Weil factors on C[Z/3] as in the card: rho_{3,2}: T = diag(1, w^2, w^2),
S_ab = (i/sqrt 3) w^(-ab); rho_{3,1}: T = diag(1, w, w), S_ab = (-i/sqrt 3) w^(ab); P_flip read as e_a -> e_-a (its
matrix is masked here); T_3 read as e_a -> e_(a+1) (its shift is masked here). Theta_r(tau) = sum over (m, n) in Z^2
of exp(2 pi i tau Q(m + r g_0/15, n + r g_1/15)), (g_0, g_1) = (2c, -b), for L_15 (a, b, c) = (1, 1, 4) and L'_15
(2, 1, 2); M_{a3, a5} = Theta_{(10 a3 + 6 a5) mod 15}; H(L) = M M^H. D_ch = (i/sqrt 3)(T_3 - T_3^-1);
K_spin = I + kappa D_ch, H_u = K_spin H(L_15) K_spin; U_spin = exp(i kappa D_ch), H_u = U_spin H(L_15) U_spin^H;
H_d = H(L'_15); K_even = I + (T_3 + T_3^-1)/3. J = -Im det([H_u, H_d]) / (2 Delta_u Delta_d), Delta_f the product
over i < j of (e_j - e_i), eigenvalues ascending: the constant 2 is this seat's reading (the standard normalisation
det[H_u, H_d] = 2 i J Delta_u Delta_d); the card's constant is masked here. kappa = 1/3.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if U1 to U7
all hold:
  U1. |O| = 72, 648, 5 832 and |G_k| = 216, 1 944, 52 488; the pair ((3,3,3), (3,3,6)) has an orbit of |G_k| pairs
      (the two-point action is faithful) at each level; the stabiliser of omega has order 3, 3, 9, and is <C> at
      mod 27 and 81.
  U2. At mod 243 an element K_p with the stated two-point action exists (unique by U1); K_p^2(3, 3, 6) = (84, 165, 6);
      K_p^3 = 1; C K_p = K_p C; <C, K_p> is the stabiliser of omega, of order 9.
  U3. X = C R and X^-1 = C^-1 L as permutations; the six moves are, as a multiset of permutations, the six
      C^a (sigma C) C^-a and C^a (C^-1 sigma) C^-a, a = 0, 1, 2; on every bundle built, sigma^2 = 1 and C^3 = 1 as
      operators and W_6 is Hermitian; on every bundle whose spectra are taken, W_6 commutes with C.
  U4. At mod 27 and at mod 81: Delta(B_0) = 0, Delta(B_1) = [3, 0, 18, 0, 162, 0, 1458] (the moments of {-3, 0, 3}),
      Delta(B_2) = -Delta(B_1); Delta(B_{1,0}) at mod 243 is the same; and on B_1 at mod 27 and 81 the eigenvalues
      of W_6 on sector q = 1 left unmatched against sector q = 2 are {-3, 0, 3}, with none left on q = 2.
  U5. At mod 243: Delta(B_{1,1}) = [3, 0, 18, 0, 90, 0, 486], Delta(B_{1,2}) = [3, 0, 18, 0, 126, 0, 810];
      Delta(B_{-j,-m}) = -Delta(B_{j,m}) for all nine; Delta(B_{0,1}) = s [0, 0, 0, 0, 36, 0, 324] for s = +1 or -1,
      so kappa_ch = Delta_4 / (72 + 36) = s/3; and B_{0,1}'s eigenvalues left unmatched between its sectors 1 and 2
      are the roots of x^2 (x^2 - 6) on one side and of (x^2 - 3)^2 on the other, within 1e-8.
  U6. For rho_{3,2} and rho_{3,1}: S^2 = (S T)^3 = -P_flip, exact; S^2 = -I on H_3^+ = span{e_0, (e_1 + e_2)/sqrt 2}
      and +1 on H_3^-; D_ch is Hermitian with eigenvalues -1, 0, 1, anticommutes with P_flip, and equals F^H diag(d) F
      for d a permutation of (0, 1, -1), F_{q,a} = w^(-q a)/sqrt 3; K_even commutes with P_flip. With U3's
      sigma^2 = 1, -1 = S^2 acts as +1 on every bundle and as -1 on H_3^+, so Hom(H_3^+, B_j) = 0 (an argument).
  U7. At 50 digits, at tau = 1/5 + 3i/2 with kappa = 1/3: J = +0.007462751934 within 5e-13 for K_spin and
      J = +0.002567502350 within 5e-13 for U_spin; for both bridges J(-conj tau) = -J(tau) and J(tau, -kappa) =
      J(tau, kappa) within 1e-30; |J| < 1e-30 at kappa = 0, with K_even in place of K_spin, and at tau = 3i/2 for both
      bridges; J unchanged within 1e-30 when H_u and H_d are conjugated by the same unitary, for three fixed unitaries.
  A failure is a fault in the card as this seat reads it, or in this seat's reading; the note says which. If U7's two
  values fail by one common factor, that is reported as the masked constant, not as a fault.
Information lines, outside the verdict: every Delta vector; the sector dimensions and unmatched spectra printed;
B_0's spectra; the K_p word R^27 L^2 R^3 L^2 R^4 that card Q0116 states, compared with U2's K_p; the J values at the
extra points; d in U6.

PRIOR, by hand, before the run: U1 to U6 hold (U4 and U5 as found post hoc on Q0073, if this K_p is that K' or its
inverse; if it is the other one, B_{1,1} and B_{1,2} swap and U5 fails); U7 unknown.

NOT CHECKED HERE: the masked parts (the Hom dimensions for H_3^-, their GF(1009) and GF(1033) ranks, the masked
vectors and spectra, B_0's doubled sector and neutral excess); the Haar measure itself; that every S^2-preserving
contraction forces J = 0 (only K_even is tried); the card's 45-digit claims beyond 50-digit agreement; its controls.
"""
import cmath
import math
import random
import sys
from fractions import Fraction

import mpmath as mp
import numpy as np
import scipy.sparse as sps
import sympy as sp

PLANTS = {"U1", "U2", "U3", "U4", "U5", "U6", "U7"}
if "--control" in sys.argv:
    PLANT = set(PLANTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
else:
    PLANT = set()
W3 = cmath.exp(2j * math.pi / 3)


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- the maps; a sequence lists maps in acting order
def C_(v, M):
    return (v[1], v[2], v[0])


def Ci_(v, M):
    return (v[2], v[0], v[1])


def s_(v, M):
    return (v[1], v[0], (v[0] * v[1] - v[2]) % M)


BASIC = {"C": C_, "Ci": Ci_, "s": s_}
INV = {"C": "Ci", "Ci": "C", "s": "s"}


def inv(sq):
    return [INV[x] for x in reversed(sq)]


L_ = ["Ci", "s"]                     # L = sigma C^-1: C^-1 acts first
R_ = ["C", "s"]                      # R = sigma C
X_ = ["C", "s", "C"]                 # X = C sigma C
if "U3" in PLANT:
    X_ = ["C", "s", "Ci"]            # wrong on purpose (U3): X = C^-1 sigma C
MOVES = {"L": L_, "Li": inv(L_), "R": R_, "Ri": inv(R_), "X": X_, "Xi": inv(X_)}


def act(sq, v, M):
    for x in sq:
        v = BASIC[x](v, M)
    return v


def tower(k, start=(3, 3, 3)):
    M = 3 ** k
    start = tuple(x % M for x in start)
    pts, idx, par, via = [start], {start: 0}, [-1], [None]
    i = 0
    while i < len(pts):
        for g in ("C", "Ci", "s"):
            w = BASIC[g](pts[i], M)
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
                par.append(i)
                via.append(g)
        i += 1
    return M, pts, idx, par, via


def perm_of(sq, tw):
    M, pts, idx = tw[0], tw[1], tw[2]
    return tuple(idx[act(sq, v, M)] for v in pts)


def pair_orbit(k, second):
    """BFS over the orbit of the pair (omega, second) under C, C^-1, sigma: {pair: the word reaching it}."""
    M = 3 ** k
    start = ((3, 3, 3), tuple(x % M for x in second))
    seen = {start: []}
    frontier = [start]
    while frontier:
        nxt = []
        for p in frontier:
            for g in ("C", "Ci", "s"):
                q = (BASIC[g](p[0], M), BASIC[g](p[1], M))
                if q not in seen:
                    seen[q] = seen[p] + [g]
                    nxt.append(q)
        frontier = nxt
    return seen


def group_order(tw):
    """|<C, sigma>| by closing the permutation group under the generators (small enough here)."""
    from sympy.combinatorics import Permutation, PermutationGroup
    return PermutationGroup([Permutation(list(perm_of(["C"], tw))), Permutation(list(perm_of(["s"], tw)))]).order()


# ---------------------------------------------------------------- the induced bundles as monomial operators
class Bundles:
    """sections over one orbit; each operator as (target index, element of H) per point."""

    def __init__(self, tw, H):
        self.tw, self.H = tw, H                            # H: list of ((a, b), seq) for the stabiliser's elements
        M, pts = tw[0], tw[1]
        base = None
        for v in pts:
            if len({act(sq, v, M) for _, sq in H}) == len(H):
                base = v
                break
        assert base is not None, "no point with a free H-action"
        self.T = []
        for _, sq in H:
            row = [None] * len(pts)
            row[0] = act(sq, base, M)
            for p in range(1, len(pts)):
                row[p] = BASIC[tw[4][p]](row[tw[3][p]], M)
            self.T.append(row)
        self.lookup = [dict() for _ in pts]
        for i in range(len(H)):
            for p, y in enumerate(self.T[i]):
                self.lookup[p][y] = i
        self.e0 = [lab for lab, _ in H].index((0, 0))

    def op(self, sq):
        M, pts, idx = self.tw[0], self.tw[1], self.tw[2]
        tgt, hix = np.zeros(len(pts), dtype=np.int64), np.zeros(len(pts), dtype=np.int64)
        for p, v in enumerate(pts):
            q = idx[act(sq, v, M)]
            y = act(sq, self.T[self.e0][p], M)
            tgt[p], hix[p] = q, self.lookup[q][y]
        return tgt, hix


def phases(hix, H, j, m):
    lab = np.array([[a, b] for (a, b), _ in H])
    return (j * lab[hix, 0] + m * lab[hix, 1]) % 3


def checks_ops(ops, ph):
    (ts, es), (tc, ec) = (ops["s"][0], ph["s"]), (ops["C"][0], ph["C"])     # run 1 lacked the [0]: it crashed
    n = len(ts)
    p = np.arange(n)
    s2 = np.all(ts[ts] == p) and np.all((es + es[ts]) % 3 == 0)
    c3 = np.all(tc[tc[tc]] == p) and np.all((ec + ec[tc] + ec[tc[tc]]) % 3 == 0)
    herm = True
    for a, b in (("L", "Li"), ("R", "Ri"), ("X", "Xi")):
        (ta, ea), (tb, eb) = (ops[a][0], ph[a]), (ops[b][0], ph[b])
        herm = herm and np.all(tb[ta] == p) and np.all((eb[ta] + ea) % 3 == 0)
    return bool(s2), bool(c3), bool(herm)


def deltas(ops, ph, rmax=7, block=972):
    """exact Delta_r, r = 0..rmax-1, via Tr(C^a W^r) in Z[w] (three integer components)."""
    n = len(ops["C"][0])
    Wt = []
    for t in range(3):
        rows, cols = [], []
        for mv in MOVES:
            tg, e = ops[mv][0], ph[mv]
            mask = e == t
            rows.append(tg[mask])
            cols.append(np.nonzero(mask)[0])
        r, c = np.concatenate(rows), np.concatenate(cols)
        Wt.append(sps.csr_matrix((np.ones(len(r), dtype=np.int64), (r, c)), shape=(n, n)))
    tc, ec = ops["C"][0], ph["C"]
    pinv = np.empty(n, dtype=np.int64)
    pinv[tc] = np.arange(n)
    p1, s1 = pinv, ec[pinv]
    p2, s2 = pinv[pinv], (ec[pinv] + ec[pinv[pinv]]) % 3
    tr = {1: [np.zeros(3, dtype=np.int64) for _ in range(rmax)], 2: [np.zeros(3, dtype=np.int64) for _ in range(rmax)]}
    for b0 in range(0, n, block):
        b1 = min(n, b0 + block)
        cols = np.arange(b0, b1)
        V = [np.zeros((n, b1 - b0), dtype=np.int64) for _ in range(3)]
        V[0][cols, cols - b0] = 1
        for r in range(rmax):
            for a, (pp, ss) in ((1, (p1, s1)), (2, (p2, s2))):
                rowsel, sh = pp[cols], ss[cols]
                for c in range(3):
                    vals = V[c][rowsel, cols - b0]
                    for t in range(3):
                        tr[a][r][(c + t) % 3] += int(vals[sh == t].sum())
            V = [sum(Wt[t] @ V[(s - t) % 3] for t in range(3)) for s in range(3)]
    out = []
    for r in range(rmax):
        d = tr[2][r] - tr[1][r]
        x, y = int(d[0] - d[2]), int(d[1] - d[2])
        assert 2 * x - y == 0, "Delta not rational"
        out.append(Fraction(x - 2 * y, 3))
    return out


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def sector_spectra(ops, ph):
    n = len(ops["C"][0])
    Wm = sps.csr_matrix((n, n), dtype=complex)
    for mv in MOVES:
        tg, e = ops[mv][0], ph[mv]
        Wm = Wm + sps.csr_matrix((W3 ** e, (tg, np.arange(n))), shape=(n, n))
    tc, ec = ops["C"][0], ph["C"]
    Cm = sps.csr_matrix((W3 ** ec, (tc, np.arange(n))), shape=(n, n))
    comm = abs(Wm @ Cm - Cm @ Wm).max() < 1e-9
    seen, cyc = np.zeros(n, dtype=bool), []
    for p in range(n):
        if not seen[p]:
            c = [p]
            seen[p] = True
            while tc[c[-1]] != p:
                c.append(int(tc[c[-1]]))
                seen[c[-1]] = True
            cyc.append(c)
    spec = {}
    for q in range(3):
        cols = []
        for c in cyc:
            v, cur, phs = {}, c[0], 0
            for a in range(3):
                v[cur] = v.get(cur, 0) + W3 ** ((-q * a + phs) % 3)
                phs = (phs + ec[cur]) % 3
                cur = int(tc[cur])
            nrm = math.sqrt(sum(abs(z) ** 2 for z in v.values()))
            if nrm > 1e-9:
                cols.append({k: z / nrm for k, z in v.items()})
        r = [k for i, col in enumerate(cols) for k in col]
        c_ = [i for i, col in enumerate(cols) for k in col]
        d = [z for col in cols for z in col.values()]
        Q = sps.csr_matrix((d, (r, c_)), shape=(n, len(cols)))
        A = (Q.conj().T @ Wm @ Q).toarray()
        spec[q] = np.sort(np.linalg.eigvalsh((A + A.conj().T) / 2))
    spec["comm"] = bool(comm)
    return spec


def unmatched(a, b, tol=1e-8):
    i = j = 0
    la, lb = [], []
    while i < len(a) and j < len(b):
        if abs(a[i] - b[j]) < tol:
            i += 1
            j += 1
        elif a[i] < b[j]:
            la.append(a[i])
            i += 1
        else:
            lb.append(b[j])
            j += 1
    return la + list(a[i:]), lb + list(b[j:])


def same(xs, ys, tol=1e-8):
    return len(xs) == len(ys) and all(abs(x - y) < tol for x, y in zip(sorted(xs), sorted(ys)))


# ---------------------------------------------------------------- U1, U2: the tower and K_p
def tower_checks():
    towers = {k: tower(k) for k in (3, 4, 5)}
    second = (3, 3, 3) if "U1" in PLANT else (3, 3, 6)   # wrong on purpose (U1): the pair's second point
    orders, faithful, stab = [], [], []
    orbits = {}
    for k in (3, 4, 5):
        tw = towers[k]
        orders.append(group_order(tw))
        orbits[k] = pair_orbit(k, second)
        faithful.append(len(orbits[k]) == orders[-1])
        stab.append(orders[-1] // len(tw[1]))
        print("  mod %d: |O| = %d, |G| = %d, pair orbit %d, stabiliser order %d"
              % (tw[0], len(tw[1]), orders[-1], len(orbits[k]), stab[-1]), flush=True)
    sizes = [len(towers[k][1]) for k in (3, 4, 5)]
    c_stab = []
    for k in (3, 4):                                     # <C> fixes omega and has order 3 = the stabiliser's
        tw = towers[k]
        Cp = perm_of(["C"], tw)
        c_stab.append(Cp[0] == 0 and stab[k - 3] == 3)
    u1 = sizes == [72, 648, 5832] and orders == [216, 1944, 52488] and all(faithful) and stab == [3, 3, 9]
    u1 = u1 and all(c_stab)
    say("U1 |O| = %s, |G_k| = %s, two-point action faithful %s, stabiliser orders %s, <C> at mod 27 and 81 %s: %s"
        % (sizes, orders, faithful, stab, c_stab, u1))
    # U2
    tw5 = towers[5]
    target = (84, 165, 6) if "U2" in PLANT else (165, 84, 6)   # wrong on purpose (U2): the target point
    key = ((3, 3, 3), target)
    orb5 = pair_orbit(5, (3, 3, 6))
    Kseq = orb5.get(key)
    if Kseq is None:
        say("U2 no element of G_5 has the stated two-point action: False")
        return towers, None, False, u1
    Kp = perm_of(Kseq, tw5)
    Cp = perm_of(["C"], tw5)
    n = len(Kp)
    K2 = tuple(Kp[Kp[i]] for i in range(n))
    K3 = tuple(Kp[K2[i]] for i in range(n))
    idx = tw5[2]
    sq2 = act(Kseq + Kseq, (3, 3, 6), 243)
    comm = all(Kp[Cp[i]] == Cp[Kp[i]] for i in range(n))
    gen = {tuple(range(n))}
    frontier = [tuple(range(n))]
    while frontier:
        nxt = []
        for g in frontier:
            for h in (Cp, Kp):
                gh = tuple(h[g[i]] for i in range(n))
                if gh not in gen:
                    gen.add(gh)
                    nxt.append(gh)
        frontier = nxt
    fixes = all(g[0] == 0 for g in gen)
    u2 = Kp[0] == 0 and sq2 == (84, 165, 6) and K3 == tuple(range(n)) and comm and len(gen) == 9 and fixes
    u2 = u2 and stab[2] == 9
    print("  K_p: a word of %d basic maps; K_p(3,3,6) = %s, K_p^2(3,3,6) = %s" %
          (len(Kseq), act(Kseq, (3, 3, 6), 243), sq2), flush=True)
    say("U2 K_p exists, fixes omega %s, K_p^2(3,3,6) = %s, K_p^3 = 1 %s, C K_p = K_p C %s, |<C, K_p>| = %d (all fix "
        "omega %s): %s" % (Kp[0] == 0, sq2, K3 == tuple(range(n)), comm, len(gen), fixes, u2))
    # information: the word card Q0116 states for K_p
    w116 = R_ * 4 + L_ * 2 + R_ * 3 + L_ * 2 + R_ * 27      # R^27 L^2 R^3 L^2 R^4, right to left
    P116 = perm_of(w116, tw5)
    rel = "K_p" if P116 == Kp else ("K_p^2" if P116 == K2 else "neither K_p nor K_p^2")
    print("  (information) Q0116's word R^27 L^2 R^3 L^2 R^4 (right to left) gives %s; it maps (3,3,6) to %s"
          % (rel, act(w116, (3, 3, 6), 243)), flush=True)
    return towers, Kseq, bool(u2), u1


# ---------------------------------------------------------------- U3 to U5: the bundles
def bundle_checks(towers, Kseq):
    tw = {k: towers[k] for k in (3, 4, 5)}
    # U3, the moves as permutations
    u3 = True
    for k in (3, 4, 5):
        P = {nm: perm_of(sq, tw[k]) for nm, sq in MOVES.items()}
        Cs = perm_of(["C"], tw[k])
        cr = perm_of(R_ + ["C"], tw[k])                   # C R: R acts first
        cil = perm_of(L_ + ["Ci"], tw[k])                 # C^-1 L
        conj = []
        for a in range(3):
            conj.append(perm_of(["Ci"] * a + ["C", "s"] + ["C"] * a, tw[k]))
            conj.append(perm_of(["Ci"] * a + ["s", "Ci"] + ["C"] * a, tw[k]))
        ms = sorted(P.values()) == sorted(conj)
        u3 = u3 and P["X"] == cr and P["Xi"] == cil and ms
        print("  mod %d: X = C R %s, X^-1 = C^-1 L %s, moves = the C-conjugates of sigma C and C^-1 sigma %s"
              % (3 ** k, P["X"] == cr, P["Xi"] == cil, ms), flush=True)
    D, spec = {}, {}
    opchecks = True
    for k in (3, 4, 5):
        if k < 5:
            H = [((a, 0), ["C"] * a) for a in range(3)]
            labels = [(j, 0) for j in range(3)]
        else:
            H = [((a, b), Kseq * b + ["C"] * a) for b in range(3) for a in range(3)]
            labels = [(j, m) for j in range(3) for m in range(3)]
        bund = Bundles(tw[k], H)
        ops = {nm: bund.op(sq) for nm, sq in list(MOVES.items()) + [("C", ["C"]), ("s", ["s"])]}
        for j, m in labels:
            jj, mm = j, m
            if "U4" in PLANT and k < 5:
                jj = (2 * j) % 3                          # wrong on purpose (U4): psi_j(C) = w^(2j)
            if "U5" in PLANT and k == 5:
                jj, mm = m, j                             # wrong on purpose (U5): j and m swapped
            ph = {nm: phases(ops[nm][1], H, jj, mm) for nm in ops}
            s2, c3, herm = checks_ops(ops, ph)
            opchecks = opchecks and s2 and c3 and herm
            D[(k, j, m)] = deltas(ops, ph)
            line = "  mod %d B_%s: Delta %s; sigma^2 = 1 %s, C^3 = 1 %s, W_6 Hermitian %s" % (
                3 ** k, ("%d" % j) if k < 5 else ("{%d,%d}" % (j, m)), show(D[(k, j, m)]), s2, c3, herm)
            if k < 5 or (j, m) in ((0, 1), (1, 0)):
                sp_ = sector_spectra(ops, ph)
                u1_, u2_ = unmatched(sp_[1], sp_[2])
                spec[(k, j, m)] = (sp_, u1_, u2_)
                opchecks = opchecks and sp_["comm"]
                line += "; W_6 commutes with C %s; sector dimensions %d, %d, %d; unmatched q=1 %s, q=2 %s" % (
                    sp_["comm"], len(sp_[0]), len(sp_[1]), len(sp_[2]), [round(x, 6) for x in u1_],
                    [round(x, 6) for x in u2_])
                if j == 0 and m == 0:
                    a0, b0 = unmatched(sp_[0], sp_[1])
                    line += "; (information) q=0 against q=1: q=0 leaves %s, q=1 leaves %s" % (
                        [round(x, 6) for x in a0], [round(x, 6) for x in b0])
            print(line, flush=True)
    u3 = bool(u3 and opchecks)
    say("U3 X = C R, X^-1 = C^-1 L, the moves are the C-conjugates, sigma^2 = 1, C^3 = 1, W_6 Hermitian on every "
        "bundle and commuting with C where its spectra are taken: %s" % u3)
    z = [0] * 7
    b1 = [3, 0, 18, 0, 162, 0, 1458]
    u4 = all(D[(k, 0, 0)] == z for k in (3, 4)) and all(D[(k, 1, 0)] == b1 for k in (3, 4)) and D[(5, 1, 0)] == b1
    u4 = u4 and all(D[(k, 2, 0)] == [-x for x in D[(k, 1, 0)]] for k in (3, 4))
    for k in (3, 4):
        _, a1, a2 = spec[(k, 1, 0)]
        u4 = u4 and same(a1, [-3, 0, 3]) and a2 == []
    say("U4 Delta(B_0) = 0, Delta(B_1) = %s at mod 27 and 81 and B_{1,0} at 243, Delta(B_2) = -Delta(B_1), B_1's "
        "unmatched spectrum {-3, 0, 3} on q = 1: %s" % (show(b1), bool(u4)))
    v01 = D[(5, 0, 1)]
    sgn = [s for s in (1, -1) if v01 == [s * x for x in [0, 0, 0, 0, 36, 0, 324]]]
    u5 = D[(5, 1, 1)] == [3, 0, 18, 0, 90, 0, 486] and D[(5, 1, 2)] == [3, 0, 18, 0, 126, 0, 810]
    u5 = u5 and all(D[(5, (-j) % 3, (-m) % 3)] == [-x for x in D[(5, j, m)]] for j in range(3) for m in range(3))
    u5 = u5 and bool(sgn)
    kap = Fraction(v01[4], 72 + 36)
    _, a1, a2 = spec[(5, 0, 1)]
    Mp, Mm = [0.0, 0.0, math.sqrt(6), -math.sqrt(6)], [math.sqrt(3)] * 2 + [-math.sqrt(3)] * 2
    u5 = u5 and ((same(a1, Mp) and same(a2, Mm)) or (same(a1, Mm) and same(a2, Mp)))
    say("U5 Delta(B_{1,1}) = %s, Delta(B_{1,2}) = %s, duality on all nine, Delta(B_{0,1}) = %s, kappa_ch = %s, "
        "unmatched x^2(x^2 - 6) vs (x^2 - 3)^2: %s" % (show(D[(5, 1, 1)]), show(D[(5, 1, 2)]), show(v01), kap,
                                                      bool(u5)))
    return u3, bool(u4), bool(u5), kap


# ---------------------------------------------------------------- U6: the Weil factors, exact
def weil_checks():
    i, r3 = sp.I, sp.sqrt(3)
    w = sp.Rational(-1, 2) + r3 * i / 2

    def zero(Mx):
        return Mx.applyfunc(lambda e: sp.simplify(sp.expand(e))) == sp.zeros(*Mx.shape)

    P = sp.Matrix(3, 3, lambda a, b: 1 if (a + b) % 3 == 0 else 0)
    coef = 1 / r3 if "U6" in PLANT else i / r3           # wrong on purpose (U6): i left out
    reps = {"rho_{3,2}": (sp.diag(1, w ** 2, w ** 2), sp.Matrix(3, 3, lambda a, b: coef * w ** ((-a * b) % 3))),
            "rho_{3,1}": (sp.diag(1, w, w), sp.Matrix(3, 3, lambda a, b: -i / r3 * w ** ((a * b) % 3)))}
    hp = sp.Matrix([[1, 0], [0, 1 / sp.sqrt(2)], [0, 1 / sp.sqrt(2)]])
    hm = sp.Matrix([0, 1 / sp.sqrt(2), -1 / sp.sqrt(2)])
    ok = True
    for name, (T, S) in reps.items():
        a = zero(S * S + P)
        b = zero((S * T) ** 3 + P)
        c = zero(hp.H * S * S * hp + sp.eye(2))
        d = zero(hm.H * S * S * hm - sp.eye(1))
        print("  %s: S^2 = -P_flip %s, (S T)^3 = -P_flip %s, S^2 = -I on H_3^+ %s, S^2 = +1 on H_3^- %s"
              % (name, a, b, c, d), flush=True)
        ok = ok and a and b and c and d
    Z = sp.Matrix(3, 3, lambda a, b: 1 if a == (b + 1) % 3 else 0)
    Dm = (i / r3) * (Z - Z.inv())
    F = sp.Matrix(3, 3, lambda q, a: w ** ((-q * a) % 3) / r3)
    herm = zero(Dm - Dm.H)
    anti = zero(Dm * P + P * Dm)
    dg = None
    import itertools
    for perm in itertools.permutations((0, 1, -1)):
        if zero(F.H * sp.diag(*perm) * F - Dm):
            dg = perm
    Ke = sp.eye(3) + (Z + Z.inv()) / 3
    keven = zero(Ke * P - P * Ke)
    ev = sorted(np.linalg.eigvalsh(np.array(Dm.evalf(), dtype=complex)))
    spec = all(abs(x - y) < 1e-12 for x, y in zip(ev, [-1, 0, 1]))
    print("  D_ch Hermitian %s, eigenvalues %s, anticommutes with P_flip %s, = F^H diag(d) F with d = %s; K_even "
          "commutes with P_flip %s" % (herm, [round(x, 12) for x in ev], anti, dg, keven), flush=True)
    ok = ok and herm and spec and anti and dg is not None and keven
    say("U6 S^2 = (S T)^3 = -P_flip for both, S^2 = -I on H_3^+ and +1 on H_3^-, D_ch as stated, K_even even: %s"
        % ok)
    return ok


# ---------------------------------------------------------------- U7: theta series, Gram matrices, J
mp.mp.dps = 50
NSUM = 22


def theta(tau, a, b, c, r, sgn_b=-1):
    g0, g1 = mp.mpf(2 * c), mp.mpf(sgn_b * b)
    s0, s1 = r * g0 / 15, r * g1 / 15
    tot = mp.mpc(0)
    for m in range(-NSUM, NSUM + 1):
        x = m + s0
        for n in range(-NSUM, NSUM + 1):
            y = n + s1
            tot += mp.exp(2j * mp.pi * tau * (a * x * x + b * x * y + c * y * y))
    return tot


_GRAM = {}


def gram(tau, abc, sgn_b=-1):
    key = (mp.nstr(tau, 40), abc, sgn_b)
    if key in _GRAM:
        return _GRAM[key].copy()
    th = {r: theta(tau, *abc, r, sgn_b=sgn_b) for r in range(15)}
    Mx = mp.matrix(3, 5)
    for a3 in range(3):
        for a5 in range(5):
            Mx[a3, a5] = th[(10 * a3 + 6 * a5) % 15]
    _GRAM[key] = Mx * Mx.H
    return _GRAM[key].copy()


def herm_eigs(Hm):
    E, _ = mp.eighe(Hm)
    return sorted([mp.re(e) for e in E])


def jarlskog(Hu, Hd):
    Cm = Hu * Hd - Hd * Hu
    eu, ed = herm_eigs(Hu), herm_eigs(Hd)

    def dl(e):
        return (e[1] - e[0]) * (e[2] - e[0]) * (e[2] - e[1])
    return -mp.im(mp.det(Cm)) / (2 * dl(eu) * dl(ed))


def jarlskog_checks():
    sb = +1 if "U7" in PLANT else -1                     # wrong on purpose (U7): g = (2c, +b)
    T3 = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])    # e_a -> e_(a+1)
    T3i = T3.T
    I3 = mp.eye(3)
    Dc = (1j / mp.sqrt(3)) * (T3 - T3i)
    Ke = I3 + (T3 + T3i) / 3

    def expm_h(Dm, kap):
        E, Q = mp.eighe(Dm)
        return Q * mp.diag([mp.exp(1j * kap * e) for e in E]) * Q.H

    def J(tau, kap, bridge, op=None):
        Hl, Hp = gram(tau, (1, 1, 4), sb), gram(tau, (2, 1, 2), sb)
        if bridge == "K":
            K = op if op is not None else I3 + kap * Dc
            Hu = K * Hl * K
        else:
            U = expm_h(Dc, kap)
            Hu = U * Hl * U.H
        return jarlskog(Hu, Hp), Hu, Hp

    tg = mp.mpf(1) / 5 + mp.mpf(3) / 2 * 1j
    tm = -mp.mpf(1) / 5 + mp.mpf(3) / 2 * 1j
    ti = mp.mpf(3) / 2 * 1j
    k = mp.mpf(1) / 3
    jk, Hu, Hd = J(tg, k, "K")
    ju, Hu2, Hd2 = J(tg, k, "U")
    print("  J(K_spin) = %s, J(U_spin) = %s at tau = 1/5 + 3i/2, kappa = 1/3"
          % (mp.nstr(jk, 20), mp.nstr(ju, 20)), flush=True)
    tol = mp.mpf("1e-30")
    vals = abs(jk - mp.mpf("0.007462751934")) < mp.mpf("5e-13") and abs(ju - mp.mpf("0.002567502350")) < mp.mpf("5e-13")
    jkm, jum = J(tm, k, "K")[0], J(tm, k, "U")[0]
    mirror = abs(jkm + jk) < tol and abs(jum + ju) < tol
    jkn, jun = J(tg, -k, "K")[0], J(tg, -k, "U")[0]
    even = abs(jkn - jk) < tol and abs(jun - ju) < tol
    j0 = J(tg, 0, "K")[0]
    je = J(tg, 0, "K", op=Ke)[0]
    jik, jiu = J(ti, k, "K")[0], J(ti, k, "U")[0]
    locks = all(abs(x) < tol for x in (j0, je, jik, jiu))
    print("  mirror: %s, %s; -kappa: %s, %s; kappa = 0: %s; K_even: %s; tau = 3i/2: %s, %s" % tuple(
        mp.nstr(x, 8) for x in (jkm, jum, jkn, jun, j0, je, jik, jiu)), flush=True)
    rnd = random.Random(20261129)
    inv_ok = True
    for t in range(3):
        A = mp.matrix(3, 3)
        for a in range(3):
            for b in range(3):
                A[a, b] = mp.mpc(rnd.gauss(0, 1), rnd.gauss(0, 1))
        Q, _ = mp.qr(A)
        jj = jarlskog(Q * Hu * Q.H, Q * Hd * Q.H)
        inv_ok = inv_ok and abs(jj - jk) < tol
    if not vals and jk != 0:
        print("  (information) ratios to the card's values: %s, %s"
              % (mp.nstr(mp.mpf("0.007462751934") / jk, 12), mp.nstr(mp.mpf("0.002567502350") / ju, 12)), flush=True)
    u7 = bool(vals and mirror and even and locks and inv_ok)
    say("U7 J = %s (K_spin), %s (U_spin) against +0.007462751934, +0.002567502350; mirror odd %s, even in kappa %s, "
        "zero under the three locks %s, unitary invariance %s: %s"
        % (mp.nstr(jk, 13), mp.nstr(ju, 13), mirror, even, locks, inv_ok, u7))
    return u7


def main():
    towers, Kseq, u2, u1 = tower_checks()
    if Kseq is None:
        u3 = u4 = u5 = False
    else:
        u3, u4, u5, _ = bundle_checks(towers, Kseq)
    u6 = weil_checks()
    u7 = jarlskog_checks()
    res = {"U1": u1, "U2": u2, "U3": u3, "U4": u4, "U5": u5, "U6": u6, "U7": u7}
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("CONTROL: plants %s; each planted check fails: %s (results %s)" % (sorted(PLANT), caught, res))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (U1-U7): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
