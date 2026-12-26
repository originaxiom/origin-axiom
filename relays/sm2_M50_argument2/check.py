#!/usr/bin/env python3
"""M50: line 14 where the turn takes two of five letters over. Exact, ranks modulo a prime. python3 check.py
Kinds that stand (three ticks): letters' changes times 1 (degree 0) or times the volume (degree 3); places' changes on degree 1 or 2, three of each. Letters 0, 1 are turned."""
import itertools, sympy as sp
from fractions import Fraction as Fr
from collections import Counter
N, P = 5, 1000003; TURN = {0, 1}; SUB = [s for k in range(6) for s in itertools.combinations(range(5), k)]; IX = {s: i for i, s in enumerate(SUB)}
sgn = lambda s: (-1) ** len(TURN & set(s))
def wm(a, b):
    o = {}
    for s, x in a.items():
        for t, y in b.items():
            if set(s) & set(t): continue
            l = s + t; g = (-1) ** sum(l[i] > l[j] for i in range(len(l)) for j in range(i + 1, len(l))); k = tuple(sorted(l)); o[k] = o.get(k, 0) + g * x * y
    return {k: v for k, v in o.items() if v}
def add(a, b, c=1):
    o = dict(a)
    for k, v in b.items(): o[k] = o.get(k, 0) + c * v
    return {k: v for k, v in o.items() if v}
left = lambda a, f: {tuple(x for x in s if x != a): v * (-1) ** s.index(a) for s, v in f.items() if a in s}
def act(e, f):
    o = {}
    for a in range(N):
        if e[a]: o = add(o, wm(e[a], left(a, f)))
    return o
# an element: (kind, list) with kind L0, L3 (5 entries) or P1, P2 (3 entries)
OFF = {"L0": 0, "L3": 160, "P1": 320, "P2": 416}
def vec(D):
    v = {}
    for a, f in enumerate(D[1]):
        for s, c in f.items():
            if c % P: v[OFF[D[0]] + 32 * a + IX[s]] = c % P
    return v
par = lambda D: next(len(s) for f in D[1] for s in f) % 2                       # number of letters gone to, even or odd
def br(E, D):                                                                    # the bracket, up to a sign for the whole
    (ke, e), (kd, d) = E, D
    if ke[0] == "L" and kd[0] == "L":
        if ke == kd == "L3": return None
        pe, pd = (par(E) + 1) % 2, (par(D) + 1) % 2; return ("L3" if "L3" in (ke, kd) else "L0"), [add(act(e, d[a]), act(d, e[a]), -(-1) ** (pe * pd)) for a in range(N)]
    if ke == "L0" and kd[0] == "P": return kd, [act(e, w) for w in d]
    if ke[0] == "P" and kd == "L0": return ke, [act(d, w) for w in e]
    return None
def Lbasis(kind):                                                                # all letters' changes of this kind that the turn leaves, without a divergence
    out = []
    for k in range(6):
        el = [(a, s) for a in range(5) for s in itertools.combinations(range(5), k) if sgn((a,)) * sgn(s) == (1 if kind == "L0" else -1)]
        groups = {}
        for a, s in el:
            if a in s: groups.setdefault(tuple(x for x in s if x != a), []).append((a, s))
            else: out.append((kind, [{s: 1} if b == a else {} for b in range(5)]))
        for r, g in groups.items():                                              # c_a -> r c_a: divergence r for each a, so differences only
            for (a, s), (b, t) in zip(g, g[1:]): e = [{} for _ in range(5)]; e[a] = wm({r: 1}, {(a,): 1}); e[b] = {q: -v for q, v in wm({r: 1}, {(b,): 1}).items()}; out.append((kind, e))
    return out
Pb = lambda kind: [(kind, [{s: 1} if i == j else {} for j in range(3)]) for i in range(3) for s in SUB if sgn(s) == (1 if kind == "P1" else -1)]
L0, L3, P1, P2 = Lbasis("L0"), Lbasis("L3"), Pb("P1"), Pb("P2")
even = [x for x in L0 if par(x) == 1] + [x for x in L3 if par(x) == 0] + [x for x in P1 if par(x) == 1] + [x for x in P2 if par(x) == 0]
odd = {"L0": [x for x in L0 if par(x) == 0], "L3": [x for x in L3 if par(x) == 1], "P1": [x for x in P1 if par(x) == 0], "P2": [x for x in P2 if par(x) == 1]}
print("even changes that stand: %d; odd: %s" % (len(even), {k: len(v) for k, v in odd.items()}))
class Span:
    def __init__(s): s.r = {}
    def put(s, v):
        v = dict(v)
        while v:
            c = min(v)
            if c not in s.r: i = pow(v[c], -1, P); s.r[c] = {k: x * i % P for k, x in v.items()}; return True
            q = v[c]
            for k, x in s.r[c].items():
                y = (v.get(k, 0) - q * x) % P
                if y: v[k] = y
                else: v.pop(k, None)
        return False
    def has(s, v): r = dict(s.r); ok = not s.put(v); s.r = r; return ok
one = lambda a, b: ("L0", [{(b,): 1} if x == a else {} for x in range(5)])
SM = [one(a, b) for a, b in ((0, 1), (1, 0), (2, 3), (3, 2), (3, 4), (4, 3))]; UP = [one(1, 0), one(3, 2), one(4, 3)]
def close(D, ops):
    S = Span(); st = list(D)
    while st:
        x = st.pop()
        if S.put(vec(x)): st += [y for E in ops for y in (br(E, x),) if y and any(y[1])]
    return S
# pieces under the Standard Model's force: vectors that no raising takes further, by kind and weight
def weight(D): a, f = next((a, f) for a, f in enumerate(D[1]) if f); s = next(iter(f)); w = [int(i in s) for i in range(5)]; w[a] -= D[0][0] == "L"; return tuple(w)
def raised_to_nothing(els):
    rows = []
    for j, x in enumerate(els): rows.append([vec(y) if (y := br(E, x)) else {} for E in UP])
    keys = sorted({(i, k) for r in rows for i, v in enumerate(r) for k in v}); M = sp.Matrix([[(r[i].get(k, 0) + P // 2) % P - P // 2 for r in rows] for i, k in keys]) if keys else sp.zeros(1, len(els)); return M.nullspace()
def comb(c, els):
    o = [{} for _ in els[0][1]]
    for q, x in zip(c, els):
        if q: o = [add(f, g, q) for f, g in zip(o, x[1])]
    return els[0][0], [{k: v.numerator * pow(v.denominator, -1, P) % P if isinstance(v, Fr) else int(v) % P for k, v in f.items()} for f in o]
Y = (Fr(1, 2), Fr(1, 2), Fr(-1, 3), Fr(-1, 3), Fr(-1, 3))
pieces = []
for kind in odd:
    G = {}
    for x in odd[kind]: G.setdefault((weight(x), next(i for i, f in enumerate(x[1]) if f) if kind[0] == "P" else 0), []).append(x)
    for (w, d), els in G.items():
        for c in raised_to_nothing(els): den = sp.ilcm(1, 1, *[sp.fraction(q)[1] for q in c]); pieces.append((kind, w, d, comb([int(q * den) for q in c], els)))
hand = {"L0": -1, "L3": 1, "P1": 1, "P2": -1}; WT = {}
for kind in odd:
    for x in odd[kind]:
        for a, f in enumerate(x[1]):
            for s in f: w = [int(i in s) for i in range(5)]; w[a] -= kind[0] == "L"; WT[OFF[kind] + 32 * a + IX[s]] = (kind, tuple(w)) if kind[0] == "L" else (kind, tuple(int(i in s) for i in range(5)))
def anom(S):                                                                     # gravity-Y, YYY, colour^2 Y, weak^2 Y, colour^3
    t = [Fr(0)] * 5
    for c in S.r: k, w = WT[c]; h = hand[k]; y = sum(p * q for p, q in zip(Y, w)); t3 = w[2] - w[3]; t8 = w[2] + w[3] - 2 * w[4]; t2 = w[0] - w[1]; t = [t[0] + h * y, t[1] + h * y ** 3, t[2] + h * y * t3 ** 2, t[3] + h * y * t2 ** 2, t[4] + h * t8 ** 3]
    return tuple(t)
info = []
for kind, w, d, D in pieces: info.append((kind, w, d, len(close([D], SM).r), anom(close([D], SM)), D))
print("pieces under the Standard Model's force:", dict(Counter(k for k, *_ in info)))
for kind in odd: S = close(odd[kind], []); print("  %s whole: %d states, sums for the five conditions %s" % (kind, len(S.r), [str(x) for x in anom(S)]))
LL = close(odd["L0"] + odd["L3"], []); print("  the letters' odd changes, both together:", [str(x) for x in anom(LL)])
# line 14, second half: what does one piece of a letter's change bring with it under all the even changes?
gen = []
for kind, w, d, n, a, D in info:
    S = close([D], even); gen.append((kind, w, d, n, a, S))
for kind, w, d, n, a, S in gen:
    if kind[0] == "L": print("  from %s, a piece of %d with highest weight %s: brings %s, %d in all" % (kind, n, w, dict(Counter(WT[c][0] for c in S.r)), len(S.r)))
# every closed set: which pieces bring which. Letters' pieces occur once each (weights differ), places' by type and number of directions
typ = [(k, w, n) for k, w, d, n, a, S in gen if k[0] == "L"]; PT = sorted({(k, w) for k, w, d, n, a, S in gen if k[0] == "P"}); low = {t: close([next(D for k, w, d, n, a, D in info if (k, w) == t)], SM) for t in PT}
def content(S):                                                                  # pieces inside a closed space
    L = frozenset((k, w) for k, w, d, n, a, D in info if k[0] == "L" and S.has(vec(D))); return L, {t: sum(S.has(vec(D)) for k, w, d, n, a, D in info if (k, w) == t) for t in PT}
C = {(k, w, d): content(S) for k, w, d, n, a, S in gen}
AN = {(k, w): a for k, w, d, n, a, D in info}; SZ = {(k, w): n for k, w, d, n, a, D in info}
brP = {t: [u for u in PT if u != t and C[next(q for q in C if q[:2] == t)][1][u]] for t in PT}
Ls = [(k, w) for k, w, n in typ]; sets = set()
for r in range(len(Ls) + 1):
    for s in itertools.combinations(Ls, r):
        L = frozenset(s)
        if all(C[(k, w, 0)][0] <= L for k, w in s): sets.add(L)
sols = []; smcut = []
for L in sets:
    need = {t: max([C[(k, w, 0)][1][t] for k, w in L] + [0]) for t in PT}; base = [sum(AN[x][i] for x in L) for i in range(5)]
    for n in itertools.product(*[range(need[t], 4) for t in PT]):
        m = dict(zip(PT, n))
        if any(m[u] < m[t] for t in PT for u in brP[t]): continue
        if all(base[i] + sum(m[t] * AN[t][i] for t in PT) == 0 for i in range(5)): sols.append((sum(SZ[x] for x in L) + sum(m[t] * SZ[t] for t in PT), sorted(L), m))
print("what a piece of a place's change brings on its own direction:", {str(t): [str(u) for u in v] for t, v in brP.items()})
print("closed sets of letters' pieces: %d; closed sets without an anomaly: %d, of which with a letter's change: %d; the greatest: %s states" % (len(sets), len(sols), sum(bool(s[1]) for s in sols), max(s[0] for s in sols)))
print("   sizes:", dict(Counter((s[0], bool(s[1])) for s in sols)))
for s in sorted((s for s in sols if s[1]), key=lambda s: -s[0])[:4]: print("   with letters:", s)
# and if only the Standard Model's force has to take the set into itself (line 14 dropped)
best = Counter(); al = 0
for r in range(len(Ls) + 1):
    for s in itertools.combinations(Ls, r):
        base = [sum(AN[x][i] for x in s) for i in range(5)]; al += 1
        for n in itertools.product(range(4), repeat=len(PT)):
            if all(base[i] + sum(q * AN[t][i] for q, t in zip(n, PT)) == 0 for i in range(5)): best[(sum(SZ[x] for x in s) + sum(q * SZ[t] for q, t in zip(n, PT)), bool(s))] += 1
print("line 14 dropped: sets without an anomaly, by size, the greatest first:", sorted(best.items(), reverse=True)[:6])
