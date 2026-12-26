"""the motions of the even space on a sort (n, v), in the frame that goes out from the middle"""
import numpy as np
from functools import lru_cache
def J_(s):
    m = np.arange(s, -s - 1, -1); p = np.diag(np.sqrt(np.maximum(s * (s + 1) - m[1:] * (m[1:] + 1), 0)), 1); return np.array([(p + p.T) / 2, (p - p.T) / 2j, np.diag(m)], complex)
def C_(n, v, l): return 1j / l * np.sqrt((l * l - n * n) * (l * l + v * v) / (4. * l * l - 1)) if l > n else 0.
def A_(n, v, l): return -n * v / (l * (l + 1.)) if l else 0.
def Kz(n, v, m, top):
    """K along the third axis on the vectors of weight m, l from max(n, |m|) to top"""
    l0 = max(n, abs(m)); ls = np.arange(l0, top + 1); d = np.array([-A_(n, v, l) * m for l in ls]); g = np.array([C_(n, v, l) * np.sqrt(l * l - m * m) for l in ls[1:]]); return ls, np.diag(d) + np.diag(g, 1) + np.diag(np.conj(g), -1)
def radial(n, v, m, s, r, L, top=None):
    """<l m| exp(-i r K_z) |s m> for l = 0..L (0 where there is none) at all distances r (may be below 0)"""
    top = top or L + 40; ls, M = Kz(n, v, m, top); out = np.zeros((len(r), L + 1), complex)
    if s < ls[0]: return out
    w, V = np.linalg.eigh(M); k = s - ls[0]; a = np.exp(-1j * np.outer(r, w)) * V[k].conj(); f = a @ V.T; n_ = L + 1 - ls[0]; out[:, ls[0]:] = f[:, :n_]; return out
def K_between(n, v, s1, s2):
    """<s1 m1| K_i |s2 m2>, i = x, y, z"""
    m1, m2 = np.arange(s1, -s1 - 1, -1), np.arange(s2, -s2 - 1, -1); Kz_, Kp, Km = (np.zeros((len(m1), len(m2)), complex) for _ in range(3)); r = lambda x: np.sqrt(max(x, 0.)); l = s2
    if s1 < n or s2 < n or abs(s1 - s2) > 1: return np.array([Kz_, Kz_, Kz_])
    for a, x in enumerate(m1):
        for b, m in enumerate(m2):
            if s1 == l - 1:
                c = C_(n, v, l)
                if x == m: Kz_[a, b] = c * r(l * l - m * m)
                if x == m + 1: Kp[a, b] = c * r((l - m) * (l - m - 1))
                if x == m - 1: Km[a, b] = -c * r((l + m) * (l + m - 1))
            elif s1 == l:
                A = A_(n, v, l)
                if x == m: Kz_[a, b] = -A * m
                if x == m + 1: Kp[a, b] = -A * r((l - m) * (l + m + 1))
                if x == m - 1: Km[a, b] = -A * r((l + m) * (l - m + 1))
            else:
                c = C_(n, v, l + 1)
                if x == m: Kz_[a, b] = -c * r((l + 1) ** 2 - m * m)
                if x == m + 1: Kp[a, b] = c * r((l + m + 1) * (l + m + 2))
                if x == m - 1: Km[a, b] = -c * r((l - m + 1) * (l - m + 2))
    return np.array([(Kp + Km) / 2, (Kp - Km) / 2j, Kz_])
def wigner(th, ph, L, mps):
    """D^l_{m m'} of the turn that takes the third axis to the place; for each m' an array points x (l, m) in the order l = 0..L, m = l..-l"""
    out = {}; cols = (L + 1) ** 2
    for mp in mps: out[mp] = np.zeros((len(th), cols), complex)
    for l in range(L + 1):
        w, U = np.linalg.eigh(J_(l)[1]); e = np.exp(-1j * np.outer(th, w)); m = np.arange(l, -l - 1, -1); f = np.exp(-1j * np.outer(ph, m))
        for mp in mps:
            if abs(mp) <= l: out[mp][:, l * l:(l + 1) ** 2] = ((e * U[l - mp].conj()) @ U.T) * f
    return out
def turn_matrix(R, s):
    """D^s of a turn given as a 3 x 3 matrix (many at once)"""
    from scipy.spatial.transform import Rotation
    v = Rotation.from_matrix(R).as_rotvec(); J = J_(s); H = np.einsum("pi,iab->pab", v, J); w, U = np.linalg.eigh(H); return np.einsum("pak,pk,pbk->pab", U, np.exp(-1j * w), U.conj())
def frame(X):
    """places on the hyperboloid -> distance, angles, and the motion that goes there (turn, then straight out)"""
    r = np.arccosh(np.maximum(X[:, 0], 1)); d = X[:, 1:] / np.maximum(np.linalg.norm(X[:, 1:], axis=1), 1e-300)[:, None]; th, ph = np.arccos(np.clip(d[:, 2], -1, 1)), np.arctan2(d[:, 1], d[:, 0]); c, s, C, S = np.cos(th), np.sin(th), np.cos(ph), np.sin(ph); o = np.zeros_like(c)
    R = np.stack([np.stack([C * c, -S, C * s], -1), np.stack([S * c, C, S * s], -1), np.stack([-s, o, c], -1)], 1); G = np.zeros((len(X), 4, 4)); G[:, 0, 0] = 1; G[:, 1:, 1:] = R; B = np.zeros((len(X), 4, 4)); B[:, 1, 1] = B[:, 2, 2] = 1; B[:, 0, 0] = B[:, 3, 3] = np.cosh(r); B[:, 0, 3] = B[:, 3, 0] = np.sinh(r); return r, th, ph, G @ B
