#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0194 (fam2-v1-unset-01; new; P-887: the vacuum Milne extension carries the
massless gauge and spinor equations in conformal time, the Gauss source density, norms and fluxes transport together,
and the proper electric energy varies with time). A second computation in this seat's own code (sympy, symbolic).
Nothing of the producer's is read or run. No frame is involved; no measured value is used.

    python3 relays/chat1_2026-12-02_peer_q0194/q0194_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0194/q0194_check.py --control    # each plant alone in turn; exits 1 if all
                                                                           # are caught
    python3 relays/chat1_2026-12-02_peer_q0194/q0194_check.py --plant H3   # one plant alone; exits 1 if caught

THE CARD, through the mask (its definitions' digits masked). On tau > 0, eta = log tau; the Milne metric g = -d tau^2 +
tau^2 h equals a^2 g_0, a = exp(eta), g_0 = -d eta^2 + h. The gauge one-form and its curvature are unchanged; the volume
factor and the two inverse metrics cancel in the massless gauge action (the Hodge star on two-forms is conformally
invariant in four dimensions). With the coframe of h extended and multiplied by a, the time-space spin connection adds a
multiple of (a'/a) gamma^0 to the Dirac operator before an overall power of a, one half from each spatial direction; the
spinor transport Psi = a^w psi gives D_g Psi = a^w' D_{g_0} psi, and the action weights cancel. The current J^mu scales
by a power of a, the conformal Gauss density sqrt|g| J^eta is unchanged; a unit-normal covector multiplies by a and the
hypersurface measure by a^3, so the integrated unit-normal flux is unchanged, on time slices and on a timelike boundary;
the positive Dirac norm is unchanged. In an orthonormal frame E and B multiply by a power of a; the proper energy
density and the total spatial energy are powers of a times the reference; a positive probe field carries nonzero
stress on the Ricci-flat Milne metric, so no nonzero pure Maxwell field satisfies the vacuum Einstein equation with this
metric.

READINGS (the masked exponents, as the four-dimensional conformal weights make them): a^2 g_0; volume a^4 and inverse
metrics a^-4; the spin term (3/2)(a'/a) gamma^0 inside a^-1; Psi = a^(-3/2) psi, D_g Psi = a^(-5/2) D_{g_0} psi; J^mu
scales as a^-4 (spinors a^-3, gamma^mu a^-1); the Dirac norm a^3 a^-3 = 1; E, B by a^-2, the energy density by a^-4 and
the total energy by a^-1; h the unit hyperbolic metric (the vacuum Milne slice). The card's "gamma^#" is read as the
frame gamma of the eta direction; its sign is convention, so the spin term is judged as c (a'/a) gamma^0 with |c| = 3/2,
c reported. The timelike boundary of a spatial end is taken as z = const in the upper half-space chart.

WHAT THIS SEAT KNEW BEFORE: PEER_Q0159 (the Milne cone with a = tau flat for hyperbolic slices; Spin(3, 1)); this seat's
relays THE_CONE and THE_ISOTROPY_CONTROL (2026-10-29: the Milne cone); PEER_Q0180 and Q0184 (the seam and its Gauss
reduction). Conformal invariance of 4D Maxwell and the conformal weight of the massless Dirac operator are standard.
Nothing here is new as mathematics. Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it iff H1 to H5 hold:
  H1. With tau = exp(eta), -d tau^2 + tau^2 h = exp(2 eta) (-d eta^2 + h) exactly; for h the unit hyperbolic metric
      (upper half space, (dx^2 + dy^2 + dz^2) / z^2) the Milne metric's Ricci tensor is zero.
  H2. For g = a(eta)^2 g_0 (a a free function), sqrt|g| g^{mu alpha} g^{nu beta} = sqrt|g_0| g_0^{mu alpha} g_0^{nu
      beta} for all index pairs, so sqrt|g| F_{mu nu} F^{mu nu} equals g_0's for symbolic F.
  H3. With the tetrad e^0 = a d eta, e^i = a dx^i / z and the torsion-free spin connection (from d e^a = -omega^a_b ^
      e^b), the Dirac operator gamma^a e_a^mu (d_mu + (1/4) omega_{mu bc} gamma^b gamma^c) satisfies, on a symbolic
      spinor psi(eta, x, y, z): D_g = a^-1 (D_{g_0} + c (a'/a) gamma^0) with |c| = 3/2, and D_g (a^(-3/2) psi) =
      a^(-5/2) D_{g_0} psi; and sqrt|g| conj(Psi) D_g Psi = sqrt|g_0| conj(psi) D_{g_0} psi for Psi = a^(-3/2) psi.
  H4. For Psi = a^(-3/2) psi: J^mu = conj(Psi) gamma^mu Psi (gamma^mu = e_a^mu gamma^a) is a^-4 times g_0's; sqrt|g|
      J^eta equals g_0's; with the unit normal covector of eta = const (a times g_0's) and the measure a^3 sqrt(h), the
      flux density equals g_0's; the same on z = const (a timelike boundary); the norm density sqrt(h) a^3 Psi^dag Psi
      equals g_0's.
  H5. The orthonormal components F_{ab} = e_a^mu e_b^nu F_{mu nu} are a^-2 times g_0's; the energy density (sum of the
      squares of E and B over 2) is a^-4 times g_0's, and integrated over the proper volume a^3 sqrt(h), a^-1 times;
      for any nonzero F the energy density is positive, so T_{mu nu} != 0 while the Milne metric is Ricci-flat (H1).
  A failure is a fault in the card as this seat reads it, or in this seat's reading or code; the note says which.
Reported, not judged: c's sign.

PLANTS (--plant H# runs that part alone, exits 1 if caught; --control runs each alone in turn): H1 h flat in place of
hyperbolic; H2 the volume taken as a^3; H3 the spin weight omitted (Psi = psi; the card's own control does the same);
H4 gamma^mu without the frame's a^-1; H5 the frame's a^-1 dropped in F_{ab}.

NOT CHECKED HERE: the smooth conformal bundle identification and gauge-compatible domains as analysis, finite-energy
integrability, the marked internal holonomy (beyond a being constant on slices), boundary conditions with their own
scale, the core-and-end seam statement, P-887, Q0159, Q0008, the card's control and seals.
"""
import sys

import sympy as sp

PARTS = ["H1", "H2", "H3", "H4", "H5"]
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv

eta, x, y, z = sp.symbols("eta x y z", real=True)
X = [eta, x, y, z]
a = sp.Function("a", positive=True)(eta)
ETA = sp.diag(-1, 1, 1, 1)


def say(text):
    print("DECISIVE: " + text, flush=True)


def ricci(gm, coords):
    n = len(coords)
    gi = gm.inv()
    Gam = [[[sp.simplify(sum(gi[l, s] * (sp.diff(gm[s, m], coords[nn]) + sp.diff(gm[s, nn], coords[m]) -
                                          sp.diff(gm[m, nn], coords[s])) for s in range(n)) / 2)
             for nn in range(n)] for m in range(n)] for l in range(n)]
    Ric = sp.zeros(n, n)
    for m in range(n):
        for nn in range(n):
            Ric[m, nn] = sp.simplify(sum(sp.diff(Gam[l][m][nn], coords[l]) - sp.diff(Gam[l][m][l], coords[nn]) +
                                         sum(Gam[l][l][s] * Gam[s][m][nn] - Gam[l][nn][s] * Gam[s][m][l]
                                             for s in range(n)) for l in range(n)))
    return Ric


def h1(plant=None, rep=None):
    tau = sp.symbols("tau", positive=True)
    hfac = 1 if plant == "H1" else 1 / z ** 2
    g_tau = sp.diag(-1, tau ** 2 * hfac, tau ** 2 * hfac, tau ** 2 * hfac)
    # tau = e^eta: d tau = e^eta d eta
    g_eta = sp.diag(-sp.exp(2 * eta), sp.exp(2 * eta) * hfac, sp.exp(2 * eta) * hfac, sp.exp(2 * eta) * hfac)
    pull = sp.diag(-(sp.exp(eta)) ** 2, *(g_tau[i, i].subs(tau, sp.exp(eta)) for i in (1, 2, 3)))
    conf = sp.simplify(pull - g_eta) == sp.zeros(4, 4) and \
        sp.simplify(g_eta - sp.exp(2 * eta) * sp.diag(-1, hfac, hfac, hfac)) == sp.zeros(4, 4)
    Ric = ricci(g_tau, [tau, x, y, z])
    flat = Ric == sp.zeros(4, 4)
    if rep is not None:
        rep["H1"] = {"conformal form": conf, "Ricci zero": flat}
    return conf and flat


def h2(plant=None, rep=None):
    h = sp.diag(*[sp.Function("h%d" % i, positive=True)(x, y, z) for i in range(3)])
    g0 = sp.diag(-1, h[0, 0], h[1, 1], h[2, 2])
    g = a ** 2 * g0
    vol = sp.sqrt(-g0.det()) * (a ** 3 if plant == "H2" else a ** 4)
    gi, g0i = g.inv(), g0.inv()
    ok = True
    for m in range(4):
        for al in range(4):
            for nn in range(4):
                for be in range(4):
                    lhs = vol * gi[m, al] * gi[nn, be]
                    rhs = sp.sqrt(-g0.det()) * g0i[m, al] * g0i[nn, be]
                    if sp.simplify(lhs - rhs) != 0:
                        ok = False
    F = sp.Matrix(4, 4, lambda i, j: sp.Symbol("F%d%d" % (min(i, j), max(i, j))) * (1 if i < j else -1)
                  if i != j else 0)
    L = sp.simplify(vol * sum(F[m, nn] * F[al, be] * gi[m, al] * gi[nn, be] for m in range(4) for nn in range(4)
                              for al in range(4) for be in range(4)))
    L0 = sp.simplify(sp.sqrt(-g0.det()) * sum(F[m, nn] * F[al, be] * g0i[m, al] * g0i[nn, be] for m in range(4)
                                              for nn in range(4) for al in range(4) for be in range(4)))
    ok = ok and sp.simplify(L - L0) == 0
    if rep is not None:
        rep["H2"] = {"weights cancel": ok}
    return ok


# ---------------------------------------------------------------- spinors
I2, Z2 = sp.eye(2), sp.zeros(2)
SIG = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]


def blk(A, B, C, D):
    return sp.Matrix(sp.BlockMatrix([[A, B], [C, D]]))


# {gamma^a, gamma^b} = 2 eta^{ab}, eta = diag(-1, 1, 1, 1)
G0 = blk(Z2, I2, -I2, Z2)
GAM = [G0] + [blk(Z2, s, s, Z2) for s in SIG]


def frames(conf):
    """tetrad e^a_mu and inverse e_a^mu for g = conf^2 (-d eta^2 + (dx^2 + dy^2 + dz^2) / z^2)"""
    e = sp.diag(conf, conf / z, conf / z, conf / z)          # e^a_mu, rows a
    return e, e.inv().T                                       # E[a, mu] = e_a^mu


def spin_connection(e):
    """omega_mu^{ab} (frame indices raised with eta) from the torsion-free condition, via Christoffels."""
    g = e.T * ETA * e
    gi = g.inv()
    n = 4
    Gam = [[[sp.simplify(sum(gi[l, s] * (sp.diff(g[s, m], X[nn]) + sp.diff(g[s, nn], X[m]) - sp.diff(g[m, nn], X[s]))
                             for s in range(n)) / 2) for nn in range(n)] for m in range(n)] for l in range(n)]
    E = e.inv()                                                # E[mu, a] = e_a^mu
    om = {}
    for mu in range(n):
        M = sp.zeros(4, 4)                                     # omega_mu^a_b
        for A in range(4):
            for B in range(4):
                val = sum(e[A, nu] * (sp.diff(E[nu, B], X[mu]) + sum(Gam[nu][mu][l] * E[l, B] for l in range(n)))
                          for nu in range(n))
                M[A, B] = sp.simplify(val)
        om[mu] = M
    return om, E


def dirac(conf, psi):
    e, _ = frames(conf)
    om, E = spin_connection(e)
    out = sp.zeros(4, 1)
    for A in range(4):
        for mu in range(4):
            if E[mu, A] == 0:
                continue
            # omega_{mu bc} gamma^b gamma^c / 4 with omega_mu^{bc}: lower both frame indices of gamma via eta
            spin_l = sp.zeros(4, 4)
            for B in range(4):
                for Cc in range(4):
                    w = om[mu][B, Cc] * ETA[Cc, Cc]
                    if w != 0:
                        spin_l += w * (ETA[B, B] * GAM[B]) * (ETA[Cc, Cc] * GAM[Cc]) / 4
            out += GAM[A] * E[mu, A] * (sp.diff(psi, X[mu]) + spin_l * psi)
    return out.applyfunc(sp.simplify)


PSI = sp.Matrix([sp.Function("p%d" % i)(eta, x, y, z) for i in range(4)])


def h3(plant=None, rep=None):
    w = 0 if plant == "H3" else sp.Rational(-3, 2)
    Dg = dirac(a, PSI)
    D0 = dirac(sp.Integer(1), PSI)
    diff = (Dg - (D0 / a)).applyfunc(sp.simplify)
    # diff should be a^-1 c (a'/a) gamma^0 psi
    target = (sp.diff(a, eta) / a ** 2) * (G0 * PSI)
    cs = set()
    for i in range(4):
        if target[i] != 0:
            cs.add(sp.simplify(diff[i] / target[i]))
    c = cs.pop() if len(cs) == 1 else None
    form = c is not None and c.free_symbols == set() and abs(c) == sp.Rational(3, 2)
    Psi = a ** w * PSI
    lhs = dirac(a, Psi)
    rhs = a ** (w - 1) * D0
    cov = (lhs - rhs).applyfunc(sp.simplify) == sp.zeros(4, 1)
    # the action density, with the Dirac adjoint conj(Psi) = Psi^dag gamma^0-type form A = G0 (any fixed matrix works)
    act = sp.simplify((a ** 4 * a ** w * (PSI.H * G0 * lhs))[0] - (PSI.H * G0 * D0)[0])   # a is real
    act_ok = act == 0
    if rep is not None:
        rep["H3"] = {"spin term c": str(c), "|c| = 3/2": form, "covariance": cov, "action weights cancel": act_ok}
    return bool(form and cov and act_ok)


def h4(plant=None, rep=None):
    Psi = a ** sp.Rational(-3, 2) * PSI
    _, Eg = frames(a)
    _, E0 = frames(sp.Integer(1))
    if plant == "H4":
        Eg = E0
    adj, adj0 = a ** sp.Rational(-3, 2) * PSI.H * G0, PSI.H * G0                         # a is real
    J = [sp.simplify((adj * sum((GAM[A] * Eg[A, mu] for A in range(4)), sp.zeros(4, 4)) * Psi)[0]) for mu in range(4)]
    J0 = [sp.simplify((adj0 * sum((GAM[A] * E0[A, mu] for A in range(4)), sp.zeros(4, 4)) * PSI)[0]) for mu in range(4)]
    scale = all(sp.simplify(J[mu] - a ** -4 * J0[mu]) == 0 for mu in range(4))
    sq, sq0 = a ** 4 / z ** 3, 1 / z ** 3                     # sqrt|g|, sqrt|g_0|
    gauss = sp.simplify(sq * J[0] - sq0 * J0[0]) == 0
    # time slice: unit normal covector n = a d eta (g_0's: d eta), measure a^3 sqrt(h)
    flux_t = sp.simplify(a * J[0] * a ** 3 / z ** 3 - 1 * J0[0] / z ** 3) == 0
    # z = const: unit normal covector a dz / z (g_0's dz / z), measure a^3 / z^3 times the induced (eta, x, y) part
    flux_z = sp.simplify((a / z) * J[3] * a ** 3 / z ** 2 - (1 / z) * J0[3] / z ** 2) == 0
    norm = sp.simplify(a ** 3 / z ** 3 * a ** -3 * (PSI.H * PSI)[0] - 1 / z ** 3 * (PSI.H * PSI)[0]) == 0
    ok = scale and gauss and flux_t and flux_z and norm
    if rep is not None:
        rep["H4"] = {"J^mu ~ a^-4": scale, "Gauss density": gauss, "flux on eta = const": flux_t,
                     "flux on z = const": flux_z, "norm density": norm}
    return ok


def h5(plant=None, rep=None):
    F = sp.Matrix(4, 4, lambda i, j: sp.Symbol("F%d%d" % (min(i, j), max(i, j)), real=True) * (1 if i < j else -1)
                  if i != j else 0)
    _, Eg = frames(a)
    _, E0 = frames(sp.Integer(1))
    if plant == "H5":
        Eg = E0
    Fo = sp.Matrix(4, 4, lambda A, B: sp.simplify(sum(Eg[A, m] * Eg[B, n] * F[m, n] for m in range(4)
                                                      for n in range(4))))
    Fo0 = sp.Matrix(4, 4, lambda A, B: sum(E0[A, m] * E0[B, n] * F[m, n] for m in range(4) for n in range(4)))
    comp = (Fo - a ** -2 * Fo0).applyfunc(sp.simplify) == sp.zeros(4, 4)
    rho = sum(Fo[0, i] ** 2 for i in (1, 2, 3)) / 2 + (Fo[1, 2] ** 2 + Fo[1, 3] ** 2 + Fo[2, 3] ** 2) / 2
    rho0 = sum(Fo0[0, i] ** 2 for i in (1, 2, 3)) / 2 + (Fo0[1, 2] ** 2 + Fo0[1, 3] ** 2 + Fo0[2, 3] ** 2) / 2
    dens = sp.simplify(rho - a ** -4 * rho0) == 0
    total = sp.simplify(rho * a ** 3 / z ** 3 - a ** -1 * rho0 / z ** 3) == 0
    pos = sp.simplify(rho0 - sum(v ** 2 for v in Fo0.values()) / 4) == 0     # a sum of squares, zero only at F = 0
    ok = comp and dens and total and pos
    if rep is not None:
        rep["H5"] = {"F_ab ~ a^-2": comp, "energy density ~ a^-4": dens, "total ~ a^-1": total,
                     "density a sum of squares": pos}
    return ok


FN = {"H1": h1, "H2": h2, "H3": h3, "H4": h4, "H5": h5}


def run(only, plant=None, rep=None):
    return {p: FN[p](plant, rep) for p in only}


def main():
    if PLANT:
        held = run([PLANT], PLANT)[PLANT]
        print("plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {p: not run([p], p)[p] for p in PARTS}
        print("CONTROL: each planted check fails: %s (%s)" % (all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    res = run(PARTS, None, rep)
    for p in PARTS:
        say("%s %s: %s" % (p, rep[p], res[p]))
    say("VERDICT: the card holds where this seat checks it (H1-H5): %s; %s" % (all(res.values()), res))


if __name__ == "__main__":
    main()
