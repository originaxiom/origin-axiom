#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0280 (fam3-v1-high-01; refiles Q0275): the ranks 2, 2, 3, 7, 7, 7, 12 of the layers of the groups G_k,
k = 3 to 9. This seat's own code (numpy); nothing of the producer's is read or run, nor any code of B2013 to B2017. Of the card this script uses its
definitions and its printed certificate (cert.py, copied from the card). The card composes truncated power series, and permutes points only up
to modulo 729; here every element is a permutation of all the 2 x 9^(k-2) points of the quotient by the four sign changes, up to k = 9.

    python3 relays/chat1_2026-12-24_peer_q0280/q0280_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-24_peer_q0280/q0280_check.py --control    # each plant in turn; exits 1 if all are caught

THE CONDITION, written before the script's first run (definitions are the card's; m = k - 2). The card holds where this seat checks it iff:
  S1. The certificate has 2461 characters and SHA-256 c0a5b8b05c44cab7...; its 24 coset words give 24 different permutations of the 8 points of
      O_9, closed under L and R; its 40 generators and 63 updates parse by the card's grammar. (The card's 456 compositions are not a condition:
      the card does not say what it counts. This script's own count is reported.)
  S2. Replayed on the 9565938 points of O_19683 modulo the sign changes, each generator of the layer k is the identity modulo 3^(k-1) and its
      shift modulo 3^k is the vector the card prints: the coefficients of the falling factorials, taken here as finite differences of values.
  S3. The layers' vectors are independent: 2, 2, 3, 7, 7, 7, 12 of them. So |G_9| is at least 24 x 3^40 = 291783971017366291224.
  S4. They generate all of ker(G_9 -> G_2): the 96 Schreier words, the 160 conjugates by L, R and their inverses, the 40 cubes and the 780
      commutators all sift to the identity. So |G_9| is 24 x 3^40.
      BY HAND, why values at the points with i + j <= m decide: a_3 solves a quadric whose derivative is a unit, so it is a power series with
      integral coefficients in u = 3 t (Hensel); so are the images a' - 1, which are 0 modulo 3 at u = 0 for an element that is trivial on O_9; and such
      series compose. So the shift of t^r s^q has a coefficient of valuation at least r + q - 1, modulo 3^m only the total degree <= m counts, and
      a polynomial of degree <= m is given by its values at i + j <= m.
  S5. The cubes of the layer k's generators have independent shifts in the layer k + 1: ranks 2, 2, 3, 7, 7, 7 for k = 3 to 8.
  S6. The layer 4 consists of translations: every shift modulo 81 is constant on each sheet.
  S7. NOT ON THE CARD, a direct check of the lemma behind S4: for 6 of the generators and for a_3 itself, the polynomial made from the values at i + j <= 7
      agrees with the permutation at all 9565938 points.
PLANTS: the last generator left out (S4); one step of one generator changed (S2); the sign change of the chart forgotten in L (S1 or S2); a square in place of a
cube (S5).
NOT CHECKED: the card's code, control, countercheck and seals; the truncated tower at k = 10 and 11 of Q0186; what B2007 and B2014 say.
"""
import hashlib
import math
import re
import sys
import time

import numpy as np

from cert import CERT

K = 9
COMPS = 0


def v3(n):
    v = 0
    while n and n % 3 == 0:
        n //= 3
        v += 1
    return v


class Chart:
    """the points of O_{3^k} modulo the sign changes: (sheet, t1, t2) with a = (1 + 3 t1, 1 + 3 t2, a3), a3 = 1 or 2 modulo 3"""

    def __init__(s, k, plant=None):
        s.k, s.m, s.q, s.M = k, k - 2, 3 ** (k - 2), 3 ** (k - 1)
        s.plant = plant
        s.size = 2 * s.q ** 2
        t1, t2 = np.meshgrid(np.arange(s.q, dtype=np.int64), np.arange(s.q, dtype=np.int64), indexing="ij")
        a1, a2 = (1 + 3 * t1).ravel(), (1 + 3 * t2).ravel()
        s.a = []
        for eps in (1, 2):
            a3 = np.full(s.q ** 2, eps, dtype=np.int64)
            for _ in range(5):                                               # Newton for a3^2 - 3 a1 a2 a3 + a1^2 + a2^2 = 0; the derivative is a unit
                b = (3 * a1 * a2) % s.M
                f = (a3 * a3 - b * a3 + a1 * a1 + a2 * a2) % s.M
                a3 = (a3 - f * s.unit((2 * a3 - b) % s.M)) % s.M
            assert not ((a3 * a3 - (3 * a1 * a2) % s.M * a3 + a1 * a1 + a2 * a2) % s.M).any() and (a3 % 3 == eps).all()
            s.a.append(a3)
        s.a3 = np.concatenate(s.a)
        s.a1, s.a2 = np.concatenate([a1, a1]), np.concatenate([a2, a2])

    def unit(s, x):
        """the inverse of a unit modulo 3^(k-1), by Newton from its value modulo 3"""
        y = x % 3
        for _ in range(4):
            y = y * ((2 - x * y) % s.M) % s.M
        return y

    def move(s, w):
        a1, a2, a3, M = s.a1, s.a2, s.a3, s.M
        b = {"L": lambda: (a1, a3, (3 * a1 * a3 - a2) % M), "R": lambda: (a3, a2, (3 * a2 * a3 - a1) % M),
             "l": lambda: (a1, (3 * a1 * a2 - a3) % M, a2), "r": lambda: ((3 * a1 * a2 - a3) % M, a2, a1)}[w]()
        sg = [np.where(x % 3 == 1, 1, -1) for x in b[:2]]
        if s.plant == "signs" and w == "L":
            sg[1] = np.ones_like(sg[1])
        c = [(sg[0] * b[0]) % M, (sg[1] * b[1]) % M, (sg[0] * sg[1] * b[2]) % M]
        p = ((c[2] % 3 - 1) * s.q + (c[0] - 1) // 3) * s.q + (c[1] - 1) // 3
        if s.plant != "signs":
            assert (c[0] % 3 == 1).all() and (c[1] % 3 == 1).all() and (s.a3[p] == c[2]).all()
        return p.astype(np.int32)


def o(a, b):
    """a after b"""
    return a[b]


def inv(p):
    r = np.empty_like(p)
    r[p] = np.arange(len(p), dtype=p.dtype)
    return r


def parse():
    m = re.fullmatch(r"COSETS=(.*?)\|GENS=(.*?)\|RREF=(.*?)\|LAYERS=(.*)", CERT)
    cos = ["" if w == "e" else w for w in m[1].split(",")]
    gens = []
    for x in m[2].strip(";").split(";"):
        g = re.fullmatch(r"g(\d+)=(n?)(u(\d+)([LRlr])|cb(\d+)|cj([LRlr])(\d+)|cm(\d+)_(\d+))(?::(.*))?", x)
        assert g and int(g[1]) == len(gens), x
        steps = [(y[0], int(y[1:])) for y in g[11].split(",")] if g[11] else []
        gens.append((bool(g[2]), g[3], steps))
    rref = [(int(a), c, int(b)) for a, c, b in re.findall(r"g(\d+)([pm])(\d+)", m[3])]
    lay = {}
    for k, body in re.findall(r"k(\d)\[(.*?)\]", m[4]):
        for x in body.split(","):
            g, vec = x[1:].split("@")
            lay[int(g)] = (int(k), {int(c): int(v) for c, v in (y.split("v") for y in vec.split("+"))})
    return cos, gens, rref, lay


def on_nine():
    """L, R and their inverses on the 8 points of O_9"""
    f = {"L": lambda x, y, z: (x, z, x * z - y), "R": lambda x, y, z: (z, y, y * z - x),
         "l": lambda x, y, z: (x, x * y - z, y), "r": lambda x, y, z: (x * y - z, y, x)}
    pts, todo = {(3, 3, 3)}, [(3, 3, 3)]
    while todo:
        p = todo.pop()
        for w in "LR":
            q = tuple(c % 9 for c in f[w](*p))
            if q not in pts:
                pts.add(q)
                todo.append(q)
    pts = sorted(pts)
    return {w: tuple(pts.index(tuple(c % 9 for c in f[w](*p))) for p in pts) for w in "LRlr"}


def word_perm(w, P, e):
    r = e
    for c in reversed(w):
        r = tuple(P[c][x] for x in r)
    return r


def s1():
    cos, gens, rref, lay = parse()
    P9 = on_nine()
    e = tuple(range(8))
    imgs = [word_perm(w, P9, e) for w in cos]
    ok = len(CERT) == 2461 and hashlib.sha256(CERT.encode()).hexdigest().startswith("c0a5b8b05c44cab7") and len(e) == len(P9["L"])
    ok &= len(set(imgs)) == 24 and all(tuple(P9[w][x] for x in g) in imgs for g in imgs for w in "LRlr")
    ok &= len(gens) == 40 and len(rref) == 63 and sorted(lay) == list(range(40))
    nxt = {(c, w): imgs.index(tuple(P9[w][x] for x in imgs[c])) for c in range(24) for w in "LRlr"} if ok else None
    return ok, (cos, gens, rref, lay, nxt)


def replay(T, data, change=False, report=lambda *a: None):
    """the 40 generators as permutations, by the card's grammar"""
    global COMPS
    cos, gens, rref, lay, nxt = data
    M = {w: T.move(w) for w in "LRlr"}
    idp = np.arange(T.size, dtype=np.int32)

    def word(w, p):
        for c in reversed(w):
            p = M[c][p]
        return p
    back = {"L": "l", "R": "r", "l": "L", "r": "R"}
    bw = lambda w: "".join(back[c] for c in reversed(w))
    g = []
    for i, (neg, seed, steps) in enumerate(gens):
        if seed[0] == "u":
            c, w = int(seed[1:-1]), seed[-1]
            cur = word(bw(cos[nxt[c, w]]) + w + cos[c], idp)
        elif seed[:2] == "cb":
            a = g[int(seed[2:])]
            cur = o(a, o(a, a))
            COMPS += 2
        elif seed[:2] == "cj":
            w, a = seed[2], g[int(seed[3:])]
            cur = o(M[w], o(a, M[back[w]]))
            COMPS += 2
        else:
            a, b = (g[int(x)] for x in seed[2:].split("_"))
            cur = o(o(a, b), inv(o(b, a)))
            COMPS += 3
        for q, (c, r) in enumerate(steps):
            if change and i == 20 and q == 1:
                c = "p" if c == "m" else "m"
            cur = o(g[r] if c == "p" else inv(g[r]), cur)
            COMPS += 1
        g.append(inv(cur) if neg else cur)
    for a, c, b in rref:
        g[a] = o(g[b] if c == "p" else inv(g[b]), g[a])
        COMPS += 1
    return g, M


class Test:
    """the points (sheet, i, j) with i + j <= m, which decide an element that is trivial on O_9"""

    def __init__(s, T):
        s.T = T
        s.ij = [(i, d - i) for d in range(T.m + 1) for i in range(d + 1)]
        s.e = np.array([[i, j] for _ in (0, 1) for i, j in s.ij], dtype=np.int64)
        s.sheet = np.repeat([0, 1], len(s.ij))
        s.idx = (s.sheet * T.q + s.e[:, 0]) * T.q + s.e[:, 1]

    def shift(s, im):
        """images of the test points -> their shifts (t1, t2) modulo 3^m, by point; the sheet must be kept"""
        q = s.T.q
        assert ((im // (q * q)) == s.sheet).all()
        return np.stack([(im // q) % q - s.e[:, 0], im % q - s.e[:, 1]], 1) % q

    def level(s, d):
        """the largest k with the shift 0 modulo 3^(k-2) (k = 2 to 9)"""
        j = 0
        while j < s.T.m and not (d % 3 ** (j + 1)).any():
            j += 1
        return j + 2

    def kempner(s, d, k):
        """the coefficients of the falling factorials of the shift modulo 3^(k-2), in the card's order, as a dict {column: v}"""
        m = k - 2
        mod, col, out = 3 ** m, 0, {}
        val = {(int(sh), int(e[0]), int(e[1])): d[r] for r, (sh, e) in enumerate(zip(s.sheet, s.e))}
        for sheet in (0, 1):
            for comp in (0, 1):
                for (i, j) in s.ij:
                    if i + j > m:
                        continue
                    e = m - v3(math.factorial(i)) - v3(math.factorial(j))
                    if e <= 0:
                        continue
                    D = sum((-1) ** (i - a + j - b) * math.comb(i, a) * math.comb(j, b) * int(val[sheet, a, b][comp]) for a in range(i + 1) for b in range(j + 1))
                    f = math.factorial(i) * math.factorial(j)
                    p = 3 ** v3(f)
                    D %= mod
                    if D % p:
                        return None                                         # not an integral coefficient: impossible for a polynomial map
                    c = D // p * pow(f // p, -1, 3 ** e) % 3 ** e
                    if c % 3 ** (e - 1):
                        return None                                         # not in the layer k
                    if c:
                        out[col] = c // 3 ** (e - 1)
                    col += 1
        return out


def rank3(rows):
    A = np.array(rows, dtype=np.int64) % 3
    r = 0
    for c in range(A.shape[1]):
        p = [i for i in range(r, len(A)) if A[i, c]]
        if not p:
            continue
        A[[r, p[0]]] = A[[p[0], r]]
        A[r] = A[r] * A[r, c] % 3
        for i in range(len(A)):
            if i != r and A[i, c]:
                A[i] = (A[i] - A[i, c] * A[r]) % 3
        r += 1
        if r == len(A):
            break
    return r


def s2(X, g, lay):
    bad = []
    for i, p in enumerate(g):
        k, vec = lay[i]
        d = X.shift(p[X.idx])
        if (d % 3 ** (k - 3)).any() or X.kempner(d, k) != vec:
            bad.append(i)
    return bad


def layer_vectors(X, g, lay):
    """per layer k: the generators' shifts modulo 3^(k-2) divided by 3^(k-3), at the test points"""
    out = {}
    for i, p in enumerate(g):
        k = lay[i][0]
        out.setdefault(k, []).append((i, ((X.shift(p[X.idx]) // 3 ** (k - 3)) % 3).ravel()))
    return out


def sifter(X, g, vecs):
    """echelon forms by layer, with the combination that makes each row, so a shift is matched by a product of generators"""
    ech = {}
    for k, rows in vecs.items():
        E = []
        n = len(rows)
        for a, (i, v) in enumerate(rows):
            v, h = v.copy(), np.eye(n, dtype=np.int64)[a]
            for (pv, w, hw) in E:
                if v[pv]:
                    v, h = (v - v[pv] * w) % 3, (h - v[pv] * hw) % 3
            if not v.any():
                continue
            pv = int(np.flatnonzero(v)[0])
            c = int(v[pv])
            E.append((pv, v * c % 3, h * c % 3))
        ech[k] = (E, [i for i, _ in rows])

    def sift(im):
        """im: the images of the test points under an element trivial on O_9. True if the element is a product of the generators"""
        for k in range(3, K + 1):
            d = X.shift(im)
            assert not (d % 3 ** (k - 3)).any()
            v = ((d // 3 ** (k - 3)) % 3).ravel()
            if not v.any():
                continue
            E, ids = ech.get(k, ([], []))
            h = np.zeros(len(ids), dtype=np.int64)
            for (pv, w, hw) in E:
                if v[pv]:
                    h, v = (h + v[pv] * hw) % 3, (v - v[pv] * w) % 3
            if v.any():
                return False
            for i, c in zip(ids, h):                                         # modulo 3^k the layer is abelian: multiply by the inverse powers
                for _ in range(int(-c) % 3):
                    im = g[i][im]
        return not X.shift(im).any()
    return sift


def s4(X, g, M, data, sift):
    cos, _, _, _, nxt = data
    back = {"L": "l", "R": "r", "l": "L", "r": "R"}
    miss = {"Schreier": 0, "conjugates": 0, "cubes": 0, "commutators": 0}
    count = dict(miss)

    def test(kind, im):
        count[kind] += 1
        miss[kind] += not sift(im)
    for (c, w), c2 in nxt.items():
        im = X.idx
        for x in reversed("".join(back[y] for y in reversed(cos[c2])) + w + cos[c]):
            im = M[x][im]
        test("Schreier", im)
    for p in g:
        test("cubes", p[p[p[X.idx]]])
        for w in "LRlr":
            test("conjugates", M[w][p[M[back[w]][X.idx]]])
    first = [None] * len(g)
    inverse_on = {}
    for j, p in enumerate(g):
        first[j] = inv(p)[X.idx]
    for i, a in enumerate(g):
        ai = inv(a)
        for j in range(i):
            inverse_on[i, j] = ai[first[j]]
        for j in range(i):                                                   # a_i a_j a_i^-1 a_j^-1 at the test points
            test("commutators", a[g[j][inverse_on[i, j]]])
    return miss, count


def s5(X, g, lay, power=3):
    out = {}
    for i, p in enumerate(g):
        k = lay[i][0]
        if k == K:
            continue
        im = X.idx
        for _ in range(power):
            im = p[im]
        d = X.shift(im)
        if (d % 3 ** (k - 2)).any():
            return None
        out.setdefault(k, []).append(((d // 3 ** (k - 2)) % 3).ravel())
    return [rank3(out[k]) for k in sorted(out)]


def s6(X, g, lay):
    for i, p in enumerate(g):
        if lay[i][0] != 4:
            continue
        d = X.shift(p[X.idx]) % 9
        for sh in (0, 1):
            if (d[X.sheet == sh] != d[X.sheet == sh][0]).any():
                return False
    return True


def s7(T, X, g, which):
    """the polynomial from the test points against the whole permutation"""
    q, m = T.q, T.m
    n = len(X.ij)
    # binomials C(t, i) modulo 3^m for all t
    B = np.zeros((m + 1, q), dtype=np.int64)
    for i in range(m + 1):
        B[i] = [math.comb(t, i) % q for t in range(q)]
    ok = []
    tables = [("g%d" % i, lambda sh, c, i=i: ((g[i][sh * q * q:(sh + 1) * q * q] // (q if c == 0 else 1)) % q).reshape(q, q)) for i in which]
    tables.append(("a3", lambda sh, c: ((T.a[sh] - (sh + 1)) // 3 % q).reshape(q, q)))
    for name, f in tables:
        good = True
        for sh in (0, 1):
            for c in (0, 1):
                F = f(sh, c)
                P = np.zeros((q, q), dtype=np.int64)
                for (i, j) in X.ij:
                    D = sum((-1) ** (i - a + j - b) * math.comb(i, a) * math.comb(j, b) * int(F[a, b]) for a in range(i + 1) for b in range(j + 1)) % q
                    if D:
                        P = (P + D * (B[i][:, None] * B[j][None, :] % q)) % q
                good &= bool((P == F).all())
        ok.append((name, good))
    return all(x for _, x in ok), ok, n


WANT = {3: 2, 4: 2, 5: 3, 6: 7, 7: 7, 8: 7, 9: 12}


def main():
    t0 = time.time()
    ok1, data = s1()
    lay = data[3]
    if "--control" in sys.argv:
        T = Chart(K)
        X = Test(T)
        got = {}
        try:
            g, M = replay(Chart(K, "signs"), data)
            got["signs forgotten"] = bool(s2(X, g, lay))
        except (AssertionError, IndexError):
            got["signs forgotten"] = True
        g, M = replay(T, data, change=True)
        got["one step changed"] = bool(s2(X, g, lay))
        del g
        g, M = replay(T, data)
        got["a square for a cube"] = s5(X, g, lay, power=2) != [2, 2, 3, 7, 7, 7]
        vecs = layer_vectors(X, g, lay)
        vecs[9] = [x for x in vecs[9] if x[0] != 39]
        miss, _ = s4(X, g, M, data, sifter(X, g, vecs))
        got["the last generator left out"] = sum(miss.values()) > 0
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    T = Chart(K)
    X = Test(T)
    g, M = replay(T, data)
    comps = COMPS
    bad = s2(X, g, lay)
    vecs = layer_vectors(X, g, lay)
    ranks = {k: rank3([v for _, v in vecs[k]]) for k in sorted(vecs)}
    order = 24 * 3 ** sum(ranks.values())
    miss, count = s4(X, g, M, data, sifter(X, g, vecs))
    cub = s5(X, g, lay)
    s6ok = s6(X, g, lay)
    ok7, rep7, npts = s7(T, X, g, (3, 9, 16, 25, 31, 39))
    print("  report: points:", T.size, "| test points:", len(X.idx), "| compositions of the replay, as counted here:", comps)
    print("  report: generators whose shift is not the card's vector:", bad, "| ranks:", ranks, "| order:", order)
    print("  report: sifted:", count, "| not sifted to the identity:", miss)
    print("  report: ranks of cubing, k = 3 to 8:", cub, "| polynomial against permutation:", rep7)
    print("  time: %d s" % (time.time() - t0), file=sys.stderr)
    r = {"S1": ok1, "S2": not bad, "S3": ranks == WANT and order == 291783971017366291224, "S4": count == {"Schreier": 96, "conjugates": 160, "cubes": 40, "commutators": 780} and not any(miss.values()),
         "S5": cub == [2, 2, 3, 7, 7, 7], "S6": s6ok, "S7": ok7}
    for k, v in r.items():
        print("DECISIVE: %s holds: %s" % (k, bool(v)))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (S1 to S7): %s" % all(r.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
