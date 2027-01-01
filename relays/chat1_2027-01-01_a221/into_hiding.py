"""A221, third program: ways that are hidden after a rule, read before and after. Exact words."""
import os, io, contextlib, itertools, collections, time, random
here = os.path.dirname(os.path.abspath(__file__)); ns = {'__file__': os.path.join(here, 'every_length.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(here, 'every_length.py')).read(), 'every_length', 'exec'), ns)
tk, red, inv, com, loops, std, app, reading, K, open_rules = (ns[k] for k in ('tk', 'red', 'inv', 'com', 'loops', 'std', 'app', 'reading', 'K', 'open_rules')); rnd = random.Random(231); t0 = time.time()
def lost(f, N=4):
    """for each side, short ways (words in the five of K) that the side loses after the rule"""
    im = [std(loops(app(f, k))) for k in K]; out = []
    for j in (1, 2, 3, 4):
        g = [tk.kill(x, j) for x in im]; lev = {(): ()}; fr = [()]; got = []; word = {(): ()}
        seen = {(): ()}; layer = [((), ())]
        for d in range(N):
            nx = []
            for w, v in layer:
                for i in range(5):
                    for s in (1, -1):
                        if w and w[-1] == -s*(i+1): continue
                        u = w+(s*(i+1),); x = red(v+(g[i] if s > 0 else inv(g[i])))
                        if x in seen:
                            n = red(u+inv(seen[x]))
                            if n: got.append(n)
                        else: seen[x] = u; nx.append((u, x))
            layer = nx
            if len(got) > 30: break
        out.append(sorted(set(got), key=len)[:30])
    return out
ab = lambda n: red(tuple(y for i in n for y in (K[i-1] if i > 0 else inv(K[-i-1]))))
rules = [r for r in open_rules if r[1] % 2][:60]+[r for r in open_rules if not r[1] % 2][:25]; c = collections.Counter(); ex = {}; none = 0
for f, d, s in rules:
    if time.time()-t0 > 330: break
    L = lost(f)
    if not all(L): none += 1; continue
    for _ in range(12):
        n = [ab(rnd.choice(x)) for x in L]; p = rnd.sample(range(4), 4); q = [n[i] for i in p]
        w = com(com(q[0], q[1]), com(q[2], q[3])) if rnd.random() < .5 else com(com(com(q[0], q[1]), q[2]), q[3])
        if not w or len(w) > 4000: continue
        a = reading(app(f, w)); b = reading(w); assert all(a[1])
        if not a[0] or len(a[0]) > 2500: c['too long to read' if a[0] else 'nothing after']; continue
        before = 'hidden before' if all(b[1]) else 'seen before'; k = ('odd determinant' if d % 2 else 'even determinant', before, tk.kind(a[0])+' after'); c[k] += 1
        if k not in ex or len(w) < len(ex[k][1]): ex[k] = (f, w)
print("rules tried:", len(rules), "; without short lost ways:", none, round(time.time()-t0), "s")
for k, v in sorted(c.items(), key=str): print("  ", k, v)
print("shortest examples:", {k: (f, len(w)) for k, (f, w) in ex.items()})
# simplest lost ways: two loops that run together
f = ((1,), (2, 2, 2)); print("rule a to a, b to bbb: what each side loses, shortest:", [ab(x[0]) for x in lost(f)])
# longer hidden runs under the rules: does any stay hidden?
al = [(1,), (2,), (3,), (-3, -2, -1)]; o0 = com(com((1,), (2,)), com((1,), (2, 3))); rw = lambda m: red(tuple(rnd.choice((1, 2, 3, -1, -2, -3)) for _ in range(m))); turn = lambda q, w: red(q+w+inv(q))
X = {1: (1, 2, 3), 2: (3, 1, 2), 3: (2, 1, 2, 3, 2)}; PAIR = {(1, 2): (1,), (2, 1): (-1,), (2, 3): (2,), (3, 2): (-2,), (1, 3): (1, 2), (3, 1): (-2, -1), (1, 1): (), (2, 2): (), (3, 3): ()}
def to_ab(v): t = [p for x in v for p in (X[x] if x > 0 else X[-x][::-1])]; return red(tuple(y for i in range(0, len(t), 2) for y in PAIR[(t[i], t[i+1])]))
stay = collections.Counter(); every = [r for r in open_rules]
for _ in range(2500):
    if time.time()-t0 > 500: break
    p = rnd.sample(range(4), 4); q = [turn(rw(rnd.randrange(3)), al[i]) for i in p]; e = com(com(com(q[0], q[1]), q[2]), q[3])
    if rnd.random() < .5: e = red(e+turn(rw(2), o0))
    if not e: continue
    w = to_ab(e); assert all(reading(w)[1]); r = reading(app(rnd.choice(every)[0], w)); stay['stays hidden' if all(r[1]) else 'comes to light'] += 1
print("longer hidden runs through these rules:", dict(stay), round(time.time()-t0), "s")
