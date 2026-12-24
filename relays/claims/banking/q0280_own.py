#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0280 (refiles Q0275; Q0186 cut to k = 3 .. 9): an own recomputation from the claim card's definitions, sharing nothing with the producer's code. Derivation only: no value is compared with a
measured one. Every decision is exact.
  A  the certificate as the card prints it: its length and hash; its grammar read as the card states it; the 40 elements as maps on the two discs (this seat's Q0270 code: a map mod 3^M is its values at the points i + j <= M); after the
     63 updates each element is trivial mod 3^(k - 1) and its vector, in falling factorials, is the printed one; the number of compositions
  B  the upper bound: 96 Schreier words, 160 conjugates, 40 cubes and 780 commutators sift to 1 through these 40 elements and nothing else; cubing ranks; L_4 as translations; |G_9|
  C  the same elements as permutations of the 52488 points of O_729, with no chart: ranks on the fibres for k = 3 .. 6, the identity for the 26 of k = 7 .. 9
    python3 relays/claims/banking/q0280_own.py             the decisive run
    python3 relays/claims/banking/q0280_own.py --control   the failing control: one step of one recipe dropped (p2 in g3)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import hashlib
import re
import sys
from collections import deque
import numpy as np

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good=True):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    ok &= bool(good)


CERT = (
    "COSETS=e,L,R,l,r,LL,RL,rL,LR,RR,lR,Rl,rl,Lr,lr,RLL,rLL,LRL,RRL,lRL,LrL,lrL,LRR,RRLL|"
    "GENS=g0=nu3l;g1=nu4r;g2=u7r:p0,m1;g3=nu12l:p0,m1,p2;g4=u12r:p0,p2;g5=u14l:p1,m2,p3,p4;g6=u14r:p2,p5;g7=nu15L:m1,p2,p3,m5,p6;g8=u16l:m0,p1,p5,m6,m7;g9=u16r:p1,p2,p3,p4,m7;g10=nu17R:m2,m5,p6;g11=nu22L:m2,m3,p5,m6,m7,p10;g12=nu2"
    "3L:m1,m2,m7,p9,m8;g13=cb0;g14=ncjR0:p0,m1,p9;g15=cb1;g16=ncm1_0:p2,p3,m4,p5,m6,p7,m9,m8,p14;g17=ncb2:m5,m6,m7,m9,p8,m14;g18=cjL2:p2,m3,m4,p5,m10,m11;g19=ncjl2:p2,p3,p4,m5,p6,m9,p8,m10,m18;g20=cjr2:p2,m3,p6,p14,m11,m18;g21=ncm"
    "2_0:m3,p4,m5,m6,m8,m12,m14,m11,p20;g22=cm2_1:p3,p4,m7,p9,p8,m12,m16,p17,p11,m18,m20,m21;g23=ncb3:m4,p5,m6,p8,m12,m14,m16,p17,p10,m11,p18,p20,m21,m22;g24=cjL3:p3,p4,m6,p9,m8,p12,p16,p17,p10,m11,p20,p19;g25=ncjR3:p3,m4,p5,m9,m8"
    ",p12,m16,p17,p11,p20,p21,p23,m19,p24;g26=cjl3:p3,p5,m7,p9,m8,p14,p16,m17,m11,m20,m21,p23,m19,p24,p25;g27=ncjr3:p3,m6,p7,m9,p8,m12,m14,m10,p20;g28=ncm3_0:m6,p7,m9,p8,p12,m17,m10,m11,p18,p20,p22,p19,p24,p25,m27;g29=ncm3_1:p4,m5"
    ",m6,p7,m8,m14,p16,p17,m11,p18,m20,m21,p23,p24,m26;g30=ncm3_2:m10,p11,p18,m19,p25;g31=ncb4:m8,p12,p14,m16,p17,p11,p18,p20,p21,p19,p24,m27,m28;g32=ncjL4:m4,m7,m9,m8,m12,m14,p16,m17,m10,p20,m21,m19,p25,m28,m29,m30;g33=cb13;g34=c"
    "b15:m3,p33,p9;g35=cb33:m6,p9;g36=cb34;g37=cb35;g38=cb36:m21,m23,p19,m24,m25,m26,m29,m30,p31;g39=ncb37:m21,p19,p24,p25,p26,p27,m28,m29,m30,p31,m32|"
    "RREF=g3m33,g2m33,g4m35,g5p35,g34m35,g7p35,g9p35,g4p9,g6m9,g7p9,g5m7,g4p34,g5p34,g4m5,g16p37,g8m37,g36m37,g14m37,g12p37,g17p37,g8p17,g12p17,g8m12,g8m14,g8p36,g10p21,g11p21,g18m21,g11p22,g10p18,g11p18,g10m20,g11p23,g25p39,g19m3"
    "9,g29m39,g26p39,g32m39,g27m39,g30m39,g28p39,g19m31,g29p31,g26p31,g28m31,g19m28,g24p28,g26m28,g27m28,g25p30,g19p30,g24m30,g26m30,g27p30,g19p27,g26p27,g19p32,g26p32,g25m26,g19p26,g24m26,g24p38,g19p29|"
    "LAYERS=k3[g1@0v1+6v2,g0@3v1+9v2];k4[g15@0v1+12v2,g13@6v1+18v2];k5[g3@0v1+20v2,g2@1v1+2v2+11v1+12v2+20v2+21v1+22v2+30v1+31v1+32v2,g33@10v1+30v2];k6[g4@0v1,g5@1v1+17v1+32v2+46v1+47v1,g34@2v1+16v2+17v2+32v2+46v1+47v1,g6@15v1,g7@"
    "30v1,g9@31v1+32v2+46v1+47v2,g35@45v1];k7[g16@0v1,g8@1v1+23v1+44v2+64v1+65v1,g36@2v1+22v2+23v2+44v2+64v1+65v1,g14@21v1,g12@42v1,g17@43v1+44v2+64v1+65v2,g37@63v1];k8[g10@0v1,g11@1v1+30v1+58v2+85v1+86v1,g23@2v1+29v2+30v2+58v2+85"
    "v1+86v1,g20@28v1,g18@56v1,g22@57v1+58v2+85v1+86v2,g21@84v1];k9[g25@0v1,g19@1v1,g29@2v1+37v2,g24@4v1+37v1+39v1+76v2+109v2+111v2,g38@5v1+37v1+40v1+77v2+109v2+112v2,g26@36v1,g32@38v1,g27@72v1,g30@73v1,g28@74v1+109v2,g31@108v1,g3"
    "9@110v1]")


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


# ---------------- A: the certificate, replayed
part = dict(x.split("=", 1) for x in CERT.split("|")); letters = "LRlr"; ops = 0
COSETS = part["COSETS"].split(","); K = 9; S = Discs(K - 2); gen = {s: S.move(f) for s, f in MOVES.items()}
UP = {**ACT, **{s.lower(): tuple(ACT[s].index(i) for i in range(8)) for s in "LR"}}                                     # the letters on the 8 residues mod 3


def on8(w):
    g = tuple(range(8))
    for s in reversed(w): g = tuple(UP[s][x] for x in g)
    return g


WORDS = ["" if u == "e" else u for u in COSETS]; at = {on8(w): c for c, w in enumerate(WORDS)}
cosets_ok = len(WORDS) == 24 and len(at) == 24                                                                             # the 24 words reach the 24 elements of G_2


class Rep:
    """the group in which the certificate is replayed: elements with their inverses, composition g after h"""
    def __init__(self, move, after, one): self.move, self.after, self.one, self.count = move, after, one, 0
    def mul(self, a, b): self.count += 1; return self.after(a[0], b[0]), self.after(b[1], a[1])
    def inv(self, a): return a[1], a[0]
    def letter(self, s): return self.move[s], self.move[s.swapcase()]
    def word(self, w):
        g = (self.one, self.one)                                                                                          # a word is built up from the identity
        for s in reversed(w): g = self.mul(self.letter(s), g)
        return g


def replay(G):
    """GENS and then RREF, as the card states the grammar; returns the 40 elements"""
    U = [G.word(w) for w in WORDS]; g = []
    for k, item in enumerate(re.findall(r"g(\d+)=([^;]+)", part["GENS"])):
        assert int(item[0]) == k; body = item[1]; flip = body[0] == "n"; body = body[1:] if flip else body; seed, _, steps = body.partition(":")
        if seed[0] == "u":
            c, s = int(seed[1:-1]), seed[-1]; cur = G.mul(G.inv(U[at[on8(s + WORDS[c])]]), G.mul(G.letter(s), U[c]))
        elif seed[:2] == "cb": x = g[int(seed[2:])]; cur = G.mul(x, G.mul(x, x))
        elif seed[:2] == "cj": x = g[int(seed[3:])]; s = G.letter(seed[2]); cur = G.mul(s, G.mul(x, G.inv(s)))
        else: a, b = (g[int(t)] for t in seed[2:].split("_")); cur = G.mul(a, G.mul(b, G.mul(G.inv(a), G.inv(b))))
        for st in filter(None, steps.split(",")):
            if CONTROL and k == 3 and st == "p2": continue
            x = g[int(st[1:])]; cur = G.mul(x if st[0] == "p" else G.inv(x), cur)
        g.append(G.inv(cur) if flip else cur)
    ups = re.findall(r"g(\d+)([pm])(\d+)", part["RREF"])
    for a, s, b in ups: x = g[int(b)]; g[int(a)] = G.mul(x if s == "p" else G.inv(x), g[int(a)])
    return g, len(ups)


D2 = Rep(gen, S.mul, S.one); E, nup = replay(D2)
LAY = {int(k): [(int(g), {int(c): int(v) for c, v in re.findall(r"(\d+)v(\d)", vec)}) for g, vec in re.findall(r"g(\d+)@([^,\]]+)", body)] for k, body in re.findall(r"k(\d+)\[([^\]]*)\]", part["LAYERS"])}
val3 = lambda i: sum(i // 3 ** t for t in range(1, 6))
unit = []                                                                                                                # i! j! without its threes, mod 3
for i, j in zip(S.I, S.J):
    u = 1
    for n in list(range(1, i + 1)) + list(range(1, j + 1)):
        while n % 3 == 0: n //= 3
        u = u * n % 3
    unit.append(u)
at_ij = {(int(i), int(j)): t for t, (i, j) in enumerate(zip(S.I, S.J))}


def vector(g, k):
    """the card's F_3 vector of an element of L_k, or None if it is not trivial mod 3^(k - 1): components (1,1), (2,1), (1,2), (2,2) as (coordinate, sheet), pairs by degree d and then i = 0 .. d"""
    m, q = k - 2, 3 ** (k - 3); dp, v = g; d = (v - S.grid) % S.mod
    if dp != (0, 1) or (d % q).any(): return None
    N = S.newton(d); out = {}; col = 0
    for sheet in (0, 1):
        for co in (0, 1):
            for dd in range(m + 1):
                for i in range(dd + 1):
                    if m - val3(i) - val3(dd - i) <= 0: continue
                    t = at_ij[(i, dd - i)]; x = int(N[sheet, t, co]) // q % 3 * unit[t] % 3
                    if x: out[col] = x
                    col += 1
    return out


match = {k: sum(vector(E[g][0], k) == vec for g, vec in L) for k, L in LAY.items()}; dims = {k: len(L) for k, L in LAY.items()}; used = sorted(g for L in LAY.values() for g, _ in L)
rref = all(v[min(v)] == 1 and all(min(v) not in w for h, w in L if h != g) for L in LAY.values() for g, v in L)
size, sha = len(CERT.encode()), hashlib.sha256(CERT.encode()).hexdigest()[:16]
show("A the certificate: (characters without white space, SHA-256, the 24 words reach G_2, 40 recipes, 63 updates, compositions); per layer: how many of the printed vectors the replayed elements have, of how many; the vectors are in reduced echelon form:",
     ((size, sha, cosets_ok, len(E), nup, D2.count), {k: (match[k], dims[k]) for k in LAY}, rref),
     (size, sha) == (2461, "c0a5b8b05c44cab7") and cosets_ok and len(E) == 40 and nup == 63 and D2.count == 456 and match == dims and rref and used == list(range(40)))

# ---------------- B: the upper bound, sifting by these 40 elements only
basis = {}
for k, L in LAY.items():
    basis[k] = []
    for g, vec in L:
        v, iv = E[g][0][1], E[g][1][1]; X = ((v - S.grid) % S.mod // 3 ** (k - 3) % 3).ravel(); basis[k].append(dict(N=S.newton(v), iN=S.newton(iv), X=X))
    A = np.array([e["X"] for e in basis[k]]); T = np.concatenate([A, np.eye(len(A), dtype=np.int64)], 1); r = 0; piv = []          # which combination kills a given vector
    for c in range(A.shape[1]):
        p = np.nonzero(T[r:, c])[0]
        if len(p) == 0: continue
        T[[r, p[0] + r]] = T[[p[0] + r, r]]; T[r] = T[r] * T[r, c] % 3
        for q in range(len(T)):
            if q != r: T[q] = (T[q] - T[q, c] * T[r]) % 3
        piv.append(c); r += 1
        if r == len(T): break
    basis[k] = (basis[k], piv, T[:, A.shape[1]:], r)


def sift(v):
    """True if v is a product of the 40 elements in layer order"""
    for k, (es, piv, M, r) in basis.items():
        d = (v - S.grid) % S.mod; q = 3 ** (k - 3)
        if not d.any(): return True
        if (d % q).any(): return False
        c = (d // q % 3).ravel()[piv] @ M[:len(piv)] % 3
        for e, n in zip(es, c):
            for _ in range(n): v = S.ap(e["iN"], v)
    return not ((v - S.grid) % S.mod).any()



def run(*Ns):
    v = S.grid
    for N in reversed(Ns): v = S.ap(N, v)
    return v


flat = [e for k in basis for e in basis[k][0]]; tests = {"Schreier words": [], "conjugates": [], "cubes": [], "commutators": []}
for c, w in enumerate(WORDS):
    u = D2.word(w)
    for s in letters: t = D2.mul(D2.inv(D2.word(WORDS[at[on8(s + w)]])), D2.mul(D2.letter(s), u)); assert t[0][0] == (0, 1); tests["Schreier words"].append(t[0][1])
for g in E:
    for s in letters: tests["conjugates"].append(D2.mul(D2.letter(s), D2.mul(g, D2.letter(s.swapcase())))[0][1])
tests["cubes"] = [run(e["N"], e["N"], e["N"]) for e in flat]; tests["commutators"] = [run(a["N"], b["N"], a["iN"], b["iN"]) for i, a in enumerate(flat) for b in flat[:i]]
left = {k: (len(v), sum(not sift(x) for x in v)) for k, v in tests.items()}
cub = {}
for k in range(3, 9):
    X = []
    for e in basis[k][0]: X.append((run(e["N"], e["N"], e["N"]) - S.grid) % S.mod)
    cub[k] = rank3(np.array([(d // 3 ** (k - 2) % 3).ravel() for d in X])) if not any((d % 3 ** (k - 2)).any() for d in X) else None
trans = all(len(set(map(tuple, (e["X"].reshape(2, S.n, 2)[t]).tolist()))) == 1 for e in basis[4][0] for t in (0, 1)); order = 24 * 3 ** len(E)
show("B (number, how many do not sift to 1) of the Schreier words, conjugates, cubes and commutators; d_3 .. d_9; ranks of cubing L_k -> L_{k+1}, k = 3 .. 8; L_4 is translations on each disc; |G_9| = 24 * 3^40:",
     (left, list(dims.values()), list(cub.values()), trans, order),
     left == {"Schreier words": (96, 0), "conjugates": (160, 0), "cubes": (40, 0), "commutators": (780, 0)} and list(dims.values()) == [2, 2, 3, 7, 7, 7, 12] and list(cub.values()) == [2, 2, 3, 7, 7, 7] and trans and order == 291783971017366291224)

# ---------------- C: on the points of O_729 themselves
f = {"L": lambda v, n: (v[0], v[2], (v[0] * v[2] - v[1]) % n), "R": lambda v, n: (v[2], v[1], (v[1] * v[2] - v[0]) % n), "l": lambda v, n: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), "r": lambda v, n: ((v[0] * v[1] - v[2]) % n, v[1], v[0])}
P = [(3, 3, 3)]; ix = {P[0]: 0}
for v in P:
    for s in "LR":
        u = f[s](v, 729)
        if u not in ix: ix[u] = len(P); P.append(u)
perm = {s: np.array([ix[f[s](v, 729)] for v in P]) for s in letters}; PG = Rep(perm, lambda a, b: a[b], np.arange(len(P))); EP, _ = replay(PG); pts = np.array(P); ranks = {}
for k in range(3, 7):
    d = [(pts[EP[g][0]] - pts) % 3 ** k for g, _ in LAY[k]]; trivial = all(not (x % 3 ** (k - 1)).any() for x in d); ranks[k] = rank3(np.array([(x // 3 ** (k - 1)).ravel() for x in d])) if trivial else None
idn = sum(np.array_equal(EP[g][0], np.arange(len(P))) for k in (7, 8, 9) for g, _ in LAY[k])
show("C on the %d points of O_729, as permutations: ranks of the layers k = 3 .. 6 on the fibres; how many of the elements of k = 7 .. 9 are the identity:" % len(P), (list(ranks.values()), idn), len(P) == 52488 and list(ranks.values()) == [2, 2, 3, 7] and idn == 26)
sys.exit((1 if not ok else 0) if CONTROL else 0)
