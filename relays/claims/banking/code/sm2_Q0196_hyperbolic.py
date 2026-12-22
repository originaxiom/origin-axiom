#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0196, the hyperbolic electric end, recomputed from the card's own definitions. Standard library, mpmath and sympy.

    python3 relays/claims/banking/code/sm2_Q0196_hyperbolic.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0196_hyperbolic.py --control  # the flat impedance k = w in place of w K_0/K_1: the flux no longer matches h_w'(0), exit 1

The end is L_w u = -(e^(-2t) u')' + w^2 u = j on t >= 0, with flux -u'(0).
  * K_n(z) = int_0^oo e^(-z cosh s) cosh(n s) ds agrees with Bessel K for n = 0, 1; K_0' = -K_1 and (z K_1)' = -z K_0.
  * h_w = e^t K_1(w e^t)/K_1(w):
    - solves L_w h = 0 (residual by mpmath differentiation, at w = 0.3, 1, 2.5 and t = 0, 0.4, 1.3);
    - h(0) = 1, and it is positive and decreasing on a grid;
    - k(w) = -h'(0) = w K_0/K_1 with 0 < k < w for w on a grid in (0, 20];
    - k -> 0 as w -> 0.
  * At w = 0 (sympy): the homogeneous solutions are A + B e^(2t), and the energy int e^(-2t) u'^2 is infinite unless B = 0, so
    the trace-one finite-energy solution is 1 and k(0) = 0.
  * The source j = C e^(-beta (e^t - 1)), at beta = 0.7, 2:
    - p_0 = int j dt = C e^beta E_1(beta);
    - p_w = int h_w j dt = C e^beta/K_1(w) int_1^oo K_1(w y) e^(-beta y) dy (quadrature in t against quadrature in y);
    - shooting (RK4, step 1/500): the solution of L_w v = j with v(0) = 0 and v'(0) = p_w ends at t = 4 at least 1e4 times below the solutions with
      slopes p_w (1 +- 1e-6), which end with opposite signs (the residual is RK4 truncation; p_w is the decaying slope to 1e-10),
      so the zero-trace decaying solution has v'(0) = p_w;
    - at w = 0, v' = e^(2t) int_t^oo j solves -(e^(-2t) v')' = j, with v'(0) = p_0, e^(-2t) v' -> 0 and finite energy.
  * The seam, on 20 exact rational models (K a connected weighted Laplacian; three seam sites):
    - with u = phi h + v at each site, the flux balance gives (S + k I) phi = J_eff + p;
    - summing at k = 0 gives 1^T (J_eff + p_0) = 0, the total core plus end charge;
    - the zero-trace energy (1/2) int j v (w = 1, beta = 1, v from the Green function on a 1/500 grid, its equation residual
      below 1e-4 relative and v'(0) near p_w) is positive.
"""
import sys, random
import mpmath as mp
import sympy as sp

CONTROL = "--control" in sys.argv
mp.mp.dps = 30
ok = {}
Kint = lambda n, z: mp.quad(lambda s: mp.exp(-z * mp.cosh(s)) * mp.cosh(n * s), [0, 1, 2, 4, 8])                 # e^(-0.3 cosh 8) < 1e-190
ok["K integrals"] = all(abs(Kint(n, z) - mp.besselk(n, z)) < mp.mpf(10) ** -25 for n in (0, 1) for z in (mp.mpf("0.3"), 1, mp.mpf("2.5"), 7))
ok["K identities"] = all(abs(mp.diff(lambda x: mp.besselk(0, x), z) + mp.besselk(1, z)) < mp.mpf(10) ** -25
                         and abs(mp.diff(lambda x: x * mp.besselk(1, x), z) + z * mp.besselk(0, z)) < mp.mpf(10) ** -25 for z in (mp.mpf("0.3"), 1, 4))
h = lambda w, t: mp.exp(t) * mp.besselk(1, w * mp.exp(t)) / mp.besselk(1, w)
def Lres(w, t, f): return -mp.diff(lambda s: mp.exp(-2 * s) * mp.diff(lambda r: f(r), s), t) + w ** 2 * f(t)
ok["h solves"] = all(abs(Lres(w, t, lambda r: h(w, r))) < mp.mpf(10) ** -18 for w in (mp.mpf("0.3"), 1, mp.mpf("2.5")) for t in (0, mp.mpf("0.4"), mp.mpf("1.3")))
grid = [mp.mpf(i) / 10 for i in range(0, 41)]
ok["h shape"] = all(abs(h(w, 0) - 1) < mp.mpf(10) ** -28 and all(h(w, a) > h(w, b) > 0 for a, b in zip(grid, grid[1:])) and h(w, 4) < mp.mpf("0.01")
                    for w in (mp.mpf("0.3"), 1, mp.mpf("2.5")))
kw = lambda w: w if CONTROL else w * mp.besselk(0, w) / mp.besselk(1, w)
ws = [mp.mpf(i) / 20 for i in range(1, 401)]
ok["impedance"] = (all(abs(kw(w) + mp.diff(lambda r: h(w, r), 0)) < mp.mpf(10) ** -20 for w in (mp.mpf("0.3"), 1, mp.mpf("2.5"), 9))
                   and all(0 < kw(w) < w for w in ws) and kw(mp.mpf(10) ** -12) < mp.mpf(10) ** -20)
t_, A, B = sp.symbols("t A B"); uf = sp.Function("u")
gen = sp.dsolve(-sp.diff(sp.exp(-2 * t_) * uf(t_).diff(t_), t_), uf(t_)).rhs
c1, c2 = sorted(gen.free_symbols - {t_}, key=str)
energyB = sp.integrate(sp.exp(-2 * t_) * sp.diff(gen, t_) ** 2, (t_, 0, sp.oo))
ok["w = 0"] = (sp.simplify(gen - (c1 + c2 * sp.exp(2 * t_))) == 0 or sp.simplify(gen - (c2 + c1 * sp.exp(2 * t_))) == 0) and energyB.has(sp.oo)   # infinite unless the e^(2t) coefficient is 0
# the loads
Cc = mp.mpf("1.3")
def j(beta, t): return Cc * mp.exp(-beta * (mp.exp(t) - 1))
NS, TEND = 2000, mp.mpf(4)
def shoot_rk4(w, beta, slope):
    hh = TEND / NS; y = [mp.mpf(0), mp.mpf(slope)]; out = [y]
    f = lambda t, y: [mp.exp(2 * t) * y[1], w ** 2 * y[0] - j(beta, t)]
    for i in range(NS):
        t = i * hh; k1 = f(t, y); k2 = f(t + hh / 2, [a + hh / 2 * b for a, b in zip(y, k1)])
        k3 = f(t + hh / 2, [a + hh / 2 * b for a, b in zip(y, k2)]); k4 = f(t + hh, [a + hh * b for a, b in zip(y, k3)])
        y = [a + hh / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, k1, k2, k3, k4)]; out.append(y)
    return out
load = True; shoot = True; w0 = True
for beta in (mp.mpf("0.7"), mp.mpf(2)):
    p0 = mp.quad(lambda t: j(beta, t), [0, 1, 3, 6])                    # j(6) < e^(-280)
    load &= abs(p0 - Cc * mp.exp(beta) * mp.e1(beta)) < mp.mpf(10) ** -25
    for w in (mp.mpf("0.4"), mp.mpf("1.5")):
        pt = mp.quad(lambda t: h(w, t) * j(beta, t), [0, 1, 3, 6])
        py = Cc * mp.exp(beta) / mp.besselk(1, w) * mp.quad(lambda y: mp.besselk(1, w * y) * mp.exp(-beta * y), [1, 3, 10, 30, 80])   # tail below e^(-88)
        load &= abs(pt - py) < mp.mpf(10) ** -24
        # shooting to t = 4 with RK4 (h = 1/500): y = (v, e^(-2t) v'), y' = (e^(2t) y1, w^2 v - j)
        mid, lo, hi = (shoot_rk4(w, beta, sl)[-1][0] for sl in (pt, pt * (1 - mp.mpf(10) ** -6), pt * (1 + mp.mpf(10) ** -6)))
        shoot &= abs(mid) < mp.mpf(10) ** -4 * min(abs(lo), abs(hi)) and lo * hi < 0     # p_w is the decaying slope to 1e-10 relative
    # w = 0: v' = e^(2t) int_t^oo j
    tail = lambda t: mp.quad(lambda s: j(beta, s), [t, t + 1, t + 3, t + 6])
    vp = lambda t: mp.exp(2 * t) * tail(t)
    w0 &= all(abs(-mp.diff(lambda s: mp.exp(-2 * s) * vp(s), t) - j(beta, t)) < mp.mpf(10) ** -18 for t in (0, mp.mpf("0.5"), mp.mpf("1.5")))
    w0 &= abs(vp(0) - p0) < mp.mpf(10) ** -25 and mp.exp(-2 * 3) * vp(3) < mp.mpf(10) ** -6
    ev = [mp.exp(-2 * (mp.mpf(i) / 20)) * vp(mp.mpf(i) / 20) ** 2 for i in range(101)]      # trapezoid on [0, 5]
    w0 &= (mp.fsum(ev) - (ev[0] + ev[-1]) / 2) / 20 < 100 and mp.exp(2 * 5) * tail(5) ** 2 < mp.mpf(10) ** -10
ok["loads"] = load; ok["shooting"] = shoot; ok["w = 0 flux"] = w0
# the seam on exact models: flux balance at each seam site, -u'(0) = k phi - p, with core K phi = J
rng = random.Random(20261222); seam = True
for trial in range(20):
    n = rng.randint(5, 8)
    while True:
        Wm = sp.zeros(n, n)
        for a in range(n):
            for b in range(a + 1, n):
                if rng.random() < 0.6: v_ = rng.randint(1, 3); Wm[a, b] = v_; Wm[b, a] = v_
        K = sp.diag(*[sum(Wm.row(a)) for a in range(n)]) - Wm
        Fi, Bi = [0, 1, 2], list(range(3, n))
        if K.extract(Bi, Bi).det() != 0 and K.rank() == n - 1: break
    KBB, KFB, KBF, KFF = K.extract(Bi, Bi), K.extract(Fi, Bi), K.extract(Bi, Fi), K.extract(Fi, Fi)
    S = KFF - KFB * KBB.inv() * KBF
    J = sp.Matrix([sp.Rational(rng.randint(-5, 5), rng.randint(1, 3)) for _ in range(n)]); JF, JB = J.extract(Fi, [0]), J.extract(Bi, [0])
    Jeff = JF - KFB * KBB.inv() * JB
    k = sp.Rational(rng.randint(1, 9), 10); p = sp.Matrix([sp.Rational(rng.randint(-4, 4), rng.randint(1, 3)) for _ in range(3)])
    ph = sp.Matrix(sp.symbols("f0:%d" % n))
    eqs = list(K * ph - J); eqs = [eqs[i] + (k * ph[i] - p[i] if i < 3 else 0) for i in range(n)]   # core residual + end flux at seam sites
    sol = sp.solve(eqs, list(ph), dict=True)[0]
    phF = ph.extract(Fi, [0]).subs(sol)
    seam &= sp.simplify((S + k * sp.eye(3)) * phF - (Jeff + p)) == sp.zeros(3, 1)
    seam &= sp.ones(1, 3) * S == sp.zeros(1, 3) and (sp.ones(1, 3) * Jeff)[0, 0] == sum(J)
    # k = 0: solvable iff 1^T (J_eff + p) = 0
    rhs = Jeff + p
    seam &= (sp.Matrix.hstack(S, rhs).rank() == S.rank()) == ((sp.ones(1, 3) * rhs)[0, 0] == 0)
ok["seam"] = seam
# the zero-trace energy (1/2) int j v at w = 1, beta = 1: v(t) = [g2(t) int_0^t f1 j + f1(t) int_t^T g2 j]/D with g2 = e^t K_1(w e^t),
# f1 = e^t I_1(w e^t) - (I_1(w)/K_1(w)) e^t K_1(w e^t) (zero trace), D = e^(-2t) (f1' g2 - f1 g2') = f1'(0) g2(0); cumulative trapezoid, T = 4
w, beta = mp.mpf(1), mp.mpf(1); hh = TEND / NS; ts = [i * hh for i in range(NS + 1)]
g2 = [mp.exp(t) * mp.besselk(1, w * mp.exp(t)) for t in ts]; gi = [mp.exp(t) * mp.besseli(1, w * mp.exp(t)) for t in ts]
f1 = [a - gi[0] / g2[0] * b for a, b in zip(gi, g2)]; jj = [j(beta, t) for t in ts]
D = mp.diff(lambda t: mp.exp(t) * mp.besseli(1, w * mp.exp(t)) - gi[0] / g2[0] * mp.exp(t) * mp.besselk(1, w * mp.exp(t)), 0) * g2[0]
A = [mp.mpf(0)]
for i in range(NS): A.append(A[-1] + hh * (f1[i] * jj[i] + f1[i + 1] * jj[i + 1]) / 2)
Bt = [mp.mpf(0)] * (NS + 1)
for i in range(NS - 1, -1, -1): Bt[i] = Bt[i + 1] + hh * (g2[i] * jj[i] + g2[i + 1] * jj[i + 1]) / 2
v = [(g2[i] * A[i] + f1[i] * Bt[i]) / D for i in range(NS + 1)]
vals = [jj[i] * v[i] for i in range(NS + 1)]
Ezt = hh * (mp.fsum(vals) - (vals[0] + vals[-1]) / 2) / 2
def res(i): return (-(mp.exp(-2 * ts[i] - hh) * (v[i + 1] - v[i]) - mp.exp(-2 * ts[i] + hh) * (v[i] - v[i - 1])) / hh ** 2 + w ** 2 * v[i] - jj[i]) / jj[i]
pw = mp.quad(lambda t: h(w, t) * j(beta, t), [0, 1, 3, 6])
ok["zero-trace energy"] = (Ezt > 0 and v[0] == 0 and all(x >= 0 for x in v) and all(abs(res(i)) < mp.mpf(10) ** -4 for i in (100, 250, 600))
                           and abs((v[1] - v[0]) / hh - pw) < mp.mpf(10) ** -2)
print("Bessel: the integral forms %s, K_0' = -K_1 and (z K_1)' = -z K_0 %s; h_w solves the equation %s, h(0) = 1, positive, decreasing, decaying %s"
      % (ok["K integrals"], ok["K identities"], ok["h solves"], ok["h shape"]))
print("impedance: -h_w'(0) = w K_0/K_1 and 0 < k < w on (0, 20], k -> 0: %s (k(1) = %s against flat 1); w = 0: solutions %s, energy of the e^(2t) mode %s: %s"
      % (ok["impedance"], mp.nstr(kw(mp.mpf(1)), 12), gen, energyB, ok["w = 0"]))
print("loads: p_0 = C e^beta E_1(beta) and the K_1 integral form %s; shooting with v'(0) = p_w bounded, 1e-6 off ends 1e4 times larger %s; massless flux %s"
      % (ok["loads"], ok["shooting"], ok["w = 0 flux"]))
print("seam: (S + k I) phi = J_eff + p from the flux balance, and the k = 0 total-charge constraint, on 20 exact models %s; zero-trace energy %s > 0 %s"
      % (ok["seam"], mp.nstr(Ezt, 10), ok["zero-trace energy"]))
print("DECISIVE: h_w = e^t K_1(w e^t)/K_1(w) is the unit-trace decaying solution and the impedance k(w) = w K_0(w)/K_1(w) satisfies 0 < k < w with k(0) = 0: %s"
      % all(ok[k_] for k_ in ("K integrals", "K identities", "h solves", "h shape", "impedance", "w = 0")))
print("DECISIVE: the load is p_w = int h_w j (p_0 = C e^beta E_1(beta)), the seam law (S + k I) phi = J_eff + p holds with the w = 0 total-charge constraint,"
      " and the zero-trace energy is positive: %s" % all(ok[k_] for k_ in ("loads", "shooting", "w = 0 flux", "seam", "zero-trace energy")))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
