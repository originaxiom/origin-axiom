#!/usr/bin/env python3
"""M82: heat kernels of spin J on hyperbolic space, and the algebra on (space spin 1/2) x (label 3/2). numpy. Its test: python3 kern.py"""
import numpy as np
from math import factorial as fa
def spin(j):
    m = np.arange(j, -j - 1, -1); n = len(m); Jz = np.diag(m).astype(complex); Jp = np.zeros((n, n), complex)
    for i in range(n - 1): Jp[i, i + 1] = np.sqrt(j * (j + 1) - m[i + 1] * (m[i + 1] + 1))
    return np.array([(Jp + Jp.conj().T) / 2, (Jp - Jp.conj().T) / 2j, Jz])
SG, S3 = 2 * spin(.5), spin(1.5); eps = np.zeros((3, 3, 3)); eps[0, 1, 2] = eps[1, 2, 0] = eps[2, 0, 1] = 1; eps[0, 2, 1] = eps[2, 1, 0] = eps[1, 0, 2] = -1
SIG = np.array([np.kron(s, np.eye(4)) for s in SG]); JT = np.array([np.kron(s / 2, np.eye(4)) + np.kron(np.eye(2), s) for s, s2 in zip(SG, SG)]) if False else np.array([np.kron(SG[a] / 2, np.eye(4)) + np.kron(np.eye(2), S3[a]) for a in range(3)])
def intertwine():                                           # W_b: label 1/2 -> label 3/2, a vector: S_a W_b - W_b s_a = i eps_abc W_c
    rows = []
    for a in range(3):
        for b in range(3):
            M = np.zeros((8, 24), complex); 
            for c in range(3):
                X = np.zeros((8, 8), complex)
                if c == b: X += np.kron(S3[a], np.eye(2)) - np.kron(np.eye(4), SG[a].T / 2)
                X -= 1j * eps[a, b, c] * np.eye(8); M[:, 8 * c:8 * c + 8] = X
            rows.append(M)
    v = np.linalg.svd(np.vstack(rows)); w = v[2][-1].conj().reshape(3, 4, 2); assert v[1][-1] < 1e-12 < v[1][-2]; return w * 1.0 / np.sqrt(abs(np.einsum("bij,bij->", w.conj(), w)) / 6)
W4 = intertwine(); W = np.array([np.kron(np.eye(2), w) for w in W4])      # on (space 1/2) x label: 8 x 4
s0 = np.array([0, 1, -1, 0], complex) / np.sqrt(2); SIG2 = np.array([np.kron(s, np.eye(2)) for s in SG])
WS = np.array([w @ s0 for w in W]); WSS = np.array([[W[b] @ SIG2[a] @ s0 for a in range(3)] for b in range(3)])        # W_b s ; W_b sigma_a s
J2 = sum(j @ j for j in JT); P1 = (6 * np.eye(8) - J2) / 4; P2 = (J2 - 2 * np.eye(8)) / 4
def wig(J, mu, m, th):
    c, s = np.cos(th / 2), np.sin(th / 2); out = 0
    for k in range(max(0, m - mu), min(J + m, J - mu) + 1): out = out + (-1) ** (k + mu - m) * np.sqrt(float(fa(J + m) * fa(J - m) * fa(J + mu) * fa(J - mu))) / (fa(J + m - k) * fa(k) * fa(J - k - mu) * fa(k - m + mu)) * c ** (2 * J + m - mu - 2 * k) * s ** (2 * k - m + mu)
    return out
XG, WG = np.polynomial.legendre.leggauss(300)
def F(J, r, t):
    """F[mu = 0..J][r]: exp(t D D) on spin J, straight way of length r"""
    r = np.maximum(np.atleast_1d(np.asarray(r, float)), 1e-5); top = np.minimum(r, 14 * np.sqrt(t) + 1e-9); s = top[:, None] * XG; w = top[:, None] * WG
    cs = np.clip((np.exp(s) - np.cosh(r)[:, None]) / np.sinh(r)[:, None], -1, 1); th = np.arccos(cs); th2 = 2 * np.arctan2(np.exp(-r)[:, None] * np.sin(th / 2), np.cos(th / 2)); out = []
    for mu in range(J + 1):
        q = 0
        for m in range(-J, J + 1): q = q + np.exp(-t * (1 + J * (J + 1) - m * m)) * wig(J, mu, m, th) * wig(J, mu, m, th2) * (1 / (2 * t) - s * s / (4 * t * t) + m * m)
        out.append((w * q * np.exp(-s * s / (4 * t))).sum(1) * np.sqrt(np.pi / t) / (4 * np.pi ** 2) / (2 * np.sinh(r)))
    return np.array(out)
MU = np.round(np.diag(JT[2]).real).astype(int)
def hel(J, mu): p = (P1 if J == 1 else P2); return p @ np.diag((MU == mu).astype(float))           # both commute
HEL = {(J, mu): sum(hel(J, q) for q in {mu, -mu}) for J in (1, 2) for mu in range(J + 1)}
def straight(F1, F2, r, dF1=None, dF2=None):
    """K along z (from x to w) as an 8 x 8, and P_x K = sigma_a (D_a K) at x, for lists of r; weights of the label put into F by the caller"""
    K = sum(F1[mu][:, None, None] * HEL[1, mu] for mu in (0, 1)) + sum(F2[mu][:, None, None] * HEL[2, mu] for mu in (0, 1, 2)); dK = sum(dF1[mu][:, None, None] * HEL[1, mu] for mu in (0, 1)) + sum(dF2[mu][:, None, None] * HEL[2, mu] for mu in (0, 1, 2)); PK = -SIG[2] @ dK; ct, th = 1 / np.tanh(r), np.tanh(r / 2)
    for a in (0, 1):
        e = np.zeros(3); e[a] = 1; om = -np.cross([0, 0, 1.], e); G = np.tensordot(om, JT, 1); rot = -1j * (G @ K - K @ G) * ct[:, None, None]; c = np.cross([0, 0, 1.], e) * -1.0  # eps_abc n_b J_c with n = z: (J x ... )
        N = sum(eps[a, 2, q] * JT[q] for q in range(3)); tr = -1j * th[:, None, None] * (K @ N); PK = PK + SIG[a] @ (rot + tr)
    return K, PK
if __name__ == "__main__":
    r = np.linspace(.01, 6, 300); t = .3; k = (4 * np.pi * t) ** -1.5 * r / np.sinh(r) * np.exp(-t - r * r / 4 / t); print("J = 0 against the known: %.0e" % abs(F(0, r, t)[0] / k - 1)[r < 3].max()); print("W_b s square", np.round(np.einsum("bi,ci->bc", WS.conj(), WS), 6)[0], " P1 W_b s = W_b s:", abs(P1 @ WS.T - WS.T).max() < 1e-12)
    from ground import *
    rng = np.random.default_rng(3); L, chi, T = build(3.6, (0, 0, 0), 1.2); X, vol = cell(L, 700, rng, 200); N, Y = harmonics(16); Cf = light(step, L, chi, X, True, T, -1, N, Y)[1][:, :1]; Cb = light(bend, L, chi, X, False, T, 1, N, Y)[1][:, :1]
    n = 40000; F0 = frames(X[:1])[0]; g = rng.normal(size=(n, 3, 3)); q = np.linalg.qr(g)[0]; q *= np.sign(np.linalg.det(q))[:, None, None]; R = np.zeros((n, 4, 4)); R[:, 0, 0] = 1; R[:, 1:, 1:] = q; Fx = F0 @ R      # one place x, frames turned at chance
    for t in (.08, .3):
        rr = np.abs(rng.normal(size=(n, 3)) * np.sqrt(2 * t)); r1 = np.sqrt((rr ** 2).sum(1)); dens = (4 * np.pi * t) ** -1.5 * np.exp(-r1 ** 2 / 4 / t) * r1 ** 2 * 4 * np.pi; wgt = 4 * np.pi * np.sinh(r1) ** 2 / dens; bz = np.zeros((n, 4, 4)); bz[:, 0, 0] = bz[:, 3, 3] = np.cosh(r1); bz[:, 0, 3] = bz[:, 3, 0] = np.sinh(r1); bz[:, 1, 1] = bz[:, 2, 2] = 1; Fw = Fx @ bz
        rt = np.linspace(1e-4, r1.max() + .01, 1500); T1, T2 = F(1, rt, t), F(2, rt, t); f1, f2 = (np.array([np.interp(r1, rt, u) for u in Q]) for Q in (T1, T2)); d1, d2 = (np.array([np.interp(r1, rt, np.gradient(u, rt, edge_order=2)) for u in Q]) for Q in (T1, T2)); K, PK = straight(f1, f2, r1, d1, d2)
        def state(kind, F_): return (np.einsum("nb,bi->ni", field(step, F_, N, Cf)[:, :, 0], WS) if kind == "f" else np.einsum("np,pab,bai->ni", field(dstep if kind == "df" else bend, F_, N, Cf if kind == "df" else Cb)[:, :, 0], S5, WSS))
        for kind, lam in (("f", 2), ("b", 3), ("df", 6)):
            a, b_ = state(kind, Fx), state(kind, Fw); one = np.einsum("ni,nij,nj,n->n", a.conj(), K, b_, wgt).real / (abs(a) ** 2).sum(1); print("t = %.2f, %-2s: %.4f +- %.4f, by its weight exp(-%d t) = %.4f" % (t, kind, one.mean(), one.std() / n ** .5, lam, np.exp(-lam * t)))
        a, b_ = state("df", Fx), state("f", Fw); one = np.einsum("ni,nij,nj,n->n", a.conj(), PK, b_, wgt).real / (abs(a) ** 2).sum(1); print("   P K on f against P f: %.4f +- %.4f, should be %.4f" % (one.mean(), one.std() / n ** .5, np.exp(-2 * t)))
        a, b_ = state("f", Fx), state("df", Fw); one = np.einsum("ni,nij,nj,n->n", a.conj(), PK, b_, wgt).real / (abs(a) ** 2).sum(1); print("   P K on P f against f: %.4f +- %.4f, should be %.4f (P P f = - 3 f)" % (one.mean(), one.std() / n ** .5, -3 * np.exp(-6 * t)), flush=True)
