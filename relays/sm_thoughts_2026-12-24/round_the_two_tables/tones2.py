"""all tones of one history up to a height.   python3 tones2.py RUN n parity chi_a chi_b top out.npz"""
import sys, time
import numpy as np
import scipy.linalg as sl
import where_the_sign_is_heard as W, one_alone as O, rep
ETA = O.ETA
def real_comp(s):
    """F_m = sum_a S_ma f_a, f real: (Re F_0, sqrt2 Re F_1, sqrt2 Im F_1, ...); order of m: s ... -s"""
    S = np.zeros((2 * s + 1, 2 * s + 1), complex); S[s, 0] = 1; h = 2 ** -.5
    for m in range(1, s + 1): S[s - m, 2 * m - 1] = h; S[s - m, 2 * m] = 1j * h; S[s + m, 2 * m - 1] = (-1) ** m * h; S[s + m, 2 * m] = -1j * (-1) ** m * h
    return S
def real_wigner(W0, L):
    """columns (l, m) turned into waves that are real: for each l first m = 0, then for m = 1..l the two real ones"""
    out = np.zeros_like(W0)
    for l in range(L + 1):
        b = l * l; out[:, b] = W0[:, b + l]
        for m in range(1, l + 1): p, q = W0[:, b + l - m], W0[:, b + l + m]; out[:, b + 2 * m - 1] = p + (-1) ** m * q; out[:, b + 2 * m] = 1j * (p - (-1) ** m * q)
    return out
class Cell:
    def __init__(self, run, L, per_face=48, inner=1500, seed=1):
        self.D = D = W.history(run); self.L = L; self.t = O.trace(run); rng = np.random.default_rng(seed); V = np.column_stack([np.ones(len(D["V"])), D["V"]]); keep = []
        for g, e in D["elems"]:
            gi = ETA @ g.T @ ETA
            if not any(np.abs(gi - h).max() < 1e-6 for h, _ in keep): keep.append((g, e))
        X, Xb, R, lab = [], [], [], []
        for g, e in keep: q = V[np.abs(V @ ETA @ g[:, 0] - V[:, 0]) < 1e-6]; w = rng.dirichlet(np.ones(len(q)) * .6, per_face); P = w @ q; P /= np.sqrt(np.einsum("ij,jk,ik->i", P, ETA, P))[:, None]; gi = ETA @ g.T @ ETA; X.append(P); Xb.append(P @ gi.T); lab += [e] * per_face; R += [gi] * per_face
        self.X, self.Xb, self.lab, R = np.concatenate(X), np.concatenate(Xb), np.array(lab), np.array(R); r, th, ph, G = rep.frame(self.X); rb, tb, pb, Gb = rep.frame(self.Xb); k = (np.linalg.inv(Gb) @ R @ G)[:, 1:, 1:]; self.r, self.rb = r, rb; self.Dk = {0: np.ones((len(r), 1, 1))}
        for s in (1, 2): S = real_comp(s); d = np.einsum("ma,pmn,bn->pab", S, rep.turn_matrix(k, s), np.linalg.inv(S)); assert np.abs(d.imag).max() < 1e-9; self.Dk[s] = d.real
        Y = O.inner_points(D, 60000, 4)[:inner]; self.ri, ti, pi, _ = rep.frame(Y); f = lambda t, p: {m: real_wigner(w, L) for m, w in rep.wigner(t, p, L, (0, 1, 2)).items()}; self.Wx, self.Wb, self.Wi = f(th, ph), f(tb, pb), f(ti, pi); self.l = np.repeat(np.arange(L + 1), 2 * np.arange(L + 1) + 1)
    def cols(self, n, parity, L): return np.flatnonzero((self.l >= n) & (self.l <= L) & ((self.l % 2 == (0 if parity > 0 else 1)) if parity else True))
    def field(self, Wd, r, n, v, s, c, sign=1):
        """real values: points x waves x (2 s + 1), over the root of 2 s + 1; sign = -1: at the places that the turn makes of them"""
        out = np.zeros((len(r), len(c), 2 * s + 1)); lc = self.l[c]
        for m in range(s + 1):
            F = Wd[m][:, c] * rep.radial(n, v, m, s, sign * r, self.L)[:, lc]
            if m == 0: out[:, :, 0] = F.real
            else: out[:, :, 2 * m - 1] = F.real * 2 ** .5; out[:, :, 2 * m] = F.imag * 2 ** .5
        return out / (2 * s + 1) ** .5
    def walls(self, n, v, eps, c):
        out = []
        for s in ((0, 1) if n == 0 else (n,)): a = self.field(self.Wx, self.r, n, v, s, c); b = self.field(self.Wb, self.rb, n, v, s, c); out.append((a - eps[:, None, None] * np.matmul(b, self.Dk[s])).transpose(0, 2, 1).reshape(-1, len(c)))
        return np.concatenate(out) / len(self.r) ** .5
    def inside(self, n, v, c): return self.field(self.Wi, self.ri, n, v, n, c).transpose(0, 2, 1).reshape(-1, len(c)) / len(self.ri) ** .5
    def parts(self, n, v, chi, parity, L=None):
        L = L or min(self.L, int(np.ceil(v * 1.9 + (15 if n < 2 else 20)))); c = self.cols(n, parity, L); eps = np.where((self.lab @ np.array(chi)) % 2, -1., 1.); return L, c, eps
    def node(self, n, v, chi, parity, L, k=22):
        """walls and inside at one place, with the waves that close best there"""
        _, c, eps = self.parts(n, v, chi, parity, L); A = self.walls(n, v, eps, c); B = self.inside(n, v, c); sc = 1 / np.sqrt((B * B).sum(0) + (A * A).sum(0)); As, Bs = A * sc, B * sc; Ga, Gb = As.T @ As, Bs.T @ Bs; w, X = sl.eigh(Ga, Ga + Gb + 1e-13 * np.eye(len(c)), subset_by_index=(0, min(k, len(c)) - 1), check_finite=False); return A, B, X * sc[:, None]
    def at(self, n, v, chi, parity, k=8, L=None):
        """the waves that close best just at v"""
        L, c, eps = self.parts(n, v, chi, parity, L); A = self.walls(n, v, eps, c); B = self.inside(n, v, c); sc = 1 / np.sqrt((B * B).sum(0) + (A * A).sum(0)); A, B = A * sc, B * sc; w, X = sl.eigh(A.T @ A, A.T @ A + B.T @ B + 1e-14 * np.eye(len(c)), subset_by_index=(0, k - 1), check_finite=False); out = np.zeros((k, (self.L + 1) ** 2)); out[:, c] = (X * sc[:, None] / np.linalg.norm(B @ X, axis=0)).T; return np.sqrt(np.abs(w)), out
def search(C, n, parity, chi, top, h=.05, bad=.003):
    """one list: places by windows of three neighbouring nodes, then each one for itself"""
    place = []; i = 0; have = {}; q = lambda M, x: M[1] + x / (2 * h) * (M[2] - M[0]) + x * x / (2 * h * h) * (M[2] + M[0] - 2 * M[1]); f = lambda x: np.array([x * (x - h) / (2 * h * h), 1 - x * x / (h * h), x * (x + h) / (2 * h * h)])
    while 2 * i * h < top:
        mid = (2 * i + 1) * h; L = C.parts(n, mid + h, chi, parity)[0]; N = [C.node(n, mid + x, chi, parity, L) if (j, L) not in have else have[j, L] for j, x in ((2 * i, -h), (2 * i + 1, 0.), (2 * i + 2, h))]; have = {(2 * i + 2, L): N[2]}
        S = np.concatenate([x[2] / np.linalg.norm(N[1][1] @ x[2], axis=0) for x in N], 1); u, dd, vt = np.linalg.svd(N[1][1] @ S, full_matrices=False); keep = dd > 1e-5 * dd[0]; X = S @ (vt[keep].T / dd[keep]); a = [x[0] @ X for x in N]; b_ = [x[1] @ X for x in N]; aa = [[p.T @ r for r in a] for p in a]; bb = [[p.T @ r for r in b_] for p in b_]; ds = np.linspace(-1.06 * h, 1.06 * h, 54); E = []
        for x in ds: e = f(x); GA = sum(e[j] * e[l] * aa[j][l] for j in range(3) for l in range(3)); GB = sum(e[j] * e[l] * bb[j][l] for j in range(3) for l in range(3)); E.append(sl.eigh(GA, GA + GB + 1e-14 * np.eye(len(GA)), eigvals_only=True, subset_by_index=(0, 5), check_finite=False))
        E = np.array(E)
        for j in range(E.shape[1]):
            e = E[:, j]
            for m in range(1, len(ds) - 1):
                if e[m] <= e[m - 1] and e[m] <= e[m + 1] and e[m] < 1e-3:
                    p = np.polyfit(ds[m - 1:m + 2], e[m - 1:m + 2], 2); x = -p[1] / (2 * p[0]) if p[0] > 0 else ds[m]
                    if -h - 1e-9 <= x < h + 1e-9 and mid + x > .02: place.append(mid + x)
        i += 1
    place = np.sort(place); groups = []
    for x in place:
        if groups and x - groups[-1][0] < .006: groups[-1].append(x)
        else: groups.append([x])
    tones = []
    for g in groups:
        v = float(np.median(g)); w, X = C.at(n, v, chi, parity); m = int((w < bad).sum())
        for j in range(m): tones.append((v, w[j], X[j]))
    # one wave found from two groups is taken once
    keep = []
    for t in tones:
        near = [u for u in keep if abs(u[0] - t[0]) < .03]
        if near:
            M = np.array([u[2] for u in near]); z = np.linalg.lstsq(M.T, t[2], rcond=None)[0]; left = np.linalg.norm(t[2] - M.T @ z) / np.linalg.norm(t[2])
            if left < .35:
                if len(near) == 1 and t[1] < near[0][1]: keep[[id(u) for u in keep].index(id(near[0]))] = t
                continue
        keep.append(t)
    return sorted(keep, key=lambda t: t[0])
if __name__ == "__main__":
    run, n, parity, a, b, top, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]), sys.argv[7]; t0 = time.time(); import math; D0 = W.history(run); L = max(int(math.ceil(top * 1.9 + 15)), 26); C = Cell(run, L, per_face=48 if n != 1 else 100); t1 = time.time(); T = search(C, n, parity, (a, b), top); np.savez(out, v=np.array([t[0] for t in T]), res=np.array([t[1] for t in T]), c=np.array([t[2] for t in T]), n=n, parity=parity, chi=(a, b), L=L, run=run, vol=D0["vol"]); print(run, "sort", n, "parity", parity, "sign", (a, b), "L", L, "tones", len(T), "worst", "%.4f" % max([t[1] for t in T] + [0]), "set up %.1f s, search %.1f s" % (t1 - t0, time.time() - t1)); print("  ", " ".join("%.3f" % t[0] for t in T[:16]))
