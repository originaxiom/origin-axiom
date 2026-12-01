"""sm3's Weil matrices rho_{N,r} for Q0117, from the card's definitions (numpy for the matrices, mpmath for Gauss sums)."""
from math import gcd
import numpy as np
import mpmath as mp

W3 = np.exp(2j * np.pi / 3)


def jacobi(a, n):
    a %= n
    t = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            t = -t
        a %= n
    return t if n == 1 else 0


def gauss(N, a):
    return mp.fsum(mp.expjpi(mp.mpf(2 * ((a * b * b) % N)) / N) for b in range(N))


def mats(N, r):
    inv2 = (N + 1) // 2
    z = lambda e: np.exp(2j * np.pi * (e % N) / N)
    j = np.arange(N)
    Gr = complex(gauss(N, (-r * inv2) % N))
    L = np.diag(z(r * inv2 * j * j))
    S = z(r * np.outer(j, j)) / Gr
    C = S.conj().T @ L.conj().T
    P = np.zeros((N, N))
    P[(-j) % N, j] = 1
    return L, S, C, P, Gr


def projectors(C):
    I = np.eye(C.shape[0])
    return [(I + W3 ** (-q) * C + W3 ** q * C.conj().T) / 3 for q in range(3)]


def what6(L, C):
    Ci = np.linalg.inv(C)
    Wp = sum(np.linalg.matrix_power(C, k) @ L @ np.linalg.matrix_power(Ci, k) for k in range(3))
    return Wp + Wp.conj().T


def sector_spec(X, Pq):
    """eigenvalues of the Hermitian X restricted to the range of the projector Pq"""
    ev, V = np.linalg.eigh((Pq + Pq.conj().T) / 2)
    B = V[:, ev > 0.5]
    return np.sort(np.linalg.eigvalsh(B.conj().T @ X @ B)) if B.shape[1] else np.array([])
