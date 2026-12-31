"""A216, fifth program: the cold reader's main points, made again by my own hand. Each says what the reader found; anything
else counts against the reader. Exact, or modulo a prime where said."""
import os, io, contextlib, importlib.util, collections, itertools, random
here = os.path.dirname(os.path.abspath(__file__))
def load(n):
    sp_ = importlib.util.spec_from_file_location(n, os.path.join(here, n+'.py')); m = importlib.util.module_from_spec(sp_)
    with contextlib.redirect_stdout(io.StringIO()): sp_.loader.exec_module(m)
    return m
st = load('states'); sh = load('shadows'); tk = st.tk; red, inv, comp = st.red, st.inv, st.comp
print("1. A HISTORY WITH ITS PLACE AT REST AT A HALF POINT (reader: 2+2+1, traces 6,6,6,6,34 after two rounds)")
f = ((2, 1, 2), (2, 1, 2, 2, 1, 2, 2)); print("   counts of letters:", [(w.count(1), w.count(2)) for w in f])
def bfs(starts, n):
    lev = {s: () for s in starts}; fr = list(starts)
    for _ in range(n):
        nx = []
        for g in fr:
            for k in st.G:
                u = comp(g, st.G[k])
                if u not in lev: lev[u] = lev[g]+(k,); nx.append(u)
        fr = nx
    return lev
A = bfs([st.I2], 5); B = bfs([f], 5)
hit = [(A[g], B[g]) for g in A if g in B]
if hit:
    p, q = min(hit, key=lambda t: len(t[0])+len(t[1])); word = p+tuple(-k for k in reversed(q)); assert st.act(word) == f
    P = [0, 1, 2, 3]
    for k in word: i = abs(k)-1; P[i], P[i+1] = P[i+1], P[i]
    print("   as a braid of four:", word, "; the four points end as", P)
    print("   after two rounds, seen from the five sides:", [(sh.shadow(word*2, i)[0], abs(sh.shadow(word*2, i)[1][0][0]+sh.shadow(word*2, i)[1][1][1])) for i in range(5)])
else: print("   no braid word found within ten letters")
print("   beside the seam, all words in s1, s2 up to seven letters: the three others see plain winding only")
bad = n = 0
for L in range(1, 8):
    for w in itertools.product((1, -1, 2, -2), repeat=L):
        for i in range(3):
            ok, M, out = sh.shadow(w, i)
            if ok: n += 1; bad += abs(M[0][0]+M[1][1]) != 2
print("     views", n, "; not plain winding:", bad)
print("2. PLUS AND MINUS PARTS (reader: 1,4 ; with four exchanged 1,1 ; with five exchanged 1,0)")
import sympy as sp
dot = lambda u, v: u[0]*v[0]-sum(a*b for a, b in zip(u[1:], v[1:])); K = (-3, 1, 1, 1, 1)
roots = [v for v in itertools.product(range(-2, 3), repeat=5) if dot(v, v) == -2 and dot(v, K) == 0]
def sign(rs):
    M = [[r[0]*1, *[-x for x in r[1:]]] for r in rs] or [[0]*5]
    N = sp.Matrix(M).nullspace(); G = sp.Matrix(len(N), len(N), lambda i, j: dot(tuple(N[i]), tuple(N[j])))
    c = sp.Poly(G.charpoly().as_expr()).all_coeffs(); s_ = [x for x in c if x != 0]          # all roots real: Descartes
    plus = sum(bool(u*v < 0) for u, v in zip(s_, s_[1:])); return plus, G.rank()-plus
seam = (1, -1, 0, 0, 0); four = [r for r in roots if dot(r, seam) == 0]
print("   none exchanged", sign([]), "; four exchanged", sign(four), "(turnings left:", len(four), "of", len(roots), ") ; five exchanged", sign(roots))
print("3. ARE THE SHORTEST HIDDEN RUNS BALANCED (reader: 8 of 84 have no balanced spelling of twelve steps)")
al = {1: (1,), 2: (2,), 3: (3,), 4: (-3, -2, -1)}
spell = collections.defaultdict(set); lvl = {((), (0, 0, 0, 0))}
for d in range(6):
    nx = set()
    for g, c in lvl:
        for k in (1, 2, 3, 4):
            for s in (1, -1):
                cc = list(c); cc[k-1] += s; nx.add((red(g+(al[k] if s > 0 else inv(al[k]))), tuple(cc)))
    lvl = nx
for g, c in lvl: spell[g].add(c)
nets = {}
for e in tk.el:
    r = set()
    for g in spell:
        h = red(inv(g)+e)
        if h in spell: r |= {tuple(a+b for a, b in zip(c1, c2)) for c1 in spell[g] for c2 in spell[h]}
    nets[e] = r
print("   net counts met:", dict(collections.Counter(tuple(sorted(v)) for v in nets.values())))
print("   without a balanced spelling:", sum((0, 0, 0, 0) not in v for v in nets.values()))
print("4. THE SEAM WALKS (reader: inner, and no net number of times round for any of the 84)")
y = {4: (1, 2)*3}; bk = {3: (3,), 2: (3, 2), 1: (3, 2, 1)}; best = None
for sg in itertools.product((1, -1), repeat=1):
    for form in (0, 1):
        Y = dict(y)
        for i, c in bk.items():
            ci = tuple(-k for k in reversed(c)); Y[i] = (c+y[4]+ci) if form == 0 else (ci+y[4]+c)
        for order in itertools.permutations((1, 2, 3, 4)):
            if st.act(sum((Y[i] for i in order), ())) == st.I2: best = (form, order, Y); break
        if best: break
    if best: break
print("   four loops of the seam whose product is nothing:", best and best[:2])
if best:
    _, order, Y = best; lp = {k: st.act(Y[i]) for k, i in zip((1, 2, 3), order[:3])}
    li = {k: st.act(tuple(-s for s in reversed(Y[i]))) for k, i in zip((1, 2, 3), order[:3])}
    print("   one loop alone, inner:", st.inner(lp[1]) is not None)
    res = collections.Counter()
    for e in tk.el:
        g = st.I2
        for x in e: g = comp(g, lp[x] if x > 0 else li[-x])
        w = st.inner(g); res[(tk.kind(e), None if w is None else (w.count(1)-w.count(-1), w.count(2)-w.count(-2)))] += 1
    print("   by kind and number of times round:", dict(res))
print("5. A STATE OF THE SPHERE WITH FIVE HOLES (reader: moved by all 84). Modulo a prime")
p = 1000003; rnd = random.Random(7)
def mm(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) % p for j in (0, 1)) for i in (0, 1))
def mi(A): return ((A[1][1], -A[0][1] % p), (-A[1][0] % p, A[0][0]))
def rm():
    a, b, c = (rnd.randrange(1, p) for _ in range(3)); return ((a, b), (c, (1+b*c)*pow(a, -1, p) % p))
g = [rm() for _ in range(4)]; t = mm(mm(g[0], g[1]), mm(g[2], g[3])); g.append(mi(t))
def go(w, g):
    g = list(g)
    for k in w:
        i = abs(k)-1; a, b = g[i], g[i+1]
        g[i], g[i+1] = (mm(mm(a, b), mi(a)), a) if k > 0 else (b, mm(mm(mi(b), a), b))
    return g
def see(g): return [(lambda M: (M[0][0]+M[1][1]) % p)(mm(g[i], g[j])) for i, j in itertools.combinations(range(5), 2)]
s0 = see(g); print("   moved:", sum(see(go(sh.walk(e), g)) != s0 for e in tk.el), "of", len(tk.el), "; control, no walk:", see(go((1, -1), g)) == s0)
