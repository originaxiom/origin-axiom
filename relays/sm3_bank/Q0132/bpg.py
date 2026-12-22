"""2T, 2O, 2I as multiplication tables; surjections from a presentation counted modulo Aut (sm3, for cards Q0132 and Q0190)"""
import itertools, math
import numpy as np


def close(gens, mul, one, key):
    els, front = {key(one): one}, [one]
    while front:
        new = []
        for x in front:
            for g in gens:
                y = mul(x, g)
                if key(y) not in els:
                    els[key(y)] = y
                    new.append(y)
        front = new
    return list(els.values()), key


def table(els, mul, key):
    ix = {key(e): i for i, e in enumerate(els)}
    n = len(els)
    T = np.array([[ix[key(mul(a, b))] for b in els] for a in els], dtype=np.int64)
    e = next(i for i in range(n) if all(T[i, j] == j for j in range(n)))
    inv = np.array([int(np.where(T[i] == e)[0][0]) for i in range(n)])
    return T, inv, e


def sl2(p):
    mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % p for j in range(2)) for i in range(2))
    els = [((a, b), (c, d)) for a in range(p) for b in range(p) for c in range(p) for d in range(p) if (a * d - b * c) % p == 1]
    return table(els, mul, lambda A: A)


def two_O():
    r = 1 / math.sqrt(2)
    def qmul(p, q):
        a1, b1, c1, d1 = p
        a2, b2, c2, d2 = q
        return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
                a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)
    key = lambda q: tuple(round(x * 1e9) for x in q)
    els, _ = close([(0, r, r, 0), (0.5, 0.5, 0.5, 0.5)], qmul, (1, 0, 0, 0), key)
    return table(els, qmul, key)


class Group:
    def __init__(self, T, inv, e):
        self.T, self.inv, self.e, self.n = T, inv, e, len(T)
        self.subs = self.maximal()
        self.aut = self.automorphisms()

    def gen(self, xs):
        S, front = {self.e}, [self.e]
        while front:
            new = []
            for a in front:
                for x in xs:
                    b = int(self.T[a, x])
                    if b not in S:
                        S.add(b)
                        new.append(b)
            front = new
        return frozenset(S)

    def maximal(self):
        subs = {self.gen([x, y]) for x in range(self.n) for y in range(x, self.n)}
        proper = [S for S in subs if len(S) < self.n]
        mx = [S for S in proper if not any(S < R for R in proper)]
        return [np.array([i in S for i in range(self.n)]) for S in mx]

    def order(self, x):
        k, y = 1, x
        while y != self.e:
            y, k = int(self.T[y, x]), k + 1
        return k

    def automorphisms(self):
        # a 2-generating pair (g, h); an automorphism is a pair (g', h') with the same orders of all words, checked by
        # extending to a map and testing the homomorphism property
        g, h = next((x, y) for x in range(self.n) for y in range(self.n) if len(self.gen([x, y])) == self.n)
        word = {self.e: ()}
        front = [self.e]
        while front:
            new = []
            for a in front:
                for s, x in ((0, g), (1, h)):
                    b = int(self.T[a, x])
                    if b not in word:
                        word[b] = word[a] + (s,)
                        new.append(b)
            front = new
        auts = []
        for g2 in range(self.n):
            for h2 in range(self.n):
                f = {}
                for a, w in word.items():
                    y = self.e
                    for s in w:
                        y = int(self.T[y, (g2, h2)[s]])
                    f[a] = y
                if len(set(f.values())) == self.n and all(f[int(self.T[a, b])] == self.T[f[a], f[b]] for a in range(self.n) for b in range(self.n)):
                    auts.append(np.array([f[a] for a in range(self.n)]))
        return auts

    def orbits(self):
        seen, reps = set(), []
        for x in range(self.n):
            if x not in seen:
                orb = {int(a[x]) for a in self.aut}
                seen |= orb
                reps.append((x, len(orb)))
        return reps

    def surjections(self, gens, rels):
        """number of surjections from <gens | rels> onto the group (the first generator over Aut-orbit representatives,
        weighted by orbit size)"""
        k = len(gens)
        gi = {g: i for i, g in enumerate(gens)}
        total = 0
        for r, size in self.orbits():
            rest = np.array(list(itertools.product(range(self.n), repeat=k - 1)), dtype=np.int64).reshape(-1, k - 1)
            X = np.concatenate([np.full((len(rest), 1), r, dtype=np.int64), rest], axis=1)
            ok = np.ones(len(X), dtype=bool)
            for rel in rels:
                y = np.full(len(X), self.e, dtype=np.int64)
                for ch in rel:
                    x = X[:, gi[ch.lower()]]
                    if ch.isupper():
                        x = self.inv[x]
                    y = self.T[y, x]
                ok &= y == self.e
            X = X[ok]
            surj = np.ones(len(X), dtype=bool)
            for M in self.subs:
                surj &= ~np.all(M[X], axis=1)
            total += size * int(surj.sum())
        return total
