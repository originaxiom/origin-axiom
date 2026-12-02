#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0187 (fam3-v1-high-03; refiles Q0017 per M88: B1 restricted to the checked
levels k = 3, 4, the mirror lock stated for the E_{phi^2}-projection, and new values: the character defects over G_3
and G_4, the trace-moment defects, [W_+, W_-] = 0 on six bundles, the Pauli identity on E_{phi^-2}, the projected
mirror lock, the full-6D minima and the 0:0:4/5:1/5 split). A second computation in this seat's own code: T1 to T4
rerun this seat's PEER_Q0017 check, copied in as q0017_core.py (SHA-256 pinned below); U1 to U5 are new here. Nothing
of the producer's is read or run; nothing is compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_q0187/q0187_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0187/q0187_check.py --control    # each plant alone in turn; exits 1 if all
                                                                           # are caught
    python3 relays/chat1_2026-12-02_peer_q0187/q0187_check.py --plant U3   # one plant alone; exits 1 if caught

THE CARD (unmasked but for its referee line 91-95). Q0017's definitions (restated in q0017_core.py's docstring),
now with O_{3^k}^{(a,b,c)} at k in {3, 4} only (sizes 72, 648), G_k = <C_tr, sigma_tr> on O_{3^k}^{(3,3,3)} with |G_3| =
216, |G_4| = 1944, rho : G_k -> mu_6 with rho(C_tr) = omega, rho(sigma_tr) = -1, V_new^(k) = ker(C[O_{3^k}^{(3,3,3)}] ->
C[Q_6]); B_{phi^2} = [e_+, e_-] a real orthonormal tau_mir-eigenbasis of E_{phi^2} (tau_mir e_+ = e_+, e_{+,6} > 0;
tau_mir e_- = -e_-, e_{-,4} = e_{-,5} > 0), Pi_{E_{phi^2}} = B B^T, E_{phi^-2} likewise; gold_frac = ||Pi Phi||^2 /
||Phi||^2; I_4^gold, I_6^gold the invariants of Pi Phi; the azimuth atan2(e_-^T Phi, e_+^T Phi). New claims: V_new ~=
rho (x) V_new at k = 3, 4 by character defects over all 216 and 1944 elements; Delta_{2m} = tr(W_6|H_0^{2m}) - 2^(2m)
tr(W_6|H_1^{2m}) on O_27^(3,3,3) x Leg(5) and O_27^(3,3,12) x Leg(5) (2m = 2, 4, 6, 8) and O_81^(3,3,3) x Leg(5) (2m =
2, 4, 6) matching Q_6 x Leg(5)'s; [W_+, W_-] = 0 on all six bundles; i(W_L - W_R)|E_{phi^-2} = sqrt(3) phi^-2 sigma_y;
the wall reflections on |tau| = 1, Re tau = 1/2, |tau - 1| = 1 are the class {tau_mir, C_3 tau_mir C_3^-1, C_3^2 tau_mir
C_3^-2}, commuting with W_{6,om}; for Phi^Siegel, gold_frac(omega_+) = 3.30e-91 (failure at >= 1e-40) with
||Phi(omega_+)||^2 = 0.3632875795; I_6^gold = 11/90 at tau = i, exp(5 pi i/12), 1/2 + 3.380451106 i to < 1e-35, the
azimuth -60 deg on Re tau = 1/2; I_6^gold = 1/10 at y_odd* = 1.2945608104 on Re tau = 0; the full-6D I6_Siegel below
0.1 on Re tau = 1/2; strict 2D minima I4_Siegel = 0.1719481244 at 1/2 + 2.2726755929 i and I6_Siegel = 0.0304118994 at
2.3052230811 i; the 0:0:4/5:1/5 norm split of Phi^wp(omega_+), 4/5 in E_{phi^2}, 1/5 in E_{phi^-2}.

READINGS. The character defect at g is chi_V(g) = |Fix_O(g)| - |Fix_{Q_6}(g)|, and V_new ~= rho (x) V_new means chi_V(g)
= 0 wherever rho(g) != 1; G_4 acts on Q_6 through O_81 -> O_27 (mod 27). The wall reflections, as matrices acting by
tau -> (a conj(tau) + b) / (c conj(tau) + d): |tau| = 1 is [[0, 1], [1, 0]], Re tau = 1/2 is [[-1, 1], [0, 1]], |tau -
1| = 1 is [[1, 0], [1, -1]]; "are the class" is read up to sign (they act on H as PGL). y_odd* is read as the point of
Re tau = 0 where Pi Phi is odd under tau_mir (its e_+ component zero). E_{phi^-2}'s basis follows the E_{phi^2}
convention where it can (e_{+,6} > 0; e_{-,4} > 0, or the first nonzero entry positive); the Pauli identity is judged
up to the sign of its constant, the sign reported. omega_+ = (1 + i sqrt 3)/2. Precision 45 digits.

WHAT THIS SEAT KNEW BEFORE: PEER_Q0017 (T1 to T4 below, all True after its run 3; Q_6, the frozen defect by
characteristic polynomials on Q_6, O_27, O_81 x Leg(5), halving on O_27^(3,3,15) and P^1(F_2) x O_27, the Pauli
identity on E_{phi^2}, the y* of I4 and I6 with I_xx signs, the 5-division pole); PEER_Q0104 (G_3 of order 216 with C,
sigma, rho well defined on it). By hand: if P_neu D = P_2chg N, then Delta_{2m} = p_{2m}(N) - p_{2m}(D) for every such
bundle, so U2's matching is expected wherever T1's identity holds. Not known: the defects over G_4, O_27^(3,3,12), the
commutators, E_{phi^-2}, the projected values, the full-6D minima values, the split. Not blind to the mass ratios
(W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it iff T1 to T4 and U1 to
U5 hold:
  T1-T4. PEER_Q0017's conditions, as written in q0017_core.py's docstring, all True again.
  U1. <C_tr, sigma_tr> on O_27^(3,3,3) and O_81^(3,3,3) has 216 and 1944 elements, rho (C_tr -> omega, sigma_tr -> -1)
      is well defined on each, and chi_V(g) = 0 for every g with rho(g) != 1 (none of 216, none of 1944 failing).
  U2. Delta_{2m} computed by traces (exact integers, H_1 as A + B omega) on O_27^(3,3,3) x Leg(5) and O_27^(3,3,12) x
      Leg(5) for 2m = 2, 4, 6, 8 and on O_81^(3,3,3) x Leg(5) for 2m = 2, 4, 6 equals Q_6 x Leg(5)'s.
  U3. [W_+, W_-] = 0 exactly on Q_6, O_27^(3,3,3), O_27^(3,3,12), O_27^(3,3,15), P^1(F_2) x O_27^(3,3,3) and
      O_81^(3,3,3), each x Leg(5).
  U4. On Leg(5) (sympy): E_{phi^-2} has dimension 2, is tau_mir-invariant, and i(W_L - W_R) there is c sigma_y with c^2
      = 3 phi^-4; the three wall reflections equal +-tau_mir, +-C_3 tau_mir C_3^-1, +-C_3^2 tau_mir C_3^-2 (one each),
      and the three Leg(5) images commute with W_{6,om}; Phi^wp(omega_+) has ||Pi_{E_{phi^2}} Phi||^2 / ||Phi||^2 = 4/5
      and ||Pi_{E_{phi^-2}} Phi||^2 / ||Phi||^2 = 1/5 to 1e-30.
  U5. For Phi^Siegel (q0017_core's, 45 digits): gold_frac(omega_+) < 1e-40 and ||Phi(omega_+)||^2 within 1e-9 of
      0.3632875795; I_6^gold within 1e-30 of 11/90 at tau = i, exp(5 pi i/12) and 1/2 + 3.380451106 i, the azimuth at
      the last within 1e-20 of -60 deg mod 180 deg; e_+^T Phi(iy) has a zero within 1e-9 of 1.2945608104 and I_6(e_-) =
      1/10 exactly; I6_Siegel(1/2 + iy) < 0.1 at y = 0.9, 1.0, ..., 6.0; I4_Siegel(1/2 + 2.2726755929 i) and
      I6_Siegel(2.3052230811 i) within 1e-9 of 0.1719481244 and 0.0304118994, and at each point the 2D Hessian is
      positive definite (I_xx > 0, I_yy > 0, I_xx I_yy - I_xy^2 > 0).
  A failure is a fault in the card as this seat reads it, or in this seat's reading or code; the note says which.
Reported, not judged: the Delta values; the counts of g with rho(g) != 1; the sign of the E_{phi^-2} Pauli constant;
gold_frac(omega_+); the azimuths at i and exp(5 pi i/12); I_6^gold at the zero near y_odd*; the largest I6_Siegel on the
grid; the Hessians; the fraction of Phi^wp(omega_+) outside E_{phi^2} + E_{phi^-2}.

PLANTS (--plant P runs that part alone, exits 1 if caught; --control runs each alone in turn): T1 to T4 the core's own
(PEER_Q0017, run 3); U1 the defect tested where rho(g) = 1 in place of rho(g) != 1; U2 2^m in place of 2^(2m); U3 W_-'s
Leg(5) factor L in place of R; U4 E_{phi^2} in place of E_{phi^-2} (Pauli and split); U5 B_2(u) = u^2 + 1/6 (the
core's T3 plant).

NOT CHECKED HERE: k >= 5 (the card makes no claim there); the Level-30 extension to O_81 via |Fix_{O_81}(g)| =
|Fix_{Q_6}(g)| beyond U1; the cusp asymptotes 2 pi y / 25 and ln(phi); the mirror lock for maps other than Phi^Siegel;
V_wp beyond PEER_Q0017's report; the card's referee, control and seals; P-629, P-845, P-882.
"""
import hashlib
import pathlib
import sys

import numpy as np

_argv = sys.argv
sys.argv = sys.argv[:1]
import q0017_core as Q  # noqa: E402  (this seat's PEER_Q0017 check, copied in)
sys.argv = _argv

mp = Q.mp
sp = Q.sp
HERE = pathlib.Path(__file__).resolve().parent
CORE_SHA = "319a5be641a500443d119252f58f5529f5018c9652b06c1133b0b0cddcc22c4d"
TPARTS = ["T1", "T2", "T3", "T4"]
UPARTS = ["U1", "U2", "U3", "U4", "U5"]
PARTS = TPARTS + UPARTS
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- bundles at any start point
def bundle_at(start, q, two=False, plant=None):
    pts, base = Q.orbit(start, q)
    nb = len(pts)
    m2 = 3 if two else 1

    def op(bperm, M):
        r5 = Q.rho5(M)
        r2 = Q.rho2(M) if two else [(0, 1)]
        tgt, sgn = [], []
        for b in range(nb):
            for a in range(m2):
                for i in range(6):
                    j, s = r5[i]
                    a2 = r2[a][0] if two else 0
                    tgt.append((bperm[b] * m2 + a2) * 6 + j)
                    sgn.append(s)
        return tgt, sgn
    return assemble(op, base, plant)


def assemble(op, base, plant=None):
    g = op(base["C"], Q.negC_0)
    XL = op(base["L"], Q.Lm)
    XR = op(base["R"], Q.Lm if plant == "U3" else Q.Rm)
    dim = len(g[0])
    g2 = scomp(g, g)
    gi = sinv(g)
    gi2 = scomp(gi, gi)
    terms = []
    for X in (XL, XR):
        terms.append(X)
        terms.append(scomp(g, scomp(X, gi)))
        terms.append(scomp(g2, scomp(X, gi2)))
    return dim, terms, g


def q6_bundle(plant=None):
    _, good, pts, P = Q.q6()
    bl, where = good[0]
    base = {k: [where[P[k][b[0]]] for b in bl] for k in ("L", "R", "C")}

    def op(bperm, M):
        r5 = Q.rho5(M)
        tgt, sgn = [], []
        for b in range(6):
            for i in range(6):
                j, s = r5[i]
                tgt.append(bperm[b] * 6 + j)
                sgn.append(s)
        return tgt, sgn
    return assemble(op, base, plant)


def scomp(A, B):
    """signed permutations (target list, sign list): A after B"""
    return [A[0][t] for t in B[0]], [A[1][t] * s for t, s in zip(B[0], B[1])]


def sinv(A):
    n = len(A[0])
    t, s = [0] * n, [0] * n
    for i in range(n):
        t[A[0][i]] = i
        s[A[0][i]] = A[1][i]
    return t, s


BUNDLES = {"Q6": None, "O27": ((3, 3, 3), 27, False), "O27_12": ((3, 3, 12), 27, False),
           "O27_15": ((3, 3, 15), 27, False), "L30": ((3, 3, 3), 27, True), "O81": ((3, 3, 3), 81, False)}


def get_bundle(name, plant=None):
    if name == "Q6":
        return q6_bundle(plant)
    s, q, two = BUNDLES[name]
    return bundle_at(s, q, two, plant)


# ---------------------------------------------------------------- U1: character defects
def u1(plant=None, rep=None):
    _, good, pts27, _ = Q.q6()
    bl, where = good[0]
    idx27 = {p: i for i, p in enumerate(pts27)}
    out, ok = {}, len(good) == 1
    for k, want in ((3, 216), (4, 1944)):
        q = 3 ** k
        pts, _ = Q.orbit((3, 3, 3), q)
        ix = {p: i for i, p in enumerate(pts)}
        mv = Q.tr_maps(q)
        gens = {"C": tuple(ix[mv["C"](p)] for p in pts), "s": tuple(ix[mv["s"](p)] for p in pts)}
        rv = {"C": 2, "s": 3}                                # rho in Z/6: omega = 2, -1 = 3
        ident = tuple(range(len(pts)))
        label = {ident: 0}
        todo, consistent = [ident], True
        while todo:
            a = todo.pop()
            for gname, gp in gens.items():
                b = tuple(gp[i] for i in a)              # gp after a
                val = (label[a] + rv[gname]) % 6
                if b in label:
                    consistent = consistent and label[b] == val
                else:
                    label[b] = val
                    todo.append(b)
        red = [where[idx27[(p[0] % 27, p[1] % 27, p[2] % 27)]] for p in pts]
        rep_pt = {}
        for i, blk in enumerate(red):
            rep_pt.setdefault(blk, i)
        bad, nontriv = 0, 0
        for gperm, val in label.items():
            if (val == 0) != (plant == "U1"):                 # the plant tests the kernel of rho instead
                continue
            nontriv += 1
            fo = sum(1 for i in range(len(pts)) if gperm[i] == i)
            fq = sum(1 for blk, i in rep_pt.items() if red[gperm[i]] == blk)
            if fo != fq:
                bad += 1
        out["k=%d" % k] = {"|G|": len(label), "rho well defined": consistent, "rho != 1": nontriv, "failing": bad}
        ok = ok and len(label) == want and consistent and bad == 0
    if rep is not None:
        rep["U1"] = out
    return ok


# ---------------------------------------------------------------- U2: trace-moment defects
def sector_arrays(name, plant=None):
    dim, terms, g = get_bundle(name)
    M0, M1 = Q.sectors(dim, terms, g)
    A0 = np.array(M0, dtype=np.float64) if M0 else np.zeros((0, 0))
    d1 = len(M1)
    A = np.array([[M1[r][c][0] for c in range(d1)] for r in range(d1)], dtype=np.float64)
    B = np.array([[M1[r][c][1] for c in range(d1)] for r in range(d1)], dtype=np.float64)
    return A0, A, B


def zmul(P, Q_):
    """(A + B w)(C + D w), w^2 = -1 - w"""
    A, B = P
    C, D = Q_
    AC, BD = A @ C, B @ D
    return AC - BD, A @ D + B @ C - BD


def exact(x):
    r = np.rint(x)
    assert abs(x - r) < 1e-6, x
    return int(r)


def deltas(name, top, plant=None):
    A0, A, B = sector_arrays(name)
    out = {}
    P0, P1 = A0 @ A0, zmul((A, B), (A, B))
    S0, S1 = P0, P1
    for m in range(1, top + 1):
        if m > 1:
            S0 = S0 @ P0
            S1 = zmul(S1, P1)
        t0 = exact(np.trace(S0))
        a, b = exact(np.trace(S1[0])), exact(np.trace(S1[1]))
        f = 2 ** m if plant == "U2" else 4 ** m
        out[2 * m] = (t0 - f * a, -f * b)                   # Delta = t0 - f (a + b w), as (real, w) parts
    return out


def u2(plant=None, rep=None):
    ref = deltas("Q6", 4, plant)
    res = {"Q6": ref}
    ok = True
    for name, top in (("O27", 4), ("O27_12", 4), ("O81", 3)):
        d = deltas(name, top, plant)
        res[name] = d
        ok = ok and all(d[2 * m] == ref[2 * m] for m in range(1, top + 1))
    if rep is not None:
        rep["U2"] = {n: {k: v[0] if v[1] == 0 else v for k, v in d.items()} for n, d in res.items()}
    return ok


# ---------------------------------------------------------------- U3: [W_+, W_-]
def sparse_sum(perms):
    out = {}
    for t, s in perms:
        for i in range(len(t)):
            key = (t[i], i)
            out[key] = out.get(key, 0) + s[i]
    return {k: v for k, v in out.items() if v}


def u3(plant=None, rep=None):
    out, ok = {}, True
    for name in BUNDLES:
        dim, terms, g = get_bundle(name, plant)
        Wp, Wm = terms[:3], terms[3:]
        ab = sparse_sum([scomp(X, Y) for X in Wp for Y in Wm])
        ba = sparse_sum([scomp(Y, X) for X in Wp for Y in Wm])
        held = ab == ba
        out[name] = (dim, held)
        ok = ok and held
    if rep is not None:
        rep["U3"] = out
    return ok


# ---------------------------------------------------------------- U4: Leg(5)
def leg_ops():
    Ci = Q.minv(Q.C_om)
    WL = sum((Q.smat5(Q.mmul(Q.mpow(Q.C_om, j), Q.mmul(Q.Lm, Q.mpow(Ci, j)))) for j in range(3)), sp.zeros(6, 6))
    WR = sum((Q.smat5(Q.mmul(Q.mpow(Q.C_om, j), Q.mmul(Q.Rm, Q.mpow(Ci, j)))) for j in range(3)), sp.zeros(6, 6))
    return WL, WR


def tau_basis(E, T):
    """orthonormal (e_+, e_-) of span(E) with T e_+ = e_+, T e_- = -e_-; signs: e_+[5] > 0, e_-[3] > 0 else first."""
    Em = sp.Matrix.hstack(*E)
    out = {}
    for sgn in (1, -1):
        c = sp.symbols("c0 c1")
        v = Em * sp.Matrix(c)
        sol = sp.solve(list(sp.simplify(T * v - sgn * v)), c, dict=True)
        vecs = []
        for s_ in sol:
            vv = sp.simplify(v.subs(s_))
            free = [x for x in c if vv.has(x)]
            if free:
                vv = sp.simplify(vv.subs({free[0]: 1, **{x: 0 for x in free[1:]}}))
            if vv != sp.zeros(6, 1):
                vecs.append(vv)
        if len(vecs) != 1:
            return None
        e = vecs[0] / sp.sqrt(sp.simplify((vecs[0].T * vecs[0])[0]))
        pref = 5 if sgn == 1 else 3
        lead = e[pref] if sp.simplify(e[pref]) != 0 else next(x for x in e if sp.simplify(x) != 0)
        if sp.N(lead, 50) < 0:
            e = -e
        out[sgn] = sp.simplify(e)
    return out[1], out[-1]


def u4(plant=None, rep=None):
    WL, WR = leg_ops()
    W6 = WL + WR
    phi = (1 + sp.sqrt(5)) / 2
    T = Q.smat5(Q.TAU)
    lam_m = sp.expand(phi ** 2) if plant == "U4" else sp.expand(phi ** -2)
    lam_p = sp.expand(phi ** 2)
    Em = (W6 - lam_m * sp.eye(6)).nullspace(simplify=True)
    Ep = (W6 - lam_p * sp.eye(6)).nullspace(simplify=True)
    out, ok = {"dim E_phi^-2": len(Em)}, len(Em) == 2 and len(Ep) == 2
    sign = None
    if ok:
        bm = tau_basis(Em, T)
        ok = bm is not None
        if ok:
            K = sp.I * (WL - WR)
            A = sp.Matrix(2, 2, lambda a, b: sp.simplify((bm[a].T * K * bm[b])[0]))
            t = sp.sqrt(3) * sp.expand(phi ** -2)
            o10, o01 = sp.simplify(A[1, 0] / sp.I), sp.simplify(A[0, 1] / (-sp.I))
            pauli = sp.simplify(A[0, 0]) == 0 and sp.simplify(A[1, 1]) == 0 and \
                sp.simplify(sp.expand(o10 - o01)) == 0 and sp.simplify(sp.expand(o10 ** 2 - t ** 2)) == 0
            sign = "+" if sp.N(o10, 50) > 0 else "-"
            out.update({"tau-invariant": True, "Pauli c^2 = 3 phi^-4": pauli, "sign of c": sign})
            ok = ok and pauli
    # the wall reflections
    C3 = tuple(-x for x in Q.C_om)
    C3i = Q.minv(C3)
    cls = [Q.mmul(Q.mpow(C3, j), Q.mmul(Q.TAU, Q.mpow(C3i, j))) for j in range(3)]
    walls = {"|tau| = 1": (0, 1, 1, 0), "Re tau = 1/2": (-1, 1, 0, 1), "|tau - 1| = 1": (1, 0, 1, -1)}
    hit = {}
    for wname, Wm in walls.items():
        hit[wname] = [j for j, M in enumerate(cls) if M == Wm or M == tuple(-x for x in Wm)]
    walls_ok = sorted(j for v in hit.values() for j in v) == [0, 1, 2] and all(len(v) == 1 for v in hit.values())
    commute = all(Q.smat5(M) * W6 == W6 * Q.smat5(M) for M in cls)
    out.update({"walls -> class index": hit, "class commutes with W_6,om": commute})
    ok = ok and walls_ok and commute
    # the 0:0:4/5:1/5 split of Phi^wp(omega_+): orthogonal projections on the exact orthonormal tau-bases
    mp.mp.dps = 45
    v = Q.phi_wp(mp.mpc(mp.mpf(1) / 2, mp.sqrt(3) / 2))
    nrm = sum(abs(v[i]) ** 2 for i in range(6))
    bp = tau_basis(Ep, T)

    def frac(basis):
        tot = 0
        for e in basis:
            en = [mp.mpf(sp.N(x, 60)) for x in e]
            tot += abs(sum(en[i] * v[i] for i in range(6))) ** 2
        return tot / nrm
    split_ok = False
    if ok and bp is not None:
        f_p, f_m = frac(bp), frac(bm)
        split_ok = abs(f_p - mp.mpf(4) / 5) < mp.mpf(10) ** -30 and abs(f_m - mp.mpf(1) / 5) < mp.mpf(10) ** -30
        out["split"] = {"E_phi^2": mp.nstr(f_p, 12), "E_phi^-2": mp.nstr(f_m, 12),
                        "the rest": mp.nstr(1 - f_p - f_m, 3)}
    ok = ok and split_ok
    if rep is not None:
        rep["U4"] = out
    return bool(ok)


# ---------------------------------------------------------------- U5: the projected mirror lock and the minima
def golden_basis():
    WL, WR = leg_ops()
    W6 = WL + WR
    phi = (1 + sp.sqrt(5)) / 2
    E = (W6 - sp.expand(phi ** 2) * sp.eye(6)).nullspace(simplify=True)
    ep, em = tau_basis(E, Q.smat5(Q.TAU))
    to = lambda e: mp.matrix([mp.mpf(sp.N(x, 60)) for x in e])  # noqa: E731
    return to(ep), to(em), ep, em


def I6_of(vec):
    return Q.I46(vec)[1]


def u5(plant=None, rep=None):
    mp.mp.dps = 45
    ep, em, ep_s, em_s = golden_basis()
    pl = "T3" if plant == "U5" else None

    def proj(t):
        v = Q.phi_siegel(t, pl)
        a = sum(ep[i] * v[i] for i in range(6))
        b = sum(em[i] * v[i] for i in range(6))
        return v, a, b

    out = {}
    w = mp.mpc(mp.mpf(1) / 2, mp.sqrt(3) / 2)
    v, a, b = proj(w)
    nrm = sum(abs(v[i]) ** 2 for i in range(6))
    gold = (abs(a) ** 2 + abs(b) ** 2) / nrm
    ok = gold < mp.mpf(10) ** -40 and abs(nrm - mp.mpf("0.3632875795")) < mp.mpf(10) ** -9
    out["gold_frac(omega_+)"] = mp.nstr(gold, 3)
    out["||Phi||^2"] = mp.nstr(nrm, 12)
    walls = {}
    for name, t in (("i", mp.mpc(0, 1)), ("exp(5 pi i/12)", mp.exp(5j * mp.pi / 12)),
                    ("1/2 + 3.380451106 i", mp.mpc(mp.mpf(1) / 2, mp.mpf("3.380451106")))):
        v, a, b = proj(t)
        pv = mp.matrix([a * ep[i] + b * em[i] for i in range(6)])
        i6 = I6_of(pv)
        az = mp.degrees(mp.atan2(mp.re(b), mp.re(a)))
        walls[name] = {"I_6^gold - 11/90": mp.nstr(i6 - mp.mpf(11) / 90, 3), "azimuth": mp.nstr(az, 12),
                       "imag parts": mp.nstr(max(abs(mp.im(a)), abs(mp.im(b))), 3)}
        ok = ok and abs(i6 - mp.mpf(11) / 90) < mp.mpf(10) ** -30
        if name.startswith("1/2"):
            d = (az + 60) % 180
            ok = ok and min(d, 180 - d) < mp.mpf(10) ** -20
    out["walls"] = walls
    # y_odd*: the zero of e_+^T Phi(iy) near 1.2945608104
    mp.mp.dps = 30
    f = lambda y: mp.re(proj(mp.mpc(0, y))[1])  # noqa: E731
    lo, hi = mp.mpf("1.2945608104") - mp.mpf(10) ** -9, mp.mpf("1.2945608104") + mp.mpf(10) ** -9
    near = f(lo) * f(hi) < 0
    y0 = mp.findroot(f, (lo, hi), solver="anderson") if near else None
    mp.mp.dps = 45
    i6_em_ok = sp.simplify(sum(x ** 6 for x in em_s) / sum(x ** 2 for x in em_s) ** 3 - sp.Rational(1, 10)) == 0
    i6_ep_ok = sp.simplify(sum(x ** 6 for x in ep_s) / sum(x ** 2 for x in ep_s) ** 3 - sp.Rational(11, 90)) == 0
    val = None
    if y0 is not None:
        v, a, b = proj(mp.mpc(0, y0))
        val = I6_of(mp.matrix([a * ep[i] + b * em[i] for i in range(6)])) - mp.mpf(1) / 10
    out["y_odd*"] = {"zero within 1e-9": near, "y": mp.nstr(y0, 13) if y0 is not None else None,
                     "I_6(e_-) = 1/10": i6_em_ok, "I_6(e_+) = 11/90": i6_ep_ok,
                     "I_6^gold - 1/10 there": mp.nstr(val, 3) if val is not None else None}
    ok = ok and near and i6_em_ok
    # the full 6D I6 on Re tau = 1/2
    grid = [mp.mpf(9 + k) / 10 for k in range(52)]
    vals = [Q.I46(Q.phi_siegel(mp.mpc(mp.mpf(1) / 2, y), pl))[1] for y in grid]
    out["max I6_Siegel on Re tau = 1/2"] = mp.nstr(max(vals), 10)
    ok = ok and max(vals) < mp.mpf(1) / 10
    # the minima and their Hessians
    mp.mp.dps = 30
    hess = {}
    for k, x0, y0s, want in ((0, mp.mpf(1) / 2, mp.mpf("2.2726755929"), mp.mpf("0.1719481244")),
                             (1, mp.mpf(0), mp.mpf("2.3052230811"), mp.mpf("0.0304118994"))):
        F = lambda x, y: Q.I46(Q.phi_siegel(mp.mpc(x, y), pl))[k]  # noqa: E731
        val0 = F(x0, y0s)
        fxx = mp.diff(lambda x: F(x, y0s), x0, 2)
        fyy = mp.diff(lambda y: F(x0, y), y0s, 2)
        fxy = mp.diff(F, (x0, y0s), (1, 1))
        pd = fxx > 0 and fyy > 0 and fxx * fyy - fxy ** 2 > 0
        name = "I4" if k == 0 else "I6"
        hess[name] = {"value - card": mp.nstr(val0 - want, 3), "xx": mp.nstr(fxx, 6), "yy": mp.nstr(fyy, 6),
                      "xy": mp.nstr(fxy, 3), "positive definite": pd}
        ok = ok and abs(val0 - want) < mp.mpf(10) ** -9 and pd
    out["minima"] = hess
    mp.mp.dps = 45
    if rep is not None:
        rep["U5"] = out
    return bool(ok)


# ---------------------------------------------------------------- the run
UFN = {"U1": u1, "U2": u2, "U3": u3, "U4": u4, "U5": u5}


def run(only, plant=None, rep=None):
    res = {}
    t_only = [p for p in only if p in TPARTS]
    if t_only:
        core_ok = hashlib.sha256((HERE / "q0017_core.py").read_bytes()).hexdigest() == CORE_SHA
        tres = Q.run(t_only, plant if plant in TPARTS else None)
        for p in t_only:
            res[p] = bool(tres[p]) and core_ok
        if rep is not None:
            rep["core pinned"] = core_ok
    for p in only:
        if p in UFN:
            res[p] = UFN[p](plant, rep)
    return res


def main():
    if PLANT:
        held = run([PLANT], PLANT)[PLANT]
        print("plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {p: not run([p], p)[p] for p in PARTS}
        print("CONTROL: each planted check fails: %s (%s)" % (all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    res = run(PARTS, None, rep)
    say("core pinned %s" % rep["core pinned"])
    say("U1 character defects %s: %s" % (rep["U1"], res["U1"]))
    say("U2 Delta_{2m} %s: %s" % (rep["U2"], res["U2"]))
    say("U3 [W_+, W_-] = 0 (dim, holds) %s: %s" % (rep["U3"], res["U3"]))
    say("U4 Leg(5) %s: %s" % (rep["U4"], res["U4"]))
    say("U5 Phi^Siegel %s: %s" % (rep["U5"], res["U5"]))
    say("VERDICT: the card holds where this seat checks it (T1-T4, U1-U5): %s; %s" % (all(res.values()), res))


if __name__ == "__main__":
    main()
