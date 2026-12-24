"""P-902: which sets of hands leave nothing to be carried off through the cusp? Exact where it says exact. No value is compared with a measured one. python3 silent.py"""
import collections
import itertools
import numpy as np
import sympy as sp
rng = np.random.default_rng(902)
sg = lambda x: 0 if abs(np.sin(2 * np.pi * x)) < 1e-6 else int(np.sign(np.sin(2 * np.pi * x))); S = lambda t, b: sg(t + b) + sg(t - b); ang = lambda M: np.angle(np.linalg.eigvals(M)) / (2 * np.pi)


def weil(N):
    """L, R and the Fourier matrix on the functions of a count modulo N, N odd"""
    j = np.arange(N); L = np.diag(np.exp(1j * np.pi * (N + 1) * j * j / N)); Fo = np.exp(2j * np.pi * np.outer(j, j) / N) / np.sqrt(N); return L, Fo @ L.conj() @ Fo.conj().T, Fo


TENS = list(itertools.combinations(range(5), 2))

# 1. exact: a field T of SU(5) in general position leaves four charges q_1 .. q_4 (q_5 = - the rest). Hands s_ij on the ten, s_i on the five-bar: when does sum s charge^3 vanish for all q? And with the sum of charges?
q = list(sp.symbols("q1:5")); q.append(-sum(q)); ch = [q[i] + q[k] for i, k in TENS] + [-x for x in q]; mon = sorted({m for c in ch for m in sp.Poly(sp.expand(c ** 3), *q[:4]).monoms()})
A = sp.Matrix([[sp.Poly(sp.expand(c ** 3), *q[:4]).coeff_monomial(m) for c in ch] for m in mon]); B = sp.Matrix([[sp.Poly(sp.expand(c), *q[:4]).coeff_monomial(v) for c in ch] for v in q[:4]]); nul = A.nullspace()
print("1. fifteen charged states, cubic condition: rank %d, solutions of dimension %d:" % (A.rank(), len(nul)), [list(v.T) for v in nul], "| the linear condition holds on it:", all((B * v).is_zero_matrix for v in nul))
sQ, su, sd, sL, se = sp.symbols("Q u d L e"); print("   with the Standard Model's group only: hands with no anomaly:", sp.solve([2 * sQ - su - sd, sQ - sL, sQ - 2 * su + sd, sQ - 2 * su + sd - sL + se], [su, sd, sL, se], dict=True))

# 2. the moves' own matrices on the five as the field, all 5760 odd pairs: is what they leave ever balanced and not empty?
L, R, Fo = weil(5); j = np.arange(5); D = np.zeros((5, 5)); D[j, 2 * j % 5] = 1; V = D @ Fo; V = V if np.allclose(V @ L, R @ V) else D.T @ Fo; par = np.zeros((5, 5)); par[j, -j % 5] = 1; ev, od = (np.eye(5) + par) / 2, (np.eye(5) - par) / 2
V = V @ (ev / np.sqrt(np.trace(ev @ V @ V) / 3 + 0j) + od / np.sqrt(np.trace(od @ V @ V) / 2 + 0j)); V = V if np.linalg.det(V).real > 0 else V @ (od - ev)
r2 = 1 / np.sqrt(2); X, Z = np.array([[0, 1], [1, 0]], complex), np.diag([1, -1]).astype(complex); uP = 1j * (X + Z) * r2; uL = (np.eye(2) + 1j * Z) * r2; uR = uP @ uL @ np.linalg.inv(uP)
key = lambda t: tuple(np.round(np.concatenate([np.concatenate([m.real.ravel(), m.imag.ravel()]) for m in t[:2]]), 4) + 0.0) + (t[2],); start = (np.eye(2, dtype=complex), np.eye(5, dtype=complex), 0); gens = [(uL, L, 0), (uR, R, 0), (uP, V, 1)]; seen = {key(start): start}; todo = [start]
while todo:
    new = []
    for a in todo:
        for g in gens:
            t = (a[0] @ g[0], a[1] @ g[1], (a[2] + g[2]) % 2); k = key(t)
            if k not in seen: seen[k] = t; new.append(t)
    todo = new
hands = lambda al, b, th: tuple(S(th + al[i] + al[k], b) for i, k in TENS) + tuple(S(th - x, b) for x in al)
for th, nm in ((0, "without the quarter"), (0.25, "with the quarter")):
    c = collections.Counter()
    for u, r, odd in seen.values():
        if odd: h = hands(ang(r), abs(ang(u)[0]), th); c["whole" if len(set(h)) == 1 and h[0] else "empty" if not any(h) else "not balanced"] += 1
    print("2. the field on, as the moves have it, %s:" % nm, dict(c))

# 3. the quarter turn times any field T of SU(5), cube unturned: where is the generation whole? By hand: |a_i| < 1/4 and |a_i + a_k| < 1/4 with sum a_i = 0, and nowhere else; done three times it needs a third of that
bad = np.zeros(3, int); big = 0.0; tot = 400000; al = rng.random((tot, 5)); al[:, 4] = -al[:, :4].sum(1); near = rng.normal(size=(tot, 5)) * 0.08; near[:, 4] = -near[:, :4].sum(1); al = np.concatenate([al, near]); I, K = np.array(TENS).T
def whole(x): y = np.concatenate([x[:, I] + x[:, K], -x], 1); c = np.cos(2 * np.pi * y); return (c > 0).all(1), (c < 0).all(1)
def region(x): c = (x + 0.5) % 1 - 0.5; return (np.abs(c) < 0.25).all(1) & (np.abs(c.sum(1)) < 1e-9) & (np.abs(c[:, I] + c[:, K]) < 0.25).all(1)
p, m = whole(al); both = p & whole(3 * al)[0]; print("3. %d fields: whole with every sign + on %d, with every sign - on %d; the region found by hand is the same set: %s; whole on the threefold run too: %d, and there the largest |a_i| is %.4f (by hand < 1/12 = 0.0833)" % (len(al), p.sum(), m.sum(), bool((p == region(al)).all()), both.sum(), np.abs((al[both] + 0.5) % 1 - 0.5).max()))
