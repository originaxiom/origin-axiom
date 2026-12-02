"""Peer check of Q0154 (stated commit a57706359; the record's commit is in the note), by fam1-v1-unset-03, the web seat:
Fix(C) on the Vieta towers O_{3^k}, the 6-move diameters from it, the Neumann bound on the resolvent, the 3 x 3 Schur
complements onto Fix(C) on the flat levels O_27 and O_81, the Sym^2((L R)^n) and Cesaro algebra, and the invariance of
the Schur complement under block unitaries. The curved quotient Q_216 = O_243 / K_27 is not checked (K_27 is not
defined in the card's visible text) and the masked Schur values are reported, not compared.

DEFINITIONS, the card's (lines 26, 39 to 45, unmasked). O_{3^k} = <L, R>.(3, 3, 3) mod 3^k, L(x, y, z) = (x, z, xz - y),
R(x, y, z) = (z, y, yz - x) (this seat's PEER_Q0051 and Q0092 used the same towers); C(x, y, z) = (y, z, x); Fix(C);
B its complement; W_6 = L + R + X + L^-1 + R^-1 + X^-1, X = C L C^-1; K_cusp = R^-1 L^-1 R L; Y_1 = (L + X + R^-1) +
(K_cusp + C K_cusp C^2 + C^2 K_cusp C); Sigma(mu I - A) = L_FF - L_FB L_BB^-1 L_BF on Fix(C) + B (Sigma_DN at mu = 6);
for a Z/3-circulant with row_0 = [c_0, c_1, c_2] the chiral vorticity is |c_1 - c_2|; rho_{Sym^2}(g) M = g M g^T on an
orthonormal basis of Sym^2(R^2); phi = (1 + sqrt 5)/2.
READINGS (this seat's; the card does not say how a word becomes a matrix). The map reading: a word is the composite
map, right to left (X = C o L o C^-1, K = R^-1 o L^-1 o R o L), and a map g is the matrix A[g(u), u] = 1. The other
reading: a word is the product, in the written order, of the matrices P_g[u, g(u)] = 1 (the same as composing the
maps left to right). H1 and H2 are judged in the map reading; H3's chiral clauses hold if they hold in either reading,
and both are reported. Fix(C) is ordered by m in t = 3 + m 3^(k - 1); p_0 = (3, 3, 3).

CONDITION (written before any run; each H holds or the verdict is False):
H0 |O_{3^k}| = 72, 648, 5832, 52488 for k = 3, 4, 5, 6; C maps each onto itself; Fix(C) = {(t, t, t) : t = 3 +
   m 3^(k - 1), m = 0, 1, 2}, three points, at each k.
H1 the largest distance from Fix(C) under L, R, X and their inverses is 4, 12, 24, 24 for k = 3..6.
H2 on O_27 and O_81, g = (7 I - W_6)^-1 e_{p_0} exactly (python-flint): 0 < g_x <= (6/7)^dist(x, p_0) at every
   x != p_0 (71 + 647 pairs).
H3 on O_27 and O_81, L_BB of 6 I - W_6 and of 6 I - Y_1 is invertible; Sigma_DN(6 I - W_6) is a symmetric
   Z/3-circulant with row sum 0; Sigma_DN(6 I - Y_1) has row_0 = [57486/19391, -28743/19391, -28743/19391] on O_27 and
   c_1 = c_2 on O_81, in at least one reading.
H4 sympy: L R v_+ = phi^2 v_+, L R v_- = phi^-2 v_- for v_+ = (1, phi), v_- = (phi, -1); for n = 1..6 the eigenvalues
   of rho_{Sym^2}((L R)^n) are phi^(4n), 1, phi^(-4n) and its condition number phi^(8n), equal at n = 1..4 to the
   card's (47 + 21 sqrt 5)/2, (2207 + 987 sqrt 5)/2, 51841 + 23184 sqrt 5, (4870847 + 2178309 sqrt 5)/2; for N = 1..6
   the Cesaro mean (1/(2N + 1)) sum_{k=-N}^{N} rho_{Sym^2}((L R)^k) has eigenvalues (Lambda_N, 2N + 1,
   Lambda_N)/(2N + 1)
   with Lambda_N - (2N + 1) = sum_{k=1}^N (phi^(2k) - phi^(-2k))^2 > 0. (All N: on E_+ and E_- the eigenvalues are
   sum_k phi^(+-4k) over k = -N..N, equal by k -> -k; an argument, not a computation.)
H5 on O_27, for 12 seeded block unitaries U = U_3 + U_B (Haar by QR, numpy), the Schur complement of U (6 I - Y_1) U^H
   equals U_3 Sigma U_3^H to 1e-9, its singular values equal Sigma's to 1e-9, and the smallest is below 1e-9.
Reported, not judged: Sigma_DN(6 I - W_6)'s rows on O_27 and O_81; both readings' chiral rows; H1 and H2 in the other
reading.

PLANTS (one wrong input per condition; --plant H# runs that one alone and exits 1 if caught; --control runs all and
exits 1 if every plant is caught): H0 L's third entry xz + y. H1 (run 2; run 1's, X left out of the moves, was
inert) distances from p_0 alone in place of Fix(C). H2 mu = 6 + 1/100 in place of 7. H3 Fix(C) replaced by p_0 and
two points of B. H4 the Cesaro sum over k = 0..2N. H5 U_3 replaced by diag(2, 1, 1).

NOT CHECKED HERE: Q_216 and every claim on it (K_27 undefined in the visible text; its diameter 8, its 215 Neumann
pairs, its vorticity); the masked values of lines 14 to 24; O_243's and O_729's Schur complements; Sigma_eff at mu > 6;
the card's 85-digit basis scrambling and its Haar sampler; its countercheck, script, controls, seals; B1966 to B2014,
P-630, P-882; 'already on main'. H2's bound is a theorem for any 6-regular graph (the walk count is at most 6^n);
checking it tests the construction, not the bound.

PRIOR, before the run: this seat built O_{3^k} and its moves in PEER_Q0051, Q0092 and V-LISTEN (orbit sizes 72, 648,
5832 known there); the Fix(C) points and the Sym^2 and Cesaro algebra follow from the definitions by hand; the
diameters, the Neumann values and the Schur rows unknown here before the run. The roadmap's step 3 names this
elimination; this seat read that row through the mask. Not blind to the mass ratios (W-L1); nothing here uses them.

RUNS. Run 1 (run1/): H0 to H5 held, but the control exited 0: the H1 plant (X left out) was inert, the diameters
being the same without X (post hoc, X = C o R as maps). Four candidate plants were then tried post hoc
(q0154_posthoc_plants.txt); run 2 changes only the H1 plant, to the one that changes the diameters (p_0 alone as the
source). The condition is as written.

Decisive lines print booleans, integers and exact rationals only. Standard library, numpy, sympy and python-flint.
"""
import sys
from collections import deque

import flint
import numpy as np
import sympy as sp

PLANTS = ("H0", "H1", "H2", "H3", "H4", "H5")
ARGS = sys.argv[1:]
PLANT = ARGS[1] if len(ARGS) == 2 and ARGS[0] == "--plant" and ARGS[1] in PLANTS else None
CONTROL = ARGS == ["--control"]
if ARGS and not PLANT and not CONTROL:
    sys.exit("usage: q0154_check.py [--plant H#] [--control]")

SIZES = {3: 72, 4: 648, 5: 5832, 6: 52488}
DIAMS = {3: 4, 4: 12, 5: 24, 6: 24}


def moves(q, plant=None):
    def L(u):
        x, y, z = u
        return (x, z, (x * z + y) % q if plant == "H0" else (x * z - y) % q)

    def Li(u):
        x, y, z = u
        return (x, (x * y - z) % q, y)

    def R(u):
        x, y, z = u
        return (z, y, (y * z - x) % q)

    def Ri(u):
        x, y, z = u
        return ((y * x - z) % q, y, x)

    def C(u):
        return (u[1], u[2], u[0])

    def Ci(u):
        return (u[2], u[0], u[1])
    return dict(L=L, Li=Li, R=R, Ri=Ri, C=C, Ci=Ci)


CACHE = {}


def orbit(k, plant=None):
    key = (k, plant)
    if key not in CACHE:
        q = 3 ** k
        mv = moves(q, plant)
        start = (3, 3, 3)
        seen, todo = {start}, deque([start])
        while todo:
            u = todo.popleft()
            for g in (mv["L"], mv["R"]):
                v = g(u)
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
        CACHE[key] = (sorted(seen), mv)
    return CACHE[key]


def word_map(mv, word, reading):
    """the composite map of a word: right to left in the map reading, left to right in the other"""
    seq = list(reversed(word)) if reading == "map" else list(word)

    def f(u):
        for w in seq:
            u = mv[w](u)
        return u
    return f


def fixc(pts):
    return [u for u in pts if u[0] == u[1] == u[2]]


def h0(plant=None):
    ok, rows = True, []
    for k in (3, 4, 5, 6):
        pts, mv = orbit(k, plant)
        S = set(pts)
        cmap = all(mv["C"](u) in S for u in pts)
        F = fixc(pts)
        want = [(3 + m * 3 ** (k - 1),) * 3 for m in range(3)]
        good = len(pts) == SIZES[k] and cmap and sorted(F) == sorted(want)
        rows.append((k, len(pts), cmap, [u[0] for u in sorted(F)]))
        ok = ok and good
    return ok, dict(rows=rows)


SIX = {"map": [["L"], ["R"], ["C", "L", "Ci"], ["Li"], ["Ri"], ["C", "Li", "Ci"]],
       "other": [["L"], ["R"], ["C", "L", "Ci"], ["Li"], ["Ri"], ["C", "Li", "Ci"]]}


def diameter(k, reading, plant=None):
    pts, mv = orbit(k)
    fs = [word_map(mv, w, reading) for w in SIX[reading]]
    dist = {u: 0 for u in ([(3, 3, 3)] if plant == "H1" else fixc(pts))}        # run 2's plant
    todo = deque(dist)
    while todo:
        u = todo.popleft()
        for f in fs:
            v = f(u)
            if v not in dist:
                dist[v] = dist[u] + 1
                todo.append(v)
    return max(dist.values()) if len(dist) == len(pts) else None, dist


def h1(plant=None):
    got = {k: diameter(k, "map", plant)[0] for k in (3, 4, 5, 6)}
    other = {k: diameter(k, "other")[0] for k in (3, 4, 5, 6)} if plant is None else None
    return got == DIAMS, dict(got=got, other=other)


def matrix(k, terms, reading):
    """dense integer matrix of a sum of words on O_{3^k}, as a list of rows, and the index"""
    pts, mv = orbit(k)
    idx = {u: i for i, u in enumerate(pts)}
    n = len(pts)
    A = [[0] * n for _ in range(n)]
    for w in terms:
        f = word_map(mv, w, reading)
        for u in pts:
            if reading == "map":
                A[idx[f(u)]][idx[u]] += 1
            else:
                A[idx[u]][idx[f(u)]] += 1
    return A, idx, pts


def h2(plant=None, reading="map"):
    mu = flint.fmpq(601, 100) if plant == "H2" else flint.fmpq(7)
    out, ok = {}, True
    for k in (3, 4):
        A, idx, pts = matrix(k, SIX[reading], reading)
        n = len(pts)
        M = flint.fmpq_mat(n, n, [(mu if i == j else 0) - A[i][j] for i in range(n) for j in range(n)])
        p0 = idx[(3, 3, 3)]
        e = flint.fmpq_mat(n, 1, [1 if i == p0 else 0 for i in range(n)])
        g = M.solve(e)
        _, dist = diameter_from(k, (3, 3, 3), reading)
        viol = 0
        for u in pts:
            i = idx[u]
            if i == p0:
                continue
            gx = g[i, 0]
            if not (gx > 0 and gx <= flint.fmpq(6, 7) ** dist[u]):
                viol += 1
        out[k] = (n - 1, viol)
        ok = ok and viol == 0
    return ok, dict(out=out)


def diameter_from(k, src, reading):
    pts, mv = orbit(k)
    fs = [word_map(mv, w, reading) for w in SIX[reading]]
    dist = {src: 0}
    todo = deque([src])
    while todo:
        u = todo.popleft()
        for f in fs:
            v = f(u)
            if v not in dist:
                dist[v] = dist[u] + 1
                todo.append(v)
    return max(dist.values()), dist


Y1 = [["L"], ["C", "L", "Ci"], ["Ri"], ["Ri", "Li", "R", "L"], ["C", "Ri", "Li", "R", "L", "C", "C"],
      ["C", "C", "Ri", "Li", "R", "L", "C"]]


def schur(k, terms, reading, mu=6, plant=None):
    A, idx, pts = matrix(k, terms, reading)
    n = len(pts)
    F = [idx[u] for u in sorted(fixc(pts))]
    if plant == "H3":
        others = [i for i in range(n) if i not in F]
        F = [F[0], others[0], others[1]]
    B = [i for i in range(n) if i not in F]
    Lm = lambda i, j: (mu if i == j else 0) - A[i][j]
    LBB = flint.fmpq_mat(len(B), len(B), [Lm(i, j) for i in B for j in B])
    LBF = flint.fmpq_mat(len(B), 3, [Lm(i, j) for i in B for j in F])
    LFB = flint.fmpq_mat(3, len(B), [Lm(i, j) for i in F for j in B])
    LFF = flint.fmpq_mat(3, 3, [Lm(i, j) for i in F for j in F])
    try:
        Z = LBB.solve(LBF)
    except ZeroDivisionError:
        return None
    S = LFF - LFB * Z
    return [[S[i, j] for j in range(3)] for i in range(3)]


def circulant(S):
    return S is not None and all(S[i][j] == S[(i + 1) % 3][(j + 1) % 3] for i in range(3) for j in range(3))


def h3(plant=None):
    rep, ok = {}, True
    for k in (3, 4):
        Sw = schur(k, SIX["map"], "map", plant=plant)
        sym = Sw is not None and circulant(Sw) and all(Sw[i][j] == Sw[j][i] for i in range(3) for j in range(3)) and \
            all(sum(r) == 0 for r in Sw)
        ok = ok and sym
        rep[("W", k)] = [str(x) for x in Sw[0]] if Sw else None
        chi = {}
        for reading in ("map", "other"):
            Sy = schur(k, Y1, reading, plant=plant)
            chi[reading] = Sy
            rep[("Y", k, reading)] = [str(x) for x in Sy[0]] if Sy else None
        if k == 3:
            want = [flint.fmpq(57486, 19391), flint.fmpq(-28743, 19391), flint.fmpq(-28743, 19391)]
            good = any(S is not None and circulant(S) and S[0] == want for S in chi.values())
        else:
            good = any(S is not None and circulant(S) and S[0][1] == S[0][2] for S in chi.values())
        ok = ok and good
    return ok, dict(rep=rep)


def h4(plant=None):
    phi = (1 + sp.sqrt(5)) / 2
    x = sp.Symbol("x")
    LR = sp.Matrix([[1, 1], [1, 2]])
    vp, vm = sp.Matrix([1, phi]), sp.Matrix([phi, -1])
    eig = sp.simplify(LR * vp - phi ** 2 * vp) == sp.zeros(2, 1) and \
        sp.simplify(LR * vm - phi ** -2 * vm) == sp.zeros(2, 1)
    r2 = sp.sqrt(2)
    basis = [sp.Matrix([[1, 0], [0, 0]]), sp.Matrix([[0, 1], [1, 0]]) / r2, sp.Matrix([[0, 0], [0, 1]])]

    def sym2(g):
        cols = []
        for E in basis:
            M = g * E * g.T
            cols.append([sp.expand(sum(M[i, j] * F[i, j] for i in range(2) for j in range(2))) for F in basis])
        return sp.Matrix(cols).T

    def same_poly(M, roots):
        cp = sp.expand(M.charpoly(x).as_expr())
        want = sp.expand(sp.prod([x - r for r in roots]))
        return all(sp.simplify(c) == 0 for c in sp.Poly(sp.expand(cp - want), x).all_coeffs())
    spec, cond = True, True
    want = {1: (47 + 21 * sp.sqrt(5)) / 2, 2: (2207 + 987 * sp.sqrt(5)) / 2, 3: 51841 + 23184 * sp.sqrt(5),
            4: (4870847 + 2178309 * sp.sqrt(5)) / 2}
    for n in range(1, 7):
        M = sym2(LR ** n)
        spec = spec and M == M.T and same_poly(M, [phi ** (4 * n), 1, phi ** (-4 * n)])
        if n in want:
            cond = cond and sp.simplify(sp.expand(phi ** (8 * n)) - want[n]) == 0
    ces = True
    for N in range(1, 7):
        ks = range(0, 2 * N + 1) if plant == "H4" else range(-N, N + 1)
        M = sum((sym2(LR ** k if k >= 0 else LR.inv() ** (-k)) for k in ks), sp.zeros(3, 3)) / (2 * N + 1)
        lam = 1 + sum(phi ** (4 * k) + phi ** (-4 * k) for k in range(1, N + 1))
        sq = sum((phi ** (2 * k) - phi ** (-2 * k)) ** 2 for k in range(1, N + 1))
        gap = sp.simplify(lam - (2 * N + 1) - sq) == 0
        ces = ces and same_poly(M, [lam / (2 * N + 1), lam / (2 * N + 1), 1]) and gap and float(lam) > 2 * N + 1
    ok = eig and spec and cond and ces
    return ok, dict(eig=eig, spec=spec, cond=cond, ces=ces)


def h5(plant=None):
    A, idx, pts = matrix(3, Y1, "map")
    n = len(pts)
    F = [idx[u] for u in sorted(fixc(pts))]
    B = [i for i in range(n) if i not in F]
    order = F + B
    Lm = 6 * np.eye(n) - np.array(A, dtype=float)
    Lm = Lm[np.ix_(order, order)]

    def sch(M):
        return M[:3, :3] - M[:3, 3:] @ np.linalg.solve(M[3:, 3:], M[3:, :3])
    S0 = sch(Lm)
    sv0 = np.linalg.svd(S0, compute_uv=False)
    rng = np.random.default_rng(20261201)

    def haar(m):
        Z = (rng.standard_normal((m, m)) + 1j * rng.standard_normal((m, m))) / np.sqrt(2)
        Q, R = np.linalg.qr(Z)
        return Q * (np.diag(R) / np.abs(np.diag(R)))
    ok = True
    for _ in range(12):
        U3, UB = haar(3), haar(n - 3)
        if plant == "H5":
            U3 = np.diag([2.0, 1.0, 1.0]).astype(complex)
        U = np.zeros((n, n), dtype=complex)
        U[:3, :3], U[3:, 3:] = U3, UB
        S = sch(U @ Lm @ U.conj().T)
        sv = np.linalg.svd(S, compute_uv=False)
        ok = ok and np.max(np.abs(S - U3 @ S0 @ U3.conj().T)) < 1e-9 and np.max(np.abs(sv - sv0)) < 1e-9 and \
            sv[-1] < 1e-9
    return bool(ok), dict(sv=[float(x) for x in sv0])


CHECKS = {"H0": h0, "H1": h1, "H2": h2, "H3": h3, "H4": h4, "H5": h5}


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
    print("DECISIVE: H0 (k, |O|, C keeps it, Fix(C)'s t) %s: %s" % (r["H0"]["rows"], v["H0"]))
    print("DECISIVE: H1 diameters from Fix(C) %s: %s" % (r["H1"]["got"], v["H1"]))
    print("DECISIVE: H2 (pairs, violations) on O_27, O_81 %s: %s" % (r["H2"]["out"], v["H2"]))
    y = r["H3"]["rep"]
    print("DECISIVE: H3 chiral row_0 on O_27 (map, other) %s, %s; on O_81 %s, %s: %s"
          % (y[("Y", 3, "map")], y[("Y", 3, "other")], y[("Y", 4, "map")], y[("Y", 4, "other")], v["H3"]))
    print("DECISIVE: H4 eigenvectors %s, Sym^2 spectra %s, condition numbers %s, Cesaro %s: %s"
          % (r["H4"]["eig"], r["H4"]["spec"], r["H4"]["cond"], r["H4"]["ces"], v["H4"]))
    print("DECISIVE: H5 block-unitary invariance on O_27, 12 draws: %s" % v["H5"])
    print("  Sigma_DN(6 I - W_6) row_0: O_27 %s, O_81 %s" % (y[("W", 3)], y[("W", 4)]))
    print("  diameters in the other reading %s" % r["H1"]["other"])
    print("  H2 in the other reading: %s" % (h2(None, "other")[1]["out"],))
    print("  singular values of Sigma_DN(6 I - Y_1) on O_27 (map) %s" % ["%.12g" % x for x in r["H5"]["sv"]])
    print("VERDICT: H0 to H5 hold: %s" % all(v.values()))


if __name__ == "__main__":
    main()
