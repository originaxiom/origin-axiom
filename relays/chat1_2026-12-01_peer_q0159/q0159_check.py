"""Peer check of Q0159 (stated commit 2448a7dfd; the record's commit is in the note), by fam1-v1-unset-03, the web
seat: the dimension-gate card (roadmap step 7, on which this seat is named cold reader). This check is the
computational part: it re-derives the card's mathematical claims in other code. The cold read of whether the card
answers step 7 is a separate writing, not this script.

DEFINITIONS, the card's (line 11, unmasked). sigma = [[2, 1], [1, 1]], P_+ = [[0, 1], [-1, 0]], P_- = [[1, -1], [0,
-1]]; Pauli sigma_k over Q(i), omega_3 = -i sigma_1 sigma_2 sigma_3; Weyl gamma^0 = [[0, I], [I, 0]], gamma^k = [[0,
sigma_k], [-sigma_k, 0]], gamma_5 = i gamma^0 gamma^1 gamma^2 gamma^3; A(M) = {G : G X + X G = 0 for X in M}; Herm_2
with det X = x_0^2 - x_1^2 - x_2^2 - x_3^2 under X -> g X g^H, det g = 1; Riley's A = [[1, 1], [0, 1]], B = [[1, 0],
[-omega, 1]], omega^2 + omega + 1 = 0; so(1, 3) by [J_a, J_b] = e_abc J_c, [J_a, K_b] = e_abc K_c, [K_a, K_b] = -e_abc
J_c; principal sl_2 by 2 J_3(w) = 2 rho^vee . w on Bourbaki E_6 and E_8; the two A_2 of e_6(C): <a_0, a_2> and <a_4,
a_5>, H^(m) = 2(h_p + h_q); ds_4^2 = eps dtau^2 + a(tau)^2 gamma_ij, gamma_ij = x_3^-2 delta_ij (K_3 = -1, Poincare
chart). READINGS (this seat's): a_0..a_5 are Bourbaki's alpha_1..alpha_6 counted from 0 (the only reading under which
the two A_2 are orthogonal, as the card says; with a_0 the extended root they are not); the joint centralizer is
counted by sl_2 x sl_2 characters, not by brackets: n_00 = m(0, 0) - m(2, 0) - m(0, 2) + m(2, 2) over e_6's bi-weights
(the Cartan at (0, 0)), which is the number of trivial summands; the 27 is the Weyl orbit of the minuscule weight
omega_1.

CONDITION (written before any run; each D holds or the verdict is False):
D0 in this seat's census import (hash pinned) m004, m015 and s447 each have two generators and one relator, so the
   presentation complex has chi = 1 - 2 + 1 = 0; whether the relators are the card's strings is reported.
D1 P_+ sigma P_+^-1 = sigma^-1 with det P_+ = 1, and P_- sigma P_-^-1 = sigma^-1 with det P_- = -1.
D2 omega_3 = I_2; dim A({sigma_1, sigma_2, sigma_3}) = 0 in M_2(C); {gamma^mu, gamma^nu} = 2 eta^{mu nu} I_4 with eta =
   diag(1, -1, -1, -1); dim A({gamma^mu}) = 1, with gamma_5 in it and gamma_5^2 = I_4; the dimension is still 1 after
   conjugating all four by a fixed integer matrix.
D3 det(g X g^H) - |det g|^2 det X expands to 0 for symbolic g and Hermitian X, and det X = x_0^2 - x_1^2 - x_2^2 -
   x_3^2; for A, B (omega = (-1 + i sqrt 3)/2) the commutant in M_2(C) has dimension 1 (the scalars), its traceless
   part 0.
D4 real 4 x 4 matrices J_a (rotations), K_a (boosts) satisfy the card's three relations, preserve eta (X^T eta + eta X
   = 0) and are linearly independent (so the relations are so(1, 3)'s); tr(X [Y, Z]) = tr([X, Y] Z) for symbolic 3 x 3
   X, Y, Z; -tr(X^2) is the sum of squares of the entries' real and imaginary parts for symbolic skew-Hermitian 3 x 3
   X. With [K_1, K_2] = -J_3 and [J_3, K_1] = K_2 these give |rho J_3|^2 = -|rho K_2|^2 for any rho into u(N), and
   cyclically every generator maps to 0.
D5 Bourbaki E_6 and E_8 have 36 and 120 positive roots; 2 J_3 is even on all 78 and 248 adjoint weights and on the
   27 weights of the orbit of omega_1 (27 of them); <a_0, a_2> and <a_4, a_5> are each A_2 and are orthogonal; the
   27's bi-weights (2(lambda_p + lambda_q))_m are all even; n_00 = 8.
D6 sympy: R_00 = -3 a''/a and R_ij = (2 K_3 - eps (a a'' + 2 a'^2)) gamma_ij, other components 0, for eps = +-1; for a
   constant no Lambda makes R = Lambda g; for a = tau, eps = -1 the Riemann tensor is 0, eps = +1 the Ricci tensor is
   not 0 and the Kretschmann scalar is 48/tau^4; R_00 = Lambda eps and R_11 = Lambda g_11 imply a'^2 = -eps(1 +
   Lambda a^2/3); a = cosh(s tau)/s (eps = 1, Lambda = -3 s^2), sinh(s tau)/s (eps = -1, Lambda = 3 s^2), tau (eps = -1,
   Lambda = 0) and sin(s tau)/s (eps = -1, Lambda = -3 s^2) solve R = Lambda g; for eps = 1 and Lambda >= 0 the right
   side of the first integral is negative for every real a, so 4 of the 6 cells admit real solutions.
Reported, not judged: the relator strings' equality; n_00's bi-weight table.

PLANTS (one wrong input per condition; --plant D# runs that one alone and exits 1 if caught; --control runs all and
exits 1 if every plant is caught): D0 m004's relator dropped. D1 P_+ = [[0, 1], [1, 0]]. D2 gamma^0 = I_4. D3 B
replaced by A. D4 [K_a, K_b] = +e_abc J_c (the compact so(4)) asked of the same matrices.
D5 A_2^(1) = <a_3, a_4> (alpha_4, alpha_5; not orthogonal to <a_0, a_2>). D6 gamma_ij = x_3^-1 delta_ij.

NOT CHECKED HERE: the Chevalley e_6 brackets with Frenkel-Kac signs and the 76,076-triple Jacobi check; the compact
e_6 Killing signature (0, 78) and the hom into compact e_6 (classical: a compact algebra embeds in some u(N));
Herm_2's radial level and the H^3 statement beyond D3; the 1 + 2 = 3 dimension counts (arithmetic); the chart change
tau = exp(s); "4 explicit unforced structural choices" (a reading, not a computation); the card's script, referee,
controls, seals; main's census file (this seat's own import is used); the premises B428 to B1708, P-276, P-289, P-490,
P-719, P-887, Q0008.

PRIOR, before the run: the facts are classical (no finite-dimensional unitary representation of a noncompact simple
Lie algebra but the trivial; Milne's cone; FRW with hyperbolic slices; principal sl_2 integrality on adjoint
representations); this seat's census import (2026-12-01) and its PEER_Q0157 (m004, m015, s447); the roadmap's step 7
row, read through the mask today; the card via the mask. n_00 = 8 and the 27's bi-weights unknown here before the
run. Not blind to the mass ratios (W-L1); nothing here uses them.

RUNS. Run 1 (run1/) printed D6 False: on the cosh branch sympy's simplify left sinh(2 s tau) tanh(s tau) - cosh(2 s
tau) + 1, which is 0 (q0159_posthoc_d6.txt: 0 once rewritten in exp, and 0 at a rational test point). Run 2 changes only
the zero test of D6's comparisons (zero(): simplify, then simplify of the exp rewrite); the condition is as written.

Decisive lines print booleans and integers only. Standard library and sympy.
"""
import hashlib
import itertools
import json
import pathlib
import sys
from fractions import Fraction

import sympy as sp

PLANTS = ("D0", "D1", "D2", "D3", "D4", "D5", "D6")
ARGS = sys.argv[1:]
PLANT = ARGS[1] if len(ARGS) == 2 and ARGS[0] == "--plant" and ARGS[1] in PLANTS else None
CONTROL = ARGS == ["--control"]
if ARGS and not PLANT and not CONTROL:
    sys.exit("usage: q0159_check.py [--plant D#] [--control]")

HERE = pathlib.Path(__file__).resolve().parent
CEN = HERE.parent / "chat1_2026-12-01_census_import" / "census_snappy.json"
CEN_SHA = "57379c1eabedb3f1280d2ee7ba5daec4e642c706547a54644f8063a6b9c89617"
CARD_SPINES = {"m004": "aaabABBAb", "m015": "abbAAbbaBBB", "s447": "aabbbbaabbbbABBBAbbbb"}


def d0(plant=None):
    raw = CEN.read_bytes()
    pinned = hashlib.sha256(raw).hexdigest() == CEN_SHA
    M = {m["name"]: m for m in json.loads(raw)["manifolds"]}
    rels = {n: list(M[n]["relators"]) for n in CARD_SPINES}
    if plant == "D0":
        rels["m004"] = []
    chi = {n: 1 - len(M[n]["generators"]) + len(rels[n]) for n in CARD_SPINES}
    same = {n: rels[n] == [CARD_SPINES[n]] for n in CARD_SPINES}
    ok = pinned and all(len(M[n]["generators"]) == 2 and len(rels[n]) == 1 and chi[n] == 0 for n in CARD_SPINES)
    return ok, dict(pinned=pinned, chi=chi, same=same)


def d1(plant=None):
    s = sp.Matrix([[2, 1], [1, 1]])
    Pp = sp.Matrix([[0, 1], [1, 0]]) if plant == "D1" else sp.Matrix([[0, 1], [-1, 0]])
    Pm = sp.Matrix([[1, -1], [0, -1]])
    a = Pp * s * Pp.inv() == s.inv() and Pp.det() == 1
    b = Pm * s * Pm.inv() == s.inv() and Pm.det() == -1
    return a and b, dict(plus=a, minus=b)


def anti_dim(fam):
    n = fam[0].shape[0]
    cols = []
    for k in range(n * n):
        E = sp.zeros(n, n)
        E[k // n, k % n] = 1
        cols.append(sp.Matrix.vstack(*[(E * X + X * E).reshape(n * n, 1) for X in fam]))
    return n * n - sp.Matrix.hstack(*cols).rank(simplify=True)


def d2(plant=None):
    I, Z2, E2 = sp.I, sp.zeros(2, 2), sp.eye(2)
    s1, s2, s3 = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I], [I, 0]]), sp.Matrix([[1, 0], [0, -1]])
    w3 = sp.simplify(-I * s1 * s2 * s3) == E2
    dp = anti_dim([s1, s2, s3])
    g0 = sp.eye(4) if plant == "D2" else sp.Matrix(sp.BlockMatrix([[Z2, E2], [E2, Z2]]))
    gs = [g0] + [sp.Matrix(sp.BlockMatrix([[Z2, s], [-s, Z2]])) for s in (s1, s2, s3)]
    eta = sp.diag(1, -1, -1, -1)
    cliff = all(sp.simplify(gs[m] * gs[n] + gs[n] * gs[m] - 2 * eta[m, n] * sp.eye(4)) == sp.zeros(4, 4)
                for m in range(4) for n in range(4))
    g5 = sp.simplify(I * gs[0] * gs[1] * gs[2] * gs[3])
    in_a = all(sp.simplify(g5 * X + X * g5) == sp.zeros(4, 4) for X in gs) and sp.simplify(g5 * g5) == sp.eye(4)
    dw = anti_dim(gs)
    S = sp.Matrix([[1, 2, 0, 1], [0, 1, 3, 0], [1, 0, 1, 2], [0, 1, 0, 1]])
    ds = anti_dim([S * X * S.inv() for X in gs]) if S.det() != 0 else None
    ok = w3 and dp == 0 and cliff and in_a and dw == 1 and ds == 1
    return ok, dict(w3=w3, dp=dp, cliff=cliff, g5=in_a, dw=dw, ds=ds)


def d3(plant=None):
    al, be, ga, de = sp.symbols("alpha beta gamma delta")
    x0, x1, x2, x3 = sp.symbols("x0:4", real=True)
    g = sp.Matrix([[al, be], [ga, de]])
    X = sp.Matrix([[x0 + x3, x1 - sp.I * x2], [x1 + sp.I * x2, x0 - x3]])
    gh = g.conjugate().T
    inv = sp.expand((g * X * gh).det() - g.det() * sp.conjugate(g.det()) * X.det()) == 0
    form = sp.expand(X.det() - (x0 ** 2 - x1 ** 2 - x2 ** 2 - x3 ** 2)) == 0
    om = sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2
    A = sp.Matrix([[1, 1], [0, 1]])
    B = A if plant == "D3" else sp.Matrix([[1, 0], [-om, 1]])
    root = sp.expand(om ** 2 + om + 1) == 0
    cols, cols_t = [], []
    for k in range(4):
        E = sp.zeros(2, 2)
        E[k // 2, k % 2] = 1
        c = sp.Matrix.vstack((E * A - A * E).reshape(4, 1), (E * B - B * E).reshape(4, 1))
        cols.append(c)
        cols_t.append(sp.Matrix.vstack(c, sp.Matrix([[E.trace()]])))
    dc = 4 - sp.Matrix.hstack(*cols).rank(simplify=True)
    dt = 4 - sp.Matrix.hstack(*cols_t).rank(simplify=True)
    ok = inv and form and root and dc == 1 and dt == 0
    return ok, dict(inv=inv, form=form, root=root, dc=dc, dt=dt)


def eps3(a, b, c):
    return sp.LeviCivita(a, b, c)


def d4(plant=None):
    def emb(L):
        M = sp.zeros(4, 4)
        M[1:, 1:] = L
        return M
    J = [emb(sp.Matrix(3, 3, lambda b, c: -eps3(a, b, c))) for a in range(3)]
    K = []
    for a in range(3):
        M = sp.zeros(4, 4)
        M[0, a + 1] = M[a + 1, 0] = 1
        K.append(M)
    br = lambda X, Y: X * Y - Y * X
    sk = 1 if plant == "D4" else -1
    rel = all(br(J[a], J[b]) == sum((eps3(a, b, c) * J[c] for c in range(3)), sp.zeros(4, 4)) and
              br(J[a], K[b]) == sum((eps3(a, b, c) * K[c] for c in range(3)), sp.zeros(4, 4)) and
              br(K[a], K[b]) == sum((sk * eps3(a, b, c) * J[c] for c in range(3)), sp.zeros(4, 4))
              for a in range(3) for b in range(3))
    eta = sp.diag(1, -1, -1, -1)
    pres = all(X.T * eta + eta * X == sp.zeros(4, 4) for X in J + K)
    indep = sp.Matrix.hstack(*[X.reshape(16, 1) for X in J + K]).rank() == 6
    Xs = [sp.Matrix(3, 3, sp.symbols("%s0:9" % t)) for t in "xyz"]
    cyc = sp.expand((Xs[0] * br(Xs[1], Xs[2])).trace() - (br(Xs[0], Xs[1]) * Xs[2]).trace()) == 0
    a_ = sp.symbols("a0:9", real=True)
    b_ = sp.symbols("b0:9", real=True)
    Sk = sp.zeros(3, 3)
    for i in range(3):
        for j in range(3):
            if i < j:
                Sk[i, j] = a_[3 * i + j] + sp.I * b_[3 * i + j]
                Sk[j, i] = -a_[3 * i + j] + sp.I * b_[3 * i + j]
            elif i == j:
                Sk[i, i] = sp.I * b_[3 * i + i]
    sq = sum((sp.re(Sk[i, j]) ** 2 + sp.im(Sk[i, j]) ** 2 for i in range(3) for j in range(3)), 0)
    norm = sp.expand(-(Sk * Sk).trace() - sq) == 0 and (Sk.H + Sk) == sp.zeros(3, 3)
    k12 = br(K[0], K[1]) == -J[2] and br(J[2], K[0]) == K[1]
    ok = rel and pres and indep and cyc and norm and k12
    return ok, dict(rel=rel, pres=pres, indep=indep, cyc=cyc, norm=norm, k12=k12)


def cartan(n, edges):
    C = [[2 if i == j else 0 for j in range(n)] for i in range(n)]
    for i, j in edges:
        C[i][j] = C[j][i] = -1
    return C


E6 = cartan(6, [(0, 2), (2, 3), (3, 4), (4, 5), (1, 3)])          # Bourbaki: 1-3, 3-4, 4-5, 5-6, 2-4, from 0
E8 = cartan(8, [(0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (1, 3)])


def pos_roots(C):
    n = len(C)
    simple = [tuple(1 if i == k else 0 for i in range(n)) for k in range(n)]
    roots, layer = set(simple), list(simple)
    while layer:
        nxt = []
        for b in layer:
            for i in range(n):
                p = 0
                while tuple(b[j] - (p + 1) * (j == i) for j in range(n)) in roots:
                    p += 1
                q = p - sum(b[j] * C[j][i] for j in range(n))
                if q > 0:
                    c = tuple(b[j] + (j == i) for j in range(n))
                    if c not in roots:
                        roots.add(c)
                        nxt.append(c)
        layer = nxt
    return sorted(roots)


def dynkin(C, root):
    n = len(C)
    return [sum(C[i][j] * root[j] for j in range(n)) for i in range(n)]


def inverse(C):
    n = len(C)
    M = [[Fraction(C[i][j]) for j in range(n)] + [Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                M[r] = [x - M[r][c] * y for x, y in zip(M[r], M[c])]
    return [row[n:] for row in M]


def weyl_orbit(C, lam):
    n = len(C)
    seen, todo = {tuple(lam)}, [tuple(lam)]
    while todo:
        w = todo.pop()
        for i in range(n):
            if w[i]:
                v = tuple(w[j] - w[i] * C[i][j] for j in range(n))
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
    return sorted(seen)


def d5(plant=None):
    r6, r8 = pos_roots(E6), pos_roots(E8)
    even_adj = all((2 * sum(r)) % 2 == 0 for r in r6 + r8)
    Ci = inverse(E6)
    orb = weyl_orbit(E6, [1, 0, 0, 0, 0, 0])
    rootc = [[sum(Fraction(w[j]) * Ci[j][k] for j in range(6)) for k in range(6)] for w in orb]
    two_j = [2 * sum(c) for c in rootc]
    even27 = all(t.denominator == 1 and t.numerator % 2 == 0 for t in two_j)
    A0 = (0, 2)
    A1 = (3, 4) if plant == "D5" else (4, 5)
    is_a2 = all(E6[p][q] == -1 for p, q in (A0, A1))
    orth = all(E6[i][j] == 0 for i in A0 for j in A1)
    bi27 = [(2 * (w[A0[0]] + w[A0[1]]), 2 * (w[A1[0]] + w[A1[1]])) for w in orb]
    ev_bi = all(a % 2 == 0 and b % 2 == 0 for a, b in bi27)
    m = {(0, 0): 6}
    for r in r6:
        for s in (1, -1):
            dl = [s * x for x in dynkin(E6, r)]
            key = (2 * (dl[A0[0]] + dl[A0[1]]), 2 * (dl[A1[0]] + dl[A1[1]]))
            m[key] = m.get(key, 0) + 1
    n00 = m.get((0, 0), 0) - m.get((2, 0), 0) - m.get((0, 2), 0) + m.get((2, 2), 0)
    ok = len(r6) == 36 and len(r8) == 120 and even_adj and len(orb) == 27 and even27 and is_a2 and orth and \
        ev_bi and n00 == 8
    return ok, dict(r6=len(r6), r8=len(r8), even_adj=even_adj, n27=len(orb), even27=even27, a2=is_a2, orth=orth,
                    ev_bi=ev_bi, n00=n00, table=sorted(m.items()))


TAU, X1, X2, X3 = sp.symbols("tau x1 x2 x3", positive=True)
CO = (TAU, X1, X2, X3)


def curvature(g):
    gi = g.inv()
    n = 4
    Gam = [[[sp.simplify(sum(gi[a, e] * (sp.diff(g[e, b], CO[c]) + sp.diff(g[e, c], CO[b]) - sp.diff(g[b, c], CO[e]))
                             for e in range(n)) / 2) for c in range(n)] for b in range(n)] for a in range(n)]
    Rup = {}
    for a, b, c, d in itertools.product(range(n), repeat=4):
        v = sp.diff(Gam[a][d][b], CO[c]) - sp.diff(Gam[a][c][b], CO[d]) + \
            sum(Gam[a][c][e] * Gam[e][d][b] - Gam[a][d][e] * Gam[e][c][b] for e in range(n))
        Rup[(a, b, c, d)] = v
    Ric = sp.Matrix(n, n, lambda b, d: sp.simplify(sum(Rup[(a, b, a, d)] for a in range(n))))
    Rdn = {(a, b, c, d): sum(g[a, e] * Rup[(e, b, c, d)] for e in range(n)) for a, b, c, d in Rup}
    kre = sp.simplify(sum(Rdn[k] ** 2 * gi[k[0], k[0]] * gi[k[1], k[1]] * gi[k[2], k[2]] * gi[k[3], k[3]]
                          for k in Rdn))
    flat = all(sp.simplify(v) == 0 for v in Rdn.values())
    return Ric, kre, flat


def zero(x):
    """an expression is 0: simplify, then simplify after rewriting in exp (run 2; run 1 used simplify alone)"""
    return sp.simplify(x) == 0 or sp.simplify(sp.simplify(x).rewrite(sp.exp)) == 0


def metric(e, a, plant=None):
    gam = 1 / X3 if plant == "D6" else 1 / X3 ** 2
    return sp.diag(e, a ** 2 * gam, a ** 2 * gam, a ** 2 * gam), gam


def d6(plant=None):
    af = sp.Function("a")(TAU)
    lam, s = sp.symbols("Lambda s", real=True)
    s = sp.Symbol("s", positive=True)
    out, ok = {}, True
    for e in (1, -1):
        g, gam = metric(e, af, plant)
        Ric, _, _ = curvature(g)
        ap, app = sp.diff(af, TAU), sp.diff(af, TAU, 2)
        want00 = -3 * app / af
        wantii = (2 * (-1) - e * (af * app + 2 * ap ** 2)) * gam
        form = zero(Ric[0, 0] - want00) and all(zero(Ric[i, i] - wantii) for i in (1, 2, 3)) \
            and all(zero(Ric[i, j]) for i in range(4) for j in range(4) if i != j)
        A2, A1, A0 = sp.symbols("A2 A1 A0")
        r00 = Ric[0, 0].subs(sp.Derivative(af, (TAU, 2)), A2).subs(sp.Derivative(af, TAU), A1).subs(af, A0)
        r11 = (Ric[1, 1] / gam).subs(sp.Derivative(af, (TAU, 2)), A2).subs(sp.Derivative(af, TAU), A1).subs(af, A0)
        sol2 = sp.solve(sp.Eq(r00, lam * e), A2)
        Q = sp.Symbol("Q")
        fi = sp.solve(sp.Eq(sp.expand(r11.subs(A2, sol2[0])).subs(A1 ** 2, Q), lam * A0 ** 2), Q) if len(sol2) == 1 \
            else []
        first = len(fi) == 1 and zero(fi[0] - (-e * (1 + lam * A0 ** 2 / 3)))
        c = sp.Symbol("c", positive=True)
        gc, _ = metric(e, c, plant)
        Rc, _, _ = curvature(gc)
        unwarped = not sp.solve([sp.Eq(Rc[0, 0], lam * gc[0, 0]), sp.Eq(Rc[1, 1], lam * gc[1, 1])], lam, dict=True)
        gl, _ = metric(e, TAU, plant)
        Rl, kl, fl = curvature(gl)
        cone = fl if e == -1 else (not fl and Rl != sp.zeros(4, 4) and zero(kl - 48 / TAU ** 4))
        out[e] = dict(form=form, first=first, unwarped=unwarped, cone=cone)
        ok = ok and form and first and unwarped and cone
    branches = [(1, -3 * s ** 2, sp.cosh(s * TAU) / s), (-1, 3 * s ** 2, sp.sinh(s * TAU) / s),
                (-1, 0, TAU), (-1, -3 * s ** 2, sp.sin(s * TAU) / s)]
    sols = []
    for e, L, a in branches:
        g, _ = metric(e, a, plant)
        Ric, _, _ = curvature(g)
        sols.append(all(zero(Ric[i, j] - L * g[i, j]) for i in range(4) for j in range(4)))
    a0 = sp.Symbol("a0", positive=True)
    none_cells = []
    for L in (0, 3 * s ** 2):
        rhs = -1 * (1 + L * a0 ** 2 / 3)
        none_cells.append(bool(sp.simplify(rhs).is_negative))
    cells = sum(sols) + sum(not x for x in none_cells)
    ok = ok and all(sols) and all(none_cells) and cells == 4
    return ok, dict(out=out, sols=sols, none=none_cells, cells=cells)


CHECKS = {"D0": d0, "D1": d1, "D2": d2, "D3": d3, "D4": d4, "D5": d5, "D6": d6}


def main():
    if PLANT:
        held = CHECKS[PLANT](PLANT)[0]
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {k: not CHECKS[k](k)[0] for k in PLANTS}
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (list(PLANTS), all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    res = {k: CHECKS[k]() for k in PLANTS}
    v = {k: r[0] for k, r in res.items()}
    r = {k: res[k][1] for k in PLANTS}
    print("DECISIVE: D0 import pinned %s; chi %s: %s" % (r["D0"]["pinned"], r["D0"]["chi"], v["D0"]))
    print("DECISIVE: D1 P_+ (det 1) %s, P_- (det -1) %s: %s" % (r["D1"]["plus"], r["D1"]["minus"], v["D1"]))
    print("DECISIVE: D2 omega_3 = I %s; dim A(Pauli) %s; Clifford relations %s; gamma_5 in A, squared I %s; "
          "dim A(gamma) %s, after conjugation %s: %s" % (r["D2"]["w3"], r["D2"]["dp"], r["D2"]["cliff"],
                                                       r["D2"]["g5"], r["D2"]["dw"], r["D2"]["ds"], v["D2"]))
    print("DECISIVE: D3 det(g X g^H) = |det g|^2 det X %s; det X the form %s; omega a root %s; commutant %s, "
          "traceless %s: %s" % (r["D3"]["inv"], r["D3"]["form"], r["D3"]["root"], r["D3"]["dc"], r["D3"]["dt"],
                                v["D3"]))
    print("DECISIVE: D4 relations %s; eta kept %s; independent %s; trace cyclic %s; skew-Hermitian norm %s; "
          "[K_1, K_2] = -J_3 and [J_3, K_1] = K_2 %s: %s" % (r["D4"]["rel"], r["D4"]["pres"], r["D4"]["indep"],
                                                         r["D4"]["cyc"], r["D4"]["norm"], r["D4"]["k12"], v["D4"]))
    q = r["D5"]
    print("DECISIVE: D5 positive roots %d, %d; adjoint 2J_3 even %s; 27 weights %d, 2J_3 even %s; A_2 %s, "
          "orthogonal %s; 27 bi-weights even %s; n_00 %d: %s" % (q["r6"], q["r8"], q["even_adj"], q["n27"],
                                                                 q["even27"], q["a2"],
                                                  q["orth"], q["ev_bi"], q["n00"], v["D5"]))
    w = r["D6"]
    print("DECISIVE: D6 per eps (Ricci form, first integral, unwarped never Einstein, cone) %s; branches %s; no real "
          "solution for eps = 1, Lambda = 0 and > 0 %s; cells %d: %s"
          % ({e: tuple(w["out"][e].values()) for e in w["out"]}, w["sols"], w["none"], w["cells"], v["D6"]))
    print("  relators equal to the card's strings: %s" % r["D0"]["same"])
    print("  e_6 bi-weight multiplicities (Cartan at (0, 0)): %s" % q["table"])
    print("VERDICT: D0 to D6 hold: %s" % all(v.values()))


if __name__ == "__main__":
    main()
