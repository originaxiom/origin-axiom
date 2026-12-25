"""sm3 (fam1-v1-unset-06): banking recomputation for Q0280 (standard library, numpy; nothing of the producer's).

tower.py keeps group elements by their values at integer nodes of the card's section, slp.py reads the certificate as
printed on the card (slp.txt). Plain run: exit 0. --control drops the generator g39 from the sift: one word is left over
and the run exits 1.
"""
import sys
import numpy as np
from tower import Section, MOVES, OPP, down
from slp import parse, Replay

DIMS = {3: 2, 4: 2, 5: 3, 6: 7, 7: 7, 8: 7, 9: 12}


def orbit(N, move=None):
    move = move or MOVES
    ix, pts = {(3, 3, 3): 0}, [(3, 3, 3)]
    for p in pts:
        for w in "LRlr":
            q = tuple(c % N for c in move[w](*p, N))
            if q not in ix:
                ix[q] = len(pts)
                pts.append(q)
    return pts, ix


class Points:
    """the group on every point of O_N; no chart"""

    def __init__(self, N):
        pts, ix = orbit(N)
        self.X = np.array(pts)
        self.one = np.arange(len(pts))
        self.gen = {w: np.array([ix[tuple(MOVES[w](*p, N))] for p in pts]) for w in "LRlr"}

    def mul(self, g, h):
        return g[h]


def word(rep, w):
    g = rep.one
    for c in reversed("" if w == "e" else w):
        g = rep.mul(rep.gen[c], g)
    return g


def rank3(M):
    M, r = np.array(M) % 3, 0
    for c in range(M.shape[1]):
        p = next((i for i in range(r, len(M)) if M[i, c]), None)
        if p is None:
            continue
        M[[r, p]] = M[[p, r]]
        M[r] = M[r] * M[r, c] % 3
        for i in range(len(M)):
            if i != r and M[i, c]:
                M[i] = (M[i] - M[i, c] * M[r]) % 3
        r += 1
    return r


class Sift:
    def __init__(self, S, T, rp, layers, drop=None):
        self.S, self.T, self.rp = S, T, rp
        self.rows = {k: [(g, v) for g, v in layers[k] if g != drop] for k in layers}

    def level(self, g):
        for k in range(3, 10):
            if not self.S[k].isone(down(g, self.S[9], self.S[k])):
                return k
        return 10

    def run(self, x):
        """the pair x reduced by the basis; None if the identity is reached, else the level where it stops"""
        for k in range(3, 10):
            low = down(x[0], self.S[9], self.S[k])
            if self.S[k].isone(low):
                continue
            v = self.S[k].coordinates(low)
            if v is None:
                return k
            for g, e in self.rows[k]:
                c = int(v[e[0][0]])
                b = self.rp.g[g]
                for _ in range(c):
                    x = self.rp.o(b[::-1], x)
            if not self.S[k].isone(down(x[0], self.S[9], self.S[k])):
                return k
        return None


def main(control):
    ok = True

    def say(name, good, text):
        nonlocal ok
        ok &= bool(good)
        print("DECISIVE: %s: %s: %s" % (name, text, bool(good)))

    cert = parse()
    nb = sum(len(v) for v in cert["layers"].values())
    say("certificate", (cert["length"], cert["sha"], len(cert["cosets"]), len(cert["gens"]), len(cert["rref"]), nb)
        == (2461, "c0a5b8b05c44cab7", 24, 40, 63, 40), "%d characters, hash %s, %d cosets, %d recipes, %d row steps, %d vectors"
        % (cert["length"], cert["sha"], len(cert["cosets"]), len(cert["gens"]), len(cert["rref"]), nb))
    nine = Points(9)
    at = {word(nine, c).tobytes(): a for a, c in enumerate(cert["cosets"])}
    nxt = {(w, a): at[nine.mul(nine.gen[w], word(nine, c)).tobytes()] for a, c in enumerate(cert["cosets"]) for w in "LRlr"}
    say("G_2", len(nine.one) == 8 and len(at) == 24, "%d points, %d elements, closed under the moves" % (len(nine.one), len(at)))

    S = {k: Section(k) for k in range(3, 10)}
    rp = Replay(S[9], cert, nxt)
    print("compositions of pairs in the replay, coset words, recipes and row steps:", rp.count)
    good = {"triv": 0, "vec": 0, "cube": 0}
    for k, rs in cert["layers"].items():
        for g, v in rs:
            x = rp.g[g][0]
            good["triv"] += k == 3 and x[0].tobytes() == S[9].sh.tobytes() or k > 3 and S[k - 1].isone(down(x, S[9], S[k - 1]))
            c = S[k].coordinates(down(x, S[9], S[k]))
            want = np.zeros(len(S[k].col), dtype=int)
            for a, b in v:
                want[a] = b
            good["vec"] += c is not None and np.array_equal(c, want)
            good["cube"] += S[k].isone(down(rp.cube(rp.g[g])[0], S[9], S[k]))
    inv = all(S[9].isone(S[9].mul(*x)) for x in rp.g)
    say("layers", inv and set(good.values()) == {40}, "of 40 elements trivial one level down, with the vector printed, "
        "with trivial cube at their level: %s" % list(good.values()))
    dims = {k: rank3([S[k].coordinates(down(rp.g[g][0], S[9], S[k])) for g, _ in rs]) for k, rs in cert["layers"].items()}
    say("ranks", dims == DIMS, "k = 3..9 %s, |G_9| = %d" % (list(dims.values()), 24 * 3 ** sum(dims.values())))
    cub = [rank3([S[k + 1].coordinates(down(rp.cube(rp.g[g])[0], S[9], S[k + 1])) for g, _ in cert["layers"][k]])
           for k in range(3, 9)]
    say("cubing", cub == [2, 2, 3, 7, 7, 7], "ranks for k = 3..8 %s" % cub)

    sf = Sift(S, None, rp, cert["layers"], drop=39 if control else None)
    G = rp.g
    fam = {"Schreier words": [(w + str(a), rp.schreier(w, a)) for a in range(24) for w in "LRlr"],
           "conjugates": [(w + str(i), rp.conj(w, x)) for i, x in enumerate(G) for w in "LRlr"],
           "cubes": [("cube of g%d" % i, rp.cube(x)) for i, x in enumerate(G)],
           "commutators": [("g%d, g%d" % (i, j), rp.comm(G[i], G[j])) for i in range(40) for j in range(i)]}
    left = {n: [a for a, x in f if sf.run(x) is not None] for n, f in fam.items()}
    say("upper bound", not any(left.values()), "%s; left over %s" % ({n: len(f) for n, f in fam.items()}, left))
    if control:
        return ok

    P = Points(729)
    rq = Replay(P, cert, nxt)
    X = P.X // 3
    vecs, bad = {}, 0
    for k in range(3, 7):
        vecs[k] = []
        for g, _ in cert["layers"][k]:
            d = (X[rq.g[g][0]] - X) % 243
            red = d % 3 ** (k - 2)
            bad += red.any() or not np.array_equal(rq.cube(rq.g[g])[0] if k == 6 else P.one, P.one)
            vecs[k].append((d // 3 ** (k - 2) % 3).ravel())
    pr = []
    for k in vecs:                                             # a rank over 157,464 columns, on the distinct ones
        pr.append(rank3(np.unique(np.array(vecs[k]), axis=1)))
    idn = [np.array_equal(rq.g[g][0], P.one) for k in (7, 8, 9) for g, _ in cert["layers"][k]]
    say("points mod 729", len(P.one) == 52488 and not bad and pr == [2, 2, 3, 7] and sum(idn) == 26 == len(idn),
        "%d points, ranks for k = 3..6 %s, %d of the other %d are the identity" % (len(P.one), pr, sum(idn), len(idn)))

    four = [(w, pure) for w in "L" for pure in [all(
        all(((x[c] - S[4].one[c]) % 9).reshape(2, S[4].n)[e].ptp() == 0 if hasattr(np.ndarray, "ptp") else
            len(set(((x[c] - S[4].one[c]) % 9).reshape(2, S[4].n)[e].tolist())) == 1 for c in (1, 2) for e in (0, 1))
        for x in [down(rp.g[g][0], S[9], S[4]) for g, _ in cert["layers"][4]])]]
    say("L_4", four[0][1], "translations of (t1, t2) on each sheet")
    val = True                                                  # falling coefficients c_ij of degree d: 3^(d-1) | c_ij
    for w in "LRlr":
        for c in (1, 2):
            D = (S[9].gen[w][c].reshape(2, S[9].n) @ S[9].D.T) % S[9].q
            for e in (0, 1):
                for a, (i, j) in enumerate(S[9].nodes):
                    val &= i + j == 0 or D[e, a] % 3 ** (i + j - 1) == 0
    print("differences of degree d of the four moves divisible by 3^(d-1):", val)

    signs = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    pts, ix = orbit(729)
    sg = lambda v, p: tuple(a * b % 729 for a, b in zip(v, p))
    free = all(sg(v, p) != p and sg(v, p) in ix for v in signs[1:] for p in orbit(9)[0] for p in [p]) if False else \
        all(tuple(a * b % 9 for a, b in zip(v, p)) != p for v in signs[1:] for p in orbit(9)[0])
    keeps = all(sg(v, p) in ix for v in signs for p in pts)
    com = {w: [all(MOVES[w](*sg(v, p), 729) == sg(v, MOVES[w](*p, 729)) for p in pts) for v in signs[1:]] for w in "LR"}
    nor = all(any(all(MOVES[w](*sg(v, p), 729) == sg(u, MOVES[w](*p, 729)) for p in pts) for u in signs) for v in signs for w in "LR")
    print("DECISIVE: V_4: maps O_729 to itself %s, acts freely on O_9 %s; its three elements commute with L %s, with R %s; "
          "L and R normalise it %s" % (keeps, free, com["L"], com["R"], nor))
    ok &= keeps and free and nor

    d0 = rank3([[S[6].coordinates(down(rp.g[g][0], S[9], S[6]))[a] for a, (c, n) in enumerate(S[6].col) if n == 0]
                for g, _ in cert["layers"][6]])
    lin = {"L": lambda x, y, z, n: (x, z, -y), "R": lambda x, y, z, n: (z, y, -x),
           "l": lambda x, y, z, n: (x, -z, y), "r": lambda x, y, z, n: (-z, y, x)}
    say("the control's sentences", (d0, len(orbit(27)[0]), len(orbit(27, lin)[0])) == (4, 72, 8),
        "constant part of L_6 has rank %d; orbit mod 27 %d, linearised %d" % (d0, len(orbit(27)[0]), len(orbit(27, lin)[0])))
    s39 = Sift(S, None, rp, cert["layers"], drop=39)
    l39 = [a for f in fam.values() for a, x in f if s39.run(x) is not None]
    print("DECISIVE: without g39, of the %d words %d are left over, among them the cube of g37: %s; cubes alone: %s"
          % (sum(map(len, fam.values())), len(l39), "cube of g37" in l39, [a for a in l39 if a.startswith("cube")]))
    return ok


if __name__ == "__main__":
    sys.exit(0 if main("--control" in sys.argv) else 1)
