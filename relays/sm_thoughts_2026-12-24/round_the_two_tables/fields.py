"""from tones to waves: the places of the cell with their weights, the waves there, and the constant tensors that join spins"""
import numpy as np
import where_the_sign_is_heard as W, one_alone as O, rep
from tones2 import real_wigner, real_comp, Cell
ETA = O.ETA
def nodes(D, nq=3, nr=8):
    """half of the cell (the turn makes the other half): places on the hyperboloid and weights for sums over the whole space"""
    V = D["V"]; T = np.diag([1., -1, -1, -1]); used = []; P, w = [], []; g, h = np.polynomial.legendre.leggauss(nq); g = (g + 1) / 2; h = h / 2; gr, hr = np.polynomial.legendre.leggauss(nr); gr = (gr + 1) / 2; hr = hr / 2
    for L, _ in D["elems"]:
        if any(np.abs(T @ L @ T - u).max() < 1e-6 for u in used): continue
        used.append(L); nrm = np.array([*L[1:, 0], -(L[0, 0] - 1)]); q = V[np.abs(V @ nrm[:3] + nrm[3]) < 1e-7]; c = q.mean(0); u = q - c; nn = nrm[:3] / np.linalg.norm(nrm[:3]); e1 = u[0] / np.linalg.norm(u[0]); e2 = np.cross(nn, e1); q = q[np.argsort(np.arctan2(u @ e2, u @ e1))]
        for i in range(len(q)):
            a, b = q[i] - c, q[(i + 1) % len(q)] - c; J = np.linalg.norm(np.cross(a, b)); H = abs(c @ nn); S, U = np.meshgrid(g, g, indexing="ij"); wt = (np.outer(h, h) * S).ravel() * J * H; Q = c + (S * (1 - U)).ravel()[:, None] * a + (S * U).ravel()[:, None] * b
            for x, y in zip(gr, hr): p = x * Q; P.append(p); w.append(wt * x * x * y / (1 - (p * p).sum(1)) ** 2)
    P, w = np.concatenate(P), np.concatenate(w); X = np.column_stack([np.ones(len(P)), P]) / np.sqrt(1 - (P * P).sum(1))[:, None]; return X, 2 * w, len(used)
class Waves:
    """waves of one history at given places"""
    def __init__(self, D, L, X):
        self.L = L; self.r, th, ph, _ = rep.frame(X); self.Wd = {m: real_wigner(w, L) for m, w in rep.wigner(th, ph, L, (0, 1, 2)).items()}; self.l = np.repeat(np.arange(L + 1), 2 * np.arange(L + 1) + 1)
    def __call__(self, n, v, s, c, sign=1):
        """c: rows of waves (real, (l m) as in tones2) that all have the same n, v; returns places x waves x (2 s + 1)"""
        c = np.atleast_2d(c); lm = min(self.L, int(self.l[np.flatnonzero(np.abs(c).max(0))].max())); k = (lm + 1) ** 2; out = np.zeros((len(self.r), len(c), 2 * s + 1)); l = self.l[:k]
        for m in range(s + 1):
            F = (self.Wd[m][:, :k] * rep.radial(n, v, m, s, sign * self.r, lm)[:, l]) @ c[:, :k].T
            if m == 0: out[:, :, 0] = F.real
            else: out[:, :, 2 * m - 1] = F.real * 2 ** .5; out[:, :, 2 * m] = F.imag * 2 ** .5
        return out / (2 * s + 1) ** .5
sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
def couple(j, s):
    """columns |s m>, m = s..-s, in (own turn of the history 1/2) x (label j); by diagonalising, phases by lowering"""
    S, T = rep.J_(.5), rep.J_(j); d = int(2 * j + 1); A = np.array([np.kron(S[i], np.eye(d)) + np.kron(np.eye(2), T[i]) for i in range(3)]); Jm = A[0] - 1j * A[1]; Jp = A[0] + 1j * A[1]
    M = np.vstack([A[2] - s * np.eye(2 * d), Jp]); u, x, vh = np.linalg.svd(M); v = vh[-1].conj(); assert x[-1] < 1e-10; v = v * np.exp(-1j * np.angle(v[np.argmax(np.abs(v))])); out = [v]
    for m in range(s, -s, -1): v = Jm @ v / np.sqrt(s * (s + 1) - m * (m - 1)); out.append(v)
    return np.array(out).T
def value(j, s):
    """real component a of a wave with history's spin s -> vector in 1/2 x label: E_a = sum_m S_ma (-1)^(s-m) |s, -m>"""
    B = couple(j, s); S = real_comp(s); m = np.arange(s, -s - 1, -1); return (B[:, ::-1] * (-1.) ** (s - m)) @ S
cart = np.array([[-2 ** -.5, 0, 2 ** -.5], [-1j * 2 ** -.5, 0, -1j * 2 ** -.5], [0, 1, 0]])                                 # columns |1 1>, |1 0>, |1 -1> in x, y, z
def vector():
    S = real_comp(1); m = np.array([1, 0, -1]); V = (cart[:, ::-1] * (-1.) ** (1 - m)) @ S; assert np.abs(V.imag).max() < 1e-12; return V.real
def motion(n, v, j, s1, s2):
    """<u_s1| - K . sigma |u_s2> : what the motion D makes of the part with spin s2"""
    K = rep.K_between(n, v, s1, s2); B1, B2 = couple(j, s1), couple(j, s2); m1, m2 = np.arange(s1, -s1 - 1, -1), np.arange(s2, -s2 - 1, -1); d = int(2 * j + 1); E1 = B1[:, ::-1] * (-1.) ** (s1 - m1) / np.sqrt(2 * s1 + 1); E2 = B2[:, ::-1] * (-1.) ** (s2 - m2) / np.sqrt(2 * s2 + 1)
    return -sum(np.einsum("ab,xa,xy,yb->", K[i], E1.conj(), np.kron(sig[i], np.eye(d)), E2) for i in range(3))
def change_of_step():
    """the first change of the closed step: real parts of spin 1 and 2 of the tone (1, 0) -> table (direction of the change, direction of the step)"""
    out = {}; e = cart[:, ::-1] * (-1.) ** (1 - np.array([1, 0, -1]))
    for s in (1, 2): K = rep.K_between(1, 0., s, 1); B = -1j * np.sqrt(2 * s + 1) / np.sqrt(3) * np.einsum("xa,mxy,iy->ami", real_comp(s), K, e); assert np.abs(B.imag).max() < 1e-12; out[s] = B.real
    return out
def label_table(j1, j2):
    """what gives mass, direction i, from label j2 to label j1 (hears no turn): T_i, or the step between 1/2 and 3/2"""
    if j1 == j2: return rep.J_(j1) / np.sqrt(j1 * (j1 + 1))
    lo, hi = .5, 1.5; a, b = rep.J_(1), rep.J_(lo); A = np.array([np.kron(a[i], np.eye(2)) + np.kron(np.eye(3), b[i]) for i in range(3)]); Jm = A[0] - 1j * A[1]; v = np.zeros(6, complex); v[0] = 1; vs = [v]
    for m in (1.5, .5, -.5): v = Jm @ v / np.sqrt(hi * (hi + 1) - m * (m - 1)); vs.append(v)
    up = np.einsum("im,mbM->iMb", cart.conj(), np.array(vs).T.reshape(3, 2, 4).conj()); return up if j1 > j2 else up.conj().transpose(0, 2, 1)
def clean(tones, D, L, X, w, n):
    """one wave found twice is taken once: compared as waves, not by their numbers"""
    v, res, c = tones["v"], tones["res"], tones["c"]; wv = Waves(D, L, X); keep = []; F = {}
    for i in np.argsort(res):
        f = wv(n, v[i], n, c[i])[:, 0, :]; g = wv(n, v[i], n, c[i], -1)[:, 0, :]; f = np.concatenate([f, g], 1) * np.sqrt(w / 2)[:, None]; f = f.ravel() / np.linalg.norm(f); near = [k for k in keep if abs(v[k] - v[i]) < .04]
        if near:
            M = np.array([F[k] for k in near]); left = f - M.T @ np.linalg.lstsq(M.T, f, rcond=None)[0]
            if np.linalg.norm(left) < .5: continue
        keep.append(i); F[i] = f
    keep = sorted(keep, key=lambda k: v[k]); return v[keep], res[keep], c[keep]
if __name__ == "__main__":
    # checks: the motion squared; tables that hear no turn
    for n, v in ((0, 1.3), (1, .8), (2, 1.9)):
        for j in (.5, 1.5):
            ss = [s for s in (int(j - .5), int(j + .5)) if s >= n]
            if ss: M = np.array([[motion(n, v, j, a, b) for b in ss] for a in ss]); print("sort", (n, v), "own spin", j, "motion squared:", np.round(np.linalg.eigvals(M @ M).real, 6), "expected %.6f" % (v * v - n * n + (j + .5) ** 2), "own opposite %.0e" % np.abs(M - M.conj().T).max())
    for a, b in ((.5, .5), (1.5, 1.5), (1.5, .5), (.5, 1.5)):
        t = label_table(a, b); Ja, Jb = rep.J_(a), rep.J_(b); eps = np.array([[[(i - j) * (j - k) * (k - i) / 2 for k in range(3)] for j in range(3)] for i in range(3)]); print("label", a, b, "hears no turn to %.0e" % max(np.abs(Ja[i] @ t[k] - t[k] @ Jb[i] - 1j * sum(eps[i, k, l] * t[l] for l in range(3))).max() for i in range(3) for k in range(3)))
    vector(); change_of_step(); print("tensors real")
