"""A220: the listening seats' three things and four things, as colours on five strands, under the hidden runs. Exact."""
import os, io, contextlib, importlib.util, itertools, collections
here = os.path.dirname(os.path.abspath(__file__)); a216 = os.path.join(os.path.dirname(here), 'chat1_2026-12-31_a216')
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(a216, n+'.py')); m = importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
sh, tk = load('shadows'), load('two_kinds')
print("1. rooms and pentagons")
diag = [frozenset(d) for d in itertools.combinations(range(5), 2) if (d[1]-d[0]) % 5 not in (1, 4)]
cross = lambda p, q: len(p & q) == 0
cuts = [c for c in itertools.combinations(diag, 2) if not cross(*c)]
walls = {frozenset(((i+k) % 5, (i+k+1) % 5)) for i in range(5) for k in (0,)}      # walls of the room 0,1,2,3,4: two neighbours meet
corners = [c for c in itertools.combinations(walls, 2) if not c[0] & c[1]]
print("   ways to cut a pentagon into triangles:", len(cuts), "; corners of a room:", len(corners), "; each cut has", {sum(len(set(c) & set(d)) == 1 for d in cuts) for c in cuts}, "flips, each corner",
      {sum(len(set(c) & set(d)) == 1 for d in corners) for c in corners}, "walls to a next corner")
def group(gens, mul, one):
    G = {one}; fr = [one]
    while fr:
        x = fr.pop()
        for g in gens:
            y = mul(x, g)
            if y not in G: G.add(y); fr.append(y)
    return G
pm = lambda p, q: tuple(p[i] for i in q)
def pinv(p): r = [0]*len(p); [r.__setitem__(v, i) for i, v in enumerate(p)]; return tuple(r)
three = sorted(p for p in itertools.permutations(range(3)) if sum(p[i] == i for i in range(3)) == 1)
cyc = pm((1, 2, 0, 3), (0, 1, 2, 3)); A4 = group([(1, 2, 0, 3), (1, 0, 3, 2)], pm, (0, 1, 2, 3)); four = sorted({pm(pm(g, cyc), pinv(g)) for g in A4})
def table(Q): ix = {q: i for i, q in enumerate(Q)}; return [[ix[pm(pm(a, b), pinv(a))] for b in Q] for a in Q]   # a after b after a undone
def cocycles(T):
    """signs f(a, b), nothing on the diagonal, that make the crossing law hold for (x, y) -> (x>y, x) with sign f(x, y)"""
    n = len(T); v = lambda a, b: 1 << (a*n+b); eqs = [v(a, a) for a in range(n)]
    for x, y, z in itertools.product(range(n), repeat=3):
        # s1 s2 s1 against s2 s1 s2 on (x, y, z)
        def run(w):
            c = [x, y, z]; e = 0
            for i in w: a, b = c[i], c[i+1]; e ^= v(a, b); c[i], c[i+1] = T[a][b], a
            return tuple(c), e
        (c1, e1), (c2, e2) = run((0, 1, 0)), run((1, 0, 1)); assert c1 == c2; eqs.append(e1 ^ e2)
    piv = {}
    for e in eqs:
        for p in sorted(piv, reverse=True):
            if e >> p & 1: e ^= piv[p]
        if e: p = e.bit_length()-1; piv = {k: (w ^ e if w >> p & 1 else w) for k, w in piv.items()}; piv[p] = e
    free = [i for i in range(n*n) if i not in piv]; sols = []
    for bits in range(1 << len(free)):
        s = sum(1 << f for k, f in enumerate(free) if bits >> k & 1)
        for p, e in piv.items():
            if bin(e & s & ~(1 << p)).count('1') & 1: s |= 1 << p
        sols.append(s)
    cob = {sum(((g >> b & 1) ^ (g >> T[a][b] & 1)) << (a*n+b) for a in range(n) for b in range(n)) for g in range(1 << n)}
    return [s for s in sols if s not in cob], len(sols), len(cob)
def act(T, f, word, c):
    n = len(T); c = list(c); e = 0; back = [{T[a][b]: b for b in range(n)} for a in range(n)]
    for k in word:
        i = abs(k)-1; x, y = c[i], c[i+1]
        if k > 0: e ^= f >> (x*n+y) & 1; c[i], c[i+1] = T[x][y], x
        else: b = back[y][x]; e ^= f >> (y*n+b) & 1; c[i], c[i+1] = y, b
    return tuple(c), e
runs = [(tk.kind(e), sh.walk(e)) for e in sorted(tk.el)]
for name, Q in (("their three things", three), ("their four things", four)):
    T = table(Q); cs, ns, nc = cocycles(T); print("2.", name, ": signs", ns, "of which trivial", nc, "; not trivial", len(cs)); f = cs[0] if cs else 0
    one = tuple(range(len(Q[0]))); cols = [c for c in itertools.product(range(len(Q)), repeat=5) if __import__('functools').reduce(pm, (Q[i] for i in c)) == one]
    print("   colourings of five strands with product one:", len(cols), "; not all alike:", sum(len(set(c)) > 1 for c in cols))
    if not cols: cols = []; print("   none: the sphere with five points has no such colouring"); continue
    for nm, w in (("once round all", (1, 2, 3, 4, 4, 3, 2, 1)), ("full turn", (1, 2, 3, 4)*5)):
        r = collections.Counter((act(T, f, w, c)[0] == c, act(T, f, w, c)[1]) for c in cols); print("   relation of the sphere,", nm, ": (colours back, sign) :", dict(r))
    r = collections.defaultdict(collections.Counter); per = collections.defaultdict(lambda: collections.defaultdict(set))
    for k, w in runs:
        for c in cols: d, e = act(T, f, w, c); r[k][('back' if d == c else 'moved', e if d == c else '-')] += 1; d == c and len(set(c)) > 1 and per[c][k].add(e)
    for k in r: print("   ", k, "runs:", dict(r[k]))
    print("   colourings where the sign follows the kind:", sum(per[c]['odd'] == {1} and per[c]['even'] == {0} for c in per), "; where both signs occur in one kind:", sum(len(per[c]['odd']) == 2 or len(per[c]['even']) == 2 for c in per))
