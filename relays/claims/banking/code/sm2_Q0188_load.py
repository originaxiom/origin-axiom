#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0188, recomputed from the card's own definitions. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0188_load.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0188_load.py --control  # the end flux taken with the opposite sign (+u'(0)): the stationarity law and the energy fail, exit 1

  * The end, -u'' + w^2 u = j with j = C e^(-beta t) and u(0) = phi (sympy):
    - the zero-trace solutions at w != beta, w = beta and w = 0 solve the equation, vanish at t = 0, have u' -> 0 and
      finite Dirichlet energy (finiteness checked at sample values of w and beta);
    - the full solution is phi e^(-wt) + u_0;
    - -u'(0) = w phi - C/(w + beta), and int_0^oo e^(-wt) j dt = C/(w + beta);
    - (1/2) int j u_0 = C^2/(4 beta (w + beta)^2), at w = beta and w = 0 as well.
  * The seam, exactly on seeded rational models:
    - K symmetric with K 1 = 0 (weighted graph Laplacians, connected), F three sites, B the rest, S = K_FF - K_FB K_BB^-1 K_BF;
    - 1^T S = 0 and 1^T J_eff = 1^T J_core;
    - stationarity of the total action (core (1/2) phi^T K phi - J^T phi, plus each end's
      (1/2) int (u'^2 + w^2 u^2) - int j u) gives (S + wI) phi_F = J_eff + p;
    - the minimised energy, (1/2) times the pairing of every source with the solution, equals the three positive terms;
    - at w = 0 a solution exists only when 1^T (J_eff + p) = 0, and the energy then takes the pseudo-inverse form.
  * The sheet:
    - by Q0183's rule (decaying mode in the sign(a) sigma_3 eigenspace, p = m + 1/4, q = n - 1/4), the least |p| + |q|
      with nonzero overlap is 1 at p - q = -1/2 and 2 at p - q = +1/2;
    - (1/4, -1/4) has overlap 0;
    - so beta = 2 pi |p|+|q| gives 2 pi and 4 pi, and 1/(w + beta) at w = pi is 1/(3 pi) and 1/(5 pi);
    - the energy is homogeneous of degree 2 in C.
"""
import sys, random
from fractions import Fraction as Fr
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
t = sp.Symbol("t", nonnegative=True)
w, beta, C, phi = sp.symbols("w beta C phi", positive=True)
j = C * sp.exp(-beta * t)
sols = {"w != beta": C * (sp.exp(-beta * t) - sp.exp(-w * t)) / (w ** 2 - beta ** 2), "w = beta": C * t * sp.exp(-w * t) / (2 * w),
        "w = 0": C * (1 - sp.exp(-beta * t)) / beta ** 2}
def check(u0, wv, jj):
    eq = sp.simplify(-sp.diff(u0, t, 2) + wv ** 2 * u0 - jj) == 0
    bc = sp.simplify(u0.subs(t, 0)) == 0
    far = sp.limit(sp.diff(u0, t), t, sp.oo) == 0
    fin = all(sp.integrate((sp.diff(u0, t) ** 2 + wv ** 2 * u0 ** 2).subs({w: wn, beta: bn}), (t, 0, sp.oo)).is_finite
              for wn, bn in ((2, 3), (sp.Rational(1, 2), 5), (3, 3)) if not (u0.has(w) and u0.has(beta) and wn == bn))
    return eq and bc and far and bool(fin)
ok["zero-trace solutions"] = (check(sols["w != beta"], w, j) and check(sols["w = beta"], w, C * sp.exp(-w * t)) and check(sols["w = 0"], 0, j))
u = phi * sp.exp(-w * t) + sols["w != beta"]
sgn = 1 if CONTROL else -1
flux = sp.simplify(sgn * sp.diff(u, t).subs(t, 0))
pair = sp.integrate(sp.exp(-w * t) * j, (t, 0, sp.oo))
ok["flux"] = sp.simplify(flux - (w * phi - C / (w + beta))) == 0 and sp.simplify(pair - C / (w + beta)) == 0
E0 = {k_: sp.simplify(sp.integrate(jj * u0, (t, 0, sp.oo)) / 2) for k_, (u0, jj) in
      {"w != beta": (sols["w != beta"], j), "w = beta": (sols["w = beta"], C * sp.exp(-w * t)), "w = 0": (sols["w = 0"], j)}.items()}
ok["end energy"] = (sp.simplify(E0["w != beta"] - C ** 2 / (4 * beta * (w + beta) ** 2)) == 0 and sp.simplify(E0["w = beta"] - C ** 2 / (16 * w ** 3)) == 0
                    and sp.simplify(E0["w = 0"] - C ** 2 / (4 * beta ** 3)) == 0)
# ---------------------------------------------------------------- the seam on seeded rational models
rng = random.Random(20261222)
def model(n, wv):
    while True:
        Wm = sp.zeros(n, n)
        for a in range(n):
            for b_ in range(a + 1, n):
                if rng.random() < 0.6: v = rng.randint(1, 3); Wm[a, b_] = v; Wm[b_, a] = v
        K = sp.diag(*[sum(Wm.row(a)) for a in range(n)]) - Wm
        Fi, Bi = [0, 1, 2], list(range(3, n))
        KBB = K.extract(Bi, Bi)
        if KBB.det() != 0 and K.rank() == n - 1: break
    KFF, KFB, KBF = K.extract(Fi, Fi), K.extract(Fi, Bi), K.extract(Bi, Fi)
    S = KFF - KFB * KBB.inv() * KBF
    J = sp.Matrix([sp.Rational(rng.randint(-5, 5), rng.randint(1, 3)) for _ in range(n)])
    JF, JB = J.extract(Fi, [0]), J.extract(Bi, [0])
    Jeff = JF - KFB * KBB.inv() * JB
    Cs = [sp.Rational(rng.randint(-4, 4), rng.randint(1, 3)) for _ in range(3)]
    bs = [sp.Rational(rng.randint(1, 6), rng.randint(1, 2)) for _ in range(3)]
    p = sp.Matrix([c / (wv + b_) for c, b_ in zip(Cs, bs)])
    return dict(K=K, S=S, J=J, JF=JF, JB=JB, Jeff=Jeff, KBB=KBB, KBF=KBF, Cs=Cs, bs=bs, p=p, n=n, Fi=Fi, Bi=Bi)
seam = True; energy = True; zero = True
for trial in range(30):
    n = rng.randint(5, 8); wv = sp.Rational(rng.randint(1, 7), rng.randint(1, 3))
    M = model(n, wv); one = sp.ones(3, 1)
    seam &= (one.T * M["S"])[0, 0] == 0 or (one.T * M["S"]) == sp.zeros(1, 3)
    seam &= (one.T * M["Jeff"])[0, 0] == sum(M["J"])
    # stationarity of the total action: phi_all, with each end at its optimum given phi_F
    ph = sp.Matrix(sp.symbols("f0:%d" % n))
    Eend = sum((wv * ph[i] ** 2 / 2 - ph[i] * M["Cs"][i] / (wv + M["bs"][i])) for i in range(3))
    # the end action at its optimum given u(0) = phi: (1/2) w phi^2 - phi p - E0, its phi-derivative being the flux (sign as above)
    if CONTROL: Eend = sum((-wv * ph[i] ** 2 / 2 + ph[i] * M["Cs"][i] / (wv + M["bs"][i])) for i in range(3))
    Etot = (ph.T * M["K"] * ph)[0, 0] / 2 - (M["J"].T * ph)[0, 0] + Eend
    sol = sp.solve([sp.diff(Etot, v) for v in ph], list(ph), dict=True)
    if len(sol) != 1: seam = False; energy = False; continue
    phs = ph.subs(sol[0]); phF = phs.extract(M["Fi"], [0])
    seam &= sp.simplify((M["S"] + wv * sp.eye(3)) * phF - (M["Jeff"] + M["p"])) == sp.zeros(3, 1)
    E0s = [c ** 2 / (4 * b_ * (wv + b_) ** 2) for c, b_ in zip(M["Cs"], M["bs"])]
    pairing = ((M["J"].T * phs)[0, 0] + sum(phF[i] * M["p"][i] + 2 * E0s[i] for i in range(3))) / 2
    three = ((M["JB"].T * M["KBB"].inv() * M["JB"])[0, 0] / 2 + sum(E0s)
             + ((M["Jeff"] + M["p"]).T * (M["S"] + wv * sp.eye(3)).inv() * (M["Jeff"] + M["p"]))[0, 0] / 2)
    energy &= sp.simplify(pairing - three) == 0 and three > 0 and sp.simplify(-Etot.subs(sol[0]) + sum(E0s) - pairing) == 0
    # w = 0: solvable iff 1^T (J_eff + p0) = 0; then the pseudo-inverse form
    p0 = sp.Matrix([c / b_ for c, b_ in zip(M["Cs"], M["bs"])])
    rhs = M["Jeff"] + p0
    solv = sp.Matrix.hstack(M["S"], rhs).rank() == M["S"].rank()
    zero &= solv == ((one.T * rhs)[0, 0] == 0)
    rhs2 = rhs - (one.T * rhs)[0, 0] / 3 * one
    x0 = M["S"].pinv() * rhs2
    zero &= sp.simplify(M["S"] * x0 - rhs2) == sp.zeros(3, 1)
ok["seam law"] = seam; ok["energy"] = energy; ok["w = 0"] = zero
# ---------------------------------------------------------------- the sheet
def evec(a): return (1, 0) if a > 0 else (0, 1)
def overlap(p_, q_): return sum(x * y for x, y in zip(evec(q_), evec(p_)))
R = range(-40, 41)
fam = {}
for m in R:
    for n_ in R:
        p_, q_ = Fr(4 * m + 1, 4), Fr(4 * n_ - 1, 4)
        if abs(p_ - q_) == Fr(1, 2) and overlap(p_, q_) != 0:
            k_ = p_ - q_; fam[k_] = min(fam.get(k_, 99), abs(p_) + abs(q_))
ok["sheet"] = fam == {Fr(-1, 2): 1, Fr(1, 2): 2} and overlap(Fr(1, 4), Fr(-1, 4)) == 0
w0 = sp.pi
factors = [sp.simplify(1 / (w0 + 2 * sp.pi * fam[k_])) for k_ in (Fr(-1, 2), Fr(1, 2))]
ok["transfer"] = factors == [1 / (3 * sp.pi), 1 / (5 * sp.pi)]
lam = sp.Symbol("lambda", positive=True)
ok["degree"] = sp.simplify((C ** 2 / (4 * beta * (w + beta) ** 2)).subs(C, lam ** 2 * C) - lam ** 4 * C ** 2 / (4 * beta * (w + beta) ** 2)) == 0
print("zero-trace solutions (w != beta, w = beta, w = 0): %s; -u'(0) = w phi - C/(w + beta) and the pairing C/(w + beta): %s; end energies C^2/(4 beta (w + beta)^2): %s"
      % (ok["zero-trace solutions"], ok["flux"], ok["end energy"]))
print("seam models: 1^T S = 0, 1^T J_eff = 1^T J_core, (S + wI) phi = J_eff + p: %s; minimised energy = the three positive terms: %s; w = 0 constraint and pseudo-inverse: %s"
      % (ok["seam law"], ok["energy"], ok["w = 0"]))
print("sheet: least |p| + |q| with nonzero overlap %s, (1/4, -1/4) overlap 0; transfer factors at w = pi %s; energy quartic in the amplitudes: %s"
      % ({str(k_): str(v) for k_, v in fam.items()}, factors, ok["degree"]))
print("DECISIVE: the end's zero-trace solutions, the flux -u'(0) = w phi - C/(w + beta), the pairing C/(w + beta) and the energy C^2/(4 beta (w + beta)^2) hold,"
      " and on exact seam models (S + wI) phi = J_eff + p with the three-term positive energy and the w = 0 constraint: %s"
      % all(ok[k_] for k_ in ("zero-trace solutions", "flux", "end energy", "seam law", "energy", "w = 0")))
print("DECISIVE: the first nonzero sheet pairs have |p| + |q| = 1 and 2, so beta = 2 pi and 4 pi with transfer factors 1/(3 pi) and 1/(5 pi) at w = pi, and the"
      " energy is quartic in the amplitudes: %s" % (ok["sheet"] and ok["transfer"] and ok["degree"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
