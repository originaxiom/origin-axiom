"""sm3 (fam1-v1-unset-06), Q0264: the Fox complex of the dual spine in a representation, d0 and J, over mpmath."""
import mpmath as mp
import numpy as np


def ad3(g):
    a, b, c, d = g
    return mp.matrix([[a * a, a * b, b * b], [2 * a * c, a * d + b * c, 2 * b * d], [c * c, c * d, d * d]])


def two(g):
    return mp.matrix([[g[0], g[1]], [g[2], g[3]]])


def complex_(rho, rels, d):
    """d0 (d r x d) and J (d N x d r), each relator's Fox derivatives taken along the word; the action x -> rho(g) x"""
    r, one = len(rho), mp.eye(d)
    inv = [m ** -1 for m in rho]
    d0 = mp.matrix(d * r, d)
    for j, m in enumerate(rho):
        for x in range(d):
            for y in range(d):
                d0[d * j + x, y] = m[x, y] - one[x, y]
    J = mp.matrix(d * len(rels), d * r)
    for i, w in enumerate(rels):
        P = one.copy()
        for g, e in w:
            if e < 0:
                P = P * inv[g]
            for x in range(d):
                for y in range(d):
                    J[d * i + x, d * g + y] += e * P[x, y]
            if e > 0:
                P = P * rho[g]
    return d0, J


def norm(M):
    return mp.sqrt(mp.fsum(abs(x) ** 2 for x in M))


def num(M):
    return np.array([[complex(M[i, j]) for j in range(M.cols)] for i in range(M.rows)])


def sv(A):
    return np.linalg.svd(A, compute_uv=False)


def cayley(d, seed=3):
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    H = (X + X.conj().T) / 2
    return (np.eye(d) + 1j * H) @ np.linalg.inv(np.eye(d) - 1j * H)


def study(rho, rels, d):
    d0, J = complex_(rho, rels, d)
    chain = norm(J * d0)
    A, B = num(d0), num(J)
    M1 = np.hstack([A, B.conj().T])
    s0, sJ, s1 = sv(A), sv(B), sv(M1)
    # the same after a unitary change of basis
    U = cayley(d)
    r, N = A.shape[0] // d, B.shape[0] // d
    A2 = np.kron(np.eye(r), U) @ A @ U.conj().T
    B2 = np.kron(np.eye(N), U) @ B @ np.kron(np.eye(r), U.conj().T)
    drift = max(np.abs(sv(A2) - s0).max(), np.abs(sv(B2) - sJ).max(),
                np.abs(sv(np.hstack([A2, B2.conj().T])) - s1).max())
    null = lambda s, n: n - int((s > 1e-8).sum())
    n1 = d * r
    return dict(chain=chain, null_J=null(sJ, n1), h0=null(s0, d), h1=null(s1, n1), drift=drift, low0=float(s0.min()),
                low1=float(sorted(s1)[0]) if len(s1) == n1 else 0.0, rankJ=int((sJ > 1e-8).sum()), r=r,
                gapJ=float(min(x for x in sJ if x > 1e-8)))
