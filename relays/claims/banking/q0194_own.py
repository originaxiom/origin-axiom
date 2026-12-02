#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0194: an own recomputation from the claim card's definitions (sympy).
Milne over the hyperbolic cusp chart, g = a^2 g_0 (a = exp(eta), g_0 = -deta^2 + dt^2 + exp(-2t)(dx^2 + dy^2)): Ricci
flatness; the Maxwell density and Hodge star; the Dirac operator with a U(1) connection from the scaled coframe; the current,
fluxes and norm; the orthonormal fields and energies.
    python3 relays/claims/banking/q0194_own.py             the decisive run
    python3 relays/claims/banking/q0194_own.py --control   the failing control: the spin weight omitted (Psi = a^-1 psi)
Exit 0 when the run computed; with --control, 1 when the card's identities are lost."""
import sys
ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
import itertools
import sympy as sp
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False
eta, t, x, y = X = sp.symbols("eta t x y", real=True)
a = sp.exp(eta)
g0 = sp.diag(-1, 1, sp.exp(-2 * t), sp.exp(-2 * t))
g = a ** 2 * g0
n = 4
def christoffel(g):
    gi = g.inv()
    return [[[sp.simplify(sum(gi[i, d] * (sp.diff(g[d, j], X[k]) + sp.diff(g[d, k], X[j]) - sp.diff(g[j, k], X[d]))
                              for d in range(n)) / 2) for k in range(n)] for j in range(n)] for i in range(n)]
def ricci(g):
    G = christoffel(g)
    return sp.Matrix(n, n, lambda b, c: sp.simplify(sum(sp.diff(G[i][b][c], X[i]) - sp.diff(G[i][b][i], X[c])
                     + sum(G[i][i][d] * G[d][b][c] - G[i][c][d] * G[d][b][i] for d in range(n)) for i in range(n))))
# Milne: tau = exp(eta): -dtau^2 + tau^2 h = exp(2 eta)(-deta^2 + h)
tau = sp.Symbol("tau", positive=True)
milne = sp.simplify((sp.diff(sp.exp(eta), eta)) ** 2 - sp.exp(2 * eta)) == 0
flat = ricci(g).is_zero_matrix
show("g = -dtau^2 + tau^2 h equals a^2 g_0 with tau = exp(eta); g Ricci-flat", (milne, flat), milne and flat)
# Maxwell: generic F; the density sqrt|g| F_mn F^mn and the Hodge star on two-forms
Fs = {(i, j): sp.Function("F%d%d" % (i, j))(*X) for i in range(n) for j in range(i + 1, n)}
F = sp.Matrix(n, n, lambda i, j: Fs[(i, j)] if i < j else (-Fs[(j, i)] if i > j else 0))
def density(g):
    gi = g.inv()
    Fu = gi * F * gi.T
    return sp.simplify(sp.sqrt(-g.det()) * sum(F[i, j] * Fu[i, j] for i in range(n) for j in range(n)))
def star(g):
    gi = g.inv(); Fu = gi * F * gi.T; sq = sp.sqrt(-g.det())
    out = sp.zeros(n)
    for i, j in itertools.combinations(range(n), 2):
        out[i, j] = sp.simplify(sum(sq * sp.LeviCivita(k, l, i, j) * Fu[k, l] for k in range(n) for l in range(n)) / 2)
    return out
dens = sp.simplify(density(g) - density(g0)) == 0
hod = (star(g) - star(g0)).applyfunc(sp.simplify).is_zero_matrix
show("sqrt|g| F_mn F^mn and *F unchanged under g -> a^2 g_0 (generic F)", (dens, hod), dens and hod)
# Dirac: gamma^a with {g^a, g^b} = 2 eta^ab, eta = diag(-1, 1, 1, 1)
I2, Z2 = sp.eye(2), sp.zeros(2)
sig = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
gam = [sp.I * sp.Matrix(sp.BlockMatrix([[I2, Z2], [Z2, -I2]]))] + \
      [sp.I * sp.Matrix(sp.BlockMatrix([[Z2, s], [-s, Z2]])) for s in sig]
etaM = sp.diag(-1, 1, 1, 1)
cliff = all(sp.simplify(gam[p] * gam[q] + gam[q] * gam[p] - 2 * etaM[p, q] * sp.eye(4)) == sp.zeros(4) for p in range(4) for q in range(4))
A = [sp.Function("A%d" % m)(*X) for m in range(n)]
def dirac(g, scale):
    E = sp.diag(1, 1, sp.exp(t), sp.exp(t)) / scale                         # E_a^mu (frame vectors), rows a
    e = sp.diag(1, 1, sp.exp(-t), sp.exp(-t)) * scale                       # e^a_mu (coframe), rows a
    G = christoffel(g)
    om = [sp.zeros(4) for _ in range(n)]
    for m in range(n):
        for p in range(4):
            for q in range(4):
                w = sp.simplify(sum(e[p, nu] * (sp.diff(E[q, nu], X[m]) + sum(G[nu][m][l] * E[q, l] for l in range(n)))
                                    for nu in range(n)))                    # omega_m^p_q
                wl = etaM[p, p] * w                                         # omega_m,pq
                om[m] += wl * gam[p] * gam[q] / 4
    def D(psi):
        out = sp.zeros(4, 1)
        for p in range(4):
            for m in range(n):
                if E[p, m] != 0:
                    out += E[p, m] * gam[p] * (psi.diff(X[m]) + om[m] * psi + sp.I * A[m] * psi)
        return out
    return D, om
psi = sp.Matrix([sp.Function("psi%d" % i)(*X) for i in range(4)])
Dg, omg = dirac(g, a)
D0, om0 = dirac(g0, 1)
w = sp.Integer(1) if CONTROL else sp.Rational(3, 2)
diff = (Dg(a ** -w * psi) - a ** (-sp.Rational(5, 2)) * D0(psi)).applyfunc(sp.simplify)
dir_ok = diff.is_zero_matrix
# the extra term: D_g Psi = a^-1 (D_0 Psi + (3/2)(a'/a) gamma^0 Psi)
extra = (Dg(psi) - (D0(psi) + sp.Rational(3, 2) * gam[0] * psi) / a).applyfunc(sp.simplify).is_zero_matrix
show("Clifford relations; D_g Psi = a^-1 (D_0 Psi + (3/2)(a'/a) gamma^0 Psi); D_g(a^(-3/2) psi) = a^(-5/2) D_0 psi "
     "(general psi, U(1) connection A)", (cliff, extra, dir_ok), cliff and extra and dir_ok)
# current, Gauss density, fluxes, norm: Psi = a^-w psi, Psibar = Psi^dagger gamma0-type (i gamma^0 up to a constant)
Psi = a ** -w * psi
def J(Psi, scale):
    Ed = sp.diag(1, 1, sp.exp(t), sp.exp(t)) / scale
    bar = Psi.H * gam[0]
    return [sp.simplify(sum(Ed[p, m] * (bar * gam[p] * Psi)[0] for p in range(4))) for m in range(n)]
psi_r = sp.Matrix(sp.symbols("p0:4"))                                       # constants suffice for the weights
Jg = J(a ** -w * psi_r, a); J0 = J(psi_r, 1)
sc = [sp.simplify(Jg[m] / J0[m]) if J0[m] != 0 else None for m in range(n)]
gauss = sp.simplify(sp.sqrt(-g.det()) * Jg[0] - sp.sqrt(-g0.det()) * J0[0]) == 0
# unit-normal fluxes: eta = const (n = a deta, area a^3 sqrt h), t = const (n = a dt, area a^3 exp(-2t))
fl_eta = sp.simplify(a * Jg[0] * a ** 3 - J0[0]) == 0
fl_t = sp.simplify(a * Jg[1] * a ** 3 - J0[1]) == 0
norm = sp.simplify((a ** -w * psi_r).H * (a ** -w * psi_r) * a ** 3 - psi_r.H * psi_r)[0] == 0 if hasattr(
    sp.simplify((a ** -w * psi_r).H * (a ** -w * psi_r) * a ** 3 - psi_r.H * psi_r), "__getitem__") else False
show("J^mu = a^-4 x reference; sqrt|g| J^eta unchanged; unit-normal flux through eta = const and t = const unchanged; "
     "the Dirac norm (proper volume a^3) unchanged", ([str(v) for v in sc], gauss, fl_eta, fl_t, norm),
     all(v is None or sp.simplify(v - a ** -4) == 0 for v in sc) and gauss and fl_eta and fl_t and norm)
# orthonormal E and B, energies
Eo = sp.diag(1, 1, sp.exp(t), sp.exp(t))
Fo_g = (Eo / a) * F * (Eo / a).T; Fo_0 = Eo * F * Eo.T
fld = (Fo_g - Fo_0 / a ** 2).applyfunc(sp.simplify).is_zero_matrix
rho = lambda Fo: sum(Fo[0, k] ** 2 for k in (1, 2, 3)) / 2 + sum(Fo[i, j] ** 2 for i, j in ((1, 2), (1, 3), (2, 3))) / 2
r_g, r_0 = rho(Fo_g), rho(Fo_0)
en = sp.simplify(r_g - r_0 / a ** 4) == 0
tot = sp.simplify(r_g * a ** 3 - r_0 / a) == 0
# T_00 in the orthonormal frame equals rho (the standard Maxwell stress); positive unless every component vanishes
show("orthonormal E, B = a^-2 x reference; energy density a^-4 x reference; total proper energy a^-1 x reference; "
     "T_00 = (E^2 + B^2)/2 > 0 for a nonzero field", (fld, en, tot), fld and en and tot)
sys.exit((1 if not ok else 0) if CONTROL else 0)
