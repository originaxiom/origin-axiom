"""The Dirac operator on the oriented double cover of a closed run, in the common point's bundle, solved directly (main; no data; no code
of the record's solver). The space is H^3 modulo <A, B, a>, a = T T, from the geometry of members.py. With s(P) = [[sqrt t, z/sqrt t],
[0, 1/sqrt t]] a spinor obeys psi(g P) = R(g) x k(g, P) psi(P), k = s(gP)^-1 g s(P). D psi = 0 makes psi = t phi with phi a sum of
exp(i q.(x, y) - |q| t) u(q), u = (i qx - qy, |q|), q on the dual lattice of the cusp shifted by the bundle's phases. A zero mode is a
combination that satisfies the relation at points carried up by the group and is not small inside: the least principal angle.
    python3 solve_run.py WORD [turns]
"""
import sys, itertools, importlib.util, pathlib, multiprocessing as mp
import numpy as np
H = pathlib.Path(__file__).resolve().parent
def load(n):
    s = importlib.util.spec_from_file_location(n, H / (n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
mem, cp = load("members"), load("common_point"); inv = np.linalg.inv
def geometry(word):
    t, _ = mem.solve(word); A, B = mem.matrices(t); a, b = mem.word_images(word, A, B); I = np.eye(2)
    M = np.vstack([np.kron(A.conj().T, I) - np.kron(I, a), np.kron(B.conj().T, I) - np.kron(I, b)]); Q = np.linalg.svd(M)[2][-1].conj().reshape(2, 2, order="F"); Q = Q / np.sqrt(np.linalg.det(Q))
    return A, B, Q @ Q.conj(), A @ B @ inv(A) @ inv(B)
def elements(A, B, a, l, need, depth=7):
    """the group's isometric spheres over the cusp: matrices with |c| < need, each with its word, and their translates by the cusp"""
    G = [("A", A), ("B", B), ("T", a)]; G += [(n.lower(), inv(m)) for n, m in G]; key = lambda M: np.unique(np.round(sgn(M)[:, None] * np.stack([M[:, 1, 0].real, M[:, 1, 0].imag, M[:, 1, 1].real, M[:, 1, 1].imag], 1), 5) + 0.0, axis=0, return_index=True)
    def sgn(M):
        v = np.round(np.stack([M[:, 1, 0].real, M[:, 1, 0].imag, M[:, 1, 1].real, M[:, 1, 1].imag], 1), 6); k = np.argmax(abs(v) > 1e-5, 1); return np.sign(v[np.arange(len(v)), k])
    M, W = np.eye(2, dtype=complex)[None], np.array([""], dtype=object)
    for _ in range(depth):                                       # bottom rows (c, d) up to sign: multiplication on the right moves them
        N = np.concatenate([M] + [M @ g for _, g in G]); V = np.concatenate([W] + [W + n for n, _ in G]); ok = abs(N[:, 1, 0]) < 2.2 * need; N, V = N[ok], V[ok]
        idx = np.sort(key(N)[1]); M, W = N[idx], V[idx]
        if len(M) > 60000: break
    k = (abs(M[:, 1, 0]) > 1e-6) & (abs(M[:, 1, 0]) < need); M, W = M[k], W[k]
    lw, li = "ABab", "BAba"; pw = lambda n, x, y: (x if n > 0 else y) * abs(n); N, V = [], []
    for p in range(-2, 3):
        for q in range(-2, 3): N.append(M @ np.linalg.matrix_power(a, p) @ np.linalg.matrix_power(l, q)); V.append(W + pw(p, "T", "t") + pw(q, lw, li))
    N, V = np.concatenate(N), np.concatenate(V); idx = np.sort(key(N)[1]); return N[idx], V[idx]
def act(m, z, t):
    c, d = m[1]; q = abs(c * z + d) ** 2 + abs(c) ** 2 * t * t; return ((m[0, 0] * z + m[0, 1]) * np.conj(c * z + d) + m[0, 0] * np.conj(c) * t * t) / q, t / q
def s_(z, t): r = np.sqrt(t); return np.array([[r, z / r], [0, 1 / r]])
class Run:
    def __init__(self, word, n=0, seed=1, digits=5.5):
        self.word = word; A, B, a, l = geometry(word); self.la, self.ll = a[0, 1] / a[0, 0], l[0, 1] / l[0, 0]; assert abs((self.la / self.ll).real) < 1e-8     # the cusp is a rectangle
        rng = np.random.default_rng(seed); uv = rng.uniform(0, 1, (14000, 2)); zz = uv[:, 0] * self.la + uv[:, 1] * self.ll; need = 6.0
        for _ in range(3):                                       # the floor of the fundamental domain: the highest sphere over each z
            M, W = elements(A, B, a, l, need); C, Dd = M[:, 1, 0], M[:, 1, 1]; r2 = 1 / abs(C) ** 2
            h2 = np.max(r2[None] - abs(zz[:1500, None] + (Dd / C)[None]) ** 2, axis=1); assert h2.min() > 0, "the spheres listed do not cover the cusp"
            self.t0 = float(np.sqrt(h2.min())); new = 1.35 / self.t0
            if new < need * 1.02: need = max(new, 1.0); break
            need = new
        self.els = list(zip(M, W)); lowest = 0.80 * self.t0; pts = []
        self.kmax = digits * np.log(10) / lowest; modes = 2 * self.kmax ** 2 * abs(self.la) * abs(self.ll) / 4 / np.pi; n = n or max(150, int(0.6 * modes)); ts = lowest * np.exp(rng.uniform(0, 0.9, 14000))
        for z, t in zip(zz[1500:], ts[1500:]):
            q = abs(C * z + Dd) ** 2 + abs(C) ** 2 * t * t; i = int(np.argmin(q))
            if q[i] < 0.93: z2, t2 = act(M[i], z, t); pts.append((z, t, i, z2, t2))
            if len(pts) == n: break
        assert len(pts) == n, 'too few points: %d of %d' % (len(pts), n); self.pts = pts; self.lowest = lowest; self.inside = [(z, self.t0 * np.exp(rng.uniform(0, 1.0))) for z in zz[-90:]]
    def matrix(self, R, alpha, vec):
        """rows: the relation at the points; columns: the modes, for the bundle's cusp lines with a's phases alpha and vectors vec (l = -1 on all)"""
        la, ll = abs(self.la), abs(self.ll); ua, ul = self.la / la, self.ll / ll; cols = []
        for i, al in enumerate(alpha):
            J, N = int(self.kmax * la / 2 / np.pi) + 2, int(self.kmax * ll / 2 / np.pi) + 2
            for j in range(-J, J + 1):
                for m in range(-N, N + 1):
                    q = 2 * np.pi * ((j + al) / la * ua + m / ll * ul)                      # l's spin sign -1 times R(l) = -1: periodic along l
                    if 1e-9 < abs(q) < self.kmax: cols.append((q.real, q.imag, abs(q), i))
        cols = np.array(cols); qx, qy, qq, li = cols[:, 0], cols[:, 1], cols[:, 2], cols[:, 3].astype(int); u = np.stack([1j * qx - qy, qq + 0j]) / (np.sqrt(2) * qq); V = vec[:, li]
        def modes(z, t): f = t * np.exp(1j * (qx * z.real + qy * z.imag) - qq * (t - self.lowest)); return (V[:, None, :] * u[None, :, :] * f).reshape(-1, len(qq))
        rows = []
        for z, t, i, z2, t2 in self.pts:
            g, w = self.els[i]; k = inv(s_(z2, t2)) @ g @ s_(z, t); r = np.eye(len(vec), dtype=complex)
            for ch in w: r = r @ R[ch]
            rows.append(modes(z2, t2) - np.kron(r, k) @ modes(z, t))
        return np.concatenate(rows), np.concatenate([modes(z, t) for z, t in self.inside])
    def angles(self, theta, count=3):
        U = cp.lift(self.word); X = np.exp(2j * np.pi * theta) * U; Ra = X @ X; w, v = np.linalg.eig(Ra); v = np.linalg.qr(v)[0] if abs(w[0] - w[1]) > 1e-9 else np.eye(2, dtype=complex)
        al = (np.angle(np.diag(v.conj().T @ Ra @ v)) / 2 / np.pi) % 1.0; R = {"A": cp.qi, "B": cp.qj, "T": Ra}; R.update({k.lower(): inv(m) for k, m in list(R.items())})
        M, N = self.matrix(R, al, v); q, _ = np.linalg.qr(np.concatenate([M, N])); return np.linalg.svd(q[:len(M)], compute_uv=False)[-count:][::-1], M.shape
def job(a): r, th = a; return th, r.angles(th)[0]
if __name__ == "__main__":
    word = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 24; r = Run(word); U = cp.lift(word); b = np.arccos(min(1, abs(np.trace(U)) / 2)) / 2 / np.pi
    print("%s: cusp %.4f by %.4f, lowest point %.4f, %d relations of 4 rows, modes %d; |tr U| = %.3f: the rule puts a wave where |t - 1/4| < %.4f, t modulo 1/2" % (word, abs(r.la), abs(r.ll), r.t0, len(r.pts), r.angles(0.25)[1][1], abs(np.trace(U)), 0.25 - b), flush=True)
    ths = [(i + 0.5) / (2 * n) for i in range(n)]
    with mp.get_context("fork").Pool(4) as pool: out = pool.map(job, [(r, t) for t in ths], chunksize=1)
    ok = 0
    for th, s in out:
        want = abs(th - 0.25) < 0.25 - b; got = s[0] < 1e-3; ok += want == got; print("  t = %.4f  least three %.1e %.1e %.1e   rule: %-7s %s" % (th, s[0], s[1], s[2], "a wave" if want else "none", "" if want == got else "<-- not alike"))
    print("%s: rule and solver alike at %d of %d turns" % (word, ok, n))
