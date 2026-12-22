"""sm3 (fam1-v1-unset-06): banking recomputation for Q0212 (refiling Q0164: step 5B's audit of frame C's joints C02, C03, C04, C07, C08, with each
joint's class). Each countermodel is checked under every generator of its class: T, S, the mirror M and the swap Sw, and
GL(2, Z/NZ) (its generators map each level's point set onto itself, so the level average is invariant).

My frame C of Q0163 at 32 digits (fxmp.py over ../Q0163/fc_mine.py), with the section, the generation metric, the level
and sector B's partner replaceable; sympy for the Smith forms and the commutant; mpmath for the Serre chain and the
triplet's representation (fitted from each section at three points, tested at a fourth).
Readings the card leaves unstated, each the one that gives all of its numbers: a "separation", "shift" or "break" is the
largest absolute difference over the seven outputs (a break: over the T and S images of tau_0); the decoupled average
takes sector A and sector B over all point pairs independently; L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]], vectors as
columns.
Plain run: DECISIVE lines, exit 0. --control builds the frame on the constant section (1, 2, 3) in place of DR; its T
and S invariance then fails, exit 1.
"""
import sys, os, itertools, warnings
warnings.filterwarnings("ignore")
import mpmath as mp
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

HERE = os.path.dirname(os.path.abspath(__file__))
import fxmp as X

mp.mp.dps = 32
T0 = mp.mpf("0.23") + 1j * mp.mpf("1.37")
L0 = mp.mpf(5) / 2
TMIR = 1j * mp.mpf(3) / 2
TOL = mp.mpf(10) ** -25


def close(a, b, tol=mp.mpf(10) ** -5):
    return abs(a - b) < tol


def break_of(**kw):
    base = X.frame(T0, L0, **kw)
    ims = X.images(T0, L0)
    return max(X.dev(X.frame(*ims[g], **kw), base) for g in ("T", "S")), base


def t1_arith():
    L, R, I2 = sp.Matrix([[1, 1], [0, 1]]), sp.Matrix([[1, 0], [1, 1]]), sp.eye(2)

    def snf(M):
        return tuple(abs(x) for x in smith_normal_form(M, domain=sp.ZZ).diagonal())

    def fixed(A):
        out = {}
        for N in range(2, 61):
            hit = [(a, b) for a in range(N) for b in range(N) if sp.gcd(sp.gcd(a, b), N) == 1 and
                   any(all(((A * sp.Matrix([a, b]))[i] - e * [a, b][i]) % N == 0 for i in range(2)) for e in (1, -1))]
            if hit:
                out[N] = hit
        return out
    LR, RL, LRR = L * R, R * L, L * R * R
    fl, fr, f3 = fixed(LR), fixed(RL), fixed(LRR)
    ok = (snf(LR - I2) == (1, 1) and snf(LR + I2) == (1, 5) and snf(RL - I2) == (1, 1) and snf(RL + I2) == (1, 5)
          and sorted(fl) == [5] and sorted(fr) == [5] and sorted(f3) == [2, 3, 6])
    lines = all(((b - 2 * a) % 5 == 0) for a, b in fl[5]) and all(((b - 3 * a) % 5 == 0) for a, b in fr[5])
    return ok, lines


def fit_rho(name, g, k):
    """f(g tau) = j_k(g, tau) rho f(tau): rho from three points, its residual at a fourth"""
    # weight k = -1/2 + an integer m: the automorphy factor (-i tau)^(-1/2) tau^m
    js = {"T": lambda t: mp.mpf(1), "S": lambda t: (-1j * t) ** (-mp.mpf(1) / 2) * t ** int(k + mp.mpf(1) / 2)}
    gs = {"T": lambda t: t + 1, "S": lambda t: -1 / t}
    pts = [mp.mpf("0.23") + 1j * mp.mpf("1.37"), mp.mpf("-0.31") + 1j * mp.mpf("1.12"),
           mp.mpf("0.4") + 1j * mp.mpf("0.95"), mp.mpf("0.05") + 1j * mp.mpf("2.1")]
    Xm = mp.matrix([list(X.sec(name, t)) for t in pts[:3]])
    Ym = mp.matrix([[c / js[g](t) for c in X.sec(name, gs[g](t))] for t in pts[:3]])
    rho = (mp.inverse(Xm) * Ym).T
    t = pts[3]
    res = max(abs(a - b) for a, b in zip(rho * mp.matrix(list(X.sec(name, t))),
                                         [c / js[g](t) for c in X.sec(name, gs[g](t))]))
    return rho, res


def to_int(M):
    flat = [M[i, j] for i in range(3) for j in range(3)]
    p = next(x for x in flat if abs(x) > 0.5)
    ph = p / abs(p)
    return tuple(tuple(int(mp.nint(mp.re(M[i, j] / ph))) for j in range(3)) for i in range(3)), \
        max(abs(M[i, j] / ph - mp.nint(mp.re(M[i, j] / ph))) for i in range(3) for j in range(3))


def group(gens):
    gens = [sp.Matrix(g) for g in gens]
    G, front = {tuple(sp.eye(3))}, [sp.eye(3)]
    while front:
        new = []
        for A in front:
            for g in gens:
                B = g * A
                if tuple(B) not in G:
                    G.add(tuple(B))
                    new.append(B)
        front = new
    return [sp.Matrix(3, 3, list(x)) for x in G]


def commutant_dim(mats):
    rows = sp.Matrix.vstack(*[sp.kronecker_product(sp.eye(3), m) - sp.kronecker_product(m.T, sp.eye(3)) for m in mats])
    return len(rows.nullspace())


def main(control):
    # T1 (C02): the arithmetic lock and the levels
    ok1, lines = t1_arith()
    lev, inv_lev = {}, 0
    for N in range(2, 8):
        v = X.frame(T0, L0, N=N)
        ims = X.images(T0, L0)
        if all(abs(x) < 10 for x in v) and max(X.dev(X.frame(*ims[g], N=N), v) for g in ims) < TOL:
            inv_lev += 1
        lev[N] = v
    dist = min(X.dev(lev[a], lev[b]) for a, b in itertools.combinations(range(2, 8), 2))

    def gl_gens(N):
        units = [u for u in range(1, N) if sp.gcd(u, N) == 1]
        return [((1, 1), (0, 1)), ((0, N - 1), (1, 0))] + [((u, 0), (0, 1)) for u in units]
    gl_ok = all({((g[0][0] * a + g[0][1] * b) % N, (g[1][0] * a + g[1][1] * b) % N) for a, b in X.points(N)}
                == set(X.points(N)) for N in range(2, 8) for g in gl_gens(N))
    print("DECISIVE: GL(2, Z/NZ) for N = 2..7: its generators map the level's point set onto itself: %s" % gl_ok)
    print("DECISIVE: T1 (C02): Smith(A - I) = (1, 1) and Smith(A + I) = (1, 5) for LR and RL, fixed torsion orders in "
          "2..60 {5}, {5} and LRR's {2, 3, 6}: %s; LR fixes k(1, 2)/5 and RL k(1, 3)/5: %s; levels N = 2..7 finite and T, S, "
          "M, Sw invariant below 1e-25: %d of 6, pairwise separated by more than 0.01: %s; N5-N3 within 1e-5 of 0.16686: %s, "
          "N5-N7 of 0.056902: %s" % (ok1, lines, inv_lev, dist > 0.01, close(X.dev(lev[5], lev[3]), mp.mpf("0.16686")),
                                      close(X.dev(lev[5], lev[7]), mp.mpf("0.056902"))))

    # T0 and T3 (C04): pair invariance, scramble, the four images of W- and W+, the quaternion identity
    name = "const123" if control else "DR"
    base, per = X.frame(T0, L0, name=name, per=True)
    pair = max(abs(per[((a, b), (a, b))][k] - per[(((-a) % 5, (-b) % 5), ((-a) % 5, (-b) % 5))][k])
               for a, b in X.points(5) for k in range(7))
    Kh = mp.matrix([[1, 2 - 1j, 0], [2 + 1j, 0, 1j], [0, -1j, -1]])
    Q = (mp.eye(3) - 1j * Kh) * mp.inverse(mp.eye(3) + 1j * Kh)
    scr = X.dev(X.frame(T0, L0, name=name, scramble=Q), base)
    ims = X.images(T0, L0)
    inv_m = max(X.dev(X.frame(*ims[g], name=name), base) for g in ims)
    wp = X.frame(T0, L0, which="W+")
    inv_p = max(X.dev(X.frame(*ims[g], which="W+"), wp) for g in ims)
    qi, qj, qk, _ = X.fc.units()
    eps = qj
    quat = all(mp.mnorm(eps * q.conjugate() * eps.T - q, 1) == 0 for q in (qi, qj, qk))
    sep0 = X.dev(base, wp)
    sepm = X.dev(X.frame(TMIR, L0), X.frame(TMIR, L0, which="W+"))
    ok0 = pair < TOL and scr < TOL and inv_m < TOL and inv_p < TOL
    print("DECISIVE: T0 and T3 (C04): the (a, b) <-> (-a, -b) pair invariance, a common unitary scramble Y -> Q Y Q^T, "
          "and W- and W+ under T, S, mirror and swap, all below 1e-25: %s; eps Q^* eps^T = Q for Q_i, Q_j, Q_k exactly: %s; "
          "W-/W+ separations within 1e-5 of 0.06007 at tau_0: %s and of 0.095633 at (3/2) i: %s"
          % (ok0, quat, close(sep0, mp.mpf("0.06007")), close(sepm, mp.mpf("0.095633"))))

    # T2 (C03): the Serre chain and the covariant countermodels
    def E2(t):
        q = mp.exp(2j * mp.pi * t)
        return 1 - 24 * mp.nsum(lambda n: n * q ** n / (1 - q ** n), [1, mp.inf])

    def serre(name_, k, i, t):
        return mp.diff(lambda s: X.sec(name_, s)[i], t) / (2j * mp.pi) - k * E2(t) / 12 * X.sec(name_, t)[i]
    r1 = max(abs(serre("R", -mp.mpf(1) / 2, i, T0) - 2 * X.sec("DRclosed", T0)[i]) for i in range(3))
    r2 = max(abs(serre("DRclosed", mp.mpf(3) / 2, i, T0) - X.sec("D2R", T0)[i]) for i in range(3))
    null = abs(sum(c ** 2 for c in X.sec("R", T0)))
    W = abs(mp.det(mp.matrix([list(X.sec(n, T0)) for n in ("R", "DRclosed", "D2R")])))
    rho, rres = {}, 0
    for nm, k in (("R", -mp.mpf(1) / 2), ("DRclosed", mp.mpf(3) / 2), ("D2R", mp.mpf(7) / 2), ("E4R+3D2R", mp.mpf(7) / 2)):
        for g in ("T", "S"):
            rho[(nm, g)], res = fit_rho(nm, g, k)
            rres = max(rres, res)
    shared = max(mp.mnorm(rho[(nm, g)] - rho[("R", g)], 1) for nm in ("DRclosed", "D2R", "E4R+3D2R") for g in ("T", "S"))
    b_d2, v_d2 = break_of(name="D2R")
    b_e4, v_e4 = break_of(name="E4R+3D2R")
    b_c, _ = break_of(name="const123")
    vR = X.frame(T0, L0, name="R")
    cls3 = max(X.dev(X.frame(*ims[g], name=nm), v) for g in ims for nm, v in (("D2R", v_d2), ("E4R+3D2R", v_e4)))
    ok2 = r1 < TOL and r2 < TOL and null < TOL and rres < TOL and shared < TOL and b_d2 < TOL and b_e4 < TOL
    print("DECISIVE: T2 (C03): D_(-1/2) R = 2 DR and D_(3/2) DR = D^2 R (D_k = (1/2 pi i) d/dtau - (k/12) E_2), R . R = 0, "
          "one representation for R, DR, D^2 R and E_4 R + 3 D^2 R, and D^2 R, E_4 R + 3 D^2 R T and S invariant, all below "
          "1e-25: %s; D^2 R and E_4 R + 3 D^2 R under T, S, M and Sw below 1e-25: %s; |Wronskian| within 1e-8 of 0.00990727: %s; separations from DR within 1e-5 of 0.096202: %s and "
          "0.53784: %s; (1, 2, 3) breaks by 0.024716 (within 1e-6): %s; R's r1 below 1e-25: %s"
          % (ok2, cls3 < TOL, close(W, mp.mpf("0.00990727"), mp.mpf(10) ** -8), close(X.dev(v_d2, base), mp.mpf("0.096202")),
             close(X.dev(v_e4, base), mp.mpf("0.53784")), close(b_c, mp.mpf("0.024716"), mp.mpf(10) ** -6),
             vR[1] < TOL and vR[3] < TOL))

    # T4 (C07): the triplet's group and its commutant; the metrics
    iT, eT = to_int(rho[("R", "T")])
    iS, eS = to_int(rho[("R", "S")])
    G = group([iT, iS])
    G24 = [g for g in G if g.det() == 1]
    cdim = (commutant_dim(G), commutant_dim(G24))
    b_d, _ = break_of(H=mp.diag([1, 2, 5]))
    hR, hD = (lambda t: X.Hcov("R", t)), (lambda t: X.Hcov("DR", t))
    vHR, vHD = X.frame(T0, L0, H=hR), X.frame(T0, L0, H=hD)
    invH = max(X.dev(X.frame(*ims[g], H=h), v) for g in ims for h, v in ((hR, vHR), (hD, vHD)))
    print("DECISIVE: T4 (C07): rho_T and rho_S, phases removed, are signed permutations (to 1e-25: %s) generating a group of "
          "order %d with a rotation subgroup of order %d; commutant dimensions %d and %d; diag(1, 2, 5) breaks by 0.051857 "
          "(within 1e-6): %s; H_cov(R) and H_cov(DR) invariant under T, S, mirror and swap below 1e-25: %s, shifting by "
          "0.093586: %s and 0.039558: %s"
          % (max(eT, eS) < TOL, len(G), len(G24), cdim[0], cdim[1], close(b_d, mp.mpf("0.051857"), mp.mpf(10) ** -6),
             invH < TOL, close(X.dev(vHR, base), mp.mpf("0.093586")), close(X.dev(vHD, base), mp.mpf("0.039558"))))

    # T5 (C08): rescaling, the partner k_2 = 2, the decoupled average
    lam = lambda a, b: (mp.mpc(2 + a, -3 + b), mp.mpc(0.5 + b, 1 + 2 * a))
    resc = X.dev(X.frame(T0, L0, scale=lam), base)
    v2 = X.frame(T0, L0, k2=2)
    inv2 = max(X.dev(X.frame(*ims[g], k2=2), v2) for g in ims)
    vd = X.frame(T0, L0, decoupled=True)
    invd = max(X.dev(X.frame(*ims[g], decoupled=True), vd) for g in ims)
    sv_same = max(X.dev(v2[:4], base[:4]), X.dev(vd[:4], base[:4]))
    print("DECISIVE: T5 (C08): per-point complex rescaling of either sector, the partner k_2 = 2 and the decoupled average under T, S, mirror and swap, "
          "and the four singular-value ratios of k_2 = 2 and of the decoupled average against frame C's, all below 1e-25: "
          "%s; overlap shifts within 1e-5 of 0.46466: %s and 0.39013: %s"
          % (resc < TOL and inv2 < TOL and invd < TOL and sv_same < TOL, close(X.dev(v2[4:], base[4:]), mp.mpf("0.46466")),
             close(X.dev(vd[4:], base[4:]), mp.mpf("0.39013"))))
    ok = (ok1 and lines and inv_lev == 6 and dist > 0.01 and gl_ok and close(X.dev(lev[5], lev[3]), mp.mpf("0.16686"))
          and close(X.dev(lev[5], lev[7]), mp.mpf("0.056902")) and ok0 and quat and close(sep0, mp.mpf("0.06007"))
          and close(sepm, mp.mpf("0.095633")) and ok2 and cls3 < TOL and close(X.dev(v_d2, base), mp.mpf("0.096202"))
          and close(X.dev(v_e4, base), mp.mpf("0.53784")) and close(b_c, mp.mpf("0.024716"), mp.mpf(10) ** -6)
          and max(eT, eS) < TOL and cdim == (1, 1) and close(b_d, mp.mpf("0.051857"), mp.mpf(10) ** -6) and invH < TOL
          and close(X.dev(vHR, base), mp.mpf("0.093586")) and close(X.dev(vHD, base), mp.mpf("0.039558"))
          and resc < TOL and inv2 < TOL and invd < TOL and sv_same < TOL
          and close(X.dev(v2[4:], base[4:]), mp.mpf("0.46466")) and close(X.dev(vd[4:], base[4:]), mp.mpf("0.39013")))
    print("DECISIVE: every statement of the card agrees: %s" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((1 if not ok else 0) if control else 0)
