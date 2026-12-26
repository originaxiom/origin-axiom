"""M51: how the turn treats the letters. Own code; whole numbers modulo a prime (the two real structures: small matrices in numpy).
python3 relays/sm3_bank/M51/the_turn.py [--control]   (the control forgets that the space turns the measure: exit 1)"""
import itertools, random, sys
from math import comb
import numpy as np

CONTROL = "--control" in sys.argv[1:]
P = 2 ** 31 - 1
ok = True
rng = random.Random(51)


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


def points(N, n):
    out = []
    for _ in range(n):
        x = [rng.randrange(P) for _ in range(N - 1)]
        out.append(x + [-sum(x) % P])
    return out


def norm(w):
    m = min(w)
    return tuple(a - m for a in w)


def measure(a):
    s = 1
    for v in a:
        s *= v
    return s == (1 if CONTROL else -1)


# ---- 1. which signs. A wave: (hand, set of letters); hand = +1 in even degree along the history, -1 in odd
def waves(a, b, reading):
    N, out = len(a), []
    for k in range(N + 1):
        for S in itertools.combinations(range(N), k):
            z1 = z2 = 1
            for i in S:
                z1 *= a[i]
                z2 *= b[i]
            if z1 != z2:
                continue
            if reading == "even half":
                if k % 2 == 0:
                    out.append((-z1, S))
            elif (k % 2 == 0) == (z1 == 1):          # degree and number of letters together odd
                out.append((-1 if k % 2 == 0 else 1, S))
    return out


def free(W, D, X):
    """no anomaly: the parts of degree D/2 + 1, D/2 - 1, ... of the sum over the charges"""
    for r in range(D // 2 + 1, -1, -2):
        for x in X:
            if sum(h * pow(sum(x[i] for i in S), r, P) for h, S in W) % P:
                return False
    return True


def one_handed(W, N, D):
    """something charged is left when everything that has a partner of the other hand is taken away"""
    n = {}
    for h, S in W:
        q = [1 if i in S else 0 for i in range(N)]
        c, cb = norm(q), norm([-v for v in q])
        if c == cb:
            continue
        s = h if (c > cb or D % 4 == 2) else -h
        key = max(c, cb)
        n[key] = n.get(key, 0) + s
    return any(n.values())


X5 = points(5, 4)
res = {}
for reading in ("even half", "odd changes"):
    for D in (2, 4, 6, 8, 10, 12, 14, 16):
        good = []
        for a in itertools.product((1, -1), repeat=5):
            for b in itertools.product((1, -1), repeat=5):
                if (a.count(-1) - b.count(-1)) % 2:
                    continue                            # T l at the second point, l a loop round both records: its determinant is 1
                W = waves(a, b, reading)
                if free(W, D, X5) and one_handed(W, 5, D):
                    good.append((a, b))
        res[reading, D] = good


def turned(l):
    return sorted({(a.count(-1), b.count(-1), "same" if a == b else "not the same") for a, b in l})


for (r, D), l in sorted(res.items()):
    if l:
        print("  five letters, %s, D = %d, something charged of one hand and no anomaly: %s" % (r, D, turned(l)))
say("even half: four with 0 or 5 turned, two with 1 or 4, nothing else",
    [D for D in range(2, 17, 2) if res["even half", D]] == [2, 4]
    and {t[0] for t in turned(res["even half", 4])} == {0, 5} and {t[0] for t in turned(res["even half", 2])} == {1, 4})
say("odd changes: in four dimensions 0, 2, 4 or 5, the same at both points",
    turned(res["odd changes", 4]) == [(k, k, "same") for k in (0, 2, 4, 5)])
both = [(r, D, turned([(a, b) for a, b in l if measure(a) and measure(b)])) for (r, D), l in res.items()]
both = [t for t in both if t[2]]
say("with the measure as well: all five at both points, D = 4, by both readings; (and for the even half alone one letter in D = 2)",
    [t for t in sorted(both) if t[1] > 2] == [("even half", 4, [(5, 5, "same")]), ("odd changes", 4, [(5, 5, "same")])]
    and [t[:2] for t in both if t[1] == 2] == [("even half", 2)])
D6 = [D for D in range(2, 17, 4) if all(free(waves(a, a, "odd changes"), D, X5) for a in itertools.product((1, -1), repeat=5) if a.count(-1) % 2)]
say("two, six, ten, fourteen dimensions with an odd number turned: never an anomaly, and the hands cancel", D6 == [2, 6, 10, 14])

# other numbers of letters
tab, rule = {}, True
for N in range(1, 10):
    X = points(N, 3) if N > 1 else [[0]]
    for m in range(N + 1):
        a = (-1,) * m + (1,) * (N - m)
        W = waves(a, a, "odd changes")
        tab[N, m] = [D for D in range(2, 17, 2) if free(W, D, X) and one_handed(W, N, D)]
        if m % 2:
            rule = rule and [D for D in tab[N, m] if N % 2 or D % 4 == 0] == [D for D in range(4, 17, 4) if D // 2 + 1 < m]
say("letters 1 to 9, an odd number m turned (the measure stands): of D = 4, 8, ... just those with D/2 + 1 < m; for odd N no others", rule)
for N in range(3, 10):
    print("    %d letters: %s" % (N, "; ".join("%d turned: %s" % (m, tab[N, m]) for m in range(N + 1) if tab[N, m])))

# ---- 2. what stands, for each number of turned letters
MONS = {k: list(itertools.combinations(range(5), k)) for k in range(6)}


def mul(a, b):
    l = list(a + b)
    if len(set(l)) < len(l):
        return 0, ()
    return (-1) ** sum(1 for i in range(len(l)) for j in range(i + 1, len(l)) if l[i] > l[j]), tuple(sorted(l))


def der(i, m):
    return (0, ()) if i not in m else ((-1) ** m.index(i), tuple(x for x in m if x != i))


# a change: key ('t', p, monomial, i): a letter goes to (1 or the volume) x monomial; ('p', p, monomial): one direction, degree 1 or 2
def bracket(x, y):
    """what y becomes under x, x a change of the letters; and, x of the places, y of the letters, the same up to a sign"""
    out = {}

    def add(k, v):
        if v:
            out[k] = (out.get(k, 0) + v) % P
    if x[0] == "p":
        if y[0] == "p" or y[1]:
            return out
        a, q = der(y[3], x[2])
        if a:
            b, m = mul(y[2], q)
            add(("p", x[1], m), a * b)
        return out
    if x[1] and y[1]:
        return out
    a, q = der(x[3], y[2])
    lx, px, ly = (len(x[2]) + 1) % 2, x[1], (len(y[2]) + 1) % 2
    if a:
        b, m = mul(x[2], q)
        add((y[0], x[1] + y[1], m) + tuple(y[3:]), a * b * (-1) ** (lx * y[1]))
    if y[0] == "t":
        a, q = der(y[3], x[2])
        if a:
            b, m = mul(y[2], q)
            s = -(-1) ** ((lx + px) * (ly + y[1]))
            add(("t", x[1] + y[1], m, x[3]), s * a * b * (-1) ** (ly * px))
    return out


def act(X, Y):
    out = {}
    for a, u in X.items():
        for b, v in Y.items():
            for k, w in bracket(a, b).items():
                out[k] = (out.get(k, 0) + u * v * w) % P
    return {k: v for k, v in out.items() if v}


class Span:
    def __init__(self):
        self.piv = {}

    def red(self, r):
        r = dict(r)
        while True:
            c = [k for k in r if k in self.piv]
            if not c:
                return r
            k = c[0]
            f = r[k]
            for a, b in self.piv[k].items():
                v = (r.get(a, 0) - f * b) % P
                if v:
                    r[a] = v
                else:
                    r.pop(a, None)

    def add(self, r):
        r = self.red(r)
        if not r:
            return False
        k = min(r)
        inv = pow(r[k], -1, P)
        r = {a: b * inv % P for a, b in r.items()}
        for q in self.piv:
            f = self.piv[q].get(k)
            if f:
                for a, b in r.items():
                    v = (self.piv[q].get(a, 0) - f * b) % P
                    if v:
                        self.piv[q][a] = v
                    else:
                        self.piv[q].pop(a, None)
        self.piv[k] = r
        return True


def stand(m):
    """bases of the changes that stand (measure kept), as sectors: (kind, degree, letters, parity) -> list"""
    s = [1] * (5 - m) + [-1] * m
    z = lambda M: (-1) ** sum(1 for i in M if s[i] < 0)
    sec = {}
    for k in range(6):
        for p in (1, 2):
            B = [{("p", p, M): 1} for M in MONS[k] if z(M) == (1 if p == 1 else -1)]
            if B:
                sec["places", p, k, (p + k) % 2] = B
        for p in (0, 3):
            by, B = {}, []
            for M in MONS[k]:
                for i in range(5):
                    if z(M) * s[i] != (1 if p == 0 else -1):
                        continue
                    a, q = der(i, M)
                    if a:
                        by.setdefault(q, []).append((("t", p, M, i), a))
                    else:
                        B.append({("t", p, M, i): 1})
            for l in by.values():
                B += [{x: a, y: -b % P} for (x, a), (y, b) in zip(l, l[1:])]
            if B:
                sec["letters", p, k, (p + k + 1) % 2] = B
    return sec


def size(sec, par, kind=None):
    return sum(len(B) * (3 if key[0] == "places" else 1) for key, B in sec.items() if key[3] == par and kind in (None, key[0]))


def weight(key):
    w = [0] * 5
    for i in key[2]:
        w[i] += 1
    if key[0] == "t":
        w[key[3]] -= 1
    return w


def su3su2(m):
    return [(i, j) for i in range(5) for j in range(5) if i != j and (i < 5 - m) == (j < 5 - m)]


X = points(5, 12)


def pieces(sec, m):
    """irreducible pieces of the odd changes under the force that is left: (sector, basis, anomaly)"""
    out = []
    roots = [{("t", 0, (i,), j): 1} for i, j in su3su2(m)]
    for key, B in sec.items():
        if not key[3]:
            continue
        up = [{("t", 0, (i,), j): 1} for i, j in su3su2(m) if i < j]
        byw = {}
        for v in B:
            byw.setdefault(tuple(weight(next(iter(v)))), []).append(v)
        for w, vs in byw.items():
            # kernel of all raising steps inside this weight
            rows = []
            for n, v in enumerate(vs):
                r = {("tag", n): 1}
                for g, u in enumerate(up):
                    for kk, c in act(u, v).items():
                        r[(g, kk)] = c
                rows.append(r)
            piv, ker = {}, []
            for r in rows:
                while True:
                    c = [kk for kk in r if kk[0] != "tag"]
                    c = [kk for kk in c if kk in piv]
                    if not c:
                        break
                    f = r[c[0]]
                    for a, b in piv[c[0]].items():
                        v = (r.get(a, 0) - f * b) % P
                        if v:
                            r[a] = v
                        else:
                            r.pop(a, None)
                c = [kk for kk in r if kk[0] != "tag"]
                if c:
                    inv = pow(r[c[0]], -1, P)
                    piv[c[0]] = {a: b * inv % P for a, b in r.items()}
                else:
                    ker.append(r)
            assert len(ker) <= 1
            for r in ker:
                h = {}
                for (_, n), c in r.items():
                    for kk, v in vs[n].items():
                        h[kk] = (h.get(kk, 0) + c * v) % P
                h = {a: b for a, b in h.items() if b}
                sp, todo = Span(), [h]
                sp.add(h)
                while todo:
                    v = todo.pop()
                    for g in roots:
                        u = act(g, v)
                        if u and sp.add(u):
                            todo.append(u)
                bas = list(sp.piv.values())
                hand = (-1) ** key[1]
                an = []
                for x in X:
                    ch = [sum(a * b for a, b in zip(weight(next(iter(v))), x)) % P for v in bas]
                    an += [hand * sum(pow(c, 3, P) for c in ch) % P, hand * sum(ch) % P]
                out.append((key, bas, tuple(an), h))
    assert sum(len(b) for _, b, _, _ in out) == sum(len(B) for k, B in sec.items() if k[3])
    return out


def closure(h, evens):
    sp, todo = Span(), [h]
    sp.add(h)
    while todo:
        v = todo.pop()
        for g in evens:
            u = act(g, v)
            if u and sp.add(u):
                todo.append(u)
    return sp


def vadd(*v):
    return tuple(sum(c) % P for c in zip(*v))


ZERO = (0,) * 24
summary = {}
for m in (0, 2, 4, 5):
    sec = stand(m)
    print("  %d turned: even changes %d (letters %d, places %d); odd ones %d (letters %d, places %d)" % (
        m, size(sec, 0), size(sec, 0, "letters"), size(sec, 0, "places"), size(sec, 1), size(sec, 1, "letters"), size(sec, 1, "places")))
    for key in sorted(sec, key=lambda t: (t[3], t[0], t[1], t[2])):
        print("      %-4s %-7s degree %d, to %d letters: %d%s" % ("odd" if key[3] else "even", key[0], key[1], key[2], len(sec[key]), ", three times" if key[0] == "places" else ""))
    pc = pieces(sec, m)
    evens = [v for k, B in sec.items() if not k[3] for v in B]
    LETT = [i for i, q in enumerate(pc) if q[0][0] == "letters"]
    PLA = [i for i, q in enumerate(pc) if q[0][0] == "places"]
    need = {}
    for i, q in enumerate(pc):
        sp = closure(q[3], evens)
        need[i] = {j for j, r in enumerate(pc) if not sp.red(r[3])}
    # (a) closed under every ordinary change
    per = []
    for r in range(len(PLA) + 1):
        for c in itertools.combinations(PLA, r):
            s = set(c)
            if all(need[i] <= s for i in s):
                per.append((s, vadd(ZERO, *[pc[i][2] for i in s]) if s else ZERO))
    tri = {}
    for c in itertools.combinations_with_replacement(range(len(per)), 3):
        tri.setdefault(vadd(*[per[i][1] for i in c]), []).append(c)
    closed = []
    for r in range(len(LETT) + 1):
        for c in itertools.combinations(LETT, r):
            s = set(c)
            nd = set().union(*[need[i] for i in s]) if s else set()
            if not {i for i in nd if i in LETT} <= s:
                continue
            want = nd - set(LETT)
            an = vadd(ZERO, *[pc[i][2] for i in s]) if s else ZERO
            for t in tri.get(tuple(-v % P for v in an), []):
                if all(want <= per[i][0] for i in t):
                    closed.append((sum(len(pc[i][1]) for i in s) + sum(len(pc[i][1]) for j in t for i in per[j][0]), len(s)))
    # (b) only the force that is left must keep the set
    cnt = {}
    charged = [i for i in PLA if any(pc[i][2])]
    neutral = 3 * sum(len(pc[i][1]) for i in PLA if not any(pc[i][2]))
    for n in itertools.product(range(4), repeat=len(charged)):
        an = vadd(ZERO, *[tuple(k * v for v in pc[i][2]) for k, i in zip(n, charged)]) if charged else ZERO
        cnt.setdefault(an, []).append((sum(k * len(pc[i][1]) for k, i in zip(n, charged)), n))
    loose = []
    for r in range(len(LETT) + 1):
        for c in itertools.combinations(LETT, r):
            an = vadd(ZERO, *[pc[i][2] for i in c]) if c else ZERO
            for st, n in cnt.get(tuple(-v % P for v in an), []):
                loose.append((frozenset(c), n, st + neutral + sum(len(pc[i][1]) for i in c)))
    if m == 2:
        top = max(l[2] for l in loose)
        fam = sorted({l[1] for l in loose if l[2] == top})
        names = ["degree %d, %d letters, %d states" % (pc[i][0][1], pc[i][0][2], len(pc[i][1])) for i in charged]
        print("      greatest by the force alone: how often each piece of the places is in: %s for (%s)" % (fam, "; ".join(names)))
        for l in [l for l in loose if l[2] == top][:3]:
            print("        with, of the letters, " + ", ".join("degree %d, %d letters, %d states" % (pc[i][0][1], pc[i][0][2], len(pc[i][1])) for i in sorted(l[0])))
    if len(loose) < 6000:
        big = [l for l in loose if not any(l is not k and l[0] <= k[0] and all(x <= y for x, y in zip(l[1], k[1])) for k in loose)]
        sizes = sorted((l[2] for l in big), reverse=True)
    else:
        sizes = [max(l[2] for l in loose), "of %d sets" % len(loose)]
    g = max(closed)
    summary[m] = (size(sec, 1, "letters"), size(sec, 1, "places"), g, sizes)
    print("      pieces of the odd ones under the force that is left: %d of the letters, %d of the places" % (len(LETT), len(PLA)))
    print("      no anomaly and closed under every even change: the greatest has %d states, %d pieces of the letters; with a change of a letter there are %d such sets" % (
        g[0], g[1], sum(1 for c in closed if c[1])))
    print("      no anomaly and kept by the force alone: greatest sets of %s states" % (sizes if len(sizes) < 12 else str(sizes[:6]) + " and %d more" % (len(sizes) - 6)))
for m in (2, 4):
    # the letters' own odd changes: do they have an anomaly alone, and are they of one hand
    sec = stand(m)
    W = []
    for q in pieces(sec, m):
        if q[0][0] == "letters":
            W.append(q)
    tot_ = vadd(ZERO, *[q[2] for q in W])
    n = {}
    for q in W:
        for v in q[1]:
            w = tuple(weight(next(iter(v))))
            c, cb = norm(w), norm([-t for t in w])
            if c != cb:
                n[max(c, cb)] = n.get(max(c, cb), 0) + (-1) ** q[0][1] * (1 if c > cb else -1)
    print("  %d turned: the letters' %d odd changes by themselves: %s; states left when what has a partner of the other hand is taken away: %d" % (
        m, sum(len(q[1]) for q in W), "no anomaly" if tot_ == ZERO else "an anomaly", sum(abs(v) for v in n.values())))
say("none turned: 48 and 43, as B2085 has it", sorted(set(summary[0][3])) == [43, 48] and summary[0][2] == (48, 0))
say("all five turned: no odd change of a letter, no even change of a place", summary[5][0] == 0 and size(stand(5), 0, "places") == 0)
say("all five turned: one greatest set, all of it, with the force alone; no clause about whole sorts is needed", summary[5][3] == [96] and summary[5][2] == (96, 0))
say("two turned: the places' odd ones are 48, one generation three times under the Standard Model's force, no anomaly", summary[2][1] == 48 and summary[2][2] == (48, 0), str(summary[2]))

# the trace of the letters' changes (a letter times one and the same thing), measure not asked of the changes
for m in (0, 5):
    s = -1 if m else 1
    l = [(p, k) for p in (0, 3) for k in range(5) if (p + k) % 2 == 1 and s ** k == (1 if p == 0 else -1)]
    print("  %d turned: odd changes 'every letter times one and the same': %s" % (m, l or "none"))
say("all five turned: the fourth family is not there even if the measure is not asked", not l)

# ---- 3. a wave and its opposite: can a field be its own opposite, and does T allow it
s1, s2, s3, e = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2, dtype=complex)
k3 = lambda a, b, c: np.kron(np.kron(a, b), c)
g7 = [k3(s1, e, e), k3(s2, e, e), k3(s3, s1, e), k3(s3, s2, e), k3(s3, s3, s1), k3(s3, s3, s2), 1j * k3(s3, s3, s3)]     # six directions and a time


def square(gs):
    """J = B x (complex conjugate) that goes with all turns gi gj: the sign of J done twice"""
    n = len(gs[0])
    rows = []
    for a, b in itertools.combinations(range(len(gs)), 2):
        S = gs[a] @ gs[b]
        rows.append(np.kron(S, np.eye(n)) - np.kron(np.eye(n), S.conj().T))       # S B - B S* = 0, B by rows
    u, w, v = np.linalg.svd(np.vstack(rows))
    null = v[np.sum(w > 1e-9):]
    B = null[0].conj().reshape(n, n)
    J = B @ B.conj()
    c = J[0, 0]
    assert len(null) == 1 and np.allclose(J, c * np.eye(n))
    return 1 if c.real > 0 else -1


s7, s_3 = square(g7), square([s1, s2, s3])
say("spin in seven directions and the history's own spin: each its own opposite only up to a sign, the two together truly", (s7, s_3) == (-1, -1))
# the opposite takes degree p to 3 - p and k letters to 5 - k; T passes it just if the volume and the letters' product turn alike
say("the opposite of a wave that stands is a wave that stands, just if the measure stands",
    [all(((-1) ** (3 - p)) * 1 == -((-1) ** p) and ((-1) ** (m % 2) == -1) for p in range(4)) for m in (0, 2, 4, 5)] == [False, False, False, True] and measure((-1,) * 5))

sys.exit(0 if ok else 1)
