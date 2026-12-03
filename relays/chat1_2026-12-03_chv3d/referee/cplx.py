"""Referee's own complex check at (0,0,0): the largest layers, own gauge, own layer-finding, closed-form tau.

Gauge Z1 = a S^-1, Z2 = b C (C = diag(lam^k), S e_k = e_(k+1)), Z3 = c (Z1 Z2)^-1, at the embedding A = e(v/2N), w = e(v/6),
a = b = e(v/6N), c^N = w (ab)^N, the weight fixed by H^2 = (c A)^2 = e(v (N - r)/N) for a radical of dimension r.
tau's intertwiner in closed form: L Z1 = Z2 L, L Z2 = Z3 L gives L_jk = kappa^j lam^(-j(j+1)/2) lam^(-jk), kappa = c/(a b^2)
(unitary up to scale), hence L X = Y L, L Y = Z L, L Z = X L. S and T by the kernel of the stacked relations (SVD).
Layers: d = N is the whole space; d = N - 1 is the kernel of the common left eigenvector (the 1-dim top); d = N - 2 is
the quotient by the 2-dim radical of the complementary weight (found as the span of common... see layer()).
Compactness: (i) the largest eigenvalue-modulus ratio over a word set; (ii) the invariant Hermitian forms, piece by
piece (definite on every piece = compact).
"""
import cmath
import itertools
import math
import sys

import numpy as np


def e(x):
    return cmath.exp(2j * cmath.pi * x)


def lift(N, u):
    for j in (0, 1, 2):
        v = u + 2 * N * j
        if math.gcd(v, 12 * N) == 1:
            return v


def rep(N, v, r):
    """the Chekhov-Fock rep at (0,0,0)'s first ray point, embedding v, weight whose radical has dimension r."""
    A = e(v / (2 * N))
    lam, mu = A ** -2, A ** -1
    a = b = e(v / (6 * N))
    C = np.diag([lam ** k for k in range(N)])
    S = np.roll(np.eye(N), 1, axis=0)        # S e_k = e_(k+1)
    Si = S.T
    Z1, Z2 = a * Si, b * C
    P = Z1 @ Z2
    PN = np.linalg.matrix_power(P, N)
    sN = PN[0, 0]
    cN = e(v / 6) * sN
    target = e(v * (N - r) / N)
    best = None
    for j in range(N):
        c = cN ** (1 / N) * e(j / N)
        dist = abs((c * A) ** 2 - target)
        if best is None or dist < best[0]:
            best = (dist, c)
    c = best[1]
    Z3 = c * np.linalg.inv(P)
    inv = np.linalg.inv

    def tr(P_, Q_):
        return (P_ @ Q_) / mu + inv(P_) @ inv(Q_) / mu + mu * P_ @ inv(Q_)
    X, Y, Z = tr(Z1, Z2), tr(Z2, Z3), tr(Z3, Z1)
    k = A ** 2 - A ** -2
    rel = max(np.abs(A * P_ @ Q_ - Q_ @ P_ / A - k * R_).max() for P_, Q_, R_ in ((X, Y, Z), (Y, Z, X), (Z, X, Y)))
    kappa = c / (a * b * b)
    jj = np.arange(N)
    Lt = (kappa ** jj * lam ** (-(jj * (jj + 1)) / 2.0))[:, None] * lam ** (-np.outer(jj, jj).astype(float))
    # recompute lam powers exactly by angle to avoid branch issues
    ang = np.angle(lam)
    Lt = np.exp(1j * (jj * np.angle(kappa) - ang * (jj * (jj + 1) / 2.0)))[:, None] * np.exp(-1j * ang * np.outer(jj, jj))
    Lt = Lt / math.sqrt(N)
    chk = max(np.abs(Lt @ Z1 - Z2 @ Lt).max(), np.abs(Lt @ Z2 - Z3 @ Lt).max())
    return dict(A=A, X=X, Y=Y, Z=Z, rel=rel, wdist=best[0], Ltau=Lt, Ltau_check=chk, Zs=(Z1, Z2, Z3))


def act(A, g, X, Y, Z):
    if g == 'tau':
        return Y, Z, X
    if g == 'S':
        return Y, X, A * X @ Y - A ** 2 * Z
    if g == 'T':
        return X, Z, X @ Z / A - Y / A ** 2


def kernel_intertwiner(sig, img):
    d = len(sig[0])
    I = np.eye(d)
    M = np.vstack([np.kron(G.T, I) - np.kron(I, Gp) for G, Gp in zip(sig, img)])
    u, s, vh = np.linalg.svd(M)
    return vh[-1].conj().reshape(d, d, order='F'), s[-1] / s[0], s[-2] / s[0]


def layer(N, v, d):
    """returns (A, sig, Q, R) with sig the layer's X, Y, Z in an orthonormal basis Q of the layer (sub or complement)."""
    if d == N:
        R = rep(N, v, N)
        return R, [R['X'], R['Y'], R['Z']], np.eye(N, dtype=complex), 'whole', 0.0
    if d == N - 1:
        R = rep(N, v, d)          # radical of dimension N - 1: top is 1-dim; the common left eigenvector
        X, Y, Z = R['X'], R['Y'], R['Z']
        vals, vecs = np.linalg.eig(X.T)
        best = None
        for i in range(N):
            f = vecs[:, i]
            f = f / np.linalg.norm(f)
            res = 0
            for G in (Y, Z):
                g = G.T @ f
                res = max(res, np.linalg.norm(g - (np.vdot(f, g)) * f))
            if best is None or res < best[0]:
                best = (res, f)
        f = best[1]
        # U = {x : f^T x = 0}
        u_, s_, vh_ = np.linalg.svd(f.reshape(1, -1))
        Q = vh_[1:].conj().T
        inv_res = max(np.linalg.norm(G @ Q - Q @ (Q.conj().T @ G @ Q)) for G in (X, Y, Z))
        return R, [Q.conj().T @ G @ Q for G in (X, Y, Z)], Q, 'radical via left eigenvector (res %.1e)' % best[0], inv_res
    if d == N - 2:
        R = rep(N, v, 2)          # radical of dimension 2; the layer is the quotient (top), d = N - 2
        X, Y, Z = R['X'], R['Y'], R['Z']
        # the 2-dim radical: the common invariant 2-plane; find it as the span of eigenvectors of a generic element whose
        # cyclic span is 2-dimensional (own implementation, orthogonal projection test)
        Gm = X + 0.29 * Y - 0.53 * Z
        vals, vecs = np.linalg.eig(Gm)
        cand = []
        for i in range(N):
            x = vecs[:, i] / np.linalg.norm(vecs[:, i])
            B = [x]
            for _ in range(3):
                Bm = np.linalg.qr(np.array(B).T)[0]
                new = []
                for G in (X, Y, Z):
                    for col in Bm.T:
                        y = G @ col
                        y = y - Bm @ (Bm.conj().T @ y)
                        if np.linalg.norm(y) > 1e-7 * np.linalg.norm(G):
                            new.append(y / np.linalg.norm(y))
                if not new:
                    break
                B.append(new[0])
            Bm = np.linalg.qr(np.array(B).T)[0]
            if Bm.shape[1] == 2:
                res = max(np.linalg.norm(G @ Bm - Bm @ (Bm.conj().T @ G @ Bm)) for G in (X, Y, Z))
                cand.append((res, Bm))
        cand.sort(key=lambda t: t[0])
        U = cand[0][1]
        full = np.linalg.svd(U.conj().T)[2].conj().T   # columns: an orthonormal basis; last N-2 span U-perp
        Q = full[:, 2:]
        inv_res = cand[0][0]
        return R, [Q.conj().T @ G @ Q for G in (X, Y, Z)], Q, 'quotient by 2-dim radical', inv_res
    raise ValueError


def intertwiners(R, sig, Q):
    A = R['A']
    Ls, info = {}, {}
    for g in ('S', 'T'):
        L, s0, s1 = kernel_intertwiner(sig, act(A, g, *sig))
        Ls[g], info[g] = L, (s0, s1)
    Lt = Q.conj().T @ R['Ltau'] @ Q
    res = max(np.linalg.norm(Lt @ s - t @ Lt) for s, t in zip(sig, act(A, 'tau', *sig)))
    Ls['tau'], info['tau'] = Lt, ('closed form; relation residual %.1e' % res,)
    return Ls, info


def unit(M):
    d = len(M)
    return M / abs(np.linalg.det(M)) ** (1 / d)


def words(Ls, maxlen=6):
    gens = {'S': unit(Ls['S']), 't': unit(Ls['tau']), 'T': unit(Ls['T'])}
    out = []
    for L in range(1, maxlen + 1):
        for w in itertools.product('StT', repeat=L):
            W = np.eye(len(Ls['S']), dtype=complex)
            for ch in w:
                W = W @ gens[ch]
            out.append((''.join(w), W))
    return out


def ratio(W):
    m = np.abs(np.linalg.eigvals(W))
    return m.max() / m.min()


def forms(Ls):
    """the invariant sesquilinear forms H (g^H H g = H for g = S, tau, T, unit-det); returns basis and singular values."""
    gs = [unit(Ls[k]) for k in ('S', 'tau', 'T')]
    d = len(gs[0])
    I = np.eye(d * d)
    M = np.vstack([np.kron(g.T, g.conj().T) - I for g in gs])
    u, s, vh = np.linalg.svd(M)
    return vh, s


def definiteness(Ls, k):
    """take the k-dim kernel; Hermitian basis; return the best min-eigenvalue/max-abs-eigenvalue over the span (grid)."""
    vh, s = forms(Ls)
    d = len(Ls['S'])
    Hs = [vh[-i - 1].conj().reshape(d, d, order='F') for i in range(k)]
    herm = []
    for H in Hs:
        for Hh in ((H + H.conj().T) / 2, (H - H.conj().T) / 2j):
            if np.linalg.norm(Hh) > 1e-8:
                herm.append(Hh / np.linalg.norm(Hh))
    # orthonormalize the real span
    vecs = np.array([h.flatten() for h in herm])
    rv = np.hstack([vecs.real, vecs.imag])
    uu, ss, vv = np.linalg.svd(rv, full_matrices=False)
    basis = []
    for i in range(len(ss)):
        if ss[i] > 1e-6 * ss[0]:
            x = vv[i]
            n2 = d * d
            basis.append((x[:n2] + 1j * x[n2:]).reshape(d, d))
    best = -np.inf
    bestv = None
    if len(basis) == 1:
        ev = np.linalg.eigvalsh((basis[0] + basis[0].conj().T) / 2)
        for sg in (1, -1):
            r = (sg * ev).min() / np.abs(ev).max()
            if r > best:
                best, bestv = r, sg * ev
    else:
        for th in np.linspace(0, 2 * np.pi, 3601):
            H = math.cos(th) * basis[0] + math.sin(th) * basis[1]
            ev = np.linalg.eigvalsh((H + H.conj().T) / 2)
            r = ev.min() / np.abs(ev).max()
            if r > best:
                best, bestv = r, ev
    return len(basis), s[-k - 1:][::-1] / s[0], best


def study(N, u, d, maxlen=6, verbose=True):
    v = lift(N, u)
    R, sig, Q, how, inv_res = layer(N, v, d)
    Ls, info = intertwiners(R, sig, Q)
    ws = words(Ls, maxlen)
    rs = [(ratio(W), name) for name, W in ws]
    rs.sort()
    return dict(N=N, u=u, v=v, d=d, how=how, inv_res=inv_res, rel=R['rel'], wdist=R['wdist'],
                Ltau_check=R['Ltau_check'], info=info, maxratio=rs[-1], nwords=len(rs), Ls=Ls)


if __name__ == '__main__':
    pass
