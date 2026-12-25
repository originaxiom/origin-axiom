"""sm3, Q0280: the card's certificate, read from its printed text (slp.txt), and its replay over any representation"""
import hashlib
import pathlib
import re


def text():
    return (pathlib.Path(__file__).parent / "slp.txt").read_text()


def parse():
    raw = "".join(text().split())
    part = dict(p.split("=", 1) for p in raw.split("|"))
    gens = []
    for s in part["GENS"].strip(";").split(";"):
        g, rec = s.split("=", 1)
        assert g == "g%d" % len(gens)
        seed, _, steps = rec.partition(":")
        neg = seed.startswith("n")
        gens.append((neg, seed[1:] if neg else seed, [(x[0], int(x[1:])) for x in steps.split(",")] if steps else []))
    rref = [re.fullmatch(r"g(\d+)([pm])(\d+)", s).groups() for s in part["RREF"].split(",")]
    lay = {}
    for s in part["LAYERS"].strip(";").split(";"):
        k, body = re.fullmatch(r"k(\d)\[(.*)\]", s).groups()
        lay[int(k)] = rows(body)
    return {"cosets": part["COSETS"].split(","), "gens": gens, "rref": [(int(a), s, int(b)) for a, s, b in rref],
            "layers": lay, "length": len(raw), "sha": hashlib.sha256(raw.encode()).hexdigest()[:16]}


def rows(body):
    out = []
    for x in body.split(","):
        g, v = x.split("@")
        out.append((int(g[1:]), [tuple(map(int, t.split("v"))) for t in v.split("+")]))
    return out


class Replay:
    """pairs (g, g^-1) over a representation with one, gen, mul, key; every product of two pairs is counted once"""

    def __init__(self, rep, cert, nxt):
        self.rep, self.n = rep, 0
        gen = {w: (rep.gen[w], rep.gen[{"L": "l", "l": "L", "R": "r", "r": "R"}[w]]) for w in "LRlr"}
        self.gen = gen
        self.u = []
        for c in cert["cosets"]:
            cur = None
            for w in reversed("" if c == "e" else c):
                cur = gen[w] if cur is None else self.o(gen[w], cur)
            self.u.append(cur or (rep.one, rep.one))
        self.next = nxt
        self.g = []
        for neg, seed, steps in cert["gens"]:
            cur = self.seed(seed)
            for s, r in steps:
                cur = self.o(self.g[r] if s == "p" else self.g[r][::-1], cur)
            self.g.append(cur[::-1] if neg else cur)
        for a, s, b in cert["rref"]:
            self.g[a] = self.o(self.g[b] if s == "p" else self.g[b][::-1], self.g[a])
        self.count = self.n

    def o(self, a, b):
        self.n += 1
        return (self.rep.mul(a[0], b[0]), self.rep.mul(b[1], a[1]))

    def schreier(self, w, a):
        return self.o(self.u[self.next[w, a]][::-1], self.o(self.gen[w], self.u[a]))

    def cube(self, x):
        return self.o(x, self.o(x, x))

    def conj(self, w, x):
        return self.o(self.gen[w], self.o(x, self.gen[w][::-1]))

    def comm(self, x, y):
        return self.o(self.o(x, y), self.o(x[::-1], y[::-1]))

    def seed(self, s):
        if s.startswith("cb"):
            return self.cube(self.g[int(s[2:])])
        if s.startswith("cj"):
            return self.conj(s[2], self.g[int(s[3:])])
        if s.startswith("cm"):
            i, j = map(int, s[2:].split("_"))
            return self.comm(self.g[i], self.g[j])
        return self.schreier(s[-1], int(s[1:-1]))
