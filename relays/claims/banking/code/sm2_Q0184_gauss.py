#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0184, recomputed from the card's own definitions. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0184_gauss.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0184_gauss.py --control  # the reduced energy with its sign flipped: positivity fails, exit 1

  * The seam: with c, w > 0 symbols, B the cyclic triangle incidence (columns (1,-1,0), (0,1,-1), (-1,0,1)) and
    D = [sqrt(c) B, sqrt(w) I]:
    - D D^T = c(3I - ee^T) + wI = H;
    - at w = 0, ker(H) = ker(D^T) = span(e), so Gauss is solvable if and only if e^T rho = 0;
    - at w > 0, H is invertible, and the e-component of rho contributes (e^T rho)^2 / (6w) to V, with no cross term.
  * General finite D: on 200 seeded random integer D (3..6 rows, 2..8 columns, rank-deficient ones included):
    - range(D D^T) = range(D);
    - for rho in range(D), E_* = D^T H^+ rho solves D E = rho;
    - E_* is orthogonal to ker(D), so |E|^2 = |E_*|^2 + |E - E_*|^2 for every other solution, checked on random solutions;
    - (E_*^T E_*)/2 = rho^T H^+ rho / 2 = V > 0 for rho != 0;
    - for rho outside range(D), no E solves Gauss.
  * Scaling, for a quadratic rho(u) = (u^T Q_i u)_i (random symmetric Q_i) and lambda symbolic: V(lambda u) = lambda^4 V(u),
    d/dlambda at 1 = 4V; with a quadratic F_2, the derivative of F_2 + V is 2F_2 + 4V, so with F_2 >= 0 both vanish.
"""
import sys, random
import sympy as sp

CONTROL = "--control" in sys.argv
SIGN = -1 if CONTROL else 1
ok = {}
c, w = sp.symbols("c w", positive=True)
e = sp.Matrix([1, 1, 1])
B = sp.Matrix([[1, 0, -1], [-1, 1, 0], [0, -1, 1]])
D = sp.Matrix.hstack(sp.sqrt(c) * B, sp.sqrt(w) * sp.eye(3))
H = c * (3 * sp.eye(3) - e * e.T) + w * sp.eye(3)
ok["realization"] = sp.simplify(D * D.T - H) == sp.zeros(3, 3)
H0 = H.subs(w, 0); D0 = sp.sqrt(c) * B
ker0 = H0.nullspace(); kerDT = D0.T.nullspace()
ok["w = 0 kernel"] = (len(ker0) == 1 and len(kerDT) == 1 and sp.simplify(ker0[0].cross(e)) == sp.zeros(3, 1)
                      and sp.simplify(kerDT[0].cross(e)) == sp.zeros(3, 1))
r = sp.Matrix(sp.symbols("r0:3"))
Vw = SIGN * sp.simplify((r.T * H.inv() * r)[0, 0] / 2)
rpar = (e.T * r)[0, 0] / 3 * e; rperp = r - rpar
split = sp.simplify(Vw - SIGN * ((e.T * r)[0, 0] ** 2 / (6 * w) + (rperp.T * H.inv() * rperp)[0, 0] / 2))
ok["uniform part"] = split == 0
rng = random.Random(20261202)
gen_ok = True; pos_ok = True; out_ok = True; ntested = 0
for trial in range(200):
    m = rng.randint(3, 6); n = rng.randint(2, 8)
    Dm = sp.Matrix(m, n, lambda i, j: rng.randint(-2, 2))
    if trial % 3 == 0 and n >= 2: Dm[:, n - 1] = Dm[:, 0] + Dm[:, 1] if n > 2 else Dm[:, 0]
    Hm = Dm * Dm.T; Hp = Hm.pinv()
    gen_ok &= Hm.rank() == Dm.rank() and Hm.columnspace() and sp.Matrix.hstack(*Hm.columnspace(), *Dm.columnspace()).rank() == Dm.rank() if Dm.rank() else True
    x = sp.Matrix(n, 1, lambda i, j: rng.randint(-3, 3))
    rho = Dm * x
    if rho == sp.zeros(m, 1): continue
    ntested += 1
    Es = Dm.T * Hp * rho
    gen_ok &= sp.simplify(Dm * Es - rho) == sp.zeros(m, 1)
    for kv in Dm.nullspace(): gen_ok &= sp.simplify((Es.T * kv)[0, 0]) == 0
    other = Es + sum((rng.randint(-2, 2) * kv for kv in Dm.nullspace()), sp.zeros(n, 1))
    gen_ok &= sp.simplify((other.T * other)[0, 0] - (Es.T * Es)[0, 0] - ((other - Es).T * (other - Es))[0, 0]) == 0
    V = SIGN * (rho.T * Hp * rho)[0, 0] / 2
    gen_ok &= sp.simplify(V - SIGN * (Es.T * Es)[0, 0] / 2) == 0
    pos_ok &= V > 0
    if Dm.rank() < m:
        kT = Dm.T.nullspace()[0]
        bad = rho + kT
        sol = sp.linsolve((Dm, bad))
        out_ok &= sol == sp.EmptySet
ok["general"] = gen_ok and out_ok and ntested >= 150
ok["positivity"] = pos_ok
lam = sp.symbols("lambda", positive=True)
u = sp.Matrix(sp.symbols("u0:4"))
Qs = [sp.Matrix(4, 4, lambda i, j: 0) for _ in range(3)]
for Q in Qs:
    for i in range(4):
        for j in range(i, 4):
            v_ = rng.randint(-3, 3); Q[i, j] = v_; Q[j, i] = v_
rho_u = lambda uu: sp.Matrix([(uu.T * Q * uu)[0, 0] for Q in Qs])
Hn = H.subs({c: 2, w: 3})
Vu = lambda uu: SIGN * (rho_u(uu).T * Hn.inv() * rho_u(uu))[0, 0] / 2
Fq = sp.Matrix(4, 4, lambda i, j: rng.randint(0, 2) if i == j else 0)
F2 = lambda uu: (uu.T * Fq * uu)[0, 0]
sc = sp.expand(Vu(lam * u) - lam ** 4 * Vu(u)) == 0
der = sp.simplify(sp.diff(Vu(lam * u), lam).subs(lam, 1) - 4 * Vu(u)) == 0
der2 = sp.simplify(sp.diff(F2(lam * u) + Vu(lam * u), lam).subs(lam, 1) - (2 * F2(u) + 4 * Vu(u))) == 0
ok["scaling"] = sc and der and der2
print("seam realization D D^T = H: %s; w = 0 kernel = span(e) for H and D^T: %s; uniform contribution (e^T rho)^2/(6w): %s"
      % (ok["realization"], ok["w = 0 kernel"], ok["uniform part"]))
print("general D (%d nonzero densities): range, unique minimal E_*, V = |E_*|^2/2, no solution off range: %s; V > 0: %s; scaling lambda^4, 4V, 2F_2 + 4V: %s"
      % (ntested, ok["general"], ok["positivity"], ok["scaling"]))
print("DECISIVE: Gauss reduction: range(H) = range(D), E_* = D^T H^+ rho uniquely minimal, V = rho^T H^+ rho / 2 > 0 on nonzero admissible densities,"
      " and the seam's realization with e^T rho = 0 at w = 0 and (e^T rho)^2/(6w) at w > 0: %s"
      % (ok["realization"] and ok["w = 0 kernel"] and ok["uniform part"] and ok["general"] and ok["positivity"]))
print("DECISIVE: for a quadratic density V(lambda u) = lambda^4 V(u), d/dlambda = 4V at 1 (2F_2 + 4V with a quadratic F_2), so a stationary state"
      " under free rescaling with F_2 >= 0 has V = 0 and hence rho = 0: %s" % (ok["scaling"] and ok["positivity"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every computed claim reproduces" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
