"""sm3 (fam1-v1-unset-06): banking recomputation for Q0034, from the card's definitions only (sympy, exact).

rho(a) = i, rho(b) = j in SU(2) (unit quaternions as 2x2 matrices); ad = su(2) = R^3 with the basis (i, j, k).
Group cohomology by Fox calculus; kappa on the card's family; m004's monodromy a -> ab, b -> bab on H^1(F2; ad).
Plain run: DECISIVE lines, exit 0 whatever they say. --control: plants a wrong monodromy, b -> ba in place of b -> bab,
for which no conjugator P exists; the check registers it and exits 1.
"""
import itertools
import sys
import sympy as sp

I2 = sp.eye(2)
QI = sp.Matrix([[sp.I, 0], [0, -sp.I]])
QJ = sp.Matrix([[0, 1], [-1, 0]])
QK = QI * QJ
BASIS = [QI, QJ, QK]


def Ad(g):
    """the matrix of X -> g X g^-1 on (i, j, k), coefficients read by X = x1 i + x2 j + x3 k, x = -tr(X e)/2"""
    gi = g.inv()
    cols = []
    for e in BASIS:
        Y = sp.simplify(g * e * gi)
        cols.append([sp.simplify(-(Y * f).trace() / 2) for f in BASIS])
    return sp.Matrix(cols).T


def word_mat(w, gens):
    M = sp.eye(gens["a"].shape[0])
    for ch in w:
        M = M * (gens[ch] if ch in gens else gens[ch.lower()].inv())
    return M


def fox_row(w, gens_ad):
    """the linear map (u_a, u_b) -> u(w), as a 3 x 6 block row, for the cocycle rule u(xy) = u(x) + Ad(x) u(y)"""
    n = 3
    blocks = {"a": sp.zeros(n, n), "b": sp.zeros(n, n)}
    prefix = sp.eye(n)
    for ch in w:
        g = ch.lower()
        if ch == g:                       # u(x g) = u(x) + Ad(x) u(g)
            blocks[g] = blocks[g] + prefix
            prefix = prefix * gens_ad[g]
        else:                             # u(g^-1) = -Ad(g^-1) u(g)
            prefix = prefix * gens_ad[g].inv()
            blocks[g] = blocks[g] - prefix
    return blocks["a"].row_join(blocks["b"])


def compute(control):
    rho = {"a": QI, "b": QJ}
    adg = {x: Ad(rho[x]) for x in "ab"}
    c = word_mat("abAB", rho)
    adc = Ad(c)
    H0 = (adg["a"] - sp.eye(3)).col_join(adg["b"] - sp.eye(3)).nullspace()
    B1 = (adg["a"] - sp.eye(3)).col_join(adg["b"] - sp.eye(3))          # v -> ((Ad a - 1) v, (Ad b - 1) v)
    rB1 = B1.rank()
    rel = fox_row("abAB", adg)                                         # u(c)
    Z1_torus = rel.nullspace()
    h1_torus = len(Z1_torus) - rB1
    h1_free = 6 - rB1
    # boundary held: u(c) in (Ad c - 1) V
    img = (adc - sp.eye(3))
    if img.rank() == 0:
        Z1_par = rel.nullspace()
    else:
        Z1_par = rel.row_join(-img).nullspace()                          # u(c) = (Ad c - 1) w
        Z1_par = [v[:6, :] for v in Z1_par]
    zpar = sp.Matrix.hstack(*Z1_par).rank() if Z1_par else 0
    h1_par = zpar - rB1
    # restriction to the boundary: rank of u -> u(c) modulo (Ad c - 1)V, on Z1(F2) = all of R^6
    restr = rel.col_join(sp.zeros(0, 6)) if img.rank() == 0 else None
    if img.rank() == 0:
        r_restr = rel.rank()
    else:
        proj = sp.Matrix.hstack(img, rel)
        r_restr = proj.rank() - img.rank()
    # the line: trivial coefficients, u(c) = u_a + u_b - u_a - u_b
    triv = {"a": sp.eye(1), "b": sp.eye(1)}
    line = sp.zeros(1, 2)
    prefix = sp.eye(1)
    for ch in "abAB":
        g = ch.lower()
        k = 0 if g == "a" else 1
        line[0, k] += 1 if ch == g else -1
    r_line = line.rank()
    # kappa on the family
    s1, s2, s3 = sp.symbols("s1 s2 s3", real=True)

    def ex(s, X):
        return sp.cos(s) * I2 + sp.sin(s) * X
    Bmat = QJ
    A = QI * ex(s1, QI) * ex(s3, QK)
    B = Bmat * ex(s2, Bmat)
    kappa = sp.simplify((A * B * A.inv() * B.inv()).trace())
    k0 = sp.simplify(kappa.subs({s1: 0, s2: 0, s3: 0}))
    grad = [sp.simplify(sp.diff(kappa, v).subs({s1: 0, s2: 0, s3: 0})) for v in (s1, s2, s3)]
    hess = sp.Matrix(3, 3, lambda p, q: sp.simplify(sp.diff(kappa, (s1, s2, s3)[p], (s1, s2, s3)[q])
                                                    .subs({s1: 0, s2: 0, s3: 0})))
    pd = all(m > 0 for m in [hess[:k, :k].det() for k in (1, 2, 3)])
    # monodromy phi: a -> ab, b -> bab
    phi = {"a": "ab", "b": "ba" if control else "bab"}
    targ = {x: Ad(word_mat(phi[x], rho)) for x in "ab"}
    Ps = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            P = sp.zeros(3, 3)
            for r, (cidx, sg) in enumerate(zip(perm, signs)):
                P[r, cidx] = sg
            if P.det() != 1:
                continue
            if all(P * targ[x] * P.inv() == adg[x] for x in "ab"):
                Ps.append(P)
    kers = []
    # a basis of Z1(F2) = R^6; phi*(u)(x) = P u(phi x); u(phi x) by the Fox row of phi x
    Fa, Fb = fox_row(phi["a"], adg), fox_row(phi["b"], adg)
    for P in Ps:
        Phi = (P * Fa).col_join(P * Fb)                                  # 6 x 6 on (u_a, u_b)
        # quotient by B1: complete B1's columns to a basis and read the induced map
        Bcols = B1.columnspace()
        Bm = sp.Matrix.hstack(*Bcols)
        comp = []
        for e in sp.eye(6).columnspace():
            if sp.Matrix.hstack(Bm, *comp, e).rank() > Bm.shape[1] + len(comp):
                comp.append(e)
        basis = sp.Matrix.hstack(Bm, *comp)
        M = basis.inv() * Phi * basis
        nb = Bm.shape[1]
        invariant = (M[nb:, :nb] == sp.zeros(6 - nb, nb))
        Q = M[nb:, nb:]
        kers.append((invariant, len((Q - sp.eye(6 - nb)).nullspace()), sp.factor(Q.charpoly(sp.Symbol("t")).as_expr())))
    return dict(h0=len(H0), h1_torus=h1_torus, h1_free=h1_free, h1_par=h1_par, r_restr=r_restr, r_line=r_line,
                k0=k0, grad=grad, hess=hess.tolist(), pd=pd, nP=len(Ps), kers=kers)


def main(control):
    r = compute(control)
    print("DECISIVE: H0 = %d, H1(Z^2; ad) = %d, H1(F2; ad) = %d, H1_par = %d" % (r["h0"], r["h1_torus"], r["h1_free"], r["h1_par"]))
    print("DECISIVE: restriction rank to the boundary: ad %d, the line %d" % (r["r_restr"], r["r_line"]))
    print("DECISIVE: kappa(0) = %s, gradient %s, Hessian %s, positive definite %s" % (r["k0"], r["grad"], r["hess"], r["pd"]))
    print("DECISIVE: conjugators P in SO(3) (signed permutations): %d" % r["nP"])
    for n, (inv, k, cp) in enumerate(r["kers"]):
        print("DECISIVE: P%d: B1 invariant %s, dim ker(phi* - 1) on H1 = %d, charpoly %s" % (n, inv, k, cp))
    holds = (r["h0"] == 0 and r["h1_torus"] == 0 and r["h1_free"] == 3 and r["h1_par"] == 0 and r["r_restr"] == 3
             and r["r_line"] == 0 and r["k0"] == -2 and all(g == 0 for g in r["grad"]) and r["pd"] and r["nP"] >= 1
             and all(inv and k == 1 for inv, k, _ in r["kers"]))
    print("DECISIVE: the card's claim holds on this recomputation: %s" % holds)
    return holds


if __name__ == "__main__":
    control = "--control" in sys.argv
    holds = main(control)
    sys.exit((0 if holds else 1) if control else 0)
