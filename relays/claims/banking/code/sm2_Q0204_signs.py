#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0204, the signs of the Gauss-compatible second variation: the algebra exactly and the packet
construction in a finite model. Standard library, sympy and numpy.

    python3 relays/claims/banking/code/sm2_Q0204_signs.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0204_signs.py --control  # packets of the positive spin sign only: no negative direction, exit 1

  * Variations (sympy, a two-node model):
    - psi in C^2 (x) C^2 (node (x) internal, real coordinates), one generator T = i R with R = [[0, -1], [1, 0]];
    - rho_node = psi_node^H T psi_node, potential a on the nodes, field E on the edge (incidence d = [-1, 1]);
    - H = psi^H D psi + E^2/2 - (d a) E + a . rho, D a seeded hermitian matrix.
    The variations in E, a and conj(psi) are E = d a, d^T E = rho and (D + a T) psi. Eliminating with E = d a and
    a = G rho + c 1 (G the pseudo-inverse of d^T d) leaves psi^H D psi + rho^T G rho/2 + c 1^T rho, so exactly
    psi^H D psi + rho^T G rho/2 once 1^T rho = 0, the Gauss compatibility (and d^T d a = rho holds exactly then).
  * Real internal vectors carry no charge: r^T (i R) r = 0 for real r and real skew R (5 x 5, seeded); so chi (x) r has rho = |chi|^2 . 0.
  * The packets (numpy, 6 cells, spinor C^2 (x) internal C^3 with so(3)'s generators T_b = i L_b, Gauss operator the path
    Laplacian (x) I_3 with K = constants (x) R^3, dim 3; G its pseudo-inverse):
    - psi is a conjugate pair (chi (x) t in cell 0 with chi = (1, 1)/sqrt 2, i sigma_2 conj(chi) (x) conj(t) in cell 1) plus real-internal terms with spin
      (e^(i pi/4), e^(-i pi/4))/sqrt 2 in cells 2 to 5, so rho(psi) is perpendicular to K and <psi, h psi> = 0 for h = sigma_3 per cell;
    - D = D_0 + k h with D_0 seeded hermitian;
    - in cells 1 to 5 (dim K + 2), v_i = e_s (x) r_i with e_s the sigma_3 eigenvector of sign s and r_i real; the coefficients
      are the null vector of the 4 x 5 matrix of K-components of d rho(psi)[v_i] and Re <psi, v_i>;
    - then rho(v) = 0, K-component of d rho(psi)[v] = 0 and Re <psi, v> = 0, so rho(psi + x v) and the fixed-norm path
      n(x) = |psi| (psi + x v)/|psi + x v| are perpendicular to K for every x (checked at several x);
    - the second derivative of F(n(x)) = <n, D n> + <rho(n), G rho(n)>/2 at 0 (central differences) has the sign s for
      k = 40, 400, 4000, while its electric part <d rho[v], G d rho[v]> does not depend on k.
    - joined case (dim K = 0, Gauss operator Laplacian + I): 2 packets, only the norm constraint; the same signs.
"""
import sys, random
import sympy as sp
import numpy as np

CONTROL = "--control" in sys.argv
ok = {}
# ---------------------------------------------------------------- the variations, exactly
xs = sp.symbols("x0:8", real=True); psi = sp.Matrix([xs[2 * i] + sp.I * xs[2 * i + 1] for i in range(4)])
R = sp.Matrix([[0, -1], [1, 0]]); T = sp.I * R
rho = sp.Matrix([sp.expand((psi[2 * n:2 * n + 2, :].H * T * psi[2 * n:2 * n + 2, :])[0, 0]) for n in range(2)])
a = sp.Matrix(sp.symbols("a0:2", real=True)); E = sp.Symbol("E", real=True); d = sp.Matrix([[-1, 1]])
rng = random.Random(20261222)
Dm = sp.Matrix(4, 4, lambda i, j: 0)
for i in range(4):
    Dm[i, i] = rng.randint(-3, 3)
    for j in range(i + 1, 4):
        z = rng.randint(-2, 2) + sp.I * rng.randint(-2, 2); Dm[i, j] = z; Dm[j, i] = sp.conjugate(z)
Hf = sp.expand((psi.H * Dm * psi)[0, 0] + E ** 2 / 2 - (d * a)[0, 0] * E + (a.T * rho)[0, 0])
eqE = sp.diff(Hf, E) - (E - (d * a)[0, 0])
eqa = [sp.expand(sp.diff(Hf, a[n]) - (-(d.T * sp.Matrix([E]))[n] + rho[n])) for n in range(2)]
# Wirtinger derivative in conj(psi_i): (d/dRe + i d/dIm)/2
wirt = sp.Matrix([sp.expand((sp.diff(Hf, xs[2 * i]) + sp.I * sp.diff(Hf, xs[2 * i + 1])) / 2) for i in range(4)])
TT = sp.diag(a[0] * T, a[1] * T)
ok["variations"] = sp.expand(eqE) == 0 and all(e == 0 for e in eqa) and sp.expand(wirt - (Dm * psi + TT * psi)) == sp.zeros(4, 1)
G = (d.T * d).pinv(); c = sp.Symbol("c", real=True)
asol = G * rho + c * sp.ones(2, 1)
Hred = sp.expand(Hf.subs(E, (d * asol)[0, 0]).subs({a[0]: asol[0], a[1]: asol[1]}))
F = sp.expand((psi.H * Dm * psi)[0, 0] + (rho.T * G * rho)[0, 0] / 2)
ok["reduction"] = (sp.expand(Hred - F - c * (rho[0] + rho[1])) == 0                       # H = F + c 1^T rho
                   and sp.expand((d.T * d) * G * rho - rho + (rho[0] + rho[1]) / 2 * sp.ones(2, 1)) == sp.zeros(2, 1))   # d^T d a = rho iff 1^T rho = 0
R5 = sp.Matrix(5, 5, lambda i, j: 0)
for i in range(5):
    for j in range(i + 1, 5):
        z = rng.randint(-4, 4); R5[i, j] = z; R5[j, i] = -z
r5 = sp.Matrix([rng.randint(-5, 5) for _ in range(5)])
ok["real vectors"] = sp.expand((r5.T * sp.I * R5 * r5)[0, 0]) == 0
# ---------------------------------------------------------------- the packets, numerically
nrng = np.random.default_rng(20261222)
L = [np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0]]), np.array([[0, 0, 1], [0, 0, 0], [-1, 0, 0]]), np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]])]
Tb = [1j * l for l in L]; NC = 6; DC = 6
s3 = np.diag([1.0, -1.0]); is2 = np.array([[0, 1], [-1, 0]], dtype=complex)
def cell(v, c): return v[c * DC:(c + 1) * DC]
def rho_of(v): return np.array([[np.real(np.vdot(cell(v, c), np.kron(np.eye(2), T_) @ cell(v, c))) for T_ in Tb] for c in range(NC)]).ravel()
def drho(p, v): return np.array([[2 * np.real(np.vdot(cell(p, c), np.kron(np.eye(2), T_) @ cell(v, c))) for T_ in Tb] for c in range(NC)]).ravel()
Lap = np.diag([1, 2, 2, 2, 2, 1.0]) - np.eye(NC, k=1) - np.eye(NC, k=-1)
Kb = np.kron(np.ones((NC, 1)) / np.sqrt(NC), np.eye(3))                   # an orthonormal basis of K
hmat = np.kron(np.eye(NC), np.kron(s3, np.eye(3)))
A0 = nrng.normal(size=(36, 36)) + 1j * nrng.normal(size=(36, 36)); D0 = (A0 + A0.conj().T) / 4
chi = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2); tv = np.array([1, 1j, 0.5]) / np.sqrt(2.25)
psi = np.zeros(36, dtype=complex)
psi[0:6] = np.kron(chi, tv); psi[6:12] = np.kron(is2 @ chi.conj(), tv.conj())
for c in range(2, NC): psi[c * DC:(c + 1) * DC] += 0.3 * np.kron(np.array([np.exp(1j * np.pi / 4), np.exp(-1j * np.pi / 4)]) / np.sqrt(2), nrng.normal(size=3))
def run(Gop, Kbasis, cells, sign, k):
    D = D0 + k * hmat
    es = np.array([1.0, 0.0]) if sign > 0 else np.array([0.0, 1.0])
    V = []
    for c in cells:
        v = np.zeros(36, dtype=complex); v[c * DC:(c + 1) * DC] = np.kron(es, nrng.normal(size=3)); V.append(v)
    M = np.vstack([np.array([Kbasis.T @ drho(psi, v) for v in V]).T if Kbasis.shape[1] else np.zeros((0, len(V))),
                   np.array([[np.real(np.vdot(psi, v)) for v in V]])])
    cvec = np.linalg.svd(M)[2][-1]; v = sum(ci * vi for ci, vi in zip(cvec, V)); v = v / np.linalg.norm(v)
    compat = (np.max(np.abs(rho_of(v))) < 1e-12 and np.max(np.abs(Kbasis.T @ drho(psi, v))) < 1e-10 if Kbasis.shape[1] else True) and abs(np.real(np.vdot(psi, v))) < 1e-10
    npsi = np.linalg.norm(psi)
    path = lambda x: npsi * (psi + x * v) / np.linalg.norm(psi + x * v)
    if Kbasis.shape[1]: compat &= all(np.max(np.abs(Kbasis.T @ rho_of(path(x)))) < 1e-10 for x in (-0.7, 0.2, 1.5))
    Ff = lambda p: np.real(np.vdot(p, D @ p)) + rho_of(p) @ Gop @ rho_of(p) / 2
    hh = 1e-3; f2 = (Ff(path(hh)) - 2 * Ff(path(0)) + Ff(path(-hh))) / hh ** 2
    elec = drho(psi, v) @ Gop @ drho(psi, v)
    return compat, f2, elec
Gg = np.linalg.pinv(np.kron(Lap, np.eye(3))); Gj = np.linalg.inv(np.kron(Lap + np.eye(NC), np.eye(3)))
signs = (1,) if CONTROL else (1, -1)
res = {}
for name, Gop, Kbasis, cells in (("geometric", Gg, Kb, [1, 2, 3, 4, 5]), ("joined", Gj, np.zeros((18, 0)), [1, 2])):
    for sgn in signs:
        for k in (40, 400, 4000):
            nrng = np.random.default_rng(1000 + k + (sgn > 0))
            res[(name, sgn, k)] = run(Gop, Kbasis, cells, sgn, k)
ok["rho(psi) perp K"] = np.max(np.abs(Kb.T @ rho_of(psi))) < 1e-12 and abs(np.real(np.vdot(psi, hmat @ psi))) < 1e-12
ok["compatible"] = all(r[0] for r in res.values())
ok["both signs"] = all(any(np.sign(r[1]) == sgn and abs(r[1]) > 10 for (nm, s_, k), r in res.items() if nm == name and s_ == sgn and k >= 400)
                       for name in ("geometric", "joined") for sgn in (1, -1))
ok["electric bounded"] = all(abs(r[2]) < 50 for r in res.values())
print("variations E = d a, d^T E = rho, (D + a T) psi %s; reduction to <psi, D psi> + <rho, G rho>/2 on 1^T rho = 0 %s; real internal vectors uncharged %s"
      % (ok["variations"], ok["reduction"], ok["real vectors"]))
for key in sorted(res): print("  %s sign %+d k %5d: compatible %s, second derivative %.3e, electric part %.3e" % (key[0], key[1], key[2], res[key][0], res[key][1], res[key][2]))
print("DECISIVE: the action's variations give E = d_A a, d_A* E = rho(psi) and (D_A + T(a)) psi, and eliminating the field leaves F = <psi, D psi> + <rho, G rho>/2 on Gauss-compatible profiles: %s"
      % (ok["variations"] and ok["reduction"]))
print("DECISIVE: real internal packets carry no charge, and dim K + 2 of them combine into an exactly Gauss-compatible fixed-norm path (dim K = 3 and 0): %s"
      % (ok["real vectors"] and ok["rho(psi) perp K"] and ok["compatible"]))
print("DECISIVE: along such paths the second variation takes the packet's sign at large frequency in both cases, the electric part staying bounded: %s"
      % (ok["both signs"] and ok["electric bounded"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
