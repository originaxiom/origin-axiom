"""B2035: which spaces the odd waves belong to. Exact: permutations of the images from waves.py; first homology by Reidemeister-Schreier from the published
presentations of the Bianchi groups (Swan 1971; Fine 1989), every relator checked on integer matrices here; cusps as orbits of the translations and units.
For Z[i]: the Borromean rings' group, by the generators printed in Matsumoto's slides of 2005, conjugated by diag(i, 1), keeps an image of the wave exactly; index 24 on both
sides makes that containment an equality. The index of the Borromean group is read from the volumes, the one number here that is not exact.
Run: python3 spaces.py  (writes spaces.json)"""
import itertools, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
from waves import RINGS, Waves, ring


def field(D):
    t, n = ring(D); mul = lambda a, b: (a[0]*b[0]-n*a[1]*b[1], a[0]*b[1]+a[1]*b[0]+t*a[1]*b[1]); add = lambda a, b: (a[0]+b[0], a[1]+b[1]); return mul, add


def mat(D):
    mul, add = field(D); return lambda g, h: tuple(add(mul(g[i], h[j]), mul(g[i+1], h[j+2])) for i in (0, 2) for j in (0, 1))


NEG = lambda c: (-c[0], -c[1])
O_, I_ = (0, 0), (1, 0)
inv = lambda g: (g[3], NEG(g[1]), NEG(g[2]), g[0])
ONE = (I_, O_, O_, I_)


def generators(D):
    """matrices and, for the action on odd waves, words in u(b) and S; l = diag(e, 1/e) for the units that are not +-1"""
    th = (0, 1); g = {"a": (O_, NEG(I_), I_, O_), "t": (I_, I_, O_, I_), "u": (I_, th, O_, I_)}
    if D == -3: g["l"] = (th, O_, O_, (1, -1))                          # th = exp(i pi/3), 1/th = 1 - th
    if D == -4: g["l"] = (th, O_, O_, (0, -1))
    return g


RELATORS = {-3: ["aa", "lll", "alal", "atatat", "tuTU", "LtltU", "LuLUt", "ualualual"], -4: ["aa", "ll", "alal", "tltl", "ulul", "atatat", "tuTU", "ualualual"],
            -7: ["aa", "tatata", "tuTU", "atUauatUau"], -8: ["aa", "atatat", "tuTU", "aUauaUau"], -11: ["aa", "tatata", "tuTU", "atUauatUauatUau"]}


def word(D, w, g):
    M = mat(D); r = ONE
    for c in w: r = M(r, g[c] if c in g else inv(g[c.lower()]))
    return r


def relators(D):
    """the presentation's relators in this file's matrices; where the source's orientation of u or l differs, the variant that holds in PSL is taken and listed"""
    g = generators(D); one = lambda w: word(D, w, g) in (ONE, tuple(NEG(c) for c in ONE)); out = []
    for w in RELATORS[D]:
        if one(w): out.append(w); continue
        base = {"LtltU": ["Ltl"+x+y for x in ("t", "T", "") for y in ("u", "U")], "LuLUt": ["Lul"+x+y for x in ("t", "T", "") for y in ("u", "U", "")]}.get(w)
        alt = base or [w.translate(str.maketrans("uU", "Uu")), w.translate(str.maketrans("lL", "Ll")), w.translate(str.maketrans("uUlL", "UuLl"))]
        out.append(next(x for x in alt if one(x)))
    return out


def act(W, m, v):
    """a matrix of SL(2, O) on an odd wave, by Euclid's algorithm: m = u(q) S^-1 m'"""
    mul, add = field(W.D); t, n = ring(W.D); M = mat(W.D); steps = []

    def quo(x, y):                                                      # nearest element to x / y
        yb = (y[0]+t*y[1], -y[1]); N = mul(y, yb)[0]; z = mul(x, yb); c = [(p, q) for p in range(z[0]//N-1, z[0]//N+3) for q in range(z[1]//N-1, z[1]//N+3)]
        nm = lambda a: a[0]*a[0]+t*a[0]*a[1]+n*a[1]*a[1]; return min(c, key=lambda k: nm(add(x, NEG(mul(k, y)))))
    S = (O_, NEG(I_), I_, O_)
    while m[2] != O_: q = quo(m[0], m[2]); steps.append(q); m = M(S, M((I_, NEG(q), O_, I_), m))
    e, x, ei = m[0], m[1], m[3]                                         # [[e, x], [0, 1/e]] = u(x e) diag(e, 1/e), 1/(1/e) = e
    if e != I_:                                                         # diag(e, 1/e) = u(e) low(-1/e) u(e) u(-1) low(1) u(-1)
        for f in reversed([lambda v: W.u(e, v), lambda v: W.low(NEG(ei), v, -1), lambda v: W.u(e, v), lambda v: W.u(NEG(I_), v), lambda v: W.low(I_, v, -1), lambda v: W.u(NEG(I_), v)]): v = f(v)
    v = W.u(mul(x, e), v)
    for q in reversed(steps): v = W.u(q, W.Sinv(v, -1))
    return v


def rank_and_torsion(M, n):
    M = [r for r in M if any(r)]; live = n; tors = []
    while M:
        i, j = min(((i, j) for i, r in enumerate(M) for j, x in enumerate(r) if x), key=lambda p: abs(M[p[0]][p[1]])); p = M[i][j]; clean = True
        for q in range(len(M)):
            if q != i and M[q][j]:
                c = M[q][j]//p; M[q] = [x-c*y for x, y in zip(M[q], M[i])]; clean &= M[q][j] == 0
        if not clean: continue
        for k in range(len(M[i])):
            if k != j and M[i][k]:
                c = M[i][k]//p
                for q in range(len(M)): M[q][k] -= c*M[q][j]
                clean &= M[i][k] == 0
        if not clean: continue
        M.pop(i); live -= 1; tors += [abs(p)] if abs(p) > 1 else []; M = [r for r in M if any(r)]
    return live, sorted(tors)


def covolume(D):
    kr = lambda n: 0 if math.gcd(D, n) > 1 else math.prod((1 if D % 8 in (1, 7) else -1) if p == 2 else (-1 if pow(D % p, (p-1)//2, p) == p-1 else 1) for p in _factors(n))
    from mpmath import mp, zeta, mpf
    mp.dps = 20; a = abs(D); return float(mpf(a)**1.5*zeta(2)*sum(kr(r)*zeta(2, mpf(r)/a) for r in range(1, a+1))/a**2/(4*mp.pi**2))


def _factors(n):
    f, p = [], 2
    while n > 1:
        while n % p == 0: f.append(p); n //= p
        p += 1
    return f


def study(D):
    W = Waves(D); g = generators(D); names = [c for c in "atul" if c in g]; rel = relators(D); res = []; left = [i for i in range(16) if W.parity[i] < 0]
    flip = lambda v: tuple(tuple(-x for x in c) for c in v); norm = lambda v: max(v, flip(v))                         # PSL: a wave up to sign
    while left:
        v0 = norm(W.lines[left[0]]); idx, vs, i = {v0: 0}, [v0], 0; P = {}
        while i < len(vs):
            for c in names:
                y = norm(act(W, g[c], vs[i]))
                if y not in idx: idx[y] = len(vs); vs.append(y)
                P[(c, i)] = idx[y]
            i += 1
        n = len(vs)
        for c in names:
            for p in range(n): P[(c.upper(), P[(c, p)])] = p
        left = [j for j in left if norm(W.lines[j]) not in idx and W.line_of(W.lines[j])[0] not in {W.line_of(v)[0] for v in vs}]
        col = {(p, c): k for k, (p, c) in enumerate(itertools.product(range(n), names))}; rows = []; seen, Fr = {0}, [0]
        while Fr:
            p = Fr.pop()
            for c in names:
                for q, key in ((P[(c, p)], (p, c)), (P[(c.upper(), p)], (P[(c.upper(), p)], c))):
                    if q not in seen: seen.add(q); Fr.append(q); r = [0]*len(col); r[col[key]] = 1; rows.append(r)
        for w in rel:
            for p in range(n):
                r, q = [0]*len(col), p
                for c in reversed(w):
                    if c.islower(): r[col[(q, c)]] += 1; q = P[(c, q)]
                    else: q = P[(c, q)]; r[col[(q, c.lower())]] -= 1
                assert q == p, "a relator moves a wave"
                rows.append(r)
        b, tors = rank_and_torsion(rows, len(col)); todo, cusps = set(range(n)), []
        while todo:
            o = {todo.pop()}; Fr = list(o)
            while Fr:
                p = Fr.pop()
                for c in (x for x in names if x != "a"):
                    for y in (P[(c, p)], P[(c.upper(), p)]):
                        if y not in o: o.add(y); Fr.append(y)
            todo -= o; cusps.append(len(o))
        words, tw = [""], 0                                             # torsion: a word of finite order (trace 0, 1 or -1) that keeps an image up to sign
        for _ in range(5):
            words = [w+c for w in words for x in names for c in (x, x.upper()) if not (w and w[-1] == c.swapcase())]
            for w in words:
                m = word(D, w, g); tr = (m[0][0]+m[3][0], m[0][1]+m[3][1])
                if tr[1] == 0 and abs(tr[0]) <= 1:
                    for p in range(n):
                        q = p
                        for c in reversed(w): q = P[(c, q)]
                        tw += q == p
        res.append({"index in PSL(2, O)": n, "volume": round(n*covolume(D), 9), "H_1": "Z^%d" % b+"".join(" + Z/%d" % x for x in tors), "cusps": len(cusps), "cusp indices": sorted(cusps), "elements of finite order found, words to length 5": tw})
    return rel, res


def borromean():
    W = Waves(-4); g = [(I_, O_, (-1, 0), I_), (I_, (0, 2), O_, I_), ((2, 1), (0, 2), (-1, 0), (0, -1))]                   # as printed; then x -> diag(i,1) x diag(i,1)^-1
    mul, _ = field(-4); h = [(m[0], mul(m[1], (0, 1)), mul(m[2], (0, -1)), m[3]) for m in g]; i0 = next(i for i in range(16) if W.parity[i] < 0); im = W.images(W.lines[i0], -1)
    kept = [v for v in im if all(act(W, m, v) == v for m in h)]; return {"generators": h, "images of the wave": len(im), "images kept as vectors by all three": len(kept)}


def sister():
    """the sister m003 has the same volume; its group is the preimage of the rotations C_5 in the same index-6 group (B731 to B734: level 2, image of order 5). Does it keep the wave up to sign?"""
    W = Waves(-3); g = generators(-3); wl = next(W.lines[i] for i in range(16) if W.parity[i] < 0 and W.u((1, 0), W.lines[i]) == W.lines[i] and W.low((1, -1), W.lines[i], -1) == W.lines[i])
    mul, add = field(-3); red = lambda m: tuple((c[0] % 2, c[1] % 2) for c in m); M = mat(-3); one = red(ONE); words, seen = [""], {}
    for _ in range(3):
        words = [w+c for w in words for x in "atul" for c in (x, x.upper()) if not (w and w[-1] == c.swapcase())]
        for w in words:
            m = word(-3, w, g); r = red(m); p, k = r, 1
            while p != one: p, k = red(M(p, r)), k+1
            if k not in (1, 5): continue
            v = act(W, m, wl); i, ph = W.line_of(v)
            if W.lines[i] and [c == (0, 0, 0, 0) for c in v] == [c == (0, 0, 0, 0) for c in wl] and W.line_of(wl)[0] == i: seen.setdefault((ph-W.line_of(wl)[1]) % 8, w)
    return {"phases (powers of zeta_8) by which elements reducing to the identity or a rotation of order 5 act on the wave's line, with a word for each": {str(k): v for k, v in sorted(seen.items())}}


def main():
    out = {}
    for D in RINGS:
        rel, res = study(D); out[str(D)] = {"relators used": rel, "groups": res}
        for r in res: print("D = %3d: index %2d, volume %.9f, H_1 = %s, %d cusp(s) of index %s, finite-order elements found: %d" % (D, r["index in PSL(2, O)"], r["volume"], r["H_1"], r["cusps"], r["cusp indices"], r["elements of finite order found, words to length 5"]))
    b = borromean(); out["Borromean rings"] = b; print("the Borromean rings' group (generators as published, conjugated by diag(i, 1)) keeps %d of the %d images of the wave over Z[i], as vectors" % (b["images kept as vectors by all three"], b["images of the wave"]))
    out["the sister m003"] = x = sister(); print("the sister m003:", *x.items())
    json.dump(out, open(os.path.join(HERE, "spaces.json"), "w"), indent=1)


if __name__ == "__main__": sys.exit(main())
