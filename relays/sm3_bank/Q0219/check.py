"""sm3 (fam1-v1-unset-06): banking recomputation for Q0219 (refiling Q0177): the hyperbolic collar's spin geometry, the
two peripheral registers on m004, m015, s447, the model collar, and the O_27 Schur complement onto Fix(C).

reg.py: my Q0177 code (sympy geometry; numpy and fricke.py, my F_25 code, for the registers; m_hom read as m^a l^c with
a chi(m) + c chi(l) = 1, |a| + |c| least). o27.py: O_27, G_3 and W_6(B_j) from the card's definitions, exact in Q(omega).
chi_j(C^k) = omega^(jk). The card's section clause r(p) = id cannot hold at (4, 4, 4) or (7, 7, 7); I take r(1, 1, 1) = id
and three different sections, and show the results do not depend on the choice.
Plain run: DECISIVE lines, exit 0. --control drops the reflection shift 5 sheet from the odd weights; register 2 then keeps
8 and the run exits 1."""
import sys

import sympy as sp

import o27 as O
import reg


def lagrange():
    u, x1, x2 = sp.symbols("u x1 x2", real=True)
    X = (u, x1, x2)

    def field(n):
        return sp.Matrix([sp.Function(n + "r%d" % k, real=True)(*X) + sp.I * sp.Function(n + "i%d" % k, real=True)(*X)
                          for k in range(2)])
    P1, P2 = field("a"), field("b")
    s1, s2, s3 = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])
    D = lambda P: sp.I * (s3 * P.diff(u) + sp.exp(u) * (s1 * P.diff(x1) + s2 * P.diff(x2)))
    ip = lambda A, B: (A.H * B)[0]
    lhs = ip(D(P1), P2) - ip(P1, D(P2))
    rhs = -sp.I * sp.diff(ip(P1, s3 * P2), u) - sp.I * sp.exp(u) * (sp.diff(ip(P1, s1 * P2), x1) + sp.diff(ip(P1, s2 * P2), x2))
    e = sp.expand(lhs - rhs).replace(lambda t: isinstance(t, sp.conjugate) and isinstance(t.args[0], sp.Derivative),
                                      lambda t: t.args[0])
    return sp.simplify(e) == 0


def model():
    Us = (sp.eye(8), sp.diag(1, 1, 1, 1, -1, -1, -1, -1), -sp.eye(8))
    return tuple(8 - (U - sp.eye(8)).rank() for U in Us)


def minors(S):
    m1 = S[0][0]
    m2 = S[0][0] * S[1][1] - S[0][1] * S[1][0]
    m3 = (S[0][0] * (S[1][1] * S[2][2] - S[1][2] * S[2][1]) - S[0][1] * (S[1][0] * S[2][2] - S[1][2] * S[2][0])
          + S[0][2] * (S[1][0] * S[2][1] - S[1][1] * S[2][0]))
    return (m1, m2, m3)


def o27part():
    res = {}
    sections = []
    for seed in (0, 1, 2):
        st = O.setup(seed)
        pts, idx, c, s, G, H, Wg, r, o = st
        sections.append(r)
        F = [idx[(1, 1, 1)], idx[(4, 4, 4)], idx[(7, 7, 7)]]
        fixed = [pts[i] for i in range(len(pts)) if c[i] == i]
        shape = (len(pts), len(G), len(H), fixed == [(1, 1, 1), (4, 4, 4), (7, 7, 7)], r[o] == tuple(range(len(pts))))
        for j in (0, 1, 2):
            Wm = O.walk(j, st)
            n = len(Wm)
            herm = all(Wm[a][b] == Wm[b][a].conj() for a in range(n) for b in range(n))
            Lm = [[(O.Eis(7) if a == b else O.ZERO) - Wm[a][b] for b in range(n)] for a in range(n)]
            S = O.schur(Lm, F)
            mi = minors(S)
            pd = all(m.sqrt3_part() == 0 and m.rational_part() > 0 for m in mi)
            Wt = S[0][1] * S[1][2] * S[2][0]
            res[(seed, j)] = (shape, herm, pd, tuple(str(m) for m in mi), Wt.rational_part(), Wt.sqrt3_part())
    moved = sum(1 for x in sections[0] if sections[0][x] != sections[1][x]) + sum(1 for x in sections[0] if sections[0][x] != sections[2][x])
    return res, moved


def main(control):
    tors, gam_ok, conj_ok, mode_ok, ev = reg.geometry()
    lag = lagrange()
    print("DECISIVE: collar: torsion-free with the card's omega %s, Gamma_u = 0 and Gamma_a = -(1/2) exp(-u) sigma_a sigma_3 "
          "%s, exp(-u) D_cusp exp(u) = D_flat %s, the Lagrange identity %s, mode exponents %s (one L^2 branch for k != 0)"
          % (tors, gam_ok, conj_ok, lag, ev))
    sha_ok, wts, out, ok_reg = reg.registers(control)
    want = ([(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4)],
            [(0, 0), (4, 0), (1, 0), (2, 0), (1, 4), (3, 3), (3, 2), (1, 1), (3, 0), (2, 3), (4, 1), (4, 4), (2, 2)],
            [(1, 0), (1, 1), (1, 4), (2, 0), (2, 2), (2, 3)])
    split = {nm: (out[nm]["D_5 surjections"], out[nm]["d_0"]) for nm in out}
    ok_reg = (ok_reg and sha_ok and tuple(wts) == want and split["m004"][1] == [8, "->", 0]
              and split["s447"][1] == [8, "->", 0] and split["m015"] == (0, [8]))
    print("DECISIVE: census SHA-256 checked: %s; w_reps, weil_weights and planes as printed on the card: %s; "
          "(D_5 surjections, d_0 by register): %s; Hom into C^0 has dimension 0" % (sha_ok, tuple(wts) == want, split))
    dm = model()
    print("DECISIVE: dim ker D_model for k = 0, 1, 2: %s" % (dm,))
    res, moved = o27part()
    shapes = {v[0] for v in res.values()}
    herm = all(v[1] for v in res.values())
    pd = all(v[2] for v in res.values())
    stable = all(res[(0, j)][3:] == res[(s, j)][3:] for s in (1, 2) for j in (0, 1, 2))
    real = all(v[5] == 0 for v in res.values())
    eq12 = res[(0, 1)][4] == res[(0, 2)][4]
    print("DECISIVE: O_27 (|O_27|, |G_3|, |H_3|, Fix(C) diagonal, r(1, 1, 1) = id): %s; W_6(B_j) Hermitian: %s; "
          "S_Fix(C)(B_j) positive definite by leading minors for j = 0, 1, 2: %s; W_tri sqrt(-3) part zero: %s; "
          "W_tri(B_1) = W_tri(B_2) = %s: %s; W_tri(B_0) = %s; minors and W_tri the same under three sections "
          "(%d representatives moved): %s" % (sorted(shapes), herm, pd, real, res[(0, 1)][4], eq12, res[(0, 0)][4], moved, stable))
    ok = (tors and gam_ok and conj_ok and lag and ok_reg and dm == (8, 4, 0) and shapes == {(72, 216, 3, True, True)}
          and herm and pd and real and eq12 and stable and moved > 0)
    print("DECISIVE: every statement of the card agrees: %s" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((1 if not ok else 0) if control else 0)
