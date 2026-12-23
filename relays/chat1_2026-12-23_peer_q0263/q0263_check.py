#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0263 (fam3-v1-high-02; refiles Q0257, returned by main): the amphicheiral census manifolds and their canonical
cells, s725 and s726 above all, and the fibring of the three-generator presentations. This seat's own code; nothing of the
producer's, its referee's or the banking seats' was read or run. Data-free.

    python3 relays/chat1_2026-12-23_peer_q0263/q0263_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-23_peer_q0263/q0263_check.py --control    # each plant in turn; exits 1 if all are caught

INPUT: q0263_input.json beside this script, from SnapPy by q0263_extract.py; main's frozen census file is not opened. SnapPy's own answer on
amphicheirality is in it for all 1199; it is used only as said in E1.
METHOD. The horospheres are kept as spinors: an edge's length is |a b' - b a'|, a 2-3 flip is a choice of five spinors, and no shape is solved
again after it. The mirror is a combinatorial automorphism of the canonical cells that reverses the orientation.

THE CONDITION, written before the first run. The card holds where this seat checks it iff:
  E1. The 1199 contain exactly the card's 20 as amphicheiral, on 2, 4 and 6 tetrahedra as 2, 4, 14: each of the 20 has an orientation-reversing
      automorphism of a triangulation of it (own search, so proved); of the others, SnapPy's answer is taken, and as many as possible
      are confirmed chiral here because the cusp's shape is not its own mirror image (margin 1e-6; the number is reported).
  E2. On the stored triangulations of the 20, shapes to 1e-40, all positively oriented: 18 are strictly convex at every face, with an
      orientation-reversing automorphism each; s725 and s726 have exactly two concave faces, both with round(1e6 Delta) = -11742058,
      s725 has no such automorphism and s726 has one.
  E3. Delta is the same for all five base vertices and from both sides of the face, and under a Lorentz boost, to 1e-35.
  E4. Flipping the most negative face between two different tetrahedra ends after exactly 4 flips on both, at 10 tetrahedra and 20 faces, all
      strictly convex, the least round(1e6 Delta) = 2429249, with 4 orientation-reversing automorphisms each. (Local convexity at every face
      makes the decomposition the canonical one: Epstein and Penner, Weeks.) All flipped tetrahedra are positively oriented.
  E5. Of the 158 presentations with three generators, one has b_1 = 2 (s789), 45 have a non-monic and 112 a monic Alexander polynomial.
  E6. The card's collapse criterion, tried after at most two elementary moves with total length at most 45, succeeds upward and downward on all
      112 and on none of the 45.
NEW FOR Q0263, written before its first run (E1 to E6 are known to hold from Q0257):
  E7. Within the same moves, 103 of the 112 have one presentation that collapses at both ends, and 9 have none such, only two different ones.
By hand: the criterion is sound. For a generator x the terms of dW/dx sit at max(h before, h after) - max(alpha(x), 0), one shift for the whole
column, so the counts at the extreme height give the leading matrix, and a triangular one with single group elements on the diagonal is
invertible over the Novikov ring; the dropped column is allowed because alpha(x) is not 0 there. So a success proves fibring (Sikorav;
Bieri, Neumann and Strebel; Stallings).
Not checked: the 42-digit conjugacies in SL(2, C) (the automorphism is used instead); the chirality of those the cusp does not decide.
BEFORE THE RUN: debugged on m004 and on the presentation of m135 only.
"""
import itertools
import json
import pathlib
import sys

import mpmath as mp

mp.mp.dps = 50
EPS = mp.mpf(10) ** -35
TWENTY = ["m003", "m004", "m135", "m136", "m206", "m207", "s463", "s464", "s725", "s726", "s881", "s882", "s891", "s892", "s911", "s912", "s955",
          "s957", "s960", "s961"]
P4 = list(itertools.permutations(range(4)))
sgn = lambda p: (-1) ** sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
det2 = lambda u, v: u[0] * v[1] - u[1] * v[0]


def shapes(m):
    z = [mp.mpc(*map(mp.mpf, s)) for s in m["shapes"]]
    n, eq = len(z), m["equations"]
    ev = lambda r, z: sum(r[0][j] * mp.log(z[j]) + r[1][j] * mp.log(1 - z[j]) for j in range(n))
    tg = [mp.mpc(0, 1) * mp.pi * mp.nint(mp.im(ev(r, z)) / mp.pi) for r in eq]
    for _ in range(9):
        J = mp.matrix([[r[0][j] / z[j] - r[1][j] / (1 - z[j]) for j in range(n)] for r in eq])
        d = mp.lu_solve(J.H * J, J.H * mp.matrix([ev(r, z) - t for r, t in zip(eq, tg)]))
        z = [a - b for a, b in zip(z, d)]
    return z, max(abs(ev(r, z) - t) for r, t in zip(eq, tg))


class Tri:
    """tetrahedra with vertices 0..3: glue[t][f] = (t', p), p carrying vertex i of t to p[i] of t'; spin[t] = four spinors of the horospheres"""

    def __init__(s, glue, spin):
        s.glue, s.spin = glue, spin

    @staticmethod
    def build(m):
        glue = [[(n, tuple(p)) for n, p in t] for t in m["gluing"]]
        z, res = shapes(m)
        n = len(z)
        # edge parameters: z at 01 and 23, then 1/(1 - z) and 1 - 1/z in the order that closes the edges of the gluing
        good = None
        for order in (0, 1):
            par = []
            for w in z:
                a, b = 1 / (1 - w), 1 - 1 / w
                if order:
                    a, b = b, a
                par.append({(0, 1): w, (2, 3): w, (0, 2): a, (1, 3): a, (0, 3): b, (1, 2): b})
            if Tri.edges_close(glue, par):
                good = par
        assert good
        # the four points of a tetrahedron with this parameter at 01: 0 at infinity, 1 at 0, 2 at 1, 3 at w or 1/w by orientation
        X = []
        for w, par in zip(z, good):
            pts = None
            for q in (w, 1 / w, 1 - w, 1 / (1 - w), 1 - 1 / w, w / (w - 1)):
                P = [(mp.mpf(1), mp.mpf(0)), (mp.mpf(0), mp.mpf(1)), (mp.mpf(1), mp.mpf(1)), (q, mp.mpf(1))]
                if all(abs(cross(P, e) - par[e]) < EPS for e in ((0, 1), (0, 2), (0, 3))) or all(abs(1 / cross(P, e) - par[e]) < EPS for e in ((0, 1), (0, 2), (0, 3))):
                    pts = P
                    break
            assert pts
            X.append(pts)
        # horosphere triangles: side at vertex i opposite j is l_kl / (l_ik l_il); carry one size through the cusp
        side = {}
        todo = [(0, 0, mp.mpf(1))]
        size = {(0, 0): mp.mpf(1)}
        raw = lambda t, i, j: (lambda k, l: abs(det2(X[t][k], X[t][l])) / (abs(det2(X[t][i], X[t][k])) * abs(det2(X[t][i], X[t][l]))))(*[v for v in range(4) if v not in (i, j)])
        for t, i, c in todo:
            for f in range(4):
                if f == i:
                    continue
                t2, p = glue[t][f]
                i2, f2 = p[i], p[f]
                want = c * raw(t, i, f) / raw(t2, i2, f2)
                if (t2, i2) not in size:
                    size[(t2, i2)] = want
                    todo.append((t2, i2, want))
                assert abs(size[(t2, i2)] - want) < EPS * 1000
        assert len(size) == 4 * n
        area = mp.mpf(0)
        for (t, i), c in size.items():
            a, b, d = (c * raw(t, i, j) for j in range(4) if j != i)
            h = (a + b + d) / 2
            area += mp.sqrt(h * (h - a) * (h - b) * (h - d))
        k = 1 / mp.sqrt(area)
        # scaling spinor i by s divides the sides at i by s^2 ... so s = 1 / sqrt(size)
        spin = [[tuple(x / mp.sqrt(k * size[(t, i)]) for x in X[t][i]) for i in range(4)] for t in range(n)]
        T = Tri(glue, spin)
        assert all(abs(abs(det2(T.spin[t][a], T.spin[t][b])) - abs(det2(T.spin[t2][p[a]], T.spin[t2][p[b]]))) < EPS * 1000
                   for t in range(n) for f in range(4) for t2, p in [glue[t][f]] for a in range(4) for b in range(4) if a < b and f not in (a, b))
        return T, res

    @staticmethod
    def edges_close(glue, par):
        for t in range(len(glue)):
            for a, b in itertools.combinations(range(4), 2):
                c, d = [v for v in range(4) if v not in (a, b)]
                pr, cur = mp.mpf(1), (t, a, b, c, d)
                while True:
                    u, a1, b1, c1, d1 = cur
                    pr *= par[u][tuple(sorted((a1, b1)))]
                    u2, p = glue[u][c1]                                      # leave through the face opposite c1, turning about ab
                    cur = (u2, p[a1], p[b1], p[d1], p[c1])
                    if cur == (t, a, b, c, d):
                        break
                if abs(pr - 1) > mp.mpf(10) ** -30:
                    return False
        return True

    def orient(s):
        """the sign of each tetrahedron's vertex order; +1 if Im of the cross ratio is positive"""
        return [1 if mp.im(cross(X, (0, 1))) > 0 else -1 for X in s.spin]

    def fifth(s, t, f):
        """the spinor, in t's frame, of the vertex across face f"""
        t2, p = s.glue[t][f]
        fa = [i for i in range(4) if i != f]
        A, B = [s.spin[t][i] for i in fa], [s.spin[t2][p[i]] for i in fa]
        # B_i = e_i M A_i up to a phase e_i: find the projective map carrying B to A
        c = [det2(A[1], A[2]) / det2(B[1], B[2]), det2(A[2], A[0]) / det2(B[2], B[0]), det2(A[0], A[1]) / det2(B[0], B[1])]
        # A_i = k_i N B_i, det(A_i, A_j) = k_i k_j det(N) det(B_i, B_j); take det N = 1
        k0 = mp.sqrt(c[1] * c[2] / c[0])
        k = [k0, c[2] / k0, c[1] / k0]
        R1 = mp.matrix([[A[0][0] / k[0], A[1][0] / k[1]], [A[0][1] / k[0], A[1][1] / k[1]]])
        R0 = mp.matrix([[B[0][0], B[1][0]], [B[0][1], B[1][1]]])
        N = R1 * R0 ** -1
        w = N * mp.matrix(s.spin[t2][p[f]])
        chk = N * mp.matrix(B[2])
        assert abs(chk[0] * k[2] - A[2][0]) + abs(chk[1] * k[2] - A[2][1]) < EPS * 10 ** 6
        assert all(abs(abs(x) - 1) < EPS * 10 ** 6 for x in k)               # the horospheres agree on the face
        return (w[0], w[1])

    def faces(s):
        return sorted({min((t, f), (s.glue[t][f][0], s.glue[t][f][1][f])) for t in range(len(s.glue)) for f in range(4)})

    def delta(s, t, f, base=0, boost=None):
        X = [s.spin[t][f]] + [s.spin[t][i] for i in range(4) if i != f] + [s.fifth(t, f)]
        if boost is not None:
            X = [tuple(boost * mp.matrix(x)) for x in X]
        V = [mink(x) for x in X]
        G = mp.matrix([[-v[0], v[1], v[2], v[3]] for v in V[:4]])
        n = mp.lu_solve(G, mp.matrix([1, 1, 1, 1]))
        up = -n[0] * V[4][0] + n[1] * V[4][1] + n[2] * V[4][2] + n[3] * V[4][3] - 1
        D = mp.det(mp.matrix([[V[i][c] - V[base][c] for c in range(4)] for i in range(5) if i != base]))
        return abs(D) * (1 if up > 0 else -1)

    def mirrors(s):
        """orientation-reversing automorphisms"""
        o, out = s.orient(), 0
        for t in range(len(s.glue)):
            for p in P4:
                if sgn(p) * o[0] * o[t] != -1:
                    continue
                im, todo, ok = {0: (t, p)}, [0], True
                while todo and ok:
                    a = todo.pop()
                    b, q = im[a]
                    for f in range(4):
                        a2, g = s.glue[a][f]
                        b2, h = s.glue[b][q[f]]
                        inv = [g.index(i) for i in range(4)]
                        r = tuple(h[q[inv[i]]] for i in range(4))
                        if a2 not in im:
                            im[a2] = (b2, r)
                            todo.append(a2)
                        elif im[a2] != (b2, r):
                            ok = False
                            break
                out += ok and len(set(v[0] for v in im.values())) == len(s.glue)
        return out

    def flip(s, t, f):
        """2-3 on the face f of t, between two different tetrahedra"""
        t2, p = s.glue[t][f]
        assert t2 != t
        a, b, c = [i for i in range(4) if i != f]
        five = {"n": s.spin[t][f], "s": s.fifth(t, f), "a": s.spin[t][a], "b": s.spin[t][b], "c": s.spin[t][c]}
        name1 = {f: "n", a: "a", b: "b", c: "c"}
        name2 = {p[f]: "s", p[a]: "a", p[b]: "b", p[c]: "c"}
        keep = [u for u in range(len(s.glue)) if u not in (t, t2)]
        ren = {u: i for i, u in enumerate(keep)}
        new = {}                                                             # each new tetrahedron: vertex names in order
        for i, (x, y) in enumerate((("a", "b"), ("b", "c"), ("c", "a"))):
            new[len(keep) + i] = ["n", "s", x, y]
        outer = {}                                                           # old outer face -> (new tetrahedron, names)
        for u, V in new.items():
            for old, nm, miss, tip in ((t, name1, "s", "n"), (t2, name2, "n", "s")):
                third = next(k for k in "abc" if k not in V)
                g = next(i for i, k in nm.items() if k == third)
                outer[(old, g)] = (u, {i: V.index(k) for i, k in nm.items() if k in V and k != miss}, V.index(miss))
        glue = [[None] * 4 for _ in range(len(keep) + 3)]
        where = lambda u, g: ((ren[u], {i: i for i in range(4) if i != g}, g) if u in ren else outer[(u, g)])
        for u in range(len(s.glue)):
            for g in range(4):
                if (u, g) in ((t, f), (t2, p[f])):
                    continue
                v, q = s.glue[u][g]
                U, mu, gu = where(u, g)
                W, mv, gv = where(v, q[g])
                r = [None] * 4
                for i in range(4):
                    if i != g:
                        r[mu[i]] = mv[q[i]]
                r[gu] = gv
                glue[U][gu] = (W, tuple(r))
        for u, V in new.items():
            for w, V2 in new.items():
                if u != w:
                    sh = next(k for k in "abc" if k in V and k in V2)
                    r = [None] * 4
                    for k in ("n", "s", sh):
                        r[V.index(k)] = V2.index(k)
                    g, g2 = [i for i, k in enumerate(V) if k not in ("n", "s", sh)][0], [i for i, k in enumerate(V2) if k not in ("n", "s", sh)][0]
                    r[g] = g2
                    glue[u][g] = (w, tuple(r))
        return Tri(glue, [s.spin[u] for u in keep] + [[five[k] for k in new[u]] for u in sorted(new)])


def cross(X, e):
    """the cross ratio of the four points, seen from the edge e, oriented"""
    a, b = e
    c, d = {(0, 1): (2, 3), (0, 2): (3, 1), (0, 3): (1, 2)}[e]
    return det2(X[d], X[b]) * det2(X[c], X[a]) / (det2(X[c], X[b]) * det2(X[d], X[a]))


def mink(x):
    a, b = x
    c = a * mp.conj(b)
    return ((abs(a) ** 2 + abs(b) ** 2) / 2, mp.re(c), mp.im(c), (abs(a) ** 2 - abs(b) ** 2) / 2)


def positive(T):
    """glued faces join tetrahedra whose vertex orders match as the gluing maps say, so all are positive or all negative as one object"""
    o = T.orient()
    return all(-sgn(p) * o[t] == o[t2] for t in range(len(T.glue)) for t2, p in T.glue[t])


r6 = lambda x: int(mp.nint(x * 10 ** 6))

# ------------------------------------------------------------------------------------------------ the presentations


def reduce_(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    while len(out) > 1 and out[0] == -out[-1]:
        out = out[1:-1]
    return tuple(out)


def alpha_of(rel):
    """the primitive map to Z, or None if b_1 is not 1"""
    A = [[sum((1 if x > 0 else -1) for x in w if abs(x) == j) for j in (1, 2, 3)] for w in rel]
    c = (A[0][1] * A[1][2] - A[0][2] * A[1][1], A[0][2] * A[1][0] - A[0][0] * A[1][2], A[0][0] * A[1][1] - A[0][1] * A[1][0])
    g = mp.libmp.libintmath.gcd(mp.libmp.libintmath.gcd(abs(c[0]), abs(c[1])), abs(c[2])) if any(c) else 0
    return tuple(x // g for x in c) if g else None


def fox(w, j, al):
    out, h = {}, 0
    for x in w:
        e = al[abs(x) - 1]
        if x > 0:
            if x == j:
                out[h] = out.get(h, 0) + 1
            h += e
        else:
            h -= e
            if -x == j:
                out[h] = out.get(h, 0) - 1
    return out


def monic(rel, al):
    """leading and trailing coefficients of the Alexander polynomial, from a 2 x 2 minor (the factor (t^a - 1)/(t - 1) is monic at both ends)"""
    k = next(j for j in (1, 2, 3) if al[j - 1])
    a, b = [j for j in (1, 2, 3) if j != k]
    M = [[fox(w, j, al) for j in (a, b)] for w in rel]
    d = {}
    for (p, q, s) in ((M[0][0], M[1][1], 1), (M[0][1], M[1][0], -1)):
        for i, u in p.items():
            for j, v in q.items():
                d[i + j] = d.get(i + j, 0) + s * u * v
    d = {i: v for i, v in d.items() if v}
    return bool(d) and abs(d[min(d)]) == 1 and abs(d[max(d)]) == 1


def collapse(rel, al, up):
    cnt = []
    for w in rel:
        h, st = 0, []
        for x in w:
            h2 = h + (al[abs(x) - 1] if x > 0 else -al[abs(x) - 1])
            st.append((abs(x), max(h, h2) if up else min(h, h2)))
            h = h2
        M = (max if up else min)(s for _, s in st)
        cnt.append([sum(1 for j, s in st if j == g and s == M) for g in (1, 2, 3)])
    return any(al[i3 - 1] and cnt[r1][i1 - 1] == 1 and cnt[1 - r1][i1 - 1] == 0 and cnt[1 - r1][i2 - 1] == 1
               for r1 in (0, 1) for i1, i2, i3 in itertools.permutations((1, 2, 3)))


MOVES = [(i, e * j, left) for i in (1, 2, 3) for j in (1, 2, 3) if i != j for e in (1, -1) for left in (False, True)]


def move(rel, m):
    i, j, left = m
    sub = {i: (j, i) if left else (i, j), -i: (-i, -j) if left else (-j, -i)}
    return tuple(reduce_([y for x in w for y in sub.get(x, (x,))]) for w in rel)


def fibres(rel, depth=2):
    """(upward, downward) reached within the depth, not necessarily after the same moves"""
    up = down = False
    level, seen = [rel], {rel}
    for d in range(depth + 1):
        for r in level:
            if all(r):
                al = alpha_of(r)
                up, down = up or collapse(r, al, True), down or collapse(r, al, False)
            if up and down:
                return True, True, d
        level = [q for q in {move(r, m) for r in level for m in MOVES} if q not in seen and sum(map(len, q)) <= 45] if d < depth else []
        seen |= set(level)
    return up, down, None


def single(rel, depth=2):
    """is there one presentation within the depth that collapses at both ends?"""
    level, seen = [rel], {rel}
    for d in range(depth + 1):
        for r in level:
            if all(r):
                al = alpha_of(r)
                if collapse(r, al, True) and collapse(r, al, False):
                    return True
        level = [q for q in {move(r, m) for r in level for m in MOVES} if q not in seen and sum(map(len, q)) <= 45] if d < depth else []
        seen |= set(level)
    return False


def words(p):
    return tuple(reduce_([(ord(c.lower()) - 96) * (1 if c.islower() else -1) for c in w]) for w in p)


# ------------------------------------------------------------------------------------------------
def geometry(data, plant=None):
    r, info = {}, {}
    ok2 = ok3 = True
    conc, tri, comb = {}, {}, {}
    B = mp.matrix([[mp.mpc("1.3", "0.4"), mp.mpc("0.2", "-0.7")], [mp.mpc("-0.5", "0.1"), 0]])
    B[1, 1] = (1 + B[0, 1] * B[1, 0]) / B[0, 0]
    for m in data["mirror"]:
        T, res = Tri.build(m)
        tri[m["name"]] = T
        ok2 &= res < mp.mpf(10) ** -40 and positive(T)
        D = []
        for t, f in T.faces():
            d = T.delta(t, f)
            D.append((d, t, f))
            t2, p = T.glue[t][f]
            others = [T.delta(t, f, base=k) for k in range(1, 5)] + [T.delta(t2, p[f]), T.delta(t, f, boost=B)]
            ok3 &= all(abs(x - d) < EPS * 10 ** 4 for x in others)
        conc[m["name"]] = sorted(r6(d) for d, _, _ in D if d < mp.mpf(10) ** -20)
        comb[m["name"]] = T.mirrors()
    names = list(tri)
    conv = [n for n in names if not conc[n]]
    r["E2"] = bool(ok2 and len(conv) == 18 and all(comb[n] > 0 for n in conv) and conc.get("s725") == conc.get("s726") == [-11742058] * 2
                   and comb["s725"] == 0 and comb["s726"] > 0)
    r["E3"] = bool(ok3)
    end = {}
    for n in ("s725", "s726"):
        T, k = tri[n], 0
        while k < 12:
            D = sorted((T.delta(t, f), t, f) for t, f in T.faces())
            bad = [(d, t, f) for d, t, f in D if d < mp.mpf(10) ** -20 and T.glue[t][f][0] != t]
            if not bad:
                break
            T = T.flip(*bad[0][1:])
            k += 1
        end[n] = (k, len(T.glue), len(T.faces()), r6(D[0][0]), T.mirrors(), positive(T))
        tri[n + "'"] = T
    want = (4, 10, 20, 2429249 + (1 if plant == "delta" else 0), 4, True)
    r["E4"] = all(v == want for v in end.values())
    cen = data["census"]
    amp = [x[0] for x in cen if x[4]]
    proved = [n for n in names if comb[n] or (n + "'" in tri and tri[n + "'"].mirrors())]
    chir = 0
    for name, N, a, b, am in cen:
        t, u = reduced(complex(a, b)), reduced(complex(-a, b))
        chir += abs(t - u) > 1e-6
        if am and abs(t - u) > 1e-6:
            r["E1"] = False
    cnt = {k: sum(1 for x in cen if x[4] and x[1] == k) for k in range(2, 7)}
    r["E1"] = r.get("E1", True) and len(cen) == 1199 and amp == TWENTY == proved and cnt == {2: 2, 3: 0, 4: 4, 5: 0, 6: 14}
    print("  report: mirror automorphisms on the stored triangulations %s" % comb)
    print("  report: ends of the flips (flips, tetrahedra, faces, least 1e6 Delta, mirrors, positive): %s" % end)
    print("  report: chiral by the cusp's shape alone: %d of the 1179 others; the rest by SnapPy's answer" % chir)
    return r


def reduced(t):
    for _ in range(100):
        t = complex(t.real - round(t.real), t.imag)
        if abs(t) >= 1 - 1e-12:
            break
        t = -1 / t
    if abs(abs(t.real) - 0.5) < 1e-9:                                        # the edges of the domain are glued
        t = complex(0.5, t.imag)
    if abs(abs(t) - 1) < 1e-9 and t.real < 0:
        t = -1 / t
    return t


def presentations(data, plant=None):
    kinds, up, dn, depth, nup, one = {"two": [], "monic": 0, "not": 0}, 0, 0, {}, 0, 0
    for name, rel in data["three_generators"]:
        rel = words(rel)
        al = alpha_of(rel)
        if al is None:
            kinds["two"].append(name)
            continue
        mo = monic(rel, al)
        kinds["monic" if mo else "not"] += 1
        u, d, k = fibres(rel, 0 if plant == "depth" else 2)
        if mo:
            up, dn = up + u, dn + d
            depth[k] = depth.get(k, 0) + 1
            one += single(rel, 0 if plant == "depth" else 2)
        else:
            nup += u or d
    print("  report: %s ; monic: collapse upward %d, downward %d, both reached at depth %s ; non-monic with either: %d" % (kinds, up, dn, depth, nup))
    print("  report: one presentation collapses at both ends on %d of the monic" % one)
    return {"E7": one == 103 and kinds["monic"] == 112, "E5": len(data["three_generators"]) == 158 and kinds == {"two": ["s789"], "monic": 112, "not": 45}, "E6": up == dn == 112 and nup == 0}


def main():
    data = json.loads(pathlib.Path(__file__).with_name("q0263_input.json").read_text())
    if "--control" in sys.argv:
        got = {"least Delta off by one": not geometry(data, "delta")["E4"], "no moves allowed": not presentations(data, "depth")["E6"]}
        bad = json.loads(json.dumps(data))
        next(x for x in bad["census"] if x[0] == "s725")[4] = False
        got["s725 called chiral"] = not geometry(bad)["E1"]
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    r = geometry(data)
    r.update(presentations(data))
    for k in sorted(r):
        print("DECISIVE: %s holds: %s" % (k, bool(r[k])))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (E1 to E7): %s" % all(r.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
