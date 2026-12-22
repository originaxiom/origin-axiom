#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0206, the geometric register's balanced frames: the finite algebra. Standard library, sympy and numpy.

    python3 relays/claims/banking/code/sm2_Q0206_frames.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0206_frames.py --control  # the traceless multiplier not absorbed (no parallel potential): the frame equation fails, exit 1

  * The Gram constraint (sympy): for the 2 x 2 Gram g = Psi^H Psi of psi's two spectator columns, the integrated charges
    tr(g tau_b), b = 1, 2, 3 (Pauli matrices), vanish iff g = c I; so psi = (epsilon/sqrt 2) Q with Q^H Q = I at norm epsilon.
  * The graph chart (numpy, seeded, n = 9, S of dimension 2, D = diag(D_S, D_perp) hermitian): with P the orthogonal projector on
    the column span of [I; L], tr(P D) = tr[(I + L^H L)^-1 (D_S + L^H D_perp L)] for 5 random L (the card's half is the q = Q/sqrt 2
    normalisation).
  * Second order at L = 0: d^2/ds^2 tr(P(sL) D) at 0 equals 2 Re tr(L^H (D_perp L - L D_S)) (central differences against the formula).
    The Sylvester map L -> D_perp L - L D_S is invertible when spec D_S and spec D_perp are disjoint, and when they share eigenvalues
    its kernel has dimension sum over shared values of the product of multiplicities (the tangent of the critical manifold).
  * The multiplier: for the frame equation D Q = Q Lambda with Lambda hermitian 2 x 2, Lambda = omega I + sum alpha_b tau_b with
    alpha real, and Q (sum alpha_b tau_b) is the action of the parallel potential I (x) sum alpha_b tau_b^T on psi as an n x 2 array.
    A frame of two eigenvectors (eigenvalues l1 != l2) solves (D - A) Q = Q (omega I) with omega = (l1 + l2)/2 and the parallel
    potential A acting as Q -> Q diag(l1 - omega, l2 - omega).
  * 129 vectors in C^128: the Gram has rank at most 128, so it is never c I with c != 0; hence some pair of the 129 has a
    non-scalar pointwise Gram wherever one is nonzero. And 78 + 3 + 64 * 2 + 13 * 3 = 248.
Premises not recomputed: Q0008's factorization D = D13 (x) I_2, the spectator centralizer su(2), and the gapped antiperiodic cusp;
the analysis on m004 is the card's hand proof.
"""
import sys
import sympy as sp
import numpy as np

CONTROL = "--control" in sys.argv
ok = {}
a, b = sp.symbols("a b", real=True)
taus = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
cr, ci = sp.symbols("cr ci", real=True)
g2 = sp.Matrix([[a, cr + sp.I * ci], [cr - sp.I * ci, b]])
sol = sp.solve([sp.expand((g2 * t_).trace()) for t_ in taus], [a, b, cr, ci], dict=True)
ok["Gram"] = len(sol) == 1 and sp.simplify(g2.subs(sol[0]) - g2.subs(sol[0])[0, 0] * sp.eye(2)) == sp.zeros(2, 2)
rng = np.random.default_rng(20261222); n, k = 9, 2
def herm(m): A = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m)); return (A + A.conj().T) / 2
DS, DP = herm(k), herm(n - k); D = np.block([[DS, np.zeros((k, n - k))], [np.zeros((n - k, k)), DP]])
def trPD(L):
    X = np.vstack([np.eye(k), L]); P = X @ np.linalg.inv(X.conj().T @ X) @ X.conj().T
    return np.real(np.trace(P @ D))
def formula(L): return np.real(np.trace(np.linalg.inv(np.eye(k) + L.conj().T @ L) @ (DS + L.conj().T @ DP @ L)))
ok["chart"] = all(abs(trPD(L) - formula(L)) < 1e-12 for L in [0.3 * (rng.normal(size=(n - k, k)) + 1j * rng.normal(size=(n - k, k))) for _ in range(5)])
L = rng.normal(size=(n - k, k)) + 1j * rng.normal(size=(n - k, k)); h = 1e-4
d2 = (trPD(h * L) - 2 * trPD(0 * L) + trPD(-h * L)) / h ** 2
ok["second order"] = abs(d2 - 2 * np.real(np.trace(L.conj().T @ (DP @ L - L @ DS)))) < 1e-5
def sylv(DS_, DP_): return np.kron(np.eye(DS_.shape[0]), DP_) - np.kron(DS_.T, np.eye(DP_.shape[0]))      # vec(DP L - L DS)
ok["Sylvester"] = np.min(np.linalg.svd(sylv(DS, DP), compute_uv=False)) > 1e-8
# shared eigenvalues: D_S = diag(1, 2), D_perp with eigenvalue 1 twice and 2 once
U, _ = np.linalg.qr(rng.normal(size=(n - k, n - k)) + 1j * rng.normal(size=(n - k, n - k)))
DP2 = U @ np.diag([1, 1, 2, 5, -3, 7, 0.5]) @ U.conj().T; DS2 = np.diag([1.0, 2.0])
sv = np.linalg.svd(sylv(DS2, DP2), compute_uv=False)
ok["kernel"] = int(np.sum(sv < 1e-10)) == 1 * 2 + 1 * 1
# the multiplier
l1, l2 = -0.4, 1.3
Q = np.linalg.qr(rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2)))[0]
Rest = np.linalg.qr(np.column_stack([Q, rng.normal(size=(n, n - 2)) + 1j * rng.normal(size=(n, n - 2))]))[0]
Dm = Rest @ np.diag([l1, l2] + list(rng.uniform(2, 5, size=n - 2))) @ Rest.conj().T; Dm = (Dm + Dm.conj().T) / 2
Q = Rest[:, :2]
om = (l1 + l2) / 2; Aq = Q @ np.diag([l1 - om, l2 - om])                  # the parallel potential acting on the frame
lam = Q.conj().T @ Dm @ Q
alpha = [np.real(np.trace((lam - om * np.eye(2)) @ np.array(t_.tolist(), dtype=complex))) / 2 for t_ in taus]
tr_part = sum(al * np.array(t_.tolist(), dtype=complex) for al, t_ in zip(alpha, taus))
absorb = 0 if CONTROL else 1
ok["multiplier"] = (np.max(np.abs(lam - lam.conj().T)) < 1e-12 and abs(np.trace(lam) / 2 - om) < 1e-12 and np.max(np.abs(lam - om * np.eye(2) - tr_part)) < 1e-12
                    and np.max(np.abs(Dm @ Q - absorb * Aq - om * Q)) < 1e-12)
# 129 vectors in C^128
V = rng.normal(size=(128, 129)) + 1j * rng.normal(size=(128, 129))
ok["129 in 128"] = np.linalg.matrix_rank(V.conj().T @ V) <= 128 and 78 + 3 + 64 * 2 + 13 * 3 == 248
print("Gram: tr(g tau_b) = 0 for b = 1, 2, 3 iff g = c I %s; graph chart tr(P D) = tr[(I + L^H L)^-1 (D_S + L^H D_perp L)] %s; second order 2 Re tr(L^H (D_perp L - L D_S)) %s"
      % (ok["Gram"], ok["chart"], ok["second order"]))
print("Sylvester map invertible for disjoint spectra %s, kernel dimension 3 = 2 x 1 + 1 x 1 with shared eigenvalues %s; multiplier omega I + traceless, absorbed by the parallel potential %s; 129 in C^128 and 248 %s"
      % (ok["Sylvester"], ok["kernel"], ok["multiplier"], ok["129 in 128"]))
print("DECISIVE: integrated spectator neutrality is a scalar Gram, so psi = (epsilon/sqrt 2) Q with Q an orthonormal frame: %s" % ok["Gram"])
print("DECISIVE: in the graph chart the kinetic trace is tr[(I + L*L)^-1 (D_S + L* D_perp L)] with Hessian D_perp L - L D_S, invertible off the critical manifold's tangent: %s"
      % (ok["chart"] and ok["second order"] and ok["Sylvester"] and ok["kernel"]))
print("DECISIVE: the hermitian multiplier is a common frequency plus a traceless part carried by the parallel temporal potential, and 129 distinct-eigenvalue modes cannot all have scalar pointwise Grams in a 128-dimensional fiber: %s"
      % (ok["multiplier"] and ok["129 in 128"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
