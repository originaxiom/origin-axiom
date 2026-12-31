"""M142 (sm3): 1 what weightless waves with one direction the room carries, for each kind (closed forms: group cohomology of L L P, axis six);
2 is there a way, of the 38 on axis six or the 262 on axis ten, that one field of forms mends, which is alike for all forces?
--control: 1 is asked with the turn's order forgotten (the open room), which must give the plain room a wave; 2 with the cubed sum left out"""
import os, sys, numpy as np
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "thoughts"))
CONTROL = "--control" in sys.argv; keep = sys.argv; sys.argv = sys.argv[:1]
import left_over_asks as L
from itertools import combinations, combinations_with_replacement as cwr, product
def H(ra, rb, rt):
    """degrees 0 to 3; a = T b T^-1, T a T^-1 = b a a, T^12"""
    k = len(ra); I = np.eye(k); inv = np.linalg.inv; g = {"a": ra, "b": rb, "T": rt, "A": inv(ra), "B": inv(rb), "S": inv(rt)}; col = {"a": 0, "b": 1, "T": 2}
    rows = []
    for w in ("TbSA", "TaSAAB") + (() if CONTROL else ("T" * 12,)):
        P = np.eye(k, dtype=complex); J = np.zeros((k, 3 * k), complex)
        for x in w:
            low = {"A": "a", "B": "b", "S": "T"}.get(x)
            if low: P = P @ g[x]; J[:, col[low] * k:col[low] * k + k] -= P
            else: J[:, col[x] * k:col[x] * k + k] += P; P = P @ g[x]
        assert np.abs(P - I).max() < 1e-9; rows.append(J)
    rk = lambda m: int((np.linalg.svd(m, compute_uv=False) > 1e-7).sum()); d0 = np.concatenate([ra - I, rb - I, rt - I]); h0 = k - rk(d0); h1 = 3 * k - rk(np.concatenate(rows)) - rk(d0)
    l = ra @ rb @ inv(ra) @ inv(rb); one = lambda m: k - rk(m - I); chi = one(rt) + one(rt @ l) - one(rt @ rt)
    h3 = k - rk(np.concatenate([ra - I, rb - I, -rt - I])) ; return h0, h1, chi - h0 + h1 + h3, h3
R = lambda p: np.array([[np.cos(2 * p), np.sin(2 * p)], [np.sin(2 * p), -np.cos(2 * p)]], complex); z = np.exp(2j * np.pi / 12)
one = lambda x, s: (np.array([[s + 0j]]), np.array([[s + 0j]]), np.array([[z ** x]]))
def two(p, x, s): return R(-p) * s, R(p) * s, np.diag([1, -1]) * z ** x
print("1  DEGREES 0 1 2 3: how many closed waves of weight nought (degree 0: forces; 1: fields without direction in our four)")
print("   the plain room", H(*one(0, 1)), "| what changes sign with the hand of space", H(*one(6, 1)))
for p in (.3, .7, 1.1):
    ad = [np.kron(m, m) for m in two(p, 0, 1)]
    print(f"   phi {np.degrees(p):.0f}: tens b", H(*two(p, 0, 1)), "| (1, ab), (5bar, ab): records +", H(*two(p, 2, 1)), "-", H(*two(p, 2, -1)), "| b b with the plain one", H(*ad))
print("   tens a", H(*one(2, 1)), H(*one(2, -1)), "| (5bar, a a)", H(*one(4, 1)), H(*one(4, -1)), "| (5bar, b b)", H(*one(6, -1)), "| a a beside, unlike records", H(*one(0, -1)))
def alike(k, x, two_):
    """the sums of every circle Q of the left-over force along its whole torus: P(q) = 3 L(q) |q|^2, L with the known force twice?"""
    F = L.fields(k, x, two_); G = [(i,) for i in range(k - 2 * two_)] + ([(k - 2, k - 1)] if two_ else []); r = np.random.default_rng(5)
    for _ in range(8):
        q0 = [int(v) for v in r.integers(-7, 8, len(G))]; t = sum(v * len(g) for v, g in zip(q0, G)); q = np.zeros(k, int)
        for v, g in zip(q0, G): q[list(g)] = k * v - t
        P = sum(h * D * int(w @ q) ** 3 for h, D, t2, u, w in F); S = sum(h * t2 * int(w @ q) for h, D, t2, u, w in F)
        if CONTROL: P = 3 * S * int(q @ q)
        if P != 3 * S * int(q @ q): return False
    return True
print("2  ONE FIELD, ALIKE FOR ALL FORCES"); tot = {}
for n in (6, 10):
    L.n = n; L.d = d = 2 * n; ways = good = 0
    for k in (5, 4, 3):
        for tw in ((False, True) if k == 5 else (False,)):
            for w in cwr([(v, s) for v in range(d) for s in (1, -1)], k - 2 * tw):
                x = [v for v, _ in w]; s = [v for _, v in w]
                for y in (range(n) if tw else (None,)):
                    X = x + ([y, y + n] if tw else [])
                    if sum(X) % d or np.prod(s) != (-1 if tw else 1) or not L.whole(k, X, s, tw): continue
                    F = L.fields(k, X, tw); N = sum(f[0] for f in F if f[1] == {5: 10, 4: 16, 3: 27}[k])
                    if N != 3 or (k == 5 and sum(f[0] for f in F if f[1] == 5) != 3): continue
                    ways += 1; good += alike(k, X, tw)
    tot[n] = (ways, good); print(f"   axis {n}: {ways} ways, mended by one such field: {good}")
b1 = H(*one(0, 1))[1] + H(*one(6, 1))[1]
print("DECISIVE: forms of degree 1 on the room", b1, "| ways mended by one field alike for all", tot[6][1], "of", tot[6][0], "and", tot[10][1], "of", tot[10][0])
sys.exit(0 if b1 == 0 and tot[6] == (38, 0) and tot[10][0] == 262 else 1)
