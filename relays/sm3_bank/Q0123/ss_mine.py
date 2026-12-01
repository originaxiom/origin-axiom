"""sm3's random Schreier-Sims with Schreier vectors (numpy permutations, p[x] the image of x); the order it returns is
the order of a subgroup of the group, equal to it unless all of the final run of random sifts were unlucky."""
import numpy as np


class StabChain:
    def __init__(self, gens, seed=0):
        self.n = len(gens[0])
        self.id = np.arange(self.n)
        self.gens = [g.copy() for g in gens]
        self.base = []
        self.sg = []          # strong generators per level (lists of indices into self.S)
        self.S = []           # all strong generators and their inverses
        self.Si = []
        self.orb = []         # per level: (sv: generator index or -1, -2 at the base point)
        self.rng = np.random.default_rng(seed)
        self.pr = [g.copy() for g in gens] * max(1, 11 // len(gens) + 1)
        self.acc = self.id.copy()
        for _ in range(60):
            self.rand()

    def rand(self):
        """product replacement with an accumulator"""
        i, j = self.rng.choice(len(self.pr), 2, replace=False)
        if self.rng.random() < 0.5:
            self.pr[i] = self.pr[i][self.pr[j]]
        else:
            self.pr[i] = self.pr[j][self.pr[i]]
        self.acc = self.acc[self.pr[i]]
        return self.acc.copy()

    def add_gen(self, g):
        self.S.append(g)
        self.Si.append(np.argsort(g))
        return len(self.S) - 1

    def orbit(self, lvl):
        b = self.base[lvl]
        sv = np.full(self.n, -1, dtype=np.int64)
        sv[b] = -2
        front = np.array([b])
        while front.size:
            new = []
            for gi in self.sg[lvl]:
                img = self.S[gi][front]
                m = sv[img] == -1
                sv[img[m]] = gi
                new.append(img[m])
            front = np.unique(np.concatenate(new)) if new else np.array([], dtype=np.int64)
        self.orb[lvl] = sv

    def sift(self, g):
        for lvl, b in enumerate(self.base):
            beta = g[b]
            sv = self.orb[lvl]
            if sv[beta] == -1:
                return g, lvl
            while sv[beta] != -2:
                gi = sv[beta]
                g = self.Si[gi][g]
                beta = self.Si[gi][beta]
        return g, len(self.base)

    def run(self, quiet=40):
        streak = 0
        while streak < quiet:
            h, lvl = self.sift(self.rand())
            if np.array_equal(h, self.id):
                streak += 1
                continue
            streak = 0
            if lvl == len(self.base):
                moved = int(np.nonzero(h != self.id)[0][0])
                self.base.append(moved)
                self.sg.append([])
                self.orb.append(None)
            gi = self.add_gen(h)
            for l in range(lvl + 1):
                self.sg[l].append(gi)
                self.orb[l] = None
            for l in range(lvl + 1):
                self.orbit(l)
        return self.order()

    def order(self):
        o = 1
        for sv in self.orb:
            o *= int(np.sum(sv != -1))
        return o
