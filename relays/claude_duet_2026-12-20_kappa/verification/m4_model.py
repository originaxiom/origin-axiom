"""Part 4: a level-4 (S4) modular lepton model on theta constants, built by the pre-registered weight rule.
Forms of weight k = polynomials of degree k in x=th2^2, y=th3^2, z=th4^2 modulo y^2 = x^2 + z^2.
Representations and invariant couplings are solved numerically (no hand-copied Clebsch-Gordan tables). numpy only."""
import itertools, cmath, math
import numpy as np

NT = 40
def thetas(tau):
    e = lambda p: cmath.exp(1j * math.pi * tau * p)  # q^p with q = e^{i pi tau}, no branch cut
    th2 = 2 * sum(e((n + 0.5) ** 2) for n in range(NT))
    th3 = 1 + 2 * sum(e(n * n) for n in range(1, NT))
    th4 = 1 + 2 * sum((-1) ** n * e(n * n) for n in range(1, NT))
    return th2 ** 2, th3 ** 2, th4 ** 2

def monomials(k):
    d = k  # theta_i^2 has weight 1, so weight k <-> degree k (dim 2k+1)
    return [(a, 0, d - a) for a in range(d + 1)] + [(a, 1, d - 1 - a) for a in range(d)]

def forms(k, tau, th=None):
    x, y, z = th if th is not None else thetas(tau)
    return np.array([x ** a * y ** b * z ** c for (a, b, c) in monomials(k)], dtype=complex)

SAMPLE = [complex(0.037 * i - 0.6, 0.9 + 0.05 * ((i * 7) % 11)) for i in range(40)]  # 40 points > max dim 13
def action(k):
    """S, T on the weight-k space: f(-1/tau) tau^-k = S f(tau); f(tau+1) = T f(tau)."""
    F = np.array([forms(k, t) for t in SAMPLE])
    GS = np.array([forms(k, -1 / t) * t ** (-k) for t in SAMPLE])
    GT = np.array([forms(k, t + 1) for t in SAMPLE])
    S = np.linalg.lstsq(F, GS, rcond=None)[0].T
    T = np.linalg.lstsq(F, GT, rcond=None)[0].T
    res = max(np.abs(F @ S.T - GS).max(), np.abs(F @ T.T - GT).max())
    # entries are exact Gaussian-rational numbers; snap away float noise so group words close exactly
    snap = lambda M: np.round(M.real, 9) + 1j * np.round(M.imag, 9)
    return snap(S), snap(T), res

def group(S, T, cap=2000):
    I = np.eye(S.shape[0], dtype=complex); key = lambda M: tuple(complex(round(z.real, 6) + 0.0, round(z.imag, 6) + 0.0) for z in M.flatten())
    seen = {key(I): I}; fr = [I]
    while fr:
        nf = []
        for A in fr:
            for g in (S, T):
                B = A @ g; k = key(B)
                if k not in seen:
                    seen[k] = B; nf.append(B)
                    if len(seen) > cap: raise RuntimeError("group too big")
        fr = nf
    return list(seen.values())

def nullspace(A, tol=1e-8):
    u, s, vh = np.linalg.svd(A)
    r = int((s > tol * max(1, s[0])).sum())
    return vh[r:].conj().T

def irreducible_pieces(S, T):
    """isotypic subspaces via a random element of the commutant"""
    d = S.shape[0]; I = np.eye(d)
    A = np.vstack([np.kron(S, I) - np.kron(I, S.T), np.kron(T, I) - np.kron(I, T.T)])
    C = nullspace(A)
    rng = np.random.default_rng(1)
    X = (C @ rng.normal(size=C.shape[1])).reshape(d, d)
    w, V = np.linalg.eig(X)
    pieces = []; used = np.zeros(d, bool)
    for i in range(d):
        if used[i]: continue
        idx = [j for j in range(d) if abs(w[j] - w[i]) < 1e-6]
        for j in idx: used[j] = True
        pieces.append(V[:, idx])
    return pieces, C.shape[1]

def restrict(M, P):
    # P columns span an invariant subspace: M P = P R
    return np.linalg.lstsq(P, M @ P, rcond=None)[0]

def unitarize(S, T):
    G = group(S, T)
    H = sum(g.conj().T @ g for g in G)
    w, V = np.linalg.eigh(H); Hh = V @ np.diag(np.sqrt(w)) @ V.conj().T; Hi = np.linalg.inv(Hh)
    return Hh @ S @ Hi, Hh @ T @ Hi, len(G)

def cp_basis(S, T):
    """unitary rep -> basis with T diagonal and S real (CP-canonical: S real, T* = T^-1)."""
    w, V = np.linalg.eig(T)
    order = np.argsort([cmath.phase(x) % (2 * math.pi) for x in w]); V = V[:, order]
    V, _ = np.linalg.qr(V)  # T unitary with distinct eigenvalues: eigenvectors orthogonal
    S2 = V.conj().T @ S @ V; T2 = V.conj().T @ T @ V
    d = S.shape[0]; ph = np.zeros(d)
    for kk in range(1, d):
        if abs(S2[0, kk]) > 1e-9: ph[kk] = cmath.phase(S2[0, kk])
    D = np.diag(np.exp(-1j * ph))
    S3 = D.conj().T @ S2 @ D
    if np.abs(S3.imag).max() > 1e-8:  # try flipping overall sign conventions
        raise RuntimeError("could not make S real")
    return S3.real.astype(complex), np.diag(np.diag(T2)), V @ D

def realify(N):
    """real basis of a complex subspace closed under conjugation"""
    if N.shape[1] == 0: return N
    M = np.hstack([N.real, N.imag])
    u, s, vh = np.linalg.svd(M, full_matrices=False)
    r = N.shape[1]
    return u[:, :r]

def invariants(mats_S, mats_T):
    """vectors v in the tensor product with (kron of transposes) v = v for S and T"""
    KS = mats_S[0].T; KT = mats_T[0].T
    for a, b in zip(mats_S[1:], mats_T[1:]):
        KS = np.kron(KS, a.T); KT = np.kron(KT, b.T)
    n = KS.shape[0]
    return nullspace(np.vstack([KS - np.eye(n), KT - np.eye(n)]))
