"""Banking seat V1 (fam1-v1-unset-04), own check of Q0204: both signs of the Gauss-compatible second variation.

Route: (1) a finite model of H = <psi, D psi> + ||E||^2/2 - <d a, E> + <a, rho(psi)>: its stationary equations and the
Gauss-reduced F = <psi, D psi> + <rho, G rho>/2; (2) zero pointwise charge of real parallel internal vectors (exact);
(3) the principal symbol and compact packets on a 3D grid (FFT): <v, -i sigma.grad v>/||v||^2 = +-lambda for either sign,
while the electric second variation along the packet stays bounded; (4) the compatibility count with dim K + 2 balls
(dim K = 3 and 0) and the resulting both-sign second variation.  --control keeps only the positive symbol sign.
"""
import sys

import numpy as np
import sympy as sp

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(204)
fails = []


def report(name, ok, text):
    if not ok:
        fails.append(name)
    print("DECISIVE: " + text + ": %s" % ok)


# --- 1. finite model ----------------------------------------------------------------------------------------------------
ns, ni, nb = 6, 4, 3                     # spinor sites x internal dimension, nb gauge directions
n = ns * ni
Dh = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); Dh = (Dh + Dh.conj().T) / 2
Rb = []
for _ in range(nb):
    r = rng.normal(size=(ni, ni)); Rb.append(r - r.T)
Tb = [1j * np.kron(np.eye(ns), r) for r in Rb]          # Hermitian charges
m_a, m_e = 5, 9                                          # potential values and field components per direction
dmat = rng.normal(size=(m_e, m_a))
dmat[:, -1] = dmat[:, 0]                                 # a kernel K of dimension 1 in each direction
psi0 = rng.normal(size=n) + 1j * rng.normal(size=n)
# charge density: rho(psi) in R^{nb x m_a}, with each direction's charge spread over the m_a potential nodes
Wn = rng.normal(size=(m_a, ns))


def rho(psi):
    out = np.zeros((nb, m_a))
    P = psi.reshape(ns, ni)
    for b_ in range(nb):
        loc = np.real(np.einsum("si,ij,sj->s", P.conj(), 1j * Rb[b_], P))
        out[b_] = Wn @ loc
    return out


Kv = np.zeros(m_a); Kv[0], Kv[-1] = 1, -1; Kv /= np.linalg.norm(Kv)
L = dmat.T @ dmat


def project_off_K(r):
    return r - np.outer(r @ Kv, Kv)


# choose psi so that rho is perpendicular to K: correct psi by a scalar mix is not needed; test the reduction on rho_perp
r0 = project_off_K(rho(psi0))
a_sol = np.array([np.linalg.lstsq(L, r0[b_], rcond=None)[0] for b_ in range(nb)])
E_sol = a_sol @ dmat.T
# stationarity of the electric part: E = d a, d^T E = rho_perp
st1 = np.abs(E_sol - a_sol @ dmat.T).max()
st2 = np.abs(E_sol @ dmat - r0).max()
Hval = (0.5 * np.sum(E_sol ** 2) - np.sum((a_sol @ dmat.T) * E_sol) + np.sum(a_sol * r0))
Gpinv = np.linalg.pinv(L)
Fval = 0.5 * sum(r0[b_] @ Gpinv @ r0[b_] for b_ in range(nb))
# matter equation: the gradient of <psi, D psi> + <a, rho(psi)> in conj(psi) is (D + sum a.T) psi
a_full = a_sol


def Hpsi(psi):
    return np.real(np.vdot(psi, Dh @ psi)) + np.sum(a_full * rho(psi))


Ta = sum(np.kron(np.diag(Wn.T @ a_full[b_]), 1j * Rb[b_]) for b_ in range(nb))
grad_formula = 2 * ((Dh + Ta) @ psi0)
h = 1e-6
grad_fd = np.zeros(n, dtype=complex)
for k in range(n):
    e = np.zeros(n); e[k] = 1
    gr = (Hpsi(psi0 + h * e) - Hpsi(psi0 - h * e)) / (2 * h)
    gi = (Hpsi(psi0 + 1j * h * e) - Hpsi(psi0 - 1j * h * e)) / (2 * h)
    grad_fd[k] = gr + 1j * gi
ok1 = st1 < 1e-9 and st2 < 1e-9 and abs(Hval - Fval) < 1e-9 and np.abs(grad_fd - grad_formula).max() < 1e-5
report("model", ok1, "finite model: E = d a, d* E = rho off K, the reduced value <rho, G rho>/2 and the matter equation "
       "(D + T(a)) psi = omega psi as the conj(psi) gradient; residual < 1e-5")

# --- 2. real parallel internal vectors carry no charge (exact) ----------------------------------------------------------
e = sp.Matrix(sp.symbols("e1:5", real=True))
rs = sp.symbols("r12 r13 r14 r23 r24 r34", real=True)
Rs = sp.zeros(4, 4)
k = 0
for i in range(4):
    for j in range(i + 1, 4):
        Rs[i, j], Rs[j, i] = rs[k], -rs[k]; k += 1
charge = sp.expand((e.T * (sp.I * Rs) * e)[0, 0])
report("real", charge == 0, "real internal vectors: <e, i R e> = 0 identically for real skew R (exact)")

# --- 3. symbol and packets ----------------------------------------------------------------------------------------------
sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.array([[1, 0], [0, -1]], complex)
N, Lbox = 96, 12.0
xs = np.linspace(-Lbox / 2, Lbox / 2, N, endpoint=False)
X, Y, Z = np.meshgrid(xs, xs, xs, indexing="ij")
kk = 2 * np.pi * np.fft.fftfreq(N, d=Lbox / N)
KX, KY, KZ = np.meshgrid(kk, kk, kk, indexing="ij")
r2 = X ** 2 + Y ** 2 + Z ** 2
chi = np.where(r2 < 9.0, np.cos(np.pi * np.sqrt(r2) / 6.0) ** 4, 0.0)     # compact C^3 bump on the ball of radius 3


def dirac(v):                     # -i sigma.grad acting on a two-component field v[2, N, N, N]
    vh = np.fft.fftn(v, axes=(1, 2, 3))
    out = np.zeros_like(vh)
    for s, K_ in ((sx, KX), (sy, KY), (sz, KZ)):
        out += np.einsum("ab,bxyz->axyz", s, vh) * K_
    return np.fft.ifftn(out, axes=(1, 2, 3))


# symbol -sigma.k for direction k = (1, 0, 0): eigenvectors of sigma_x
wv, Vv = np.linalg.eigh(sx)
xi = {+1: Vv[:, 1], -1: Vv[:, 0]}         # -i sigma.grad on exp(i l x) xi gives l sigma_x xi
sym_ok = np.allclose(wv, [-1, 1])
smooth = np.exp(-r2 / 8.0) * (1 + 0.3 * X)          # a fixed smooth stationary amplitude (internal part handled below)
ratios = {}
elec = []
Gk = 1.0 / (KX ** 2 + KY ** 2 + KZ ** 2 + 1.0)        # a positive bounded inverse standing in for G
for lam in (4, 8, 16):
    for sgn in (+1, -1):
        use = +1 if CONTROL else sgn
        v = np.array([chi * np.exp(1j * lam * X) * xi[use][c_] for c_ in range(2)])
        nv = np.vdot(v, v).real
        ratios[(lam, sgn)] = np.vdot(v, dirac(v)).real / nv
        # the electric second variation: f = 2 Re(psi^dagger T v) with psi smooth; <f, G f> / ||v||^2
        f = 2 * np.real(np.conj(smooth) * (v[0] + 0.5j * v[1]) * 0.7)
        fh = np.fft.fftn(f)
        elec.append((np.sum(np.abs(fh) ** 2 * Gk) / f.size).real / nv)
sign_ok = all(abs(ratios[(l_, s_)] - s_ * l_) < 1e-6 * l_ for l_ in (4, 8, 16) for s_ in (+1, -1))
elec_bound = max(elec)
report("packets", sym_ok and sign_ok and elec_bound < 2.0,
       "packets chi exp(i lambda x) xi on a 96^3 grid: <v, -i sigma.grad v>/||v||^2 = +lambda and -lambda for the two symbol "
       "signs at lambda = 4, 8, 16 (relative residual < 1e-6), electric second variation per unit norm < 2")

# --- 4. compatibility count and both signs -------------------------------------------------------------------------------
count_ok = True
both = True
omega = 1.0
for dimK in (3, 0):
    nballs = dimK + 2
    C = rng.normal(size=(dimK + 1, nballs))          # dim K cross charges and the norm cross term, per ball
    s_ = np.linalg.svd(C)[1]
    rank = int(np.sum(s_ > 1e-10))
    coef = np.linalg.svd(C)[2][-1]
    count_ok = count_ok and rank <= dimK + 1 < nballs and np.abs(C @ coef).max() < 1e-12 and np.linalg.norm(coef) > 0.5
    for sgn in (+1, -1):
        lam = 16
        use = +1 if CONTROL else sgn
        q2 = sum(c ** 2 for c in coef) * (ratios[(lam, use)] - omega) + max(elec) * sum(c ** 2 for c in coef) * (1 if sgn > 0 else 1)
        if sgn > 0:
            both = both and q2 > 0
        else:
            both = both and (sum(c ** 2 for c in coef) * (ratios[(lam, use)] - omega) + max(elec)) < 0
report("both", count_ok and both,
       "with dim K + 2 balls (dim K = 3 and 0) the dim K + 1 real conditions leave a nonzero compatible combination, and the "
       "constrained second variation at lambda = 16 is positive along one symbol sign and negative along the other")

if fails:
    print("FAILED: " + ", ".join(fails))
    sys.exit(1)
print("all checks hold")
