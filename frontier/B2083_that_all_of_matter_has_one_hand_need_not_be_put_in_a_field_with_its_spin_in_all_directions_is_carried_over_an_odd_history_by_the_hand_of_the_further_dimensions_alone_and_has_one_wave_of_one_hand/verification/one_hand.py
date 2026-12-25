"""B2083: a field with its spin in all D + 3 directions, D even.  What can carry it over a motion that turns the history's three directions over; what stands on the two flat closed histories; a mass of
its own; and that with the history's own spin beside it it is the board's field.  Whole numbers and quarters of the circle only: a matrix is a dict {(row, column): number}, the numbers in Q(i).
    python3 one_hand.py [--control]     (--control carries it over by a matrix that knows nothing of the further hand, and exits 1)"""
import sys
from fractions import Fraction as F
class G:
    """a + b i"""
    __slots__ = ('a', 'b')
    def __init__(s, a=0, b=0): s.a, s.b = F(a), F(b)
    def __add__(s, o): return G(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return G(s.a - o.a, s.b - o.b)
    def __mul__(s, o): return G(s.a*o.a - s.b*o.b, s.a*o.b + s.b*o.a)
    def inv(s): n = s.a*s.a + s.b*s.b; return G(s.a/n, -s.b/n)
    def conj(s): return G(s.a, -s.b)
    def __bool__(s): return bool(s.a or s.b)
    def __eq__(s, o): return s.a == o.a and s.b == o.b
ONE, NEG, I, NI = G(1), G(-1), G(0, 1), G(0, -1)
class M:
    """a square matrix, only its entries that are not 0"""
    def __init__(s, n, e): s.n, s.e = n, {k: v for k, v in e.items() if v}
    def __mul__(s, o):
        rows = {}
        for (i, j), v in o.e.items(): rows.setdefault(i, []).append((j, v))
        out = {}
        for (i, k), u in s.e.items():
            for j, v in rows.get(k, ()): out[i, j] = out.get((i, j), G()) + u*v
        return M(s.n, out)
    def __add__(s, o): e = dict(s.e); [e.__setitem__(k, e.get(k, G()) + v) for k, v in o.e.items()]; return M(s.n, e)
    def by(s, c): return M(s.n, {k: c*v for k, v in s.e.items()})
    def x(s, o): return M(s.n*o.n, {(i*o.n + k, j*o.n + l): u*v for (i, j), u in s.e.items() for (k, l), v in o.e.items()})
    def dag(s): return M(s.n, {(j, i): v.conj() for (i, j), v in s.e.items()})
    def __eq__(s, o): return s.e.keys() == o.e.keys() and all(v == o.e[k] for k, v in s.e.items())
def one(n): return M(n, {(i, i): ONE for i in range(n)})
s0, s1, s2, s3 = one(2), M(2, {(0, 1): ONE, (1, 0): ONE}), M(2, {(0, 1): NI, (1, 0): I}), M(2, {(0, 0): ONE, (1, 1): NEG})
def solve(rows, n):
    """a basis of the vectors of length n that all the rows (dicts) kill"""
    piv = {}
    for r in rows:
        r = dict(r)
        while r:
            c = min(r)
            if c not in piv: q = r[c].inv(); piv[c] = {k: q*v for k, v in r.items()}; break
            f = r[c]
            for k, v in piv[c].items():
                w = r.get(k, G()) - f*v
                if w: r[k] = w
                else: r.pop(k, None)
    out = []
    for f in (c for c in range(n) if c not in piv):
        v = {f: ONE}
        for c in sorted(piv, reverse=True):
            t = G()
            for k, u in piv[c].items():
                if k != c and k in v: t = t + u*v[k]
            if t: v[c] = G() - t
        out.append(v)
    return out
def further(D):
    """gammas of D further directions, all squares one (a time is one of them times i), and their hand"""
    g, n = [], D//2
    for k in range(n):
        for s in (s1, s2):
            m = one(1)
            for j in range(n): m = m.x(s3 if j < k else s if j == k else s0)
            g.append(m)
    h = one(1)
    for j in range(n): h = h.x(s3)
    return g, h
def whole(D): g, h = further(D); return [x.x(s0) for x in g] + [h.x(s) for s in (s1, s2, s3)], h.x(s0)
def carriers(gam, turned):
    """all matrices C with C g = e g' C, g' the gamma where the motion takes it (turned: those it turns over), for e = 1 and -1: how many, and one of them"""
    n, out = gam[0].n, {}
    for e in (1, -1):
        rows = []
        for i, g in enumerate(gam):
            s = G(-e if i in turned else e); byrow, bycol = {}, {}
            for (a, b), v in g.e.items(): byrow.setdefault(a, []).append((b, v)); bycol.setdefault(b, []).append((a, v))
            for r in range(n):
                for c in range(n):
                    q = {}
                    for k, v in bycol.get(c, ()): q[r*n + k] = q.get(r*n + k, G()) + v
                    for k, v in byrow.get(r, ()): q[k*n + c] = q.get(k*n + c, G()) - s*v
                    q = {k: v for k, v in q.items() if v}
                    if q: rows.append(q)
        out[e] = [M(n, {(k//n, k % n): v for k, v in x.items()}) for x in solve(rows, n*n)]
    return out
def multiple(A, B):
    """A is a number times B"""
    k = next(iter(B.e)); return k in A.e and A == B.by(A.e[k]*B.e[k].inv())
A_, B_ = s1.by(I), s2.by(I)                                                     # the two records on spin: half-turns
H_ = G(F(1, 2)); C_ = (one(2) + s1.by(I) + s2.by(I) + s3.by(I)).by(H_)          # a third of a turn, that takes the three directions round
def directions(U): return M(3, {(b, a): H_*sum((x for k, x in (s*(U*t*U.dag())).e.items() if k[0] == k[1]), G()) for a, t in enumerate((s1, s2, s3)) for b, s in enumerate((s1, s2, s3))})
def stands(turns, T, beside, control=False, phase=ONE):
    """constants that the two records and T (which turns space over) keep, as (waves of the one further hand, of the other); four further dimensions"""
    h = further(4)[1]; one4 = one(4)
    def on(U, over):
        X = ((one4 if control else h) if over else one4).x(U)
        for b in beside: X = X.x(U if b == 'spin' else directions(U).by(NEG) if over else directions(U))
        return X.by(phase) if over else X
    gens = [on(u, False) for u in turns] + [on(T, True)]; n = gens[0].n; rows = lambda g: [{**{j: v for (i, j), v in g.e.items() if i == r}} for r in range(n)]
    def minus1(q, r): q = dict(q); w = q.get(r, G()) - ONE; q.pop(r, None); q.update({r: w} if w else {}); return q
    base = [minus1(q, r) for g in gens for r, q in enumerate(rows(g))]; hand = h.x(one(n//4))
    return tuple(len(solve(base + [minus1(q, r) if s == 1 else {**q, **({r: q.get(r, G()) + ONE} if q.get(r, G()) + ONE else {})} if (q.get(r, G()) + ONE) else {k: v for k, v in q.items() if k != r} for r, q in enumerate(rows(hand))], n))//2 for s in (1, -1))
def with_itself(D):
    """in how many ways two fields of the one hand in D dimensions make a number that no turn changes: (odd under their exchange, even)"""
    g, h = further(D); n = h.n; up = [i for i in range(n) if h.e[i, i] == ONE]; at = {i: k for k, i in enumerate(up)}; m = len(up); rows = []
    for a in range(D):
        for b in range(a):
            s = g[a]*g[b]
            for r in range(m):
                for c in range(m):                                  # s^t B + B s = 0 on the one hand
                    q = {}
                    for (i, j), v in s.e.items():
                        if j == up[r] and i in at: q[at[i]*m + c] = q.get(at[i]*m + c, G()) + v
                        if j == up[c] and i in at: q[r*m + at[i]] = q.get(r*m + at[i], G()) + v
                    q = {k: v for k, v in q.items() if v}
                    if q: rows.append(q)
    part = lambda e: len(solve(rows + [{r*m + c: ONE, c*m + r: G(e)} if r != c else {r*m + r: G(1 + e)} for r in range(m) for c in range(r + 1) if r != c or e == 1], m*m))
    return part(1), part(-1)
if __name__ == '__main__':
    control = '--control' in sys.argv; ok = []
    def say(t, g): ok.append(bool(g)); print(t, '|', bool(g))
    for D in (2, 4, 6):
        gam, hand = whole(D); n = gam[0].n; anti = all((a*b + b*a) == one(n).by(G(2 if i == j else 0)) for i, a in enumerate(gam) for j, b in enumerate(gam)); c = carriers(gam, {D, D + 1, D + 2})
        say('D = %d: %d gammas; a motion that turns the history\'s three over is carried by %d matrices that keep the law\'s sign, and by %d, up to a factor, that turn it: the hand of the further dimensions' % (D, len(gam), len(c[1]), len(c[-1])), anti and not c[1] and len(c[-1]) == 1 and multiple(c[-1][0], hand))
    gam, hand = whole(4); two = carriers(gam, {4, 5}); say('a motion that turns two of the three over (a half-turn, an even history) is carried by one that keeps the law\'s sign and by none that turns it, and it tells the further hands not apart', len(two[1]) == 1 and not two[-1] and two[1][0]*hand == hand*two[1][0] and not multiple(two[1][0], hand) and multiple(two[1][0], gam[4]*gam[5]))
    bar = gam[0]; say('the law\'s action stands: C+ (bar) C = - (bar), and the law turns its sign; a mass, bar alone, turns its sign and is shut out', hand.dag()*bar*hand == bar.by(NEG) and all(hand.dag()*(bar*g)*hand == (bar*g).by(ONE if i < 4 else NEG) for i, g in enumerate(gam)))
    turned = [gam[4], gam[5], gam[6]]; lift = C_; besides = one(4).x(lift); moved = [(besides*g*besides.dag()).by(NEG) for g in turned]; C3 = hand*besides          # the tick: a third of a turn and all three turned over
    say('if the motion turns by a third besides, as the tick does, it is carried by the hand times that turn, and not by the hand alone', all(C3*g == (g*C3).by(NEG) for g in gam[:4]) and all(C3*g*C3.dag() == m.by(NEG) for g, m in zip(turned, moved)) and not all(hand*g*hand.dag() == m.by(NEG) for g, m in zip(turned, moved)))
    twin = [g.x(s3) for g in gam]; pr = one(16)                                                                                                     # the two unlike spinors of seven directions side by side
    for g in twin: pr = pr*g
    ex = hand.x(s1); say('two unlike spinors side by side (sm3): the product of the gammas takes both numbers; the motion can exchange them, and then the law keeps its sign', multiple(pr, one(8).x(s3)) and all(ex*g == g*ex for g in twin[:4]) and all(ex*g == (g*ex).by(NEG) for g in twin[4:]))
    say('  and then a mass is allowed, and of the constants both hands are kept', ex.dag()*twin[0]*ex == twin[0] and all(solve([{**q, r: (q.get(r, G()) - ONE)} if (q.get(r, G()) - ONE) else {k: v for k, v in q.items() if k != r} for r, q in enumerate([{j: v for (i, j), v in ex.e.items() if i == r} for r in range(16)])] + [{r: ONE} for r in range(16) if hand.x(one(2)).e[r, r] == (NEG if s == 1 else ONE)], 16) for s in (1, -1)))
    want = {'nothing': ((0, 0), (0, 0)), 'the history\'s own spin': ((1, 0), (1, 0)), 'a direction': ((0, 0), (0, 0)), 'the history\'s own spin and a direction': ((0, 1), (0, 3))}
    for b, beside in (('nothing', ()), ('the history\'s own spin', ('spin',)), ('a direction', ('dir',)), ('the history\'s own spin and a direction', ('spin', 'dir'))):
        got = tuple(stands((A_, B_), T, beside, control) for T in (C_, one(2))); say('beside the spin in all directions %s: on the tick %s, on three ticks %s, of the one hand and of the other' % (b, *got), got == want[b])
    say('with a sign of its own along the history: the other hand, a matter of names', stands((A_, B_), one(2), ('spin',), control, NEG) == (0, 1)); say('with a quarter of a turn: nothing', stands((A_, B_), one(2), ('spin',), control, I) == (0, 0))
    pair = {D: with_itself(D) for D in (2, 4, 6, 8)}; say('a state with no charge may pair with itself, if that is odd under exchange (fields that anticommute): ways, by D: %s; so in four dimensions and in no other up to eight' % {D: v[0] for D, v in pair.items()}, {D: v[0] for D, v in pair.items()} == {2: 0, 4: 1, 6: 0, 8: 0} and pair[8][1] == 1)
    grp = [one(2)]
    while True:
        new = []
        for x in grp:
            for g in (A_, B_, C_):
                y = x*g
                if not any(y == z for z in grp + new): new.append(y)
        if not new: break
        grp += new
    tr = lambda m: sum((v for (i, j), v in m.e.items() if i == j), G())
    say('it is the field of forms: on each of the %d turns the spin twice over has the trace of the forms of even degree, and with the sense of the space, turned over, that of those of odd degree' % len(grp), len(grp) == 24 and all(tr(u)*tr(u) == ONE + tr(directions(u)) for u in grp))
    print('all as the page says' if all(ok) else 'NOT as the page says'); sys.exit(0 if all(ok) else 1)
