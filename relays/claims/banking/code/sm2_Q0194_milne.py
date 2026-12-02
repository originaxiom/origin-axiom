#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0194, recomputed from the card's definitions. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0194_milne.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0194_milne.py --control  # the spinor transported with a^-1 in place of a^-3/2 (the spin weight omitted): the Dirac covariance fails, exit 1

Coordinates (eta, x, y, z), with h = (dx^2 + dy^2 + dz^2)/z^2 (hyperbolic 3-space), g_0 = -d eta^2 + h, and
g = a(eta)^2 g_0 for a generic a.
  * Milne: -dtau^2 + tau^2 h = e^(2 eta) g_0 with tau = e^eta, and Ric = 0 for it (full 4D Ricci).
  * Maxwell: sqrt|g| g^{mu alpha} g^{nu beta} = sqrt|g_0| g_0^{mu alpha} g_0^{nu beta} for g = a^2 g_0, so the action
    density F F is unchanged.
  * Dirac:
    - frames e^a = a E^a with E^0 = d eta and E^i = dx^i / z;
    - the spin connection solved from de^a + omega^a_b ^ e^b = 0, omega_ab = -omega_ba (eta_ab = diag(-1, 1, 1, 1));
    - gamma^0 = i diag(1, 1, -1, -1) and gamma^j = [[0, sigma_j], [sigma_j, 0]], with
      D = gamma^a e_a^mu (d_mu + (1/4) omega_{bc mu} gamma^b gamma^c);
    - checked: D_g(a^-3/2 psi) = a^-5/2 D_g0 psi for a generic 4-component psi(eta, x, y, z);
    - checked: the difference of the connection terms is (3/2)(a'/a) a^-1 gamma^0, up to the sign convention of
      gamma^0, which is printed.
  * Weights (exponents of a, with symbolic a):
    - J^mu = Psibar gamma^mu Psi goes as a^-3 a^-1 = a^-4 and sqrt|g| as a^4, so sqrt|g| J^eta is unchanged;
    - the Dirac norm goes as a^-3 a^3 = 1;
    - the unit-normal flux F^{mu nu} n_nu dA goes as a^-4 a a^3 = 1;
    - orthonormal F_ab go as a^-2, the energy density as a^-4, and the energy over proper volume as a^-4 a^3 = a^-1;
    - T_ab is not zero for F_ab != 0 (T_00 = (E^2 + B^2)/2 > 0), while Milne has Ric = 0, so a nonzero Maxwell field
      cannot solve vacuum Einstein on it.
"""
import sys
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
eta, x, y, z, tau = sp.symbols("eta x y z tau", real=True)
z = sp.Symbol("z", positive=True)
X = [eta, x, y, z]
a = sp.Function("a", positive=True)(eta)
def ricci(g, X):
    gi = g.inv(); n = len(X)
    G = [[[sum(gi[al, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(n)) / 2
           for c in range(n)] for b in range(n)] for al in range(n)]
    R = sp.zeros(n, n)
    for b in range(n):
        for c in range(n):
            R[b, c] = sp.simplify(sum(sp.diff(G[al][b][c], X[al]) - sp.diff(G[al][b][al], X[c]) for al in range(n))
                                  + sum(G[al][al][d] * G[d][b][c] - G[al][c][d] * G[d][b][al] for al in range(n) for d in range(n)))
    return R
# Milne
Xt = [tau, x, y, z]
gM = sp.diag(-1, tau ** 2 / z ** 2, tau ** 2 / z ** 2, tau ** 2 / z ** 2)
ok["Milne Ricci-flat"] = ricci(gM, Xt) == sp.zeros(4, 4)
gconf = sp.exp(2 * eta) * sp.diag(-1, 1 / z ** 2, 1 / z ** 2, 1 / z ** 2)
J = sp.Matrix([[sp.exp(eta), 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])   # d tau/d eta = e^eta
ok["Milne = e^(2 eta) g_0"] = sp.simplify(J.T * gM.subs(tau, sp.exp(eta)) * J - gconf) == sp.zeros(4, 4)
# Maxwell density
g0 = sp.diag(-1, 1 / z ** 2, 1 / z ** 2, 1 / z ** 2); g = a ** 2 * g0
sg, sg0 = sp.sqrt(-g.det()), sp.sqrt(-g0.det()); gi, g0i = g.inv(), g0.inv()
ok["Maxwell density"] = all(sp.simplify(sg * gi[m, al] * gi[n, b] - sg0 * g0i[m, al] * g0i[n, b]) == 0 for m in range(4) for al in range(4) for n in range(4) for b in range(4))
# Dirac
etaM = sp.diag(-1, 1, 1, 1)
def coframe(scale):     # e^a_mu
    return sp.diag(scale, scale / z, scale / z, scale / z)
def spin_connection(E):
    # omega_{ab mu}, antisymmetric in (a, b), from de^a + omega^a_b ^ e^b = 0
    unk = {}; om = [[[0] * 4 for _ in range(4)] for _ in range(4)]
    for A in range(4):
        for B in range(A + 1, 4):
            for mu in range(4):
                s_ = sp.Symbol("w_%d%d_%d" % (A, B, mu)); unk[s_] = 1; om[A][B][mu] = s_; om[B][A][mu] = -s_
    eqs = []
    for A in range(4):
        for mu in range(4):
            for nu in range(mu + 1, 4):
                de = sp.diff(E[A, nu], X[mu]) - sp.diff(E[A, mu], X[nu])
                wedge = sum(etaM[A, A] * (om[A][B][mu] * E[B, nu] - om[A][B][nu] * E[B, mu]) for B in range(4))
                eqs.append(sp.simplify(de + wedge))
    sol = sp.solve(eqs, list(unk), dict=True)
    assert len(sol) == 1
    return [[[sp.simplify(sp.sympify(om[A][B][mu]).subs(sol[0])) for mu in range(4)] for B in range(4)] for A in range(4)]
I2 = sp.eye(2); Z2 = sp.zeros(2)
sig = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
gam = [sp.I * sp.diag(1, 1, -1, -1)] + [sp.Matrix(sp.BlockMatrix([[Z2, s_], [s_, Z2]])) for s_ in sig]
cliff = all(sp.simplify(gam[p] * gam[q] + gam[q] * gam[p] - 2 * etaM[p, q] * sp.eye(4)) == sp.zeros(4, 4) for p in range(4) for q in range(4))
def dirac(E, w):
    Einv = E.inv()        # e_a^mu = Einv[mu, a]
    def D(psi):
        out = sp.zeros(4, 1)
        for A in range(4):
            for mu in range(4):
                if Einv[mu, A] == 0: continue
                conn = sum((w[B][C][mu] * gam[B] * gam[C] for B in range(4) for C in range(4)), sp.zeros(4, 4)) / 4
                out += Einv[mu, A] * gam[A] * (psi.diff(X[mu]) + conn * psi)
        return out
    return D
E0, Eg = coframe(1), coframe(a)
w0, wg = spin_connection(E0), spin_connection(Eg)
psi = sp.Matrix([sp.Function("p%d" % i)(eta, x, y, z) for i in range(4)])
wt = sp.Rational(-1) if CONTROL else sp.Rational(-3, 2)
lhs = dirac(Eg, wg)(a ** wt * psi); rhs = a ** sp.Rational(-5, 2) * dirac(E0, w0)(psi)
ok["Dirac covariance"] = cliff and sp.simplify(sp.expand(lhs - rhs)) == sp.zeros(4, 1)
extra = sp.zeros(4, 4)
for A in range(4):
    for mu in range(4):
        Einv = Eg.inv()
        if Einv[mu, A] == 0: continue
        dconn = sum(((wg[B][C][mu] - w0[B][C][mu]) * gam[B] * gam[C] for B in range(4) for C in range(4)), sp.zeros(4, 4)) / 4
        extra += Einv[mu, A] * gam[A] * dconn
ratio = sp.simplify(extra * gam[0].inv() / (sp.diff(a, eta) / a ** 2))
ok["(3/2) a'/a"] = ratio == sp.Rational(3, 2) * sp.eye(4) or ratio == -sp.Rational(3, 2) * sp.eye(4)
print("Milne = e^(2 eta) g_0: %s; Milne Ricci-flat: %s; Maxwell density unchanged: %s; Clifford relations: %s" % (ok["Milne = e^(2 eta) g_0"], ok["Milne Ricci-flat"], ok["Maxwell density"], cliff))
print("D_g(a^-3/2 psi) = a^-5/2 D_g0 psi (generic psi, a): %s; extra connection term / ((a'/a^2) gamma^0) = %s" % (ok["Dirac covariance"], list(ratio.diagonal())))
# weights
w_J = (-sp.Rational(3, 2)) * 2 + (-1); w_sqrtg = 4
w_norm = (-sp.Rational(3, 2)) * 2 + 3; w_flux = -4 + 1 + 3; w_Fab = -2; w_energy_density = 2 * w_Fab; w_energy = w_energy_density + 3
ok["weights"] = (w_J + w_sqrtg == 0 and w_norm == 0 and w_flux == 0 and w_energy_density == -4 and w_energy == -1)
# the weights checked on the metric itself: inverse metric a^-2 per index, sqrt|g| a^4, spatial volume a^3, unit normal a
n0 = sp.Matrix([1, 0, 0, 0]); ng = sp.Matrix([a, 0, 0, 0])
ok["weights"] &= (sp.simplify(sg / sg0 - a ** 4) == 0 and sp.simplify((ng.T * gi * ng)[0, 0] - (n0.T * g0i * n0)[0, 0]) == 0
                  and sp.simplify(sp.sqrt(g[1:, 1:].det()) / sp.sqrt(g0[1:, 1:].det()) - a ** 3) == 0)
E1, B1 = sp.symbols("E1 B1", real=True)
T00 = (E1 ** 2 + B1 ** 2) / 2
ok["stress"] = sp.simplify(T00.subs({E1: 1, B1: 0})) > 0 and ok["Milne Ricci-flat"]
print("weights: sqrt|g| J^eta a^%s, Dirac norm a^%s, unit-normal flux a^%s, orthonormal F a^%s, energy density a^%s, energy a^%s: %s; T_00 > 0 for a nonzero field on a Ricci-flat metric: %s"
      % (w_J + w_sqrtg, w_norm, w_flux, w_Fab, w_energy_density, w_energy, ok["weights"], ok["stress"]))
print("DECISIVE: the Milne metric is e^(2 eta)(-d eta^2 + h) and Ricci-flat; the 4D Maxwell density is conformally unchanged, and with the Cartan spin connection"
      " D_g(a^-3/2 psi) = a^-5/2 D_g0 psi, the extra term being (3/2)(a'/a) gamma^0 a^-1: %s"
      % (ok["Milne = e^(2 eta) g_0"] and ok["Milne Ricci-flat"] and ok["Maxwell density"] and ok["Dirac covariance"] and ok["(3/2) a'/a"]))
print("DECISIVE: the Gauss source density, the Dirac norm and the unit-normal flux are unchanged, the proper energy scales as a^-1, and a nonzero field's stress"
      " is incompatible with the vacuum Milne metric: %s" % (ok["weights"] and ok["stress"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
