#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0073 (fam3-v1-high-03): a second computation in other code, by other means.

The card has four halves: the 3-adic tower and its bundles, the bundles' charged traces, the rank-2 Weil factors, and
the Jarlskog bridges. This script checks the first three where this seat's copy states them; the bridges are not
checked (which matrices enter J, and J's normalisation, are not given or are masked here). It imports nothing of the
producer's and reads no file of theirs.

THE DEFINITIONS USED (the card's definitions line). On triples mod 3^k: C(x, y, z) = (y, z, x), sigma(x, y, z) =
(y, x, xy - z); O_{3^k} = the orbit of omega = (3, 3, 3); G_k = <C, sigma> as permutations of O_{3^k}; H_k = the
stabiliser of omega. L = C sigma, R = sigma C, X = L^-1 R, K_p = L R^-1 L^-1 R L^-1 R. The card does not say in which
order a product acts; this seat runs both readings, the same for every product: "rtl" (the right factor acts first,
as for functions) and "ltr" (the left factor acts first). B_j = Ind_<C>^G_k(psi_j), psi_j(C^a) = w^(j a), at mod 27
and 81; B_{j,m} = Ind_H_5^G_5(psi_{j,m}), psi_{j,m}(C^a K_p^b) = w^(j a + m b), at mod 243; w = e^(2 pi i/3). Realised
on sections over the orbit: with g_p a fixed element taking omega to p, an element s sends f_p to psi(h) f_q, where
q = s p and h = g_q^-1 s g_p in H. W_6 = L + R + L^-1 + R^-1 + X + X^-1; sector q is C's eigenvalue w^q;
Delta_r = Tr_{q=1}(W_6^r) - Tr_{q=2}(W_6^r), r = 1..7, computed exactly in Z[w]. Weil factors on C[Z/3]: rho_{3,2},
T = diag(1, w^2, w^2), S_ab = (i/sqrt3) w^(-ab); rho_{3,1}, T = diag(1, w, w), S_ab = (-i/sqrt3) w^(ab); P_flip is
read as e_a -> e_(-a) (its matrix is masked in this copy); T_3 in D_ch is read as the cyclic shift e_a -> e_(a+1).

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if T4 holds
and, under one of the two readings ("rtl" or "ltr", the note says which), T1 to T3 all hold:
  T1. |O| = 72, 648, 5 832 and |G_k| = 216, 1 944, 52 488 at mod 27, 81, 243; the stabiliser is <C> (order 3) at mod 27
      and 81; at mod 243, K_p fixes omega and commutes with C, and <C, K_p> is the stabiliser, of order 9; sigma^2 = 1
      and C^3 = 1, as permutations and as operators on every bundle checked.
  T2. Delta(B_0) = 0 at mod 27 and 81 and Delta(B_{0,0}) = 0 at mod 243; Delta(B_1) is not 0, is the same at mod 27, at
      mod 81 and for B_{1,0} at mod 243; and Delta(B_2) = -Delta(B_1) at each of the three.
  T3. At mod 243: Delta(B_{1,1}) = [3, 0, 18, 0, 90, 0, 486] and Delta(B_{1,2}) = [3, 0, 18, 0, 126, 0, 810];
      Delta(B_{-j,-m}) = -Delta(B_{j,m}) for all nine; Delta_4(B_{0,1}) = 36, so kappa_ch = 36 / (72 + 36) = 1/3; and
      the eigenvalues of W_6 left unmatched between B_{0,1}'s sectors q = 1 and q = 2 are the roots of x^2 (x^2 - 6) on
      one side and of (x^2 - 3)^2 on the other, within 1e-8.
  T4. For rho_{3,2} and for rho_{3,1}: S^2 = (S T)^3 = -P_flip exactly, in Q(zeta_12). The operators that commute with
      the shift and anticommute with P_flip form a space of dimension 1, spanned by D = (i/sqrt3)(T_3 - T_3^-1), which
      is Hermitian with eigenvalues -1, 0, 1 and anticommutes with P_flip.
  Any one failing is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
Information lines, outside the verdict: every Delta vector; each sector's dimension and the unmatched eigenvalues at
mod 27 and 81; whether W_6 is Hermitian, and whether it commutes with C, on each bundle whose spectra are taken;
everything under the reading that does not pass; and a third reading, "sym", in which X is replaced by C L C^-1 (the
third member, with L and R, of the moves' orbit under conjugation by C, which makes W_6 commute with C), L, R and K_p
as in "rtl". In "rtl", X = L^-1 R is not that move, so W_6 need not commute with C there; Tr_q(W_6^r) is computed
as Tr(P_q W_6^r), P_q the projector onto C's eigenvalue w^q, which needs no commuting, while the unmatched spectra
are those of W_6 compressed to each sector.

PRIOR, by hand, before the run: T4 holds (S^2 = -P_flip is a short sum); if T3's unmatched spectra hold, then
Delta(B_{0,1}) = [0, 0, 0, 36, 0, 324, 0]. This seat already knew |G_k| = 216, 1 944, 52 488 for these orbits from its
check of Q0066 (there with other generators of the same group).

NOT CHECKED HERE: the Jarlskog invariant and its values at tau = 1/5 + 3/2 i, the bridges K_spin and U_spin, the three
locks, the Haar scrambles; the theta series and the Gram matrices H(L_15), H(L'_15); the intertwiner dimensions
Hom(H_3^+-, B_j) (masked here; that Hom(H_3^+, B_j) = 0 follows from -1 acting as -1 on H_3^+ and as +1 on any
PSL(2, Z) bundle, by hand) and their ranks over GF(1009) and GF(1033); the faithful two-point action; the other six
mod-243 trace vectors beyond what the duality and T2 give; the card's controls.

    python3 relays/chat1_2026-11-29_peer_q0073/q0073_check.py            # the check; exits 0, prints the verdict
    python3 relays/chat1_2026-11-29_peer_q0073/q0073_check.py --control  # one input made wrong per part; exits 1
"""
import cmath
import math
import sys
from fractions import Fraction

import numpy as np
import scipy.sparse as sps
import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup

CONTROL = "--control" in sys.argv
W3 = cmath.exp(2j * math.pi / 3)


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- the maps and the two readings of a product
def C_(v, M):
    return (v[1], v[2], v[0])


def Ci_(v, M):
    return (v[2], v[0], v[1])


def s_(v, M):
    return (v[1], v[0], (v[0] * v[1] - v[2]) % M)


BASIC = {"C": C_, "Ci": Ci_, "s": s_}
INV = {"C": "Ci", "Ci": "C", "s": "s"}
DEF = {"L": ("C", "s"), "R": ("s", "C")}              # L = C sigma, R = sigma C, as written
WORDS = {"X": ["Li", "R"], "K": ["L", "Ri", "Li", "R", "Li", "R"]}


def seq(name, conv):
    """the basic maps of a named element, in the order they act."""
    inv = name.endswith("i") and name != "Ci"
    base = name[:-1] if inv else name
    if base in ("C", "Ci", "s"):
        out = [base]
    elif conv == "sym" and base == "X":
        out = ["Ci"] + seq("L", "rtl") + ["C"]                   # C L C^-1: C^-1 acts first
    elif conv == "sym":
        out = seq(base, "rtl")
    elif base in DEF:
        a, b = DEF[base]
        out = [b, a] if conv == "rtl" else [a, b]
    else:
        out = word(WORDS[base], conv)
    if inv:
        out = [INV[x] for x in reversed(out)]
    return out


def word(names, conv):
    parts = [seq(n, conv) for n in names]
    if conv == "rtl":
        parts = parts[::-1]
    return [x for p in parts for x in p]


def act(sq, v, M):
    for x in sq:
        v = BASIC[x](v, M)
    return v


# ---------------------------------------------------------------- the tower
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
    return [idx[act(sq, v, M)] for v in pts]


def group_order(tw):
    return PermutationGroup([Permutation(perm_of(["C"], tw)), Permutation(perm_of(["s"], tw))]).order()


# ---------------------------------------------------------------- the induced bundles as monomial operators
class Bundles:
    """the sections over one orbit, for one reading: each operator as (target index, element of H) per point."""

    def __init__(self, tw, conv, H):
        self.tw, self.conv, self.H = tw, conv, H        # H: list of (label, seq) for the elements of the stabiliser
        M, pts = tw[0], tw[1]
        # a base point on which H acts freely
        base = None
        for v in pts:
            if len({act(sq, v, M) for _, sq in H}) == len(H):
                base = v
                break
        assert base is not None, "no point with a free H-action"
        # T[i][p] = g_p(h_i(base)), along the tree (g_p = via[p] after g_par[p])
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

    def op(self, name):
        M, pts, idx = self.tw[0], self.tw[1], self.tw[2]
        sq = seq(name, self.conv)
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
    """sigma^2 = 1, C^3 = 1 as operators; W_6 Hermitian (each move's inverse is its adjoint)."""
    (ts, es), (tc, ec) = (ops["s"], ph["s"]), (ops["C"], ph["C"])
    n = len(ts)
    p = np.arange(n)
    s2 = np.all(ts[ts] == p) and np.all((es + es[ts]) % 3 == 0)
    c3 = np.all(tc[tc[tc]] == p) and np.all((ec + ec[tc] + ec[tc[tc]]) % 3 == 0)
    herm = True
    for a, b in (("L", "Li"), ("R", "Ri"), ("X", "Xi")):
        (ta, ea), (tb, eb) = (ops[a], ph[a]), (ops[b], ph[b])
        herm = herm and np.all(tb[ta] == p) and np.all((eb[ta] + ea) % 3 == 0)
    return bool(s2), bool(c3), bool(herm)


MOVES = ["L", "Li", "R", "Ri", "X", "Xi"]


def deltas(ops, ph, rmax=7, block=972):
    """exact Delta_r, r = 1..rmax, via Tr(C^a W^r) in Z[w] (vectors kept as three integer components)."""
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
    p1, s1 = pinv, ec[pinv]                                      # (C u)[p] = w^ec[pinv p] u[pinv p]
    p2, s2 = pinv[pinv], (ec[pinv] + ec[pinv[pinv]]) % 3          # (C^2 u)[p]
    tr = {1: [np.zeros(3, dtype=np.int64) for _ in range(rmax)], 2: [np.zeros(3, dtype=np.int64) for _ in range(rmax)]}
    for b0 in range(0, n, block):
        b1 = min(n, b0 + block)
        cols = np.arange(b0, b1)
        V = [np.zeros((n, b1 - b0), dtype=np.int64) for _ in range(3)]
        V[0][cols, cols - b0] = 1
        for r in range(rmax):
            V = [sum(Wt[t] @ V[(s - t) % 3] for t in range(3)) for s in range(3)]
            for a, (pp, ss) in ((1, (p1, s1)), (2, (p2, s2))):
                rowsel, sh = pp[cols], ss[cols]
                for c in range(3):
                    vals = V[c][rowsel, cols - b0]
                    for t in range(3):
                        tr[a][r][(c + t) % 3] += int(vals[sh == t].sum())
    out = []
    for r in range(rmax):
        d = tr[2][r] - tr[1][r]
        x, y = int(d[0] - d[2]), int(d[1] - d[2])                   # x + y w
        # (1 + 2w)(x + y w) = (x - 2y) + (2x - y) w; Delta = that / 3
        assert 2 * x - y == 0, "Delta not rational"
        out.append(Fraction(x - 2 * y, 3))
    return out


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def sector_spectra(ops, ph):
    """W_6's eigenvalues on C's sectors q = 0, 1, 2 (floating, Hermitian)."""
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
            # the vector sum_a w^(-q a) C^a f_c0, restricted to the cycle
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


# ---------------------------------------------------------------- T1 to T3 under one reading
def H_of(k, conv):
    if k < 5:
        return [((a, 0), ["C"] * a) for a in range(3)]
    return [((a, b), word(["K"] * b, conv) + ["C"] * a) for b in range(3) for a in range(3)]


def reading(conv, towers, orders):
    res = {}
    # T1
    ok1 = [len(towers[k][1]) for k in (3, 4, 5)] == [72, 648, 5832] and orders == [216, 1944, 52488]
    ok1 = ok1 and all(orders[i] // len(towers[k][1]) == 3 for i, k in enumerate((3, 4)))
    tw5 = towers[5]
    Kp = perm_of(seq("K", conv), tw5)
    Cp = perm_of(["C"], tw5)
    kfix = Kp[0] == 0
    comm = all(Kp[Cp[i]] == Cp[Kp[i]] for i in range(len(Cp)))
    H5 = PermutationGroup([Permutation(Cp), Permutation(Kp)]).order() if kfix else 0
    ok1 = ok1 and kfix and comm and H5 == 9 and orders[2] // 5832 == 9
    print("  [%s] T1: K_p fixes omega %s, commutes with C %s, |<C, K_p>| = %d, stabiliser order %d"
          % (conv, kfix, comm, H5, orders[2] // 5832), flush=True)
    if not (kfix and comm and H5 == 9):
        print("  [%s] the mod-243 bundles are not built under this reading" % conv, flush=True)
        return {"T1": False, "T2": False, "T3": False}
    opchecks = True
    D = {}
    for k in (3, 4, 5):
        H = H_of(k, conv)
        bund = Bundles(towers[k], conv, H)
        ops = {nm: bund.op(nm) for nm in MOVES + ["C", "s"]}
        labels = [(j, 0) for j in range(3)] if k < 5 else [(j, m) for j in range(3) for m in range(3)]
        for j, m in labels:
            if CONTROL and k == 5:
                jj, mm = m, j                                    # wrong on purpose in the control: j and m swapped
            else:
                jj, mm = j, m
            ph = {nm: phases(ops[nm][1], H, jj, mm) for nm in ops}
            s2, c3, herm = checks_ops(ops, ph)
            opchecks = opchecks and s2 and c3
            D[(k, j, m)] = deltas(ops, ph)
            line = "  [%s] mod %d B_%s: Delta %s; sigma^2 = 1 %s, C^3 = 1 %s, W_6 Hermitian %s" % (
                conv, 3 ** k, ("%d" % j) if k < 5 else ("{%d,%d}" % (j, m)), show(D[(k, j, m)]), s2, c3, herm)
            if k < 5 or (j, m) == (0, 1):
                sp_ = sector_spectra(ops, ph)
                u1, u2 = unmatched(sp_[1], sp_[2])
                line += "; W_6 commutes with C %s; sector dimensions %d, %d, %d; unmatched q=1 %s, q=2 %s" % (
                    sp_["comm"], len(sp_[0]), len(sp_[1]), len(sp_[2]), [round(x, 6) for x in u1],
                    [round(x, 6) for x in u2])
                if (k, j, m) == (5, 0, 1):
                    D["u01"] = (u1, u2)
            print(line, flush=True)
    res["T1"] = bool(ok1 and opchecks)
    # T2
    z = [0] * 7
    b1_81 = D[(4, 2, 0)] if CONTROL else D[(4, 1, 0)]            # wrong on purpose in the control: B_2 for B_1
    ok2 = D[(3, 0, 0)] == z and D[(4, 0, 0)] == z and D[(5, 0, 0)] == z and D[(3, 1, 0)] != z
    ok2 = ok2 and D[(3, 1, 0)] == b1_81 == D[(5, 1, 0)]
    ok2 = ok2 and all(D[(k, 2, 0)] == [-x for x in D[(k, 1, 0)]] for k in (3, 4, 5))
    res["T2"] = bool(ok2)
    # T3
    ok3 = D[(5, 1, 1)] == [3, 0, 18, 0, 90, 0, 486] and D[(5, 1, 2)] == [3, 0, 18, 0, 126, 0, 810]
    ok3 = ok3 and all(D[(5, (-j) % 3, (-m) % 3)] == [-x for x in D[(5, j, m)]] for j in range(3) for m in range(3))
    ok3 = ok3 and D[(5, 0, 1)][3] == 36 and Fraction(D[(5, 0, 1)][3], 72 + 36) == Fraction(1, 3)
    u1, u2 = D["u01"]
    Mp, Mm = [0.0, 0.0, math.sqrt(6), -math.sqrt(6)], [math.sqrt(3)] * 2 + [-math.sqrt(3)] * 2
    ok3 = ok3 and ((same(u1, Mp) and same(u2, Mm)) or (same(u1, Mm) and same(u2, Mp)))
    res["T3"] = bool(ok3)
    print("  [%s] T1 %s, T2 %s, T3 %s" % (conv, res["T1"], res["T2"], res["T3"]), flush=True)
    return res


# ---------------------------------------------------------------- T4, exact in Q(zeta_12)
def t4():
    i, r3 = sp.I, sp.sqrt(3)
    w = sp.Rational(-1, 2) + r3 * i / 2

    def simp(Mx):
        return Mx.applyfunc(lambda e: sp.simplify(sp.expand(e)))

    P = sp.Matrix(3, 3, lambda a, b: 1 if (a + b) % 3 == 0 else 0)
    coef = 1 / r3 if CONTROL else i / r3                         # wrong on purpose in the control: i left out
    reps = {"rho_{3,2}": (sp.diag(1, w ** 2, w ** 2), sp.Matrix(3, 3, lambda a, b: coef * w ** ((-a * b) % 3))),
            "rho_{3,1}": (sp.diag(1, w, w), sp.Matrix(3, 3, lambda a, b: -i / r3 * w ** ((a * b) % 3)))}
    ok = True
    for name, (T, S) in reps.items():
        a = simp(S * S + P) == sp.zeros(3, 3)
        b = simp((S * T) ** 3 + P) == sp.zeros(3, 3)
        print("  %s: S^2 = -P_flip %s, (S T)^3 = -P_flip %s" % (name, a, b), flush=True)
        ok = ok and a and b
    Z = sp.Matrix(3, 3, lambda a, b: 1 if a == (b + 1) % 3 else 0)
    xs = sp.symbols("m0:9")
    Mx = sp.Matrix(3, 3, xs)
    eqs = list(Mx * Z - Z * Mx) + list(Mx * P + P * Mx)
    A = sp.Matrix([[sp.diff(e, x) for x in xs] for e in eqs])
    dim = 9 - A.rank()
    Dm = (i / r3) * (Z - Z.inv())
    herm = simp(Dm - Dm.H) == sp.zeros(3, 3)
    anti = simp(Dm * P + P * Dm) == sp.zeros(3, 3)
    comm = simp(Dm * Z - Z * Dm) == sp.zeros(3, 3)
    ev = sorted(np.linalg.eigvalsh(np.array(Dm.evalf(), dtype=complex)))
    spec = all(abs(x - y) < 1e-12 for x, y in zip(ev, [-1, 0, 1]))
    print("  the space commuting with the shift and anticommuting with P_flip has dimension %d; D Hermitian %s, "
          "anticommutes %s, commutes with the shift %s, eigenvalues %s" % (dim, herm, anti, comm,
                                                                        [round(x, 12) for x in ev]), flush=True)
    ok = ok and dim == 1 and herm and anti and comm and spec
    say("T4 S^2 = (S T)^3 = -P_flip for rho_{3,2} and rho_{3,1}; the odd circulant space is spanned by D, Hermitian "
        "with eigenvalues -1, 0, 1: %s" % ok)
    return ok


def main():
    towers = {k: tower(k) for k in (3, 4, 5)}
    orders = []
    for k in (3, 4, 5):
        tw = tower(k, (1, 1, 1)) if CONTROL and k == 3 else towers[k]   # wrong on purpose in the control: the start
        orders.append(group_order(tw))
        print("  mod %d: |O| = %d, |G| = %d" % (tw[0], len(tw[1]), orders[-1]), flush=True)
    if CONTROL:
        orders_ok = len(tower(3, (1, 1, 1))[1]) == 72
        if not orders_ok:
            orders[0] = -1
    res = {conv: reading(conv, towers, orders) for conv in ("rtl", "ltr", "sym")}
    for t in ("T1", "T2", "T3"):
        say("%s under rtl %s, under ltr %s" % (t, res["rtl"][t], res["ltr"][t]))
    print("  (information) under sym: %s" % res["sym"], flush=True)
    ok4 = t4()
    passing = [c for c in ("rtl", "ltr") if all(res[c].values())]
    if CONTROL:
        caught = not passing and not ok4 and not any(res[c][t] for c in res for t in ("T1", "T2", "T3"))
        print("CONTROL: the checks %s the errors made on purpose (every part fails under both readings: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (T1-T4): %s; readings passing T1-T3: %s"
        % (bool(passing) and ok4, passing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
