#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0270 (refiles Q0030): an own recomputation from the claim card's definitions, sharing nothing with the producer's code and little with
this seat's Q0030 script. Derivation only: no value is compared with a measured one. Every decision is exact.
  A  the layers L_k of K = ker(G -> G_2). K acts on the two residue discs a_1 = a_2 = 1, a_3 = 1 or -1 (mod 3) of O_{3^k} / V_4 in b = (a - 1) / 3. Every element is a power series in
     3 b with 3-adic integer coefficients (Hensel), so in b the coefficient of b^alpha has valuation >= |alpha| - 1, and mod 3^M, M = k - 2, Newton's formula gives the map from its values at
     b = (i, j), i + j <= M. A list of elements, echeloned level by level, whose cubes and commutators all sift to 1 is a group: its orders are proved, not sampled.
  B  the levels at which the layer grows, and those at which a vector field of a new degree enters, against the card's list; the two cubing maps
  C  the bundles O_{3^k} (x) Weil(N, r): the fibre's identities, commutators, dimensions, index and moments, in F_p for every embedding of the roots of unity (an algebraic integer whose
     conjugates are all c mod p and small is c)
  D  Golden and Silver in their number fields, towers of square roots over Q, with ln 2 split off
    python3 relays/claims/banking/q0270_own.py             the decisive run
    python3 relays/claims/banking/q0270_own.py --control   the failing control: Phi_{1,1} = 0, so Phi = Phi_lin
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when part D's outcome is lost."""
import random
import sys
from collections import deque
from fractions import Fraction
from math import gcd
import numpy as np

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
rest = True


def show(label, got, good=True):
    global rest
    print("DECISIVE: %s %s" % (label, got), flush=True)
    rest &= bool(good)


# ---------------- A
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


def rank3(A):
    A = A.copy() % 3; r = 0
    for c in range(A.shape[1]):
        p = np.nonzero(A[r:, c])[0]
        if len(p) == 0: continue
        A[[r, p[0] + r]] = A[[p[0] + r, r]]; A[r] = A[r] * A[r, c] % 3
        for q in np.nonzero(A[:, c])[0]:
            if q != r: A[q] = (A[q] - A[q, c] * A[r]) % 3
        r += 1
        if r == len(A): break
    return r


KMAX = 13
G = Layers(KMAX - 2); S = G.S; dims = [len(G.lev[k]) for k in G.lev]; order7 = len(WORD) * 3 ** sum(dims[:5])
# the representation against the moves themselves: random words of K at random points, through the normal form
rnd = random.Random(270); direct = True
for _ in range(12):
    w = "".join(rnd.choice("LRlr") for _ in range(60)); g = tuple(range(8)); up = {**ACT, **{s.lower(): tuple(ACT[s].index(i) for i in range(8)) for s in "LR"}}
    for s in reversed(w): g = tuple(up[s][x] for x in g)
    w = WORD[g][::-1].translate(INV) + w; ex = []; direct &= G.sift(G.of_word(w), ex) is None
    for d in (0, 1):
        b = np.array([[rnd.randrange(S.mod), rnd.randrange(S.mod)] for _ in range(20)]); a = S.a_of(d, b); q = np.stack([b, b])
        for s in reversed(w): a = MOVES[s](a, S.up)
        for e, c in reversed(ex):
            for _ in range(c): q = S.ap(e["N"], q) if len(q[0]) == S.n else np.stack([S.basis(q)[t] @ e["N"][t] % S.mod for t in (0, 1)])
        dd, bb = S.b_of(a); direct &= bool((dd == d).all() and np.array_equal(bb, q[d]))
# V_4 commutes with K: the words of K on the four sign changes of the grid
v4 = True
for w in SCHREIER:
    for d in (0, 1):
        a0 = S.a_of(d, S.grid[d]); im = []
        for e in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
            a = a0 * np.array(e) % S.up
            for s in reversed(w): a = MOVES[s](a, S.up)
            im.append(a * np.array(e) % S.up)
        v4 &= all(np.array_equal(im[0], x) for x in im)
# transitive on each disc: the layer holds both constant fields, at every level
const = all(rank3(np.array([S.newton(e["X"].reshape(2, S.n, 2))[0].ravel() for e in G.lev[k]])[:, :2]) == 2 for k in G.lev)
show("A |G_2|; dim L_k for k = 3 .. %d; |G_7| = 24 * 3^21; normal forms agree with the moves at random points; V_4 commutes with K; K_k is transitive on each disc (so |O_{3^k}| = 8 * 9^(k-2), |S_k| = 2 * 9^(k-2)):" % KMAX,
     (len(WORD), dims, order7 == 24 * 3 ** 21 == 251048476872, bool(direct), bool(v4), const), len(WORD) == 24 and dims[:5] == [2, 2, 3, 7, 7] and direct and v4 and const)

# ---------------- B
deg = np.repeat(np.repeat((S.I + S.J)[None, :, None], 2, 0), 2, 2).ravel(); first = {}
for k, E in G.lev.items():
    A = np.array([(S.newton(e["X"].reshape(2, S.n, 2)) % 3).ravel() for e in E])
    for r in range(S.M + 1):
        if r not in first and rank3(A[:, deg >= r]): first[r] = k
v3f = lambda d: sum(d // 3 ** i for i in range(1, 9))
wake = [2 * d + 1 - v3f(d) for d in range(1, 7)]
grow = [k for k, a, b in zip(range(3, KMAX + 1), dims, [0] + dims) if a > b]
levels = range(3, 12)
law = [k for k in levels if (k in wake) != (k in grow)]
show("B the card's wake-up levels 2 d + 1 - v_3(d!); its gaps in 3 .. 9; the levels in 3 .. 11 at which the layer grows; those at which it does not; where the card's list is wrong:",
     (wake, [k for k in range(3, 10) if k not in wake], [k for k in levels if k in grow], [k for k in levels if k not in grow], law))
show("B read by degree instead: the first level at which a field of degree d - 1 (a Hamiltonian of degree d) is in the layer, d = 1, 2, 3, 4:", [first.get(r) for r in range(4)])


def cubing(k):
    """cubes of the basis of level k at level k + 1: rank; and [N_{k-1}, N_{k-1}] is trivial through level k + 1, so that cubing is a homomorphism L_k -> L_{k+1}"""
    q = 3 ** (k - 2); Xs = []; hom = True
    for e in G.lev[k]:
        d = (G.run(e["N"], e["N"], e["N"]) - S.grid) % S.mod; hom &= not (d % q).any(); Xs.append((d // q % 3).ravel())
        for f in G.lev[k] + G.lev[k + 1]: hom &= not ((G.run(e["N"], f["N"], e["iN"], f["iN"]) - S.grid) % S.mod % (3 * q)).any()
    return rank3(np.array(Xs)), hom


c34, c67 = cubing(3), cubing(6)
show("B cubing L_3 -> L_4 and L_6 -> L_7: (rank, a homomorphism):", (c34, c67), c34 == (2, True) and c67 == (7, True))

# ---------------- C
PRIME = next(p for p in range(10 ** 7 + 1, 10 ** 7 + 10 ** 5) if p % 135 == 1 and all(p % t for t in range(2, 3300)))
def root(n):
    """a root of unity of exact order n in F_p"""
    for a in range(2, 99):
        z = pow(a, (PRIME - 1) // n, PRIME)
        if all(pow(z, n // t, PRIME) != 1 for t in (3, 5) if n % t == 0): return z
def orbit(n):
    """O_n with L, R, C as matrices (column: point, row: image)"""
    pts = [(3, 3, 3)]; ix = {pts[0]: 0}; f = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n), lambda v: (v[1], v[2], v[0]))
    for v in pts:
        for g in f[:2]:
            u = g(v)
            if u not in ix: ix[u] = len(pts); pts.append(u)
    return pts, [np.array([ix[g(v)] for v in pts]) for g in f]
def perm(p):
    M = np.zeros((len(p), len(p)), dtype=np.int64); M[p, np.arange(len(p))] = 1; return M
def fibre(N, r, z):
    """L_w, R_w, g_3 and their inverses mod p, from the card's definitions, with zeta_N = z; ^dagger is z -> 1 / z, transposed"""
    p = PRIME; I = np.eye(N, dtype=np.int64)
    if r % N == 0: return I, I, I, I, True
    h = (N + 1) // 2; j = np.arange(N); pw = np.array([pow(z, int(t), p) for t in range(N)])
    def build(s):                                                                                                        # s = -1: the conjugate matrix
        g_ = int(pw[(-s * r * h * j * j) % N].sum() % p); return np.diag(pw[(s * r * h * j * j) % N]), pw[(s * r * np.outer(j, j)) % N] * pow(g_, -1, p) % p
    (Lw, Sw), (Lc, Sc) = build(1), build(-1); Ld, Sd = Lc.T, Sc.T; m = lambda *x: x[0] if len(x) == 1 else m(x[0] @ x[1] % p, *x[2:])
    Rw, Rd, S2 = m(Sw, Ld, Sd), m(Sw, Lw, Sd), m(Sw, Sw); g = m(S2, Rd, Lw); gd = m(Ld, Rw, m(Sd, Sd)); q = m(Lw, g, Lw, g)
    good = all(np.array_equal(a, b) for a, b in ((m(g, g, g), I), (m(g, gd), I), (m(Lw, Ld), I), (m(Rw, Rd), I), (m(S2, Lw), m(Lw, S2)), (m(S2, g), m(g, S2)), (m(q, Lw), m(Lw, q)), (m(q, g), m(g, q)), (m(S2, Lw), m(Rw, g))))
    return Lw, Rw, g, gd, good
fib, grid = {}, {}
for N, r in ((3, 1), (9, 1), (27, 1), (5, 1), (3, 2), (3, 0)):
    n = N if N % 3 == 0 else 3 * N; got = set()
    for t in range(1, n):
        if gcd(t, n) > 1: continue
        z = pow(root(n), t, PRIME); w = pow(z, n // 3, PRIME); Lw, Rw, g, gd, good = fibre(N, r, pow(z, n // N, PRIME)); tr = [N, int(np.trace(g) % PRIME), int(np.trace(gd) % PRIME)]
        got.add((good, tuple(int(pow(3, -1, PRIME) * sum(pow(w, (-q * s) % 3, PRIME) * tr[s] for s in range(3)) % PRIME) for q in range(3))))
    fib[(N, r)] = got.pop() if len(got) == 1 else got                                                                    # the same small integers for every embedding
OK3 = True
for k in (2, 3, 4, 5):
    pts, (PL, PR, PC) = orbit(3 ** k); fixC = int((PC == np.arange(len(pts))).sum())
    OK3 &= bool(np.array_equal(PR[PC], PL) and np.array_equal(PL[PC][PL[PC]], np.arange(len(pts))) and len(pts) == 8 * 9 ** (k - 2))   # L = R C, (L C)^2 = 1
    b = ((len(pts) + 2 * fixC) // 3, (len(pts) - fixC) // 3)
    for m in (1, 2, 3):
        f = fib[(3 ** m, 1)][1]; d = [b[0] * f[q] + b[1] * (f[(q + 1) % 3] + f[(q + 2) % 3]) for q in range(3)]; grid[(k, m)] = (d[1] - d[2], (b[0] - b[1]) * (f[1] - f[2]))
show("C fibres Weil(N, r): (g^3 = 1, unitary, S^2 and (L g)^2 central, S^2 L = R g; dimensions of the eigenspaces of g), the same for every embedding:", fib, all(isinstance(v, tuple) and v[0] for v in fib.values()))
show("C index d_1 - d_2 on O_{3^k} (x) Weil(3^m, 1), m = 1, 2, 3: at k = 3, 4, 5; and at k = 2, where C fixes 2 points and not 3; the product formula holds; L = R C and (L C)^2 = 1 on the points:",
     (sorted({grid[(k, m)][0] for k in (3, 4, 5) for m in (1, 2, 3)}), sorted({grid[(2, m)][0] for m in (1, 2, 3)}), all(a == b for a, b in grid.values()), OK3),
     all(grid[(k, m)] == (6, 6) for k in (3, 4, 5) for m in (1, 2, 3)) and all(a == b for a, b in grid.values()) and OK3)
pts, (PL, PR, PC) = orbit(27); bund = {}
for N, r in ((3, 1), (5, 1), (3, 0), (3, 2)):
    n = N if N % 3 == 0 else 3 * N; got = set(); p = PRIME
    for t in range(1, n):
        if gcd(t, n) > 1: continue
        z = pow(root(n), t, p); w = pow(z, n // 3, p); Lw, Rw, g, gd, _ = fibre(N, r, pow(z, n // N, p)); Ld = fibre(N, r, pow(z, -(n // N), p))[0].T; m = lambda a, b: a @ b % p
        Gt, Gi, Lt, Rt, Li = np.kron(perm(PC), g), np.kron(perm(PC).T, gd), np.kron(perm(PL), Lw), np.kron(perm(PR), Rw), np.kron(perm(PL).T, Ld)
        orb = lambda A: (A + m(m(Gt, A), Gi) + m(m(Gi, A), Gt)) % p                                                          # G^3 = 1
        Wp, Wr, Wl = orb(Lt), orb(Rt), orb(Li); W = (Wp + Wl) % p; W2 = m(W, W)
        com = np.array_equal(m(Wp, Wr), m(Wr, Wp)) and np.array_equal(m(Wp, Wl), m(Wl, Wp)) and np.array_equal(m(W, Gt), m(Gt, W)) and np.array_equal(m(Lt, Li), np.eye(72 * N, dtype=np.int64))
        res = []
        for q in range(3):
            Pi = (np.eye(72 * N, dtype=np.int64) + pow(w, -q, p) * Gt + pow(w, q, p) * Gi) % p * pow(3, -1, p) % p; tr = lambda A, B: int((A * B.T % p).sum() % p); PW = m(Pi, W)
            res.append((int(np.trace(Pi) % p),) + tuple(x if x < p // 2 else x - p for x in (int(np.trace(PW) % p), tr(Pi, W2), tr(PW, W2), tr(m(Pi, W2), W2))))
        got.add((com, tuple(res)))
    bund[(N, r)] = got.pop() if len(got) == 1 else got
dimsC = {k: [x[0] for x in v[1]] for k, v in bund.items() if isinstance(v, tuple)}
show("C O_27 (x) Weil(N, r): (W_+(L) commutes with W_-(R) and with W_-(L^-1); per sector q = 0, 1, 2 the dimension and tr(W^n), n = 1 .. 4), the same for every embedding:", bund,
     dimsC == {(3, 1): [72, 75, 69], (5, 1): [118, 121, 121], (3, 0): [78, 69, 69], (3, 2): [72, 69, 75]} and all(v[0] for v in bund.values()))


# ---------------- D
class Field:
    """Q(g_1, .., g_n), g_i^2 = sq[i] in the field of the first i - 1; an element is a list of 2^n rationals; conj from the images of the generators"""
    def __init__(self, squares, conj):
        self.n = len(squares); self.sq = squares; self.cj = conj
    def el(self, *terms):
        v = [Fraction(0)] * 2 ** self.n
        for c, idx in terms: v[idx] += Fraction(c)
        return v
    def mul(self, a, b):
        if len(a) == 1: return [a[0] * b[0]]
        h = len(a) // 2; a0, a1, b0, b1 = a[:h], a[h:], b[:h], b[h:]; s = self.sq[h.bit_length() - 1]
        if not any(a1) and not any(b1): return self.mul(a0, b0) + [Fraction(0)] * h
        return self.add(self.mul(a0, b0), self.mul(self.mul(a1, b1), s)) + self.add(self.mul(a0, b1), self.mul(a1, b0))
    def add(self, a, b): return [x + y for x, y in zip(a, b)]
    def inv(self, a):
        if len(a) == 1: return [1 / a[0]]
        h = len(a) // 2; a0, a1 = a[:h], a[h:]; s = self.sq[h.bit_length() - 1]; nrm = self.inv(self.add(self.mul(a0, a0), [-x for x in self.mul(self.mul(a1, a1), s)]))
        return self.mul(a0, nrm) + [-x for x in self.mul(a1, nrm)]
    def conj(self, a):
        if len(a) == 1: return a
        h = len(a) // 2; return self.add(self.conj(a[:h]) + [Fraction(0)] * h, self.mul(self.conj(a[h:]) + [Fraction(0)] * h, self.cj[h.bit_length() - 1]))


class Z:
    """a field element with operators; F is the field in use"""
    F = None
    def __init__(s, v): s.v = v if isinstance(v, list) else Z.F.el((v, 0))
    def __add__(s, o): return Z(Z.F.add(s.v, Z.o(o).v))
    __radd__ = __add__
    def __neg__(s): return Z([-x for x in s.v])
    def __sub__(s, o): return s + (-Z.o(o))
    def __rsub__(s, o): return Z.o(o) - s
    def __mul__(s, o): return Z(Z.F.mul(s.v, Z.o(o).v))
    __rmul__ = __mul__
    def inv(s): return Z(Z.F.inv(s.v))
    def __truediv__(s, o): return s * Z.o(o).inv()
    def __rtruediv__(s, o): return Z.o(o) * s.inv()
    def __eq__(s, o): return s.v == Z.o(o).v
    def bar(s): return Z(Z.F.conj(s.v))
    @staticmethod
    def o(x): return x if isinstance(x, Z) else Z(x)


class Jet:
    """a + b xi + c eta + d xi eta"""
    def __init__(s, a, b=0, c=0, d=0): s.t = [Z.o(x) for x in (a, b, c, d)]
    def __add__(s, o): return Jet(*(x + y for x, y in zip(s.t, Jet.o(o).t)))
    def __mul__(s, o): (a, b, c, d), (e, f, g, h) = s.t, Jet.o(o).t; return Jet(a * e, a * f + b * e, a * g + c * e, a * h + d * e + b * g + c * f)
    def inv(s): a, b, c, d = s.t; i = a.inv(); return Jet(i, -b * i * i, -c * i * i, 2 * b * c * i * i * i - d * i * i)
    @staticmethod
    def o(x): return x if isinstance(x, Jet) else Jet(x)


def run(word, z):
    """z_{r+1} = F_{s_r}(z_r), the letters read from the left; the w_r on the way"""
    ws = []
    for s in word:
        u, v = z
        if s == "L": i = (v * v + 1).inv(); ws.append(v * v * i); z = (u * i, u * v * i)
        else: i = (u * u + 1).inv(); ws.append(i); z = (u * v * i, v * i)
    return z, ws


def two_power(x):
    """e with x = 2^e, x a rational in the field"""
    assert not any(x.v[1:]) and x.v[0] > 0; q = x.v[0]; e = 0
    while q > 1: q /= 2; e += 1
    while q < 1: q *= 2; e -= 1
    assert q == 1; return e


def moser(word, p, root_of_disc, curved):
    """(F(p) = p, tr J, det J, the ln 2 coefficient of -2i d^2 V / dxi deta, 0 or not for d^2 V / dxi d conj(eta), the exponents of 2 in |w|^2 and |1 - w|^2)"""
    z, _ = run(word, (Jet(p[0], 1, 0), Jet(p[1], 0, 1))); J = [[z[0].t[1], z[0].t[2]], [z[1].t[1], z[1].t[2]]]; tr, det = J[0][0] + J[1][1], J[0][0] * J[1][1] - J[0][1] * J[1][0]
    assert root_of_disc * root_of_disc == tr * tr - 4; lam = [(tr + root_of_disc) / 2, (tr - root_of_disc) / 2]; ep, em = ((J[0][1], x - J[0][0]) for x in lam)
    f, _ = run(word, (Jet(p[0], ep[0], em[0]), Jet(p[1], ep[1], em[1]))); D2 = (f[0].t[3], f[1].t[3]); a, b, c, d = 1 - J[0][0], -J[0][1], -J[1][0], 1 - J[1][1]; i = (a * d - b * c).inv()
    phi = ((d * D2[0] - b * D2[1]) * i, (a * D2[1] - c * D2[0]) * i) if curved else (0, 0)                                     # (1 - J)^-1 D^2 F
    _, ws = run(word, (Jet(p[0], ep[0], em[0], phi[0]), Jet(p[1], ep[1], em[1], phi[1]))); hol, mix, exps = Z(0), Z(0), []
    for w in ws:
        w0, wx, we, wxe = w.t; n0, n1 = w0 * w0.bar(), (1 - w0) * (1 - w0).bar(); x, y = two_power(n0), two_power(n1); exps.append((x, y)); A, B = Fraction(x, 2), Fraction(y, 2)    # log|w| = A ln 2, log|1 - w| = B ln 2
        hol += (A / ((1 - w0) * (1 - w0)) - B / (w0 * w0)) * wx * we + (B / w0 + A / (1 - w0)) * wxe                            # times i ln 2 / 2
        mix += (w0 - w0.bar()) / (n0 * n1) * wx * we.bar()                                                                     # times i / 4
    return z[0].t[0] == p[0] and z[1].t[0] == p[1], tr, det, hol, mix == 0, exps


# Golden: Q(sqrt -3, sqrt 21)
Z.F = Field([[Fraction(-3)], [Fraction(21), Fraction(0)]], None); Z.F.cj = [[Fraction(0), Fraction(-1)], [Fraction(0), Fraction(0), Fraction(1), Fraction(0)]]
pg = (Z(Z.F.el((Fraction(1, 2), 0), (Fraction(-1, 2), 1))), Z(1)); rg = Z(Z.F.el((1, 2)))
g_lin, g_cur = moser("RL", pg, rg, False), moser("RL", pg, rg, not CONTROL)
gold = (g_cur[0], g_cur[1] == 5, g_cur[2] == 1, g_cur[3] == 0 and g_cur[4], g_lin[3] == 0 and g_lin[4], g_lin[5])
show("D Golden RL: (fixed point, tr J = 5, det J = 1, both mixed derivatives 0 for Phi, both already 0 for the linear map, exponents of 2 in |w|^2 and |1 - w|^2):", gold, all(gold[:4]))
# Silver: Q(i, sqrt 2, sqrt 5, y), y^2 = 2 + 2 i, conj y = sqrt 2 (1 - i) y / 2
o, l = Fraction(0), Fraction(1)
Z.F = Field([[-l], [2 * l, o], [5 * l, o, o, o], [2 * l, 2 * l] + [o] * 6], None); cy = [o] * 16; cy[8 + 2] = l / 2; cy[8 + 3] = -l / 2
Z.F.cj = [[o, -l], [o, o, l, o], [o] * 4 + [l] + [o] * 3, cy]
im, s2, s5, y = (Z(Z.F.el((1, 2 ** t))) for t in range(4)); assert y * y == 2 + 2 * im and y * y.bar() == 2 * s2 and y.bar().bar() == y
z2 = s2 * (1 + im); x2 = -y * z2 * z2 * z2 / 8; ps = (x2 / z2, y / z2)
s_lin, s_cur = moser("RRLL", ps, 8 * s5, False), moser("RRLL", ps, 8 * s5, not CONTROL)
half_i = im / 2; silver = (s_cur[0], s_cur[1] == 18, s_cur[2] == 1, s_lin[3] * half_i == 276 - 52 * im, s_lin[4], s_cur[3] == 0 and s_cur[4])
show("D Silver RRLL: (fixed point, tr J = 18, det J = 1, d^2 V / dxi deta = ln 2 (276 - 52 i) for the linear map, d^2 V / dxi d conj(eta) already 0 for it, both 0 for Phi):", silver, all(silver))
sys.exit((1 if not rest else 0) if CONTROL else 0)
