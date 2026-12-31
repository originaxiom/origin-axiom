"""Flat sheets in the rooms of closed runs, and the folds along them.
A flat sheet: a plane of the saddle that so many motions of the room leave where it is that it closes up to a surface of finite size. Sought are those that hold the line of the rim
C = a b a^-1 b^-1, which goes through the two special points. A fold along it: z(g) = the sum, over the copies of the plane between the middle p and g p, of the phase of the copy times its
outward direction. It asks that the phase is deaf on the sheet (all that leaves the plane where it is has the phase nothing); then it is a bending of the room to first order."""
import heapq, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for f in ("sm_M191_B2144", "sm_M196_P1007", "sm_M197_P1008"): sys.path.insert(0, os.path.join(HERE, "..", f))
import numpy as np
from scipy.spatial import HalfspaceIntersection
import one_alone as O
ETA, E3 = np.diag([1., -1, -1, -1]), np.diag([1., -1, -1]); X0 = np.array([1., 0, 0, 0])
SHAPES = {tuple(o["run"]): (o["X"], 2 * o["size"]) for o in json.load(open(os.path.join(HERE, "..", "sm_M197_P1008", "shapes65.json")))}
letters = lambda r: "".join("L" * (n - 1) + "F" for n in r)
inv = lambda L: ETA @ L.T @ ETA
def right(L, eta=ETA):
    """back onto the motions, so that no error grows"""
    for _ in range(2): L = L - L @ (eta @ L.T @ eta @ L - np.eye(len(L))) / 2
    return L
class Room:
    def __init__(self, r, reach):
        self.r, self.run, self.reach = r, letters(r), reach; X = np.array([complex(*v) for v in SHAPES[r][0]]); self.t = t = O.trace(self.run); G, A, B, _, _ = O.turn(self.run, X, (1, 1)); T = O.lorentz(G) @ O.CONJ
        w, v = np.linalg.eig(T); p = v[:, int(np.argmin(np.abs(w - 1)))].real; p = p / np.sqrt(abs(p @ ETA @ p)); p *= np.sign(p[0]); P = O.boost_to(p); Pi = ETA @ P.T @ ETA; put = lambda g: right(Pi @ O.lorentz(g) @ P)
        self.a, self.b, self.T = put(A), put(B), right(Pi @ T @ P); start = {}; IA, IB = np.linalg.inv(A), np.linalg.inv(B)
        for (a, b), (ea, eb) in zip(O.pages(self.run * 2, A, B), O.record_pages(self.run * 2, t)):
            for g, e in ((a, ea), (b, eb), (a @ b, ea + eb), (a @ np.linalg.inv(b), ea - eb), (A @ B @ IA @ IB, 0 * ea)): L = put(g); start[tuple(np.round(L[:, 0], 4) + 0.)] = (L, e % t)
        small = [(L, e) for L, e in start.values() if 1.0001 < L[0, 0] <= np.cosh(max(3.2, reach - .8))]; gens = small + [(inv(L), -e) for L, e in small]; key = lambda L: tuple(np.round(L[:, 0], 4) + 0.); seen = {key(np.eye(4)): (np.eye(4), (0, 0))}; todo = [(1., 0, np.eye(4), (0, 0))]; c = 0
        while todo:
            _, _, L, e = heapq.heappop(todo)
            for g, eg in gens:
                N = L @ g
                if N[0, 0] > np.cosh(reach): continue
                N = right(N); k = key(N)
                if k in seen: continue
                n = (int((e[0] + eg[0]) % t), int((e[1] + eg[1]) % t)); seen[k] = (N, n); c += 1; heapq.heappush(todo, (N[0, 0], c, N, n))
        self.G = np.array([L for L, _ in seen.values()]); self.H = np.array([e for _, e in seen.values()]); self.expected = np.pi * (np.sinh(2 * reach) - 2 * reach) / SHAPES[r][1]
        self.C = right(self.a @ self.b @ inv(self.a) @ inv(self.b)); N = np.linalg.svd(self.C - np.eye(4))[2][2:].T; self.line_is_through_the_middle = float(np.abs(N[0]).max()); self.across = N; l = np.cross(N[1:, 0], N[1:, 1]); self.line = np.concatenate([[0.], l / np.linalg.norm(l)])
    def kept(self): return [(x, y) for x in range(self.t) for y in range(self.t) if self.moved(x, y) == (x, y)]
    def moved(self, x, y):
        for m in self.run: x, y = (x, (x + y) % self.t) if m == "L" else ((x + y) % self.t, x)
        return x, y
    def sheets(self, least=9):
        """the planes through the line of the rim that at least so many motions leave alone, and of these the ones that close"""
        G, N, found = self.G, self.across, {}
        for L in G:
            if np.abs(L @ N - N).max() < 1e-6: continue
            for s in (1, -1):
                u, d, v = np.linalg.svd(L @ N - s * N)
                if d[1] < 1e-6 and d[0] > 1e-4: n = N @ v[1]; n = n * np.sign(n[np.argmax(np.abs(n))]); found.setdefault(tuple(np.round(n, 4) + 0.), n)
        out = []
        for n in found.values():
            d = G @ n; plus, minus = np.abs(d - n).max(1) < 1e-6, np.abs(d + n).max(1) < 1e-6; st = plus | minus
            if st.sum() < least: continue
            area = self.closes(n, G[st])
            if area: out.append(dict(n=n, area=area, left=int(st.sum()), sides=int(minus.sum()), holds={tuple(int(q) for q in e) for e in self.H[st]}))
        return sorted(out, key=lambda q: (round(q["area"], 2), -q["sides"], -q["left"]))
    def closes(self, n, S):
        """the cell about the middle, in the plane; its size by its angles, in parts of 2 pi; None if it is open"""
        F = np.array([X0, self.line, np.concatenate([[0.], np.cross(n[1:], self.line[1:])])]).T; g3 = [right(E3 @ F.T @ ETA @ L @ F, E3) for L in S]; g3 = sorted((g for g in g3 if g[0, 0] > 1 + 1e-6), key=lambda g: g[0, 0]); pts = {tuple(np.round(g[:, 0], 4)): g[:, 0] for g in g3}
        for g in g3[:60]:
            for h in g3[:60]:
                q = g @ h[:, 0]
                if q[0] < np.cosh(8.5): pts.setdefault(tuple(np.round(q, 4)), q)
        Q = np.array([q for q in pts.values() if q[0] > 1 + 1e-6])
        if len(Q) < 4: return None
        box = np.array([[1, 0, -1.2], [-1, 0, -1.2], [0, 1, -1.2], [0, -1, -1.2]]); hs = HalfspaceIntersection(np.vstack([np.column_stack([Q[:, 1:], 1. - Q[:, 0]]), box]), np.zeros(2)); V = np.unique(np.round(hs.intersections, 8), axis=0)
        if (np.hypot(*V.T) > 1 - 1e-7).any(): return None
        V = V[np.argsort(np.arctan2(V[:, 1], V[:, 0]))]; W = np.column_stack([np.ones(len(V)), V]) / np.sqrt(1 - (V ** 2).sum(1))[:, None]; ang = 0.
        for i in range(len(W)): p, a, c = W[i], W[i - 1], W[(i + 1) % len(W)]; u, w = a - p * (p @ E3 @ a), c - p * (p @ E3 @ c); ang += np.arccos(np.clip(-(u @ E3 @ w) / np.sqrt((u @ E3 @ u) * (w @ E3 @ w)), -1, 1))
        return ((len(W) - 2) * np.pi - ang) / 2 / np.pi
    def folder(self, sheet):
        """the copies of the plane, each once, with what they hold; and the fold as eight numbers for a phase that is deaf on the sheet"""
        planes = {}
        for L, e in zip(self.G, self.H): u = L @ sheet["n"]; planes.setdefault(max(tuple(np.round(u, 3) + 0.), tuple(np.round(-u, 3) + 0.)), (u, e))
        U, W = np.array([u for u, _ in planes.values()]), np.array([e for _, e in planes.values()]); q = np.random.default_rng(1).normal(size=3); q /= np.linalg.norm(q); base = np.cosh(.011) * X0 + np.sinh(.011) * np.concatenate([[0.], q]); s0 = U @ ETA @ base; cut = {}
        for name, g in (("a", self.a), ("b", self.b)): c = s0 * (U @ ETA @ (g @ base)) < 0; cut[name] = (U[c] * np.sign(s0[c])[:, None], W[c])
        def fold(x, y): return np.concatenate([(np.exp(2j * np.pi * ((W @ np.array([x, y])) % self.t) / self.t)[:, None] * U).sum(0) for U, W in (cut["a"], cut["b"])])
        return fold
    def look(self, z, x, y):
        """of eight numbers with a phase: how far they are from empty; what is felt at the rim; whether the run done twice gives them back"""
        ea, eb = np.exp(2j * np.pi * x / self.t), np.exp(2j * np.pi * y / self.t); a, b = ea * self.a, eb * self.b; Em = np.vstack([a - np.eye(4), b - np.eye(4)]); true = np.linalg.norm(z - Em @ np.linalg.lstsq(Em, z, rcond=None)[0]); za, zb = z[:4], z[4:]
        ab = a @ b; back_a = np.linalg.inv(a); zc = za + a @ zb - ab @ back_a @ za - (ab @ back_a @ np.linalg.inv(b)) @ zb; rim = np.linalg.norm(self.across.T @ ETA @ zc); DA, DB = np.hstack([np.eye(4), np.zeros((4, 4))]), np.hstack([np.zeros((4, 4)), np.eye(4)]); M, K = a, b
        for s in self.run * 2: DC, CC = DB + K @ DA, K @ M; M, K, DA, DB = (M, CC, DA, DC) if s == "L" else (CC, M, DC, DA)
        E = np.vstack([DA, DB]); return true, rim, np.linalg.norm(E @ z - z) / (1 + np.linalg.norm(E) * np.linalg.norm(z))
