"""Banking seat V1 (fam1-v1-unset-04), own check of Q0202: conjugate-pair cancellation of the minimal temporal source.

Route: real gamma matrices of Cl(16) built from octonion-like anticommuting 8x8 sets, the semispin 128 of Spin(16) as the
real odd coefficient space with its 120 real skew generators R_ab, T_ab = i R_ab, the spin conjugation J_s = i sigma_2 K,
and J = J_s x K_E. Checks the sign laws for the temporal vertex I x T and the spatial vertices sigma_j x T, J-invariant
densities, and the card's local witness.  --control drops the internal conjugation (J becomes linear) and must fail.
"""
import itertools
import sys

import numpy as np

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(20261222)
TOL = 1e-10
fails = []


def check(name, ok):
    if not ok:
        fails.append(name)
    return ok


# --- 1. spin conjugation ---------------------------------------------------------------------------------------------
s1 = np.array([[0, 1], [1, 0]], dtype=complex)
s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
s3 = np.array([[1, 0], [0, -1]], dtype=complex)
sig = [s1, s2, s3]
Us = 1j * s2                                     # J_s psi = Us conj(psi); Us is real
cj = [1j * s for s in sig]
# J_s^2 = Us conj(Us) = -I
r1 = np.abs(Us @ Us.conj() + np.eye(2)).max()
# J_s c_j J_s^-1 = Us conj(c_j) Us^-1 ; commutes iff equal to c_j
r2 = max(np.abs(Us @ c.conj() @ np.linalg.inv(Us) - c).max() for c in cj)
# J_s^-1 sigma_j J_s : flips each sigma_j
r3 = max(np.abs(Us @ s.conj() @ np.linalg.inv(Us) + s).max() for s in sig)
check("spin conjugation", r1 < TOL and r2 < TOL and r3 < TOL)
print("DECISIVE: spin conjugation J_s = i sigma_2 K: J_s^2 = -I, commutes with c_j = i sigma_j, flips sigma_j; residual < 1e-10: %s"
      % (r1 < TOL and r2 < TOL and r3 < TOL))

# --- 2. the semispin 128 with a real structure --------------------------------------------------------------------------
one = np.eye(2)
a = np.array([[0.0, 1.0], [-1.0, 0.0]])          # i sigma_2, real antisymmetric, a^2 = -1
b = np.array([[0.0, 1.0], [1.0, 0.0]])
c = np.array([[1.0, 0.0], [0.0, -1.0]])
prods = []
for t in itertools.product([one, b, a, c], repeat=3):
    m = np.kron(np.kron(t[0], t[1]), t[2])
    if np.allclose(m, -m.T) and np.allclose(m @ m, -np.eye(8)):
        prods.append(m)


def anti(x, y):
    return np.allclose(x @ y + y @ x, 0)


seven = None
for combo in itertools.combinations(range(len(prods)), 7):
    if all(anti(prods[i], prods[j]) for i, j in itertools.combinations(combo, 2)):
        seven = [prods[i] for i in combo]
        break
G8 = [np.block([[np.zeros((8, 8)), e], [e.T, np.zeros((8, 8))]]) for e in seven]
G8.append(np.block([[np.zeros((8, 8)), np.eye(8)], [np.eye(8), np.zeros((8, 8))]]))
chi8 = np.eye(16)
for g in G8:
    chi8 = chi8 @ g
G16 = [np.kron(g, np.eye(16)) for g in G8] + [np.kron(chi8, g) for g in G8]
cl_ok = all(np.allclose(G16[i] @ G16[j] + G16[j] @ G16[i], 2.0 * (i == j) * np.eye(256))
            for i in range(16) for j in range(i, 16)) and all(np.allclose(g, g.T) for g in G16)
chi16 = np.eye(256)
for g in G16:
    chi16 = chi16 @ g
w, V = np.linalg.eigh((chi16 + chi16.T) / 2)
P = V[:, w > 0]                                   # real orthonormal basis of the +1 chirality
R = []
for i, j in itertools.combinations(range(16), 2):
    full = G16[i] @ G16[j] / 2.0
    R.append(P.T @ full @ P)
dim = P.shape[1]
skew = max(np.abs(r + r.T).max() for r in R)
real = max(np.abs(np.imag(r)).max() for r in R)
rank = np.linalg.matrix_rank(np.array([r.ravel() for r in R]))
# closure under commutators (the span is a Lie algebra of dimension 120)
basis = np.array([r.ravel() for r in R]).T
Q, _ = np.linalg.qr(basis)
close = 0.0
for _ in range(40):
    x, y = R[rng.integers(120)], R[rng.integers(120)]
    cm = (x @ y - y @ x).ravel()
    close = max(close, np.abs(cm - Q @ (Q.T @ cm)).max())
T = [1j * r for r in R]
herm = max(np.abs(t - t.conj().T).max() for t in T)
flipT = max(np.abs(t.conj() + t).max() for t in T)   # K_E T K_E = conj(T) = -T
ok2 = cl_ok and dim == 128 and len(R) == 120 and rank == 120 and skew < TOL and real == 0 and close < TOL and herm < TOL and flipT < TOL
check("odd space", ok2)
print("DECISIVE: odd coefficient space: real Cl(16) gammas, semispin dimension %d, %d real skew generators of rank %d, closed under "
      "commutators, T = i R Hermitian and flipped by K_E; residual < 1e-10: %s" % (dim, len(R), rank, ok2))

# --- 3. sign laws -------------------------------------------------------------------------------------------------------
U = np.kron(Us, np.eye(128))                      # J psi = U conj(psi): spin conjugation with K_E


def J(psi):
    return U @ psi if CONTROL else U @ psi.conj()


def ev(psi, M):
    return np.vdot(psi, M @ psi)


worst_t, worst_s, worst_jj = 0.0, 0.0, 0.0
gens = rng.choice(120, 24, replace=False)
for _ in range(6):
    psi = rng.normal(size=256) + 1j * rng.normal(size=256)
    jp = J(psi)
    worst_jj = max(worst_jj, np.abs(J(jp) + psi).max() if not CONTROL else 0.0)
    for k in gens:
        Tt = np.kron(np.eye(2), T[k])
        worst_t = max(worst_t, abs(ev(jp, Tt) + ev(psi, Tt)))
        for s in sig:
            Ts = np.kron(s, T[k])
            worst_s = max(worst_s, abs(ev(jp, Ts) - ev(psi, Ts)))
# a generic real skew generator in a small dimension (the card's reach is a class)
n = 5
Rg = rng.normal(size=(n, n)); Rg = Rg - Rg.T; Tg = 1j * Rg
Ug = np.kron(Us, np.eye(n))
for _ in range(20):
    psi = rng.normal(size=2 * n) + 1j * rng.normal(size=2 * n)
    jp = Ug @ psi if CONTROL else Ug @ psi.conj()
    worst_t = max(worst_t, abs(ev(jp, np.kron(np.eye(2), Tg)) + ev(psi, np.kron(np.eye(2), Tg))))
    for s in sig:
        worst_s = max(worst_s, abs(ev(jp, np.kron(s, Tg)) - ev(psi, np.kron(s, Tg))))
ok3 = worst_t < TOL and worst_s < TOL and worst_jj < TOL
check("sign laws", ok3)
print("DECISIVE: under J the temporal vertex I x T_a changes sign and each spatial vertex sigma_j x T_a keeps it (24 generators of "
      "the 128 and a generic 5-dimensional class member, random spinors); residual < 1e-10: %s" % ok3)

# --- 4. J-invariant densities and the local witness ---------------------------------------------------------------------
worst_rho = 0.0
for _ in range(3):
    rho = np.zeros((256, 256), dtype=complex)
    for _ in range(3):
        v = rng.normal(size=256) + 1j * rng.normal(size=256)
        v /= np.linalg.norm(v)
        nocc = rng.uniform(0.1, 1.0)
        jv = J(v)
        rho += nocc * (np.outer(v, v.conj()) + np.outer(jv, jv.conj()))
    for k in gens:
        worst_rho = max(worst_rho, abs(np.trace(rho @ np.kron(np.eye(2), T[k]))))
k0 = int(gens[0])
wq, Vq = np.linalg.eigh(T[k0])
q = wq[-1]
x = Vq[:, -1]
up = np.array([1.0, 0.0])
psi = np.kron(up, x)
jp = J(psi)
spin_minus = abs(ev(jp, np.kron(s3, np.eye(128))) + 1) < TOL
charge_mq = abs(ev(jp, np.kron(np.eye(2), T[k0])) + q) < TOL
tot0 = abs(ev(psi, np.kron(np.eye(2), T[k0])) + ev(jp, np.kron(np.eye(2), T[k0])))
tot3 = abs(ev(psi, np.kron(s3, T[k0])) + ev(jp, np.kron(s3, T[k0])) - 2 * q)
ok4 = worst_rho < 1e-9 and spin_minus and charge_mq and tot0 < TOL and tot3 < TOL and q > 0.1
check("densities and witness", ok4)
print("DECISIVE: J-invariant finite-rank densities have zero temporal charge in every tested channel; the witness (spin +, charge q) "
      "pairs with (spin -, charge -q), total temporal 0 and spatial third component 2q (q = top eigenvalue of one T_a); "
      "residual < 1e-9: %s" % ok4)

if fails:
    print("FAILED: " + ", ".join(fails))
    sys.exit(1)
print("all checks hold")
