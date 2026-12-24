#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0267: an own recomputation from the claim card's definitions alone, sharing nothing with the producer's code. Derivation only: no value is compared
with a measured one. Every decision is exact: permutations, residues, Z[omega] as pairs of integers.
  A  k = 5 on the 5832 points of O_243: A_243 = ker(G_5 -> G_3) from the 432 Schreier generators over G_3, so |G_5| = 216 |A_243| with no search; H_5, K_p, K_27 = [C, A_243], Q_216, the
     coordinates (b, d) of A_243 / K_27 = <K_p> x <L^12>, and the card's congruences mod K_27
  B  the nine blocks B_{m, c_2}: g t_u = t_{g(u)} k K_p^b (L^12)^d C^a over u in O_27; relations, a random second transversal, C-sector dimensions; Y_a, H_a, K_skew and sector traces
  C  k = 6 (mod 729): K_6 by a polycyclic sequence of maps on the two residue discs of O_729 / V_4 (this seat's Q0270 code); A_6 = levels 4 to 6; its centre, [A_6, A_6], [C, Z(A_6)], the
     quotient by <[A_6, A_6], [C, A_6]>, H_6, the restrictions, the split of the 81 bundles and the C-sector dimensions of the three C-fixed summands of each
  D  where the settled slowest rate of the row P-630 lives: the six-move sum on the functions on Q_216 against the minimal polynomial of 20 + 16 cos(pi / 9)
    python3 relays/claims/banking/q0267_own.py             the decisive run
    python3 relays/claims/banking/q0267_own.py --control   the failing control: L^12 replaced by its inverse in the coordinates (b, d)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import random
import sys
from collections import Counter, deque
from itertools import product
import numpy as np
from flint import fmpz_mat, fmpz_poly

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good=True):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    ok &= bool(good)


# ---------------- A
def orbit(n):
    f = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n), lambda v: (v[1], v[2], v[0])); pts = [(3, 3, 3)]; ix = {pts[0]: 0}
    for v in pts:
        for g in f[:2]:
            u = g(v)
            if u not in ix: ix[u] = len(pts); pts.append(u)
    return pts, ix, [np.array([ix[g(v)] for v in pts]) for g in f]


def after(*ps):
    """the composite, the last applied first"""
    r = ps[-1]
    for p in reversed(ps[:-1]): r = p[r]
    return r


def power(p, n):
    p = np.argsort(p) if n < 0 else p; r = np.arange(len(p))
    for _ in range(abs(n)): r = p[r]
    return r


key = lambda p: p.astype(np.int32).tobytes()
P27, ix27, (l3, r3, c3) = orbit(27); P243, ix243, (L, R, C) = orbit(243); one = np.arange(len(P243))
els = [np.arange(72)]; lift = [one]; where = {key(els[0]): 0}                                                             # G_3 and a lift of every element
for i, g in enumerate(els):
    for s, S5 in ((l3, L), (r3, R)):
        h = s[g]
        if key(h) not in where: where[key(h)] = len(els); els.append(h); lift.append(S5[lift[i]])
gens = {}
for i, g in enumerate(els):
    for s, S5 in ((l3, L), (r3, R)):
        x = after(np.argsort(lift[where[key(s[g])]]), S5, lift[i]); gens[key(x)] = x
gens = list(gens.values()); abelian = all(np.array_equal(a[b], b[a]) for a in gens for b in gens)
A = [one]; inA = {key(one)}
for g in gens:                                                                                                            # an abelian group: add powers until they fall in
    new, p = list(A), g
    while key(p) not in inA: new += [x[p] for x in A]; p = p[g]
    A = new; inA = {key(x) for x in A}
X = after(C, L, power(C, -1)); Kc = after(power(R, -1), power(L, -1), R, L); L12 = power(L, 12)
Kp = after(power(Kc, -3), power(after(power(L, 4), power(R, -4)), 9)); base = ix243[(3, 3, 3)]
K27 = {key(x): x for x in (after(C, a, power(C, -1), np.argsort(a)) for a in A)}; Kl = list(K27.values())
normal = all(key(after(s, x, power(s, -1))) in K27 for s in (L, R) for x in Kl); cubes = all(key(power(a, 3)) in K27 for a in A)
free = all(not (x == one).any() for x in Kl if not np.array_equal(x, one)); cl = np.min(np.array(Kl), axis=0); q216 = len(np.unique(cl)); subgroup = all(key(x[y]) in K27 for x in Kl for y in Kl)
coord = {}
for b in range(3):
    for d in range(3):
        for x in Kl: coord[key(after(power(Kp, b), power(L12, -d if CONTROL else d), x))] = (b, d)
faithful = len(coord) == 243 and set(coord) == inA
n5 = len(els) * len(A); stab = dict(order=n5 // len(P243), fixes=bool(C[base] == base and Kp[base] == base), commute=bool(np.array_equal(C[Kp], Kp[C])),
                                   orders=(key(power(Kp, 3)) == key(one) and key(Kp) != key(one), key(power(C, 3)) == key(one)), apart=all(key(after(power(C, i), power(Kp, j))) != key(one) for i, j in product(range(3), repeat=2) if (i, j) != (0, 0)))
show("A (|O_9|, |O_27|, |O_243|, |G_3|, |A_243|, abelian, |G_5|); H_5: (order, C and K_p fix (3,3,3), commute, have order 3, meet in 1); K_p(3,3,6):",
     ((len(orbit(9)[0]), len(P27), len(P243), len(els), len(A), abelian, n5), tuple(stab.values()), P243[Kp[ix243[(3, 3, 6)]]]),
     len(orbit(9)[0]) == 8 and (len(P27), len(P243), len(els), len(A), n5) == (72, 5832, 216, 243, 52488) and abelian and stab["order"] == 9 and all(stab.values()) and P243[Kp[ix243[(3, 3, 6)]]] == (165, 84, 6))
cong = {"K_cusp^3": coord.get(key(power(Kc, 3))), "(L R)^3": coord.get(key(power(L[R], 3))), "(R L)^3": coord.get(key(power(R[L], 3))), "R^12": coord.get(key(power(R, 12))),
        "(L^4 R^-4)^3": coord.get(key(power(after(power(L, 4), power(R, -4)), 3))), "[L^12, R]": coord.get(key(after(L12, R, power(L12, -1), power(R, -1)))),
        "L K_p L^-1": coord.get(key(after(L, Kp, power(L, -1)))), "R K_p R^-1": coord.get(key(after(R, Kp, power(R, -1)))), "[C, K_p]": coord.get(key(after(C, Kp, power(C, -1), power(Kp, -1))))}
show("A K_27 = [C, A_243]: (order, a subgroup, normal in G_5, holds the cubes of A_243, free on O_243, orbits, |G_5 / K_27|); A_243 / K_27 = <K_p> x <L^12>; coordinates (b, d) mod K_27:",
     ((len(K27), subgroup, normal, cubes, free, q216, n5 // len(K27)), faithful, cong),
     (len(K27), q216, n5 // len(K27)) == (27, 216, 1944) and subgroup and normal and cubes and free and faithful and (CONTROL or cong == {"K_cusp^3": (2, 0), "(L R)^3": (2, 0), "(R L)^3": (1, 0), "R^12": (0, 2), "(L^4 R^-4)^3": (0, 2), "[L^12, R]": (0, 0), "L K_p L^-1": (2, 0), "R K_p R^-1": (2, 0), "[C, K_p]": (0, 0)}))

# ---------------- B
NAMES = {"L": L, "R": R, "Li": power(L, -1), "Ri": power(R, -1), "X": X, "Xi": power(X, -1), "C": C, "K": Kc, "Ki": power(Kc, -1)}
to27 = np.array([ix27[tuple(x % 27 for x in v)] for v in P243]); T0 = [None] * 72
for g, t in zip(els, lift):
    u = g[ix27[(3, 3, 3)]]
    if T0[u] is None: T0[u] = t
Cp = [one, C, C[C]]


def holonomy(T):
    """for each move the permutation of O_27 and the coordinates (b, d) of g t_u = t_{g(u)} k K_p^b (L^12)^d C^a"""
    out = {}
    for nm, g in NAMES.items():
        im = np.zeros(72, dtype=int); bd = np.zeros((72, 2), dtype=int)
        for u in range(72):
            x = g[T[u]]; v = to27[x[base]]; h = np.argsort(T[v])[x]; hits = [coord[key(h[Cp[-a % 3]])] for a in range(3) if key(h[Cp[-a % 3]]) in coord]; assert len(hits) == 1
            im[u] = v; bd[u] = hits[0]
        out[nm] = (im, bd)
    return out


def mult(x, y): return x[0][y[0]], (y[1] + x[1][y[0]]) % 3                                                                    # x after y
H0 = holonomy(T0); same = lambda x, y: np.array_equal(x[0], y[0]) and np.array_equal(x[1], y[1]); unit = (np.arange(72), np.zeros((72, 2), dtype=int))
rel = all((same(mult(H0["L"], H0["Li"]), unit), same(mult(H0["R"], H0["Ri"]), unit), same(mult(H0["X"], H0["Xi"]), unit), same(mult(H0["K"], H0["Ki"]), unit), same(mult(H0["Ri"], H0["L"]), H0["C"]),
           same(mult(H0["C"], mult(H0["C"], H0["C"])), unit), same(mult(H0["C"], mult(H0["L"], mult(H0["C"], H0["C"]))), H0["X"]), same(mult(H0["Ri"], mult(H0["Li"], mult(H0["R"], H0["L"]))), H0["K"])))
rnd = random.Random(267); pick = [rnd.choice(A) for _ in range(72)]; T1 = [after(t, a, Cp[rnd.randrange(3)]) for t, a in zip(T0, pick)]; H1 = holonomy(T1); bt = np.array([coord[key(a)] for a in pick])
gauge = all(np.array_equal(H1[n][0], H0[n][0]) and np.array_equal(H1[n][1], (H0[n][1] + bt - bt[H0[n][0]]) % 3) for n in NAMES)
fixed = np.nonzero(H0["C"][0] == np.arange(72))[0]
def sectors(e): return [(72 + sum(2 if (x - q) % 3 == 0 else -1 for x in e)) // 3 for q in range(3)]                        # e: the exponents of omega at the fixed points
secs = {(m, c): sectors([(m * b + c * d) % 3 for b, d in H0["C"][1][fixed]]) for m in range(3) for c in range(3)}
active = sorted(k for k, v in secs.items() if v == [26, 23, 23]); others = {tuple(v) for k, v in secs.items() if k not in active}
show("B the nine blocks, dimension 72, monomial over the cube roots of unity: (relations of the nine moves, a random second transversal is a diagonal change of gauge, |Fix C| on O_27); blocks with C-sectors [26, 23, 23]; the sectors of the other six:",
     ((rel, gauge, len(fixed)), active, sorted(others)), rel and gauge and active == [(0, 0), (1, 2), (2, 1)] and others == {(24, 24, 24)})


class E:
    """a matrix over Z[omega]: a + b omega"""
    def __init__(s, a, b): s.a, s.b = a, b
    def __add__(s, o): return E(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return E(s.a - o.a, s.b - o.b)
    def __matmul__(s, o): p, q = s.a @ o.a, s.b @ o.b; return E(p - q, s.a @ o.b + s.b @ o.a - q)
    def dag(s): return E((s.a - s.b).T, -s.b.T)
    def tr(s): return int(np.trace(s.a)), int(np.trace(s.b))
    def skew(s): return E(s.a - 2 * s.b, 2 * s.a - s.b)                                                                      # times 2 omega + 1
W3 = ((1, 0), (0, 1), (-1, -1))
def matrix(nm, m, c):
    im, bd = H0[nm]; a, b = np.zeros((72, 72), dtype=np.int64), np.zeros((72, 72), dtype=np.int64); e = (m * bd[:, 0] + c * bd[:, 1]) % 3
    for u in range(72): a[im[u], u], b[im[u], u] = W3[e[u]]
    return E(a, b)
def by_sector(M, Cm):
    """tr(M|_q) = (1/3) sum_s omega^(-q s) tr(C^s M)"""
    t = [M.tr(), (Cm @ M).tr(), (Cm @ Cm @ M).tr()]; out = []
    for q in range(3):
        x = y = 0
        for s in range(3): (p, r), (f, g) = W3[-q * s % 3], t[s]; x += p * f - r * g; y += p * g + r * f - r * g
        assert y == 0 and x % 3 == 0; out.append(x // 3)
    return out
blocks = {}
for m in range(3):
    for c in range(3):
        M = {n: matrix(n, m, c) for n in NAMES}; Cm, Ci = M["C"], M["C"] @ M["C"]; Ks = M["K"] + Cm @ M["K"] @ Ci + Ci @ M["K"] @ Cm
        wp, wm = M["L"] + M["X"] + M["Ri"], M["R"] + M["Li"] + M["Xi"]; Y = (wp + Ks, wm + Ks); Ha = [y @ y.dag() for y in Y]; Kk = (Ha[0] @ Ha[1] - Ha[1] @ Ha[0]).skew(); K2 = Kk @ Kk
        for y in Y: d = Cm @ y - y @ Cm; assert not d.a.any() and not d.b.any()                                                # C_sym: Y_a commutes with C
        d = Kk - Kk.dag(); assert not d.a.any() and not d.b.any(); blocks[(m, c)] = [by_sector(Z, Cm) for Z in (Ha[0], Ha[1], K2, K2 @ Kk)]
act = blocks[(1, 2)]; net = {k: sum(v[3]) for k, v in blocks.items()}
show("B on B_{1, 2}: tr(H_1|_q), tr(H_2|_q), tr(K_skew^2|_q), tr(K_skew^3|_q) for q = 0, 1, 2:", act, act == [[165, 138, 129], [165, 138, 129], [0, 55404, 43740], [0, -839808, 308367]])
show("B net tr(K_skew^3) on every block (m, c_2); 3^12 = 531441:", net, net == {(m, c): {(1, 2): -531441, (2, 1): 531441}.get((m, c), 0) for m in range(3) for c in range(3)})


# ---------------- C
class Discs:
    """maps of the two discs, held as (image discs, values at the grid points mod 3^M)"""
    def __init__(self, M):
        self.M, self.mod, self.up = M, 3 ** M, 3 ** (M + 1)
        P = [(i, j) for i in range(M + 1) for j in range(M + 1 - i)]; ix = {p: t for t, p in enumerate(P)}
        self.I, self.J = np.array(P).T; self.n = len(P)
        self.T = np.zeros((self.mod, M + 1), dtype=np.int64); self.T[:, 0] = 1                                          # binomials mod 3^M
        for i in range(1, M + 1): self.T[1:, i] = np.cumsum(self.T[:-1, i - 1]) % self.mod
        bi = [[1]]
        for i in range(M): bi.append([1] + [bi[-1][t] + bi[-1][t + 1] for t in range(i)] + [1])
        D = np.zeros((self.n, self.n), dtype=np.int64)
        for (i, j), t in ix.items():
            for r in range(i + 1):
                for s in range(j + 1): D[t, ix[(r, s)]] = (-1) ** (i - r + j - s) * bi[i][r] * bi[j][s]
        self.D = D % self.mod; self.grid = np.stack([np.stack([self.I, self.J], 1)] * 2).astype(np.int64); self.one = ((0, 1), self.grid)
    def newton(self, val): return np.matmul(self.D, val) % self.mod
    def basis(self, q): return self.T[q[..., 0]][..., self.I] * self.T[q[..., 1]][..., self.J] % self.mod
    def mul(self, g, h):
        """g after h"""
        N = self.newton(g[1]); B = self.basis(h[1])
        return tuple(g[0][d] for d in h[0]), np.stack([B[d] @ N[h[0][d]] % self.mod for d in (0, 1)])
    def ap(self, N, v): return np.matmul(self.basis(v), N) % self.mod                                                     # a map that keeps the discs
    def inv(self, v):
        """y with g(y) = p, for g in K, whose derivative is 1 mod 3"""
        N = self.newton(v); y = self.grid.copy()
        for _ in range(self.M + 2): y = (y - self.ap(N, y) + self.grid) % self.mod
        assert np.array_equal(self.ap(N, y), self.grid); return y
    def a_of(self, d, b):
        u = self.up; a1, a2 = (1 + 3 * b[:, 0]) % u, (1 + 3 * b[:, 1]) % u; a3 = np.full(len(b), 1 if d == 0 else u - 1, dtype=np.int64); q = 3 * (a1 * a2 % u) % u
        for _ in range(self.M + 2):
            a3 = (a3 - (a3 * a3 - q * a3 + a1 * a1 + a2 * a2) % u * np.array([pow(int(x), -1, u) for x in (2 * a3 - q) % u])) % u
        assert not ((a3 * a3 - q * a3 + a1 * a1 + a2 * a2) % u).any(); return np.stack([a1, a2, a3], 1)
    def b_of(self, a):
        """the point of the V_4-orbit with a_1 = a_2 = 1 mod 3: (discs, b)"""
        e = np.where(a % 3 == 1, 1, -1); a = a * np.stack([e[:, 0], e[:, 1], e[:, 0] * e[:, 1]], 1) % self.up
        return np.where(a[:, 2] % 3 == 1, 0, 1), (a[:, :2] - 1) // 3 % self.mod
    def move(self, f):
        r = [self.b_of(f(self.a_of(d, self.grid[d]), self.up)) for d in (0, 1)]
        assert all((x[0] == x[0][0]).all() for x in r); return tuple(int(x[0][0]) for x in r), np.stack([x[1] for x in r])


MOVES = {"L": lambda a, u: np.stack([a[:, 0], a[:, 2], (3 * (a[:, 0] * a[:, 2] % u) - a[:, 1]) % u], 1), "R": lambda a, u: np.stack([a[:, 2], a[:, 1], (3 * (a[:, 1] * a[:, 2] % u) - a[:, 0]) % u], 1),
         "l": lambda a, u: np.stack([a[:, 0], (3 * (a[:, 0] * a[:, 1] % u) - a[:, 2]) % u, a[:, 1]], 1), "r": lambda a, u: np.stack([(3 * (a[:, 0] * a[:, 1] % u) - a[:, 2]) % u, a[:, 1], a[:, 0]], 1)}


def cube_group():
    """G_2 on the 8 residues mod 3: a word (last letter applied first) for every element, and the action of the letters"""
    pts = [(x, y, z) for x in (1, 2) for y in (1, 2) for z in (1, 2)]; ix = {p: i for i, p in enumerate(pts)}
    act = {"L": tuple(ix[(x, z, -y % 3)] for x, y, z in pts), "R": tuple(ix[(z, y, -x % 3)] for x, y, z in pts)}
    word = {tuple(range(8)): ""}; dq = deque(word)
    while dq:
        g = dq.popleft()
        for s in "LR":
            h = tuple(act[s][x] for x in g)
            if h not in word: word[h] = s + word[g]; dq.append(h)
    return word, act


WORD, ACT = cube_group(); INV = str.maketrans("LRlr", "lrLR")
SCHREIER = [WORD[tuple(ACT[s][x] for x in g)][::-1].translate(INV) + s + w for g, w in WORD.items() for s in "LR"]           # words of K


class Layers:
    def __init__(self, M):
        self.S = S = Discs(M); self.lev = {k: [] for k in range(3, M + 3)}; self.gen = {s: S.move(f) for s, f in MOVES.items()}
        todo = deque(self.of_word(w) for w in SCHREIER)
        while todo:
            res = self.sift(todo.popleft())
            if res is None: continue
            k, v = res; X = ((v - S.grid) % S.mod // 3 ** (k - 3) % 3).ravel(); piv = int(np.nonzero(X)[0][0]); i1 = S.inv(v); N1 = S.newton(i1)
            e = dict(N=S.newton(v), iN=N1, i2N=S.newton(S.ap(N1, i1)), piv=piv, lead=int(X[piv]), X=X); old = [f for kk in self.lev for f in self.lev[kk]]; self.lev[k].append(e)
            todo.append(self.run(e["N"], e["N"], e["N"])); todo.extend(self.run(e["N"], f["N"], e["iN"], f["iN"]) for f in old)
    def of_word(self, w):
        g = self.S.one
        for s in reversed(w): g = self.S.mul(self.gen[s], g)
        assert g[0] == (0, 1); return g[1]
    def run(self, *Ns):
        v = self.S.grid
        for N in reversed(Ns): v = self.S.ap(N, v)
        return v
    def sift(self, v, exps=None):
        """None if v is in the group so far, else (level, what is left)"""
        S = self.S; g = S.grid.ravel()
        for k, E in self.lev.items():
            d = (v - S.grid) % S.mod; q = 3 ** (k - 3)
            if not d.any(): return None
            assert not (d % q).any()
            for e in E:
                c = int((v.reshape(-1)[e["piv"]] - g[e["piv"]]) % S.mod // q % 3) * e["lead"] % 3
                if c: v = S.ap(e["iN"] if c == 1 else e["i2N"], v)
                if exps is not None: exps.append((e, c))
            if ((v - S.grid) % S.mod // q % 3).any(): return k, v
        assert np.array_equal(v, S.grid); return None


G = Layers(4); S = G.S; pc = [e for k in G.lev for e in G.lev[k]]; top = len(G.lev[3]); B = pc[top:]; r = len(B); grid = S.grid                       # K_6; A_6 = levels 4, 5, 6
def exps(v, start=0):
    """the exponents of v in the polycyclic sequence"""
    out = []; assert G.sift(v, out) is None; d = {id(e): c for e, c in out}; full = [d.get(id(e), 0) for e in pc]; assert not any(full[:start]); return full[start:]
val = lambda *Ns: G.run(*Ns)
C6, Ci6 = S.newton(S.move(lambda a, u: a[:, [1, 2, 0]])[1]), S.newton(S.move(lambda a, u: a[:, [2, 0, 1]])[1]); assert np.array_equal(val(C6, Ci6), grid)
n729 = len(orbit(729)[0]); g6 = 24 * 3 ** len(pc); a6 = 3 ** r
comm = [[exps(val(x["N"], y["N"], x["iN"], y["iN"]), top) for y in B] for x in B]; seen = {tuple(v) for row in comm for v in row if any(v)}
first = next((i, j) for i in range(r) for j in range(r) if any(comm[i][j])); c0 = val(B[first[0]]["N"], B[first[1]]["N"], B[first[0]]["iN"], B[first[1]]["iN"]); N0 = S.newton(c0); c00 = val(N0, N0)
central = np.array_equal(val(N0, N0, N0), grid) and all(np.array_equal(val(N0, e["N"]), val(e["N"], N0)) for e in B); v1, v2 = tuple(exps(c0, top)), tuple(exps(c00, top)); derived3 = central and seen == {v1, v2}
form = np.array([[0 if not any(v) else 1 if tuple(v) == v1 else 2 for v in row] for row in comm]); assert ((form + form.T) % 3 == 0).all()                              # [e_i, e_j] = c0^form_ij


def kernel3(F):
    """a basis of the row vectors x with x F = 0 mod 3"""
    n = len(F); M = np.concatenate([F % 3, np.eye(n, dtype=np.int64)], 1); r_ = 0
    for c in range(F.shape[1]):
        p = np.nonzero(M[r_:, c])[0]
        if len(p) == 0: continue
        M[[r_, p[0] + r_]] = M[[p[0] + r_, r_]]; M[r_] = M[r_] * M[r_, c] % 3
        for q in range(n):
            if q != r_: M[q] = (M[q] - M[q, c] * M[r_]) % 3
        r_ += 1
    return M[r_:, F.shape[1]:], r_


rad, rk = kernel3(form); NZ = []
for x in rad:                                                                                                             # generators of Z(A_6): lifts of the radical, and the cubes
    v = grid
    for e, c in zip(reversed(B), reversed(x)):
        for _ in range(c): v = S.ap(e["N"], v)
    NZ.append(v)
NZ += [val(e["N"], e["N"], e["N"]) for e in B]; assert all(np.array_equal(S.ap(S.newton(z), S.ap(e["N"], grid)), S.ap(e["N"], z)) for z in NZ for e in B)
def closure(vs):
    """the abelian group generated by commuting maps, as a set of values"""
    grp = grid[None]; keys = {grid.tobytes()}
    for v in vs:
        p, new = v, [grp]; Nv = S.newton(v)
        while p.tobytes() not in keys: Np = S.newton(p); new.append(np.matmul(S.basis(grp), Np[None]) % S.mod); p = S.ap(Nv, p)
        if len(new) > 1: grp = np.concatenate(new); keys = {x.tobytes() for x in grp}; assert len(keys) == len(grp)
    return keys
cz = lambda v: S.ap(C6, S.ap(S.newton(v), S.ap(Ci6, S.inv(v))))                                                               # [C, v]
CZ = closure([cz(z) for z in NZ]); inside = c0.tobytes() in CZ
cubes6 = [[3 * (i == j) - x for j, x in enumerate(exps(val(e["N"], e["N"], e["N"]), top))] for i, e in enumerate(B)]; cA = [exps(cz(val(e["N"])), top) for e in B]


def snf(rows, n):
    """invariants of Z^n / rows and V with x = V y for characters: (rows) V is diagonal up to row operations"""
    M = [list(map(int, x)) for x in rows if any(x)]; V = [[int(i == j) for j in range(n)] for i in range(n)]; inv = []; t = 0
    while t < n:
        piv = min(((abs(M[i][j]), i, j) for i in range(t, len(M)) for j in range(t, n) if M[i][j]), default=None)
        if piv is None: inv += [0] * (n - t); break
        _, i, j = piv; M[t], M[i] = M[i], M[t]
        for W in (M, V):
            for row in W: row[t], row[j] = row[j], row[t]
        p = M[t][t]; clean = True
        for i in range(t + 1, len(M)):
            q = M[i][t] // p
            if q: M[i] = [x - q * y for x, y in zip(M[i], M[t])]
            clean &= M[i][t] == 0
        for j in range(t + 1, n):
            q = M[t][j] // p
            if q:
                for W in (M, V):
                    for row in W: row[j] -= q * row[t]
            clean &= M[t][j] == 0
        if clean: inv.append(abs(p)); t += 1
    return inv, V


inv_ab = sorted(x for x in snf(cubes6 + [list(v1)], r)[0] if x != 1); inv81, V = snf(cubes6 + [list(v1)] + cA, r)
ranges = [range(0, 27, 27 // d) if d in (3, 9, 27) else range(1) for d in inv81]; chars = [tuple(sum(V[i][j] * y[j] for j in range(r)) % 27 for i in range(r)) for y in product(*ranges)]
assert all(sum(a * b for a, b in zip(row, x)) % 27 == 0 for row in cubes6 + [list(v1)] + cA for x in chars) and len(set(chars)) == len(chars)                        # characters, in 27ths of a turn
# H_6 n A_6, the stabiliser of b = 0 on the disc of (3, 3, 3)
orb, stab6 = {(0, 0): grid}, []; pt = lambda v: tuple(int(x) for x in v[0, 0])
for e in reversed(B):
    p = pt(S.ap(e["N"], grid))
    if p in orb: stab6.append(S.ap(S.newton(S.inv(orb[p])), S.ap(e["N"], grid))); assert pt(stab6[-1]) == (0, 0)
    else:
        one_, two_ = {}, {}
        for v in orb.values(): w = S.ap(e["N"], v); one_[pt(w)] = w; x = S.ap(e["N"], w); two_[pt(x)] = x
        orb.update(one_); orb.update(two_)
hN = [S.newton(v) for v in stab6]; hab = all(np.array_equal(val(a, b), val(b, a)) for a in hN for b in hN); HA = closure(stab6); HH = closure([cz(v) for v in stab6]); meets = pt(c0) == (0, 0)
def order_mod(v, group):
    n, w, Nv = 1, v, S.newton(v)
    while w.tobytes() not in group: w = S.ap(Nv, w); n += 1
    return n
# the coinvariants of H_6 n A_6 under C: every element's order, over products of the generators
ords = Counter()
for x in product(range(3), repeat=len(stab6)):
    v = grid
    for c, N in zip(x, hN):
        for _ in range(c): v = S.ap(N, v)
    ords[order_mod(v, HH)] += 1
hab_inv = {(1, 26): [3, 3, 3], (1, 8, 18): [3, 9]}.get(tuple(ords[k] // len(HH) for k in sorted(ords)))                          # a group of order 27 by the orders of its elements
hx = [exps(v, top) for v in stab6]; res = {}
for x in chars: res.setdefault(tuple(sum(a * b for a, b in zip(h, x)) % 27 for h in hx), []).append(x)
h6 = 3 * len(HA)
show("C k = 6: (|O_729|, |G_6|, |A_6|, |H_6|, |[H_6, H_6]|, invariants of H_6^ab beside <C>); [A_6, A_6]: (order 3 and central, meets H_6, rank of the commutator form); Z(A_6) order; [A_6, A_6] <= [C, Z(A_6)]; A_6^ab; A_6 / <[A_6, A_6], [C, A_6]>; restrictions to H_6 n A_6 (number, fibre sizes):",
     ((n729, g6, a6, h6, len(HH), hab_inv), (derived3, meets, rk), 3 ** (r - rk), inside, inv_ab, sorted(x for x in inv81 if x != 1), (len(res), sorted({len(v) for v in res.values()}))),
     (n729, g6, a6, h6, len(HH), hab_inv) == (52488, 114791256, 531441, 2187, 27, [3, 9]) and derived3 and not meets and rk == 2 and inside and hab and sorted(x for x in inv81 if x != 1) == [3, 3, 9] and len(res) == 27 and {len(v) for v in res.values()} == {3})
ext = a6 // 3 // len(HA); split = [72 * (a6 // len(HA) - ext), 72 * (ext - 3), 72 * 3]
# the fixed points of C on O_27: a = 1, 4, 7 mod 9, so b = (s, s) mod 3 on the first disc; t_u^-1 C t_u = a_u C with a_u in A_6
au = []
for s in range(3):
    t = next(v for v in (val(*([pc[0]["N"]] * i + [pc[1]["N"]] * j)) for i in range(3) for j in range(3)) if (v[0, 0] % 3 == s).all()); au.append(exps(S.ap(S.newton(S.inv(t)), S.ap(C6, S.ap(S.newton(t), val(Ci6)))), top))
kinds, sums, cube_ok = Counter(), set(), True
for tup, xs in res.items():
    ninth = any(t % 9 for t in tup)
    for j in range(3):
        trip = []
        for x in xs:
            e = [sum(a * b for a, b in zip(u, x)) % 27 for u in au]; cube_ok &= all(t % 9 == 0 for t in e); trip.append(sectors([(t // 9 + j) % 3 for t in e]))
        kinds[("ninth" if ninth else "cube", tuple(sorted(tuple(sorted(t)) for t in trip)))] += 1
        if j == 0: sums.add(tuple(sum(t[q] for t in trip) for q in range(3)))
show("C every one of the 81 bundles splits as (moved by [A_6, A_6], the other characters C moves, the C-fixed core); the core's three summands, C-sector dimensions sorted, by the order of chi (ninth roots, or cube roots at most): number of bundles; the core's sectors at j = 0:",
     (split, dict(kinds), sorted(sums)), split == [34992, 17280, 216] and cube_ok and dict(kinds) == {("ninth", ((23, 24, 25),) * 3): 54, ("cube", ((23, 23, 26), (24, 24, 24), (24, 24, 24))): 27} and sums == {(74, 71, 71)})

# ---------------- D
lab = np.unique(cl, return_inverse=True)[1]; rep = np.unique(cl, return_index=True)[1]; W6 = np.zeros((216, 216), dtype=np.int64)
for j in range(3):
    for g in (L, R): np.add.at(W6, (lab[after(Cp[j], g, Cp[-j % 3])[rep]], np.arange(216)), 1)
P81, ix81, (l4, r4, c4) = orbit(81); c4p = [np.arange(648), c4, c4[c4]]; W81 = np.zeros((648, 648), dtype=np.int64)
for j in range(3):
    for g in (l4, r4): np.add.at(W81, (after(c4p[j], g, c4p[-j % 3]), np.arange(648)), 1)
u = fmpz_poly([-20, 1]); rate = u ** 3 - 192 * u - 512                                                                        # 2 cos(pi / 9) is a root of x^3 - 3 x - 1; the rate squared is 20 + 8 x
on216 = divmod(fmpz_mat((W6 @ W6).tolist()).charpoly(), rate)[1] == 0
mult81 = int((abs(np.linalg.eigvalsh(W81.astype(float)) - 2 * np.sqrt(5 + 4 * np.cos(np.pi / 9))) < 1e-9).sum())
show("D the settled rate 2 sqrt(5 + 4 cos(pi / 9)) of the flow W_6: an eigenvalue on the functions on Q_216 (exact); its multiplicity on the functions on O_81 (double precision):", (on216, mult81))
sys.exit((1 if not ok else 0) if CONTROL else 0)
