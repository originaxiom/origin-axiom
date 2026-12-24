"""sm3 (fam1-v1-unset-06): a census manifold from its frozen triangulation: shapes, cusp shape, the dual spine's group.

A tetrahedron's vertices 0, 1, 2, 3 sit at oo, 0, 1, z, so the edges carry the parameters of tri.py. A face f of
tetrahedron t is glued to t' = nb[f] by the permutation gl[f]. The tetrahedra are placed along a spanning tree of the dual
graph; every other face gives a generator, every edge class a relator. Matrices are 2 x 2 tuples over mpmath complexes."""
import itertools
import json
import pathlib
import mpmath as mp
import tri


def census():
    here = pathlib.Path(__file__).resolve()
    f = next(p / "data/census/census_le6_one_cusped.json" for p in here.parents
             if (p / "data/census/census_le6_one_cusped.json").exists())
    return f, json.loads(f.read_text(encoding="utf-8"))["manifolds"]


def mul(A, B):
    return (A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3])


def inv(A):                                                             # determinant 1
    return (A[3], -A[1], -A[2], A[0])


def unit(A):
    s = mp.sqrt(A[0] * A[3] - A[1] * A[2])
    return tuple(x / s for x in A)


def corners(z):
    return [(mp.mpc(1), mp.mpc(0)), (mp.mpc(0), mp.mpc(1)), (mp.mpc(1), mp.mpc(1)), (z, mp.mpc(1))]


def frame(p, q, r):
    """the matrix taking oo, 0, 1 to the points p, q, r (homogeneous)"""
    d = lambda u, v: u[0] * v[1] - u[1] * v[0]
    a, b = d(r, q) / d(p, q), d(p, r) / d(p, q)                          # r = a p + b q
    return unit((a * p[0], b * q[0], a * p[1], b * q[1]))


def face_map(tets, z, t, f):
    """g with g(corner g_f(v) of the neighbour) = corner v of t, for the three vertices v of the face"""
    u, g = tets[t]["nb"][f], tets[t]["gl"][f]
    vs = [v for v in range(4) if v != f]
    A = frame(*[corners(z[t])[v] for v in vs])
    B = frame(*[corners(z[u])[g[v]] for v in vs])
    return unit(mul(A, inv(B)))


def dual_group(tets, z, planted=False):
    """generators (matrices, det 1) and relators as lists of (generator, +-1)"""
    n = len(tets)
    place, todo = {0: (mp.mpc(1), mp.mpc(0), mp.mpc(0), mp.mpc(1))}, [0]
    tree = set()
    for t in todo:
        for f in range(4):
            u = tets[t]["nb"][f]
            if u not in place:
                place[u] = unit(mul(place[t], face_map(tets, z, t, f)))
                tree |= {(t, f), (u, tets[t]["gl"][f][f])}
                todo.append(u)
    gen, mats = {}, []
    for t in range(n):
        for f in range(4):
            if (t, f) in tree or (t, f) in gen:
                continue
            u, h = tets[t]["nb"][f], tets[t]["gl"][f][f]
            gen[(t, f)], gen[(u, h)] = (len(mats), 1), (len(mats), -1)
            mats.append(unit(mul(mul(place[t], face_map(tets, z, t, f)), inv(place[u]))))
    rels, seen = [], set()
    for t in range(n):
        for e in itertools.combinations(range(4), 2):
            if (t, frozenset(e)) in seen:
                continue
            a, b = [v for v in range(4) if v not in e]
            word, s, ed, out, back = [], t, e, a, b                     # leave s through the face opposite `out`
            while True:
                seen.add((s, frozenset(ed)))
                if (s, out) in gen:
                    word.append(gen[(s, out)])
                g = tets[s]["gl"][out]
                s, ed, out, back = tets[s]["nb"][out], (g[ed[0]], g[ed[1]]), g[back], g[out]
                if (s, ed, out) == (t, e, a):
                    break
                if s == t and frozenset(ed) == frozenset(e) and out == a and ed != e:
                    raise ValueError("an edge glued to itself reversed")
            rels.append(word)
    if planted:
        rels[0] = rels[0] + [rels[0][0]]
    return mats, rels


def evaluate(word, mats, one=None):
    r = one or (mp.mpc(1), mp.mpc(0), mp.mpc(0), mp.mpc(1))
    for g, e in word:
        r = mul(r, mats[g] if e > 0 else inv(mats[g]))
    return r


def lifts(mats, rels):
    """all sign choices making every relator +1"""
    s = []
    for w in rels:
        v = evaluate(w, mats)
        assert max(abs(v[1]), abs(v[2]), abs(abs(mp.re(v[0])) - 1)) < mp.mpf(10) ** (-mp.mp.dps + 12), v
        s.append(1 if mp.re(v[0]) > 0 else -1)
    out = []
    for sg in itertools.product((1, -1), repeat=len(mats)):
        ok = all(sr * mp.fprod(sg[g] for g, _ in w) == 1 for w, sr in zip(rels, s))
        if ok:
            out.append(sg)
    return out


def shapes(m, dps):
    tets = tri.parse(m["triangulation"])
    z, E, Mr, Lr, res, _ = tri.solve(tets, dps)
    return tets, z, tri.cusp_shape(z, E, Mr, Lr), res
