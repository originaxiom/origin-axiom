"""sm3 (fam1-v1-unset-06), Q0263: the canonical (Epstein-Penner) decomposition by flips, on spinors.

Each tetrahedron keeps four spinors (a, b), one per ideal vertex, scaled so that |det(s_u, s_w)| = exp(d/2), d the signed
distance between the horoballs; the light-cone vector of (a, b) is the card's. A face's gluing is the Moebius map between
the two spinor triples (the scales then agree up to a phase). The code runs on floats or on mpmath numbers."""
import itertools
import mpmath as mp
import hyp


def det2(u, v):
    return u[0] * v[1] - u[1] * v[0]


def light(s):
    a, b = s
    x, y = abs(a) ** 2, abs(b) ** 2
    c = a * b.conjugate()
    return ((x + y) / 2, c.real, c.imag, (x - y) / 2)


def det(M):
    if len(M) == 1:
        return M[0][0]
    return sum((-1) ** j * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(len(M)) if M[0][j] != 0)


def lift_det(P, base=0):
    """the 4 x 4 determinant of the differences of five vectors from one of them"""
    o = P[base]
    return det([tuple(x - y for x, y in zip(p, o)) for k, p in enumerate(P) if k != base])


def delta(P):
    """the signed determinant of the card for v0..v3 and v4: the sign of <n, v4> - 1, an affine function that vanishes on
    v0..v3 and is -1 at the origin"""
    zero = (0 * P[0][0],) * 4
    d, d0 = lift_det(P), lift_det(P[:4] + [zero])
    return abs(d) if (d > 0) != (d0 > 0) else -abs(d)


class Tri:
    def __init__(self, tets, z, exact):
        self.exact, self.flats = exact, False                            # flats: allow a flat tetrahedron on the way
        n = len(tets)
        cv = (lambda x: x) if exact else complex
        S = {t: [tuple(cv(x) for x in p) for p in hyp.corners(z[t])] for t in range(n)}
        self.glue = {(t, f): (T["nb"][f], T["gl"][f]) for t, T in enumerate(tets) for f in range(4)}
        self.S = S
        # horoball scales: c[t, v], one cusp
        c = {(0, 0): 1}
        todo = [(0, 0)]
        for t, v in todo:
            for f in range(4):
                if f == v:
                    continue
                u, g = self.glue[t, f]
                if (u, g[v]) not in c:
                    A = self.face(t, f)
                    w = self.act(A, S[u][g[v]])
                    s = S[t][v]
                    k = max((0, 1), key=lambda i: abs(s[i]))
                    c[u, g[v]] = c[t, v] / abs(w[k] / s[k])
                    todo.append((u, g[v]))
        assert len(c) == 4 * n
        self.S = {t: [(c[t, v] * p[0], c[t, v] * p[1]) for v, p in enumerate(S[t])] for t in S}
        ar = self.area()
        k = mp.sqrt(mp.sqrt(ar)) if exact else ar ** 0.25
        self.S = {t: [(k * p[0], k * p[1]) for p in ps] for t, ps in self.S.items()}
        self.next = n

    def side(self, t, v, u, w):
        s = self.S[t]
        return abs(det2(s[u], s[w])) / abs(det2(s[v], s[u])) / abs(det2(s[v], s[w]))

    def area(self):
        tot = 0
        for t in self.S:
            for v in range(4):
                a, b, c = (self.side(t, v, *p) for p in itertools.combinations([x for x in range(4) if x != v], 2))
                h = (a + b + c) / 2
                x = h * (h - a) * (h - b) * (h - c)
                tot += mp.sqrt(x) if self.exact else max(x, 0) ** 0.5
        return tot

    @staticmethod
    def act(A, p):
        return (A[0] * p[0] + A[1] * p[1], A[2] * p[0] + A[3] * p[1])

    def face(self, t, f):
        u, g = self.glue[t, f]
        vs = [v for v in range(4) if v != f]

        def frame(p, q, r):
            d = det2(p, q)
            a, b = det2(r, q) / d, det2(p, r) / d
            return (a * p[0], b * q[0], a * p[1], b * q[1])
        A, B = frame(*[self.S[t][v] for v in vs]), frame(*[self.S[u][g[v]] for v in vs])
        dB = B[0] * B[3] - B[1] * B[2]
        M = hyp.mul(A, (B[3] / dB, -B[1] / dB, -B[2] / dB, B[0] / dB))
        d = M[0] * M[3] - M[1] * M[2]
        s = mp.sqrt(d) if self.exact else d ** 0.5
        return tuple(x / s for x in M)

    def across(self, t, f):
        """the developed fifth spinor beyond the face"""
        u, g = self.glue[t, f]
        return self.act(self.face(t, f), self.S[u][g[f]])

    def five(self, t, f):
        return [light(self.S[t][v]) for v in range(4)] + [light(self.across(t, f))]

    def deltas(self):
        out = {}
        for (t, f), (u, g) in self.glue.items():
            if (u, g[f]) not in out:
                out[t, f] = delta(self.five(t, f))
        return out

    def shape(self, t):
        a, b, c, d = self.S[t]                                           # oo, 0, 1, z
        return det2(d, b) * det2(a, c) / (det2(c, b) * det2(a, d))

    def replace(self, old, new, P):
        """old: {tet: labels of its four vertices}; new: lists of four labels; P: label -> spinor"""
        home = {}
        ids = []
        for lab in new:
            i, self.next = self.next, self.next + 1
            ids.append(i)
            self.S[i] = [P[x] for x in lab]
            for f in range(4):
                home.setdefault(frozenset(lab[:f] + lab[f + 1:]), []).append((i, f, lab))
        outer = {}
        for t, lab in old.items():
            for f in range(4):
                key = frozenset(lab[:f] + lab[f + 1:])
                if len(home.get(key, [])) == 1:
                    outer[t, f] = home[key][0]
        fresh = {}
        for (t, f), (i, k, lab) in outer.items():
            u, g = self.glue[t, f]
            to = {old[t][v]: g[v] for v in range(4) if v != f}           # label -> vertex of the old neighbour
            if (u, g[f]) in outer:
                j, m, lab2 = outer[u, g[f]]
                to = {x: lab2.index(old[u][v]) for x, v in to.items()}
                fresh[i, k] = (j, tuple(m if v == k else to[lab[v]] for v in range(4)))
            else:
                perm = tuple(g[f] if v == k else to[lab[v]] for v in range(4))
                fresh[i, k] = (u, perm)
                back = [0] * 4
                for a, b in enumerate(perm):
                    back[b] = a
                fresh[u, g[f]] = (i, tuple(back))
        for hs in home.values():
            if len(hs) == 2:
                (i, k, a), (j, m, b) = hs
                fresh[i, k] = (j, tuple(m if v == k else b.index(a[v]) for v in range(4)))
                fresh[j, m] = (i, tuple(k if v == m else a.index(b[v]) for v in range(4)))
        for t in old:
            del self.S[t]
            for f in range(4):
                del self.glue[t, f]
        self.glue.update(fresh)
        return ids

    def orient(self, lab, P):
        """labels ordered so that the shape has positive imaginary part; also |Im|'s size"""
        a, b, c, d = (P[x] for x in lab)
        z = det2(d, b) * det2(a, c) / (det2(c, b) * det2(a, d))
        return (list(lab), z.imag) if z.imag > 0 else ([lab[1], lab[0], lab[2], lab[3]], z.imag)

    def flip23(self, t, f, force=False):
        u, g = self.glue[t, f]
        if u == t:
            return False
        P = {v: self.S[t][v] for v in range(4)}
        P[4] = self.across(t, f)
        old = {t: [0, 1, 2, 3], u: [None] * 4}
        for v in range(4):
            old[u][g[v]] = 4 if v == f else v
        vs = [v for v in range(4) if v != f]
        new = []
        for i in range(3):
            lab = [f, 4, vs[(i + 1) % 3], vs[(i + 2) % 3]]
            a, b, c, d = (P[x] for x in lab)
            z = det2(d, b) * det2(a, c) / (det2(c, b) * det2(a, d))
            new.append((lab, z.imag))
        if sum(w for _, w in new) < 0:
            new = [([l[1], l[0], l[2], l[3]], -w) for l, w in new]
        low = min(w for _, w in new)
        if low < (-1e-9 if self.flats else 1e-9):                        # the new edge misses the face
            return False
        self.replace(old, [l for l, _ in new], P)
        return True

    def flip32(self, t, f):
        """a 3-2 move at an edge of degree 3 lying on the face"""
        for e in itertools.combinations([v for v in range(4) if v != f], 2):
            a, b = [v for v in range(4) if v not in e]
            u, g = self.glue[t, a]
            w, h = self.glue[t, b]
            if len({t, u, w}) < 3:
                continue
            # degree 3: crossing u away from t leads to w
            x, k = self.glue[u, g[b]]
            if x != w or {k[g[e[0]]], k[g[e[1]]]} != {h[e[0]], h[e[1]]} or k[g[e[0]]] != h[e[0]]:
                continue
            P = {v: self.S[t][v] for v in range(4)}
            P[4] = self.across(t, a)
            old = {t: [0, 1, 2, 3], u: [None] * 4, w: [None] * 4}
            for v in range(4):
                old[u][g[v]] = 4 if v == a else v
                old[w][h[v]] = 4 if v == b else v
            q = self.across(t, b)
            if abs(det2(q, P[4])) > 1e-6 * abs(q[0] * P[4][1]) + 1e-6:
                continue
            tri3 = [a, b, 4]
            l1, s1 = self.orient([e[0]] + tri3, P)
            l2, s2 = self.orient([e[1]] + tri3, P)
            if min(abs(s1), abs(s2)) < 1e-9 or (s1 > 0) == (s2 > 0):
                continue
            self.replace(old, [l1, l2], P)
            return True
        return False

    def canonize(self, only23=False, eps=1e-9):
        n23 = n32 = 0
        for _ in range(400):
            bad = sorted((d, k) for k, d in self.deltas().items() if d < -eps)
            if not bad:
                return n23, n32
            for d, (t, f) in bad:
                if self.glue[t, f][0] != t and self.flip23(t, f):
                    n23 += 1
                    break
                if not only23 and self.flip32(t, f):
                    n32 += 1
                    break
            else:
                return None
        return None

    def isos(self, odd=True, with_shapes=False):
        """the combinatorial self-maps that reverse (odd) or keep the orientation"""
        ids = sorted(self.S)
        out = []
        for t in ids:
            for p in itertools.permutations(range(4)):
                par = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2
                if par != (1 if odd else 0):
                    continue
                m, todo, good = {ids[0]: (t, p)}, [ids[0]], True
                for s in todo:
                    u, q = m[s]
                    for f in range(4):
                        x, g = self.glue[s, f]
                        y, h = self.glue[u, q[f]]
                        r = [0] * 4
                        for v in range(4):
                            r[g[v]] = h[q[v]]
                        r = tuple(r)
                        if x in m:
                            good &= m[x] == (y, r)
                        else:
                            m[x] = (y, r)
                            todo.append(x)
                    if not good:
                        break
                if good:
                    out.append(m)
        return out
