#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0188: an own recomputation from the claim card's definitions (a distributed
cylinder current on the Q0180 ends, its Poisson pairing with the seam and the grounded electric energy), sharing nothing
with the producer's code. Exact (sympy). The core is this seat's own instance of a positive form K = 6I - W with
1^T K = 0 (Q0173's banked core is not frozen on the card); the identities checked are structural.
--control reverses the end flux's source term."""
import sys
import random
import sympy as sp

CONTROL = "--control" in sys.argv
fails = []
t = sp.symbols("t", nonnegative=True)
phi, C = sp.symbols("phi C", real=True)


def check(name, ok):
    if not ok:
        fails.append(name)
    return bool(ok)


def end_solution(w, beta, ph, Cc):
    """the decaying (w > 0) or bounded-gradient (w = 0) solution of -u'' + w^2 u = Cc exp(-beta t), u(0) = ph"""
    if w == 0:
        return ph + Cc * (1 - sp.exp(-beta * t)) / beta**2
    if w == beta:
        return ph * sp.exp(-w * t) + Cc * t * sp.exp(-w * t) / (2 * w)
    return ph * sp.exp(-w * t) + Cc * (sp.exp(-beta * t) - sp.exp(-w * t)) / (w**2 - beta**2)


# 1 and 2: the end problem, its flux and the pairing
cases = [(sp.Integer(0), sp.Integer(3)), (sp.Integer(2), sp.Integer(5)), (sp.Integer(3), sp.Integer(1)),
         (sp.Integer(2), sp.Integer(2)), (sp.Rational(1, 2), sp.Rational(7, 3)), (sp.pi, 2 * sp.pi), (sp.pi, 4 * sp.pi)]
ok1 = ok2 = True
for w, beta in cases:
    u = end_solution(w, beta, phi, C)
    j = C * sp.exp(-beta * t)
    ok1 &= sp.simplify(-sp.diff(u, t, 2) + w**2 * u - j) == 0
    ok1 &= sp.simplify(u.subs(t, 0) - phi) == 0
    ok1 &= sp.limit(sp.diff(u, t), t, sp.oo) == 0
    ok1 &= sp.integrate(sp.expand(sp.diff(u, t)**2), (t, 0, sp.oo)).is_finite
    flux = sp.simplify(-sp.diff(u, t).subs(t, 0))
    sign = -1 if CONTROL else 1
    ok1 &= sp.simplify(flux - (w * phi - sign * C / (w + beta))) == 0
    p = sp.integrate(sp.exp(-w * t) * j, (t, 0, sp.oo))
    ok2 &= sp.simplify(p - C / (w + beta)) == 0
    # the one-site zero-trace term (1/2) int j G_D j
    u0 = end_solution(w, beta, 0, C)
    half = sp.simplify(sp.integrate(sp.expand(j * u0), (t, 0, sp.oo)) / 2)
    ok1 &= sp.simplify(half - C**2 / (4 * beta * (w + beta)**2)) == 0
check("item1", ok1)
check("item2", ok2)

# 3 and 4: a seam on this seat's own core
rng = random.Random(188)


def core(n):
    while True:
        Wm = sp.zeros(n, n)
        for _ in range(3):
            perm = list(range(n))
            rng.shuffle(perm)
            P = sp.zeros(n, n)
            for i, pi_ in enumerate(perm):
                P[i, pi_] = 1
            Wm += P + P.T
        K = 6 * sp.eye(n) - Wm
        if K.rank() == n - 1:
            return K


ok3 = ok4 = True
nmod = 0
for trial in range(4):
    n = 6
    K = core(n)
    F, B = [0, 1, 2], [3, 4, 5]
    KFF, KFB, KBF, KBB = K.extract(F, F), K.extract(F, B), K.extract(B, F), K.extract(B, B)
    S = KFF - KFB * KBB.inv() * KBF
    one = sp.Matrix([1, 1, 1])
    ok3 &= (one.T * S) == sp.zeros(1, 3)
    J = sp.Matrix(n, 1, lambda i, j: sp.Rational(rng.randint(-9, 9), rng.randint(1, 4)))
    JF, JB = J.extract(F, [0]), J.extract(B, [0])
    Jeff = JF - KFB * KBB.inv() * JB
    ok3 &= sp.simplify((one.T * Jeff)[0] - sum(J)) == 0
    for w in (sp.Integer(0), sp.Integer(2), sp.Rational(3, 2)):
        betas = [sp.Integer(rng.randint(1, 5)) for _ in F]
        Cs = [sp.Rational(rng.randint(-6, 6), rng.randint(1, 3)) for _ in F]
        pvec = sp.Matrix([Cs[i] / (w + betas[i]) for i in range(3)])
        if w == 0:
            # compatibility: total core plus end source zero; shift the core source to meet it
            total = sum(J) + sum(pvec)
            J = J - sp.Matrix([total] + [0] * (n - 1))
            JF, JB = J.extract(F, [0]), J.extract(B, [0])
            Jeff = JF - KFB * KBB.inv() * JB
            ok3 &= sp.simplify((one.T * (Jeff + pvec))[0]) == 0
            M = S
        else:
            M = S + w * sp.eye(3)
            ok3 &= M.det() != 0
        # the full minimisation: E(psi) = psi^T K psi/2 - J^T psi + sum_F Eend(psi_f), Eend from the explicit solutions
        psi = sp.Matrix(sp.symbols("y0:%d" % n))
        Etot = (psi.T * K * psi)[0] / 2 - (J.T * psi)[0]
        selfterm = 0
        for i, f in enumerate(F):
            u = end_solution(w, betas[i], psi[f], Cs[i])
            j = Cs[i] * sp.exp(-betas[i] * t)
            Eend = sp.integrate(sp.expand((sp.diff(u, t)**2 + w**2 * u**2) / 2 - j * u), (t, 0, sp.oo))
            Etot += sp.expand(Eend)
            u0 = end_solution(w, betas[i], 0, Cs[i])
            selfterm += sp.integrate(sp.expand(j * u0), (t, 0, sp.oo)) / 2
        eqs = [sp.diff(Etot, v) for v in psi]
        sol = sp.solve(eqs, list(psi), dict=True)
        sol = sol[0]
        free = [v for v in psi if v not in sol]
        sub = {v: 0 for v in free}
        psistar = psi.subs(sol).subs(sub)
        phiF = psistar.extract(F, [0])
        # the seam law
        ok3 &= sp.simplify(M * phiF - (Jeff + pvec)) == sp.zeros(3, 1)
        Emin = sp.simplify(Etot.subs(dict(zip(psi, psistar))))
        energy = -Emin
        three = (JB.T * KBB.inv() * JB)[0] / 2 + selfterm + ((Jeff + pvec).T * M.pinv() * (Jeff + pvec))[0] / 2
        ok4 &= sp.simplify(energy - three) == 0 and energy > 0
        nmod += 1
check("item3", ok3)
check("item4", ok4)

# 5: Q0183's decaying sheet modes at w = pi (amplitude exp(-2 pi |a| t)); the polarisations coincide iff the signs agree
best = {}
for m in range(-30, 31):
    for half, n in (("+1/2", m), ("-1/2", m + 1)):
        p, q = sp.Rational(4 * m + 1, 4), sp.Rational(4 * n - 1, 4)
        if sp.sign(p) == sp.sign(q):
            tot = abs(p) + abs(q)
            best[half] = min(best.get(half, tot), tot)
zero_pair = sp.sign(sp.Rational(1, 4)) != sp.sign(sp.Rational(-1, 4))
w = sp.pi
betas5 = sorted(2 * sp.pi * v for v in best.values())
factors = [sp.simplify(1 / (w + bb)) for bb in betas5]
ok5 = zero_pair and sorted(best.values()) == [1, 2] and betas5 == [2 * sp.pi, 4 * sp.pi] and \
    factors == [1 / (3 * sp.pi), 1 / (5 * sp.pi)]
check("item5", ok5)

# 6: C quadratic in amplitudes (C = a1 a2), no core source: the energy is homogeneous of degree four
a1, a2, lam = sp.symbols("a1 a2 lam", positive=True)
Cq = a1 * a2
en = Cq**2 / (4 * 2 * sp.pi * (sp.pi + 2 * sp.pi)**2) + (Cq / (3 * sp.pi))**2 / (2 * sp.pi)
ok6 = sp.simplify(en.subs({a1: lam * a1, a2: lam * a2}) - lam**4 * en) == 0
check("item6", ok6)

st = lambda k: "holds" if k not in fails else "FAILS"
print("DECISIVE: Q0188 item1 end solutions, flux -u'(0) = w phi - C/(w + beta) and the zero-trace term C^2/(4 beta (w + beta)^2) on %d (w, beta) cases incl. w = 0 and resonance: %s" % (len(cases), st("item1")))
print("DECISIVE: Q0188 item2 pairing int exp(-wt) j = C/(w + beta): %s" % st("item2"))
print("DECISIVE: Q0188 item3 1^T S = 0, 1^T J_eff = 1^T J_core, w = 0 compatibility, (S + wI) phi = J_eff + p from the full minimisation on %d own-core models: %s" % (nmod, st("item3")))
print("DECISIVE: Q0188 item4 grounded energy equals the three positive terms on %d models: %s" % (nmod, st("item4")))
print("DECISIVE: Q0188 item5 at w = pi beta = 2 pi, 4 pi (totals 1, 2; the (1/4, -1/4) pair zero), transfer 1/(3 pi), 1/(5 pi): %s" % st("item5"))
print("DECISIVE: Q0188 item6 quadratic load gives a degree-four energy: %s" % st("item6"))
if fails:
    print("FAILED:", ", ".join(fails))
    sys.exit(1)
