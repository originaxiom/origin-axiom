#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0177 (fam3-v1-high-02; new; roadmap step 3: the two-register cusp
boundary-flux domain theorem, the cross-register Hom vanishing, and the Fix(C) Schur-complement handedness erasure). A
second computation in this seat's own code. The E_8 registers reuse this seat's PEER_Q0178 check, copied in with its
own core (q0178_core.py, q0146_core.py; SHA-256 pinned below). Nothing of the producer's is read or run; main's census
file is not opened (the presentations are inline on the card).

    python3 relays/chat1_2026-12-02_peer_q0177/q0177_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0177/q0177_check.py --control    # each plant alone in turn; exits 1 if all
                                                                           # are caught
    python3 relays/chat1_2026-12-02_peer_q0177/q0177_check.py --plant E3   # one plant alone; exits 1 if caught

THE CARD (unmasked). Collar metric du^2 + exp(-2u)(dx_1^2 + dx_2^2), coframe e^0 = du, e^1 = exp(-u) dx_1, e^2 = exp(-u)
dx_2; the Cartan forms omega_{1,0} = -exp(-u) dx_1, omega_{2,0} = -exp(-u) dx_2, omega_{1,2} = 0; Pauli (sigma_3,
sigma_1, sigma_2) along (e^0, e^1, e^2); Gamma_mu = (1/4) omega_{ab,mu} sigma^a sigma^b gives Gamma_u = 0, Gamma_a =
-(1/2) exp(-u) sigma_a sigma_3; D_cusp = i(sigma_3 (d_u - 1) + exp(u)(sigma_1 d_1 + sigma_2 d_2)); Phi = exp(-u) Psi
turns it into D_flat = i(sigma_3 d_u + exp(u)(sigma_1 d_1 + sigma_2 d_2)); the Lagrange identity; on modes k != 0
the solutions exp(+-2 pi |k| exp(u)), one in L^2. The E_8 registers as Q0178 defines them (sheet 0 = register 1,
sheet 1 = register 2 when D_5 surjections exist), d_0 = max(#(0, 10), #(10, 10)): [8] -> [0] on m004 and s447, [8] on
m015 (no D_5 surjection), U(d_0) of real dimension d_0^2. Hom from register 1's C^16 to register 2's C^0 is 0. On the
normalised O_27 (the 72 solutions of x^2 + y^2 + z^2 = 3xyz mod 9 reached from (1, 1, 1) by C(x, y, z) = (y, z, x)
and sigma(x, y, z) = (3yz - x mod 9, z, y)), |G_3| = 216, |Stab(1, 1, 1)| = 3; B_j = Ind_H^G(chi_j), j = 0, 1, 2;
L_j = 8 I_72 - W_6(B_j) over Q(omega); Fix(C) = {(1, 1, 1), (4, 4, 4), (7, 7, 7)}; S = L_FF - L_FB L_BB^-1 L_BF;
W_tri(S) = S_01 S_12 S_20.

READINGS. W_6 = L + R + X + L^-1 + R^-1 + X^-1 with L = sigma C^2, R = sigma C, X = C L C^-1 (this seat's PEER_Q0154
reading of the card family's W_6; this card does not write it out). H = Stab(1, 1, 1) = <C>, chi_j(C^k) = omega^(jk),
omega = exp(2 pi i / 3); the induced matrices rho(g)_{gv, v} = chi_j(t_gv^-1 g t_v) for coset representatives t_v
chosen by a breadth-first tree (W_tri does not depend on that choice). Q(omega) is carried as pairs (a, b) = a + b
omega, as 2 x 2 rational blocks, so the elimination is a 138 x 138 rational solve (python-flint). Fix(C)'s order is
(1, 1, 1), (4, 4, 4), (7, 7, 7). "Model collar spectral zero-mode jump 8 -> 4 -> 0" is not defined in the card's
visible text: not checked.

WHAT THIS SEAT KNEW BEFORE: PEER_Q0178 (the registers: 8 -> 0 on m004 and s447, 8 on m015, forced by the definitions),
PEER_Q0019 and PEER_Q0157 (the same setup on m004 and the three); PEER_Q0154 and PEER_Q0173 (Schur complements onto
Fix(C) on O_27, O_81, Q_216; Fix(C)'s t-coordinates 3, 12, 21 on O_27, i.e. 1, 4, 7 here). The Cartan forms of the
upper half-space metric are classical. Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it iff E1 to E3 hold:
  E1. (sympy) The torsion-free metric-compatible Cartan forms, solved for, are unique and are the card's; Gamma_u = 0
      and Gamma_a = -(1/2) exp(-u) sigma_a sigma_3; D_cusp acting on a generic spinor is the card's; exp(-u) D_cusp
      exp(u) = D_flat; the Lagrange identity holds for generic spinors; for k != 0 the matrix -2 pi i sigma_3 (k_1
      sigma_1 + k_2 sigma_2) has eigenvalues +-2 pi |k|, so exp(lambda exp(u)) v solves D_flat Phi = 0 for each
      eigenpair, exactly one in L^2((u_0, inf)).
  E2. On every parabolic SL(2, F_25) surjection of each root (Q0178's enumeration), d_0 = 8 on register 1; on register
      2, which m004 and s447 have (D_5 surjections) and m015 has not, d_0 = 0; so U(8) of real dimension 64 on m015's
      register 1, a single self-adjoint extension on register 2, and Hom(C^16, C^(2 d_0)) of dimension 0.
  E3. 72 vertices, each a solution mod 9; |G_3| = 216; |Stab(1, 1, 1)| = 3 and it is <C>; Fix(C) is the three named;
      for j = 0, 1, 2 the Schur complement S(B_j) is Hermitian and positive definite (its leading minors positive);
      W_tri(B_1) and W_tri(B_2) have zero sqrt(-3) part and are equal.
  A failure is a fault in the card as this seat reads it, or in this seat's reading or code; the note says which.
Reported, not judged: W_tri for j = 0, 1, 2.

PLANTS (--plant E# runs that part alone, exits 1 if caught; --control runs each alone in turn): E1 the coframe e^1 =
exp(+u) dx_1; E2 the sheet's spinor shift 10 in place of 5; E3 L_j = -8 I - W_6 (not positive).

RUN 2 (2026-12-02). Run 1 printed E1's Lagrange identity False: sympy leaves conjugate(Derivative(f)) unsimplified for
a real function f, so the difference did not cancel (a code fault, diagnosed after the run). Run 2 replaces conjugate(z)
by z inside the inner product, every function there being real. Nothing else changed; the condition is as written.

NOT CHECKED HERE: the model collar zero-mode jump 8 -> 4 -> 0 (not defined in the visible text); von Neumann's
classification itself (U(d_0) of dimension d_0^2 is taken as the standard count); the census file; P-876, P-887, S01,
Q0008; the card's referee, control and seals.
"""
import hashlib
import pathlib
import sys

_argv = sys.argv
sys.argv = sys.argv[:1]
import q0178_core as V  # noqa: E402  (this seat's PEER_Q0178 check, copied in)
sys.argv = _argv

import flint  # noqa: E402
import sympy as sp  # noqa: E402
from sympy.combinatorics import Permutation, PermutationGroup  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
SHAS = {"q0178_core.py": "11f9cba59ce5d6fbef5573d81750a3f12160f18cb09547cb8bfb95d0b4005ee6",
        "q0146_core.py": "aa3c22fece7b1b6af1569f5bc09744d67e0b7c3fd527098accddd57865d3b0d7"}
PARTS = ["E1", "E2", "E3"]
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- E1: the collar's spin geometry
def e1(plant=None):
    u, x1, x2 = sp.symbols("u x1 x2", real=True)
    X = [u, x1, x2]
    s1 = sp.Matrix([[0, 1], [1, 0]])
    s2 = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    s3 = sp.Matrix([[1, 0], [0, -1]])
    SIG = [s3, s1, s2]                       # along e^0, e^1, e^2
    sg = 1 if plant == "E1" else -1
    E = [[1, 0, 0], [0, sp.exp(sg * u), 0], [0, 0, sp.exp(-u)]]   # e^a = E[a][mu] dx^mu
    # unknown omega_{ab} (a < b) = sum_mu w[(a, b)][mu] dx^mu; omega_{ba} = -omega_{ab}
    w = {(a, b): [sp.Symbol("w_%d%d_%d" % (a, b, m)) for m in range(3)] for a in range(3) for b in range(a + 1, 3)}

    def om(a, b, m):
        if a == b:
            return 0
        return w[(a, b)][m] if a < b else -w[(b, a)][m]
    eqs = []
    for a in range(3):
        for m in range(3):
            for n in range(m + 1, 3):
                # (de^a)_{mn} + sum_b (omega^a_b ^ e^b)_{mn} = 0 (Euclidean frame: omega^a_b = omega_{ab})
                de = sp.diff(E[a][n], X[m]) - sp.diff(E[a][m], X[n])
                wedge = sum(om(a, b, m) * E[b][n] - om(a, b, n) * E[b][m] for b in range(3))
                eqs.append(sp.simplify(de + wedge))
    unknowns = [s for v in w.values() for s in v]
    sol = sp.solve(eqs, unknowns, dict=True)
    unique = len(sol) == 1 and set(sol[0]) == set(unknowns)
    want = {(0, 1): [0, sp.exp(-u), 0], (0, 2): [0, 0, sp.exp(-u)], (1, 2): [0, 0, 0]}   # omega_{01} = -omega_{10}
    cartan = unique and all(sp.simplify(sol[0][w[k][m]] - want[k][m]) == 0 for k in w for m in range(3))
    if not unique:
        say("E1 the Cartan forms are not unique or not solved: False")
        return False
    W = {k: [sol[0][s] for s in v] for k, v in w.items()}

    def omv(a, b, m):
        if a == b:
            return 0
        return W[(a, b)][m] if a < b else -W[(b, a)][m]
    Gam = [sp.simplify(sum((sp.Rational(1, 4) * omv(a, b, m) * SIG[a] * SIG[b] for a in range(3) for b in range(3)),
                           sp.zeros(2, 2))) for m in range(3)]
    gam_ok = Gam[0] == sp.zeros(2, 2) and all(sp.simplify(Gam[k] + sp.exp(-u) / 2 * SIG[k] * s3) == sp.zeros(2, 2)
                                              for k in (1, 2))
    # D_cusp = i sigma^a e_a^mu (d_mu + Gamma_mu), e_a^mu the inverse frame
    Einv = sp.Matrix(E).inv()
    p = [sp.Function("p%d" % i)(u, x1, x2) for i in range(2)]
    Psi = sp.Matrix(p)

    def D_cusp(F):
        out = sp.zeros(2, 1)
        for a in range(3):
            for m in range(3):
                if Einv[m, a] != 0:
                    out += sp.I * SIG[a] * Einv[m, a] * (sp.diff(F, X[m]) + Gam[m] * F)
        return out

    def D_flat(F):
        return sp.I * (s3 * sp.diff(F, u) + sp.exp(u) * (s1 * sp.diff(F, x1) + s2 * sp.diff(F, x2)))
    card_cusp = sp.I * (s3 * (sp.diff(Psi, u) - Psi) + sp.exp(u) * (s1 * sp.diff(Psi, x1) + s2 * sp.diff(Psi, x2)))
    dc_ok = sp.simplify(D_cusp(Psi) - card_cusp) == sp.zeros(2, 1)
    conj_ok = sp.simplify(sp.exp(-u) * D_cusp(sp.exp(u) * Psi) - D_flat(Psi)) == sp.zeros(2, 1)
    # Lagrange identity with real and imaginary parts
    def rf(name):
        return sp.Function(name, real=True)(u, x1, x2)
    f = [[rf("a%d%d" % (s, i)) + sp.I * rf("b%d%d" % (s, i)) for i in range(2)] for s in range(2)]
    P1, P2 = sp.Matrix(f[0]), sp.Matrix(f[1])

    def ip(A, B):
        # every function here is real, so conjugate(Derivative(f)) = Derivative(f); sympy leaves it unsimplified (run 1)
        return (A.H * B)[0, 0].replace(sp.conjugate, lambda z: z)
    lhs = ip(D_flat(P1), P2) - ip(P1, D_flat(P2))
    rhs = -sp.I * sp.diff(ip(P1, s3 * P2), u) - sp.I * sp.exp(u) * (sp.diff(ip(P1, s1 * P2), x1) +
                                                                    sp.diff(ip(P1, s2 * P2), x2))
    lag_ok = sp.simplify(sp.expand(lhs - rhs)) == 0
    # modes k != 0
    k1, k2 = sp.symbols("k1 k2", real=True)
    A = -2 * sp.pi * sp.I * s3 * (k1 * s1 + k2 * s2)
    kk = sp.sqrt(k1 ** 2 + k2 ** 2)
    ev_ok = sp.simplify(A * A - 4 * sp.pi ** 2 * kk ** 2 * sp.eye(2)) == sp.zeros(2, 2) and sp.simplify(A.trace()) == 0
    sols_ok, l2 = True, 0
    for sgn in (1, -1):
        lam = sgn * 2 * sp.pi * kk
        v = (A + lam * sp.eye(2))[:, 0]
        Phi = sp.exp(lam * sp.exp(u)) * v * sp.exp(2 * sp.pi * sp.I * (k1 * x1 + k2 * x2))
        sols_ok = sols_ok and v != sp.zeros(2, 1) and sp.simplify(D_flat(Phi)) == sp.zeros(2, 1)
        l2 += int(sgn < 0)
    ok = cartan and gam_ok and dc_ok and conj_ok and lag_ok and ev_ok and sols_ok and l2 == 1
    say("E1 Cartan forms unique and the card's %s; Gamma %s; D_cusp %s; exp(-u) D_cusp exp(u) = D_flat %s; Lagrange "
        "identity %s; mode eigenvalues +-2 pi |k| %s, both solve D_flat Phi = 0 %s, %d in L^2: %s"
        % (cartan, gam_ok, dc_ok, conj_ok, lag_ok, ev_ok, sols_ok, l2, ok))
    return ok


# ---------------------------------------------------------------- E2: the registers
def e2(plant=None):
    cores = all(hashlib.sha256((HERE / n).read_bytes()).hexdigest() == h for n, h in SHAS.items())
    w_reps, weil, planes, spin = V.weights()
    lists = w_reps == V.W_REPS_CARD and weil == V.WEIL_CARD and planes == V.PLANES_CARD and len(spin) == 64
    rp = "V5" if plant == "E2" else None
    out, ok = {}, cores and lists
    for n in V.CARD:
        R, mer, lon = V.CARD[n]
        d5 = V.C.surj(R, mer, lon, *V.C.d5())[0]
        _, _, _, mu_hom, lon_hom = V.periph_words(n)
        d0 = {1: set(), 2: set()}
        count = 0
        for im in V.para_surj(R, mer):
            um = V.unip(V.C.ev(mu_hom, im, V.C.mm, V.C._Inv()))
            ul = V.unip(V.C.ev(lon_hom, im, V.C.mm, V.C._Inv()))
            r = V.ratio(ul[1], um[1])
            count += 1
            d0[1].add(V.registers(um[0], ul[0], V.C.FE[r], 0, weil, spin, rp)["d0"])
            if d5 > 0:
                d0[2].add(V.registers(um[0], ul[0], V.C.FE[r], 1, weil, spin, rp)["d0"])
        out[n] = (count, d5, sorted(d0[1]), sorted(d0[2]))
        ok = ok and count > 0 and d0[1] == {8}
        ok = ok and (d0[2] == {0} if n in ("m004", "s447") else (d5 == 0 and d0[2] == set()))
    dims = {"m015 U(8)": 8 * 8, "Hom(C^16, C^0)": 16 * 2 * 0}
    ok = ok and dims["m015 U(8)"] == 64 and dims["Hom(C^16, C^0)"] == 0
    say("E2 cores pinned %s, lists %s; (parabolic surjections, D_5 surjections, d_0 on register 1, on register 2) %s; "
        "dimensions %s: %s" % (cores, lists, out, dims, ok))
    return ok


# ---------------------------------------------------------------- E3: Fix(C) on the normalised O_27
def qmul(x, y):
    """(a + b w)(c + d w), w^2 = -1 - w, exact rationals"""
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)


def qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qconj(x):
    a, b = x            # conj(w) = w^2 = -1 - w
    return (a - b, -b)


def e3(plant=None):
    M = 9

    def Cm(v):
        return (v[1], v[2], v[0])

    def sg(v):
        return ((3 * v[1] * v[2] - v[0]) % M, v[2], v[1])
    pts, frontier = [(1, 1, 1)], [(1, 1, 1)]
    seen = {(1, 1, 1)}
    while frontier:
        nxt = []
        for v in frontier:
            for f in (Cm, sg):
                w = f(v)
                if w not in seen:
                    seen.add(w)
                    pts.append(w)
                    nxt.append(w)
        frontier = nxt
    idx = {v: i for i, v in enumerate(pts)}
    n = len(pts)
    on = all((x * x + y * y + z * z - 3 * x * y * z) % M == 0 for x, y, z in pts)
    pC = [idx[Cm(v)] for v in pts]
    pS = [idx[sg(v)] for v in pts]
    PC, PS = Permutation(pC), Permutation(pS)
    G = PermutationGroup([PC, PS])
    base = idx[(1, 1, 1)]
    stab = G.stabilizer(base)
    Hel = [Permutation(list(range(n))), PC, PC ** 2]
    stab_ok = stab.order() == 3 and all(h in Hel for h in stab.elements)
    fixC = sorted(v for v in pts if Cm(v) == v)
    # coset representatives by a breadth-first tree: t_v (as permutations) with t_v(base) = v
    t = {base: Permutation(list(range(n)))}
    order = [base]
    i = 0
    while i < len(order):
        v = order[i]
        for g in (PC, PS):
            wv = g(v)
            if wv not in t:
                t[wv] = t[v] * g                          # sympy: (p * q)(x) = q(p(x)); t[v] then g
                order.append(wv)
        i += 1
    assert all(t[v](base) == v for v in t)
    # L = sigma C^2, R = sigma C, X = C L C^-1, as maps on the points
    Lmap = [idx[sg(Cm(Cm(v)))] for v in pts]
    Rmap = [idx[sg(Cm(v))] for v in pts]
    Lp, Rp = Permutation(Lmap), Permutation(Rmap)
    Cinv = [pC.index(k) for k in range(n)]
    Xmap = [pC[Lmap[Cinv[k]]] for k in range(n)]          # X = C L C^-1
    Xp = Permutation(Xmap)
    gens = [Lp, Rp, Xp, Lp ** -1, Rp ** -1, Xp ** -1]
    w3 = {0: (1, 0), 1: (0, 1), 2: (-1, -1)}                # omega^k as pairs
    results, ok = {}, on and n == 72 and G.order() == 216 and stab_ok and fixC == [(1, 1, 1), (4, 4, 4), (7, 7, 7)]
    F = [idx[v] for v in fixC]
    Bk = [k for k in range(n) if k not in F]
    for j in (0, 1, 2):
        Wm = [[(0, 0)] * n for _ in range(n)]
        for g in gens:
            for v in range(n):
                gv = g(v)
                h = (t[v] * g) * (t[gv] ** -1)                # sympy: apply t_v, then g, then t_gv^-1
                k = Hel.index(h)
                Wm[gv][v] = qadd(Wm[gv][v], w3[(j * k) % 3])
        c = -8 if plant == "E3" else 8
        Lj = [[qadd((c if r == s else 0, 0), (-Wm[r][s][0], -Wm[r][s][1])) for s in range(n)] for r in range(n)]
        herm = all(Lj[r][s] == qconj(Lj[s][r]) for r in range(n) for s in range(n))

        def block(rows, cols):
            m = flint.fmpq_mat(2 * len(rows), 2 * len(cols))
            for a, r in enumerate(rows):
                for b, s in enumerate(cols):
                    x, y = Lj[r][s]
                    m[2 * a, 2 * b], m[2 * a, 2 * b + 1] = x, -y
                    m[2 * a + 1, 2 * b], m[2 * a + 1, 2 * b + 1] = y, x - y
            return m
        LFF, LFB, LBF, LBB = block(F, F), block(F, Bk), block(Bk, F), block(Bk, Bk)
        Sm = LFF - LFB * LBB.solve(LBF)
        S = [[(Sm[2 * a, 2 * b], Sm[2 * a + 1, 2 * b]) for b in range(3)] for a in range(3)]
        s_herm = all(S[a][b] == qconj(S[b][a]) for a in range(3) for b in range(3))
        m1 = S[0][0]
        m2 = qadd(qmul(S[0][0], S[1][1]), qmul((-1, 0), qmul(S[0][1], S[1][0])))
        det = (0, 0)
        for perm, sgn in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1),
                          ((1, 0, 2), -1)):
            term = qmul(qmul(S[0][perm[0]], S[1][perm[1]]), S[2][perm[2]])
            det = qadd(det, (sgn * term[0], sgn * term[1]))
        pd = all(m[1] == 0 and m[0] > 0 for m in (m1, m2, det))
        Wt = qmul(qmul(S[0][1], S[1][2]), S[2][0])
        results[j] = {"Hermitian": herm and s_herm, "pd": pd, "W_tri": Wt}
    rational = all(results[j]["W_tri"][1] == 0 for j in (1, 2))
    equal = results[1]["W_tri"] == results[2]["W_tri"]
    ok = ok and all(results[j]["Hermitian"] and results[j]["pd"] for j in (0, 1, 2)) and rational and equal
    dens = {}
    for j in (0, 1, 2):
        a, b = results[j]["W_tri"]
        dens[j] = str(a) + (" + (%s) omega" % b if b else "")
    say("E3 %d vertices on the cubic mod 9 %s; |G_3| = %d; Stab(1, 1, 1) = <C> %s; Fix(C) %s; S(B_j) Hermitian and "
        "positive definite %s; W_tri(B_1), W_tri(B_2) without sqrt(-3) part %s and equal %s (reported: W_tri for "
        "j = 0, 1, 2: %s): %s"
        % (n, on, G.order(), stab_ok, fixC, {j: results[j]["Hermitian"] and results[j]["pd"] for j in (0, 1, 2)},
           rational, equal, dens, ok))
    return ok


def run(only, plant=None):
    fn = {"E1": e1, "E2": e2, "E3": e3}
    return {p: fn[p](plant) for p in only}


def main():
    if PLANT:
        held = run([PLANT], PLANT)[PLANT]
        print("plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {p: not run([p], p)[p] for p in PARTS}
        print("CONTROL: each planted check fails: %s (%s)" % (all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    res = run(PARTS)
    say("VERDICT: the card holds where this seat checks it (E1-E3): %s; %s" % (all(res.values()), res))


if __name__ == "__main__":
    main()
