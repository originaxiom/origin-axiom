"""A221, second program: does one side see every way that has gone through a rule? By folding. Exact, for all lengths."""
import os, io, contextlib, itertools, collections, time
here = os.path.dirname(os.path.abspath(__file__)); ns = {'__file__': os.path.join(here, 'forward.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(here, 'forward.py')).read().split("\nwords = [(tk.kind")[0], 'forward', 'exec'), ns)
tk, red, inv, loops, std, app, reading, st = (ns[k] for k in ('tk', 'red', 'inv', 'loops', 'std', 'app', 'reading', 'st')); com = tk.comm; t0 = time.time()
src = open(os.path.join(here, 'forward.py')).read(); exec(compile(src[src.index("def det(f)"):src.index('print("2. moves')], 'f', 'exec'), ns); det, undoable = ns['det'], ns['undoable']
K = [(1, 1), (2, 2), (1, 2, 2, -1), (2, 1, 1, -2), (1, 2, 1, 2)]                       # five words; checked below to make all of K
def fold(gens):
    """graph of the group made by gens (letters are any nonzero whole numbers); returns (points, edges, rank)"""
    par = [0]; find = lambda x: x if par[x] == x else find(par[x]); out = [dict()]; todo = []
    def new(): par.append(len(par)); out.append({}); return len(par)-1
    def link(a, x, b):
        stack = [(a, x, b)]
        while stack:
            a, x, b = stack.pop()
            for p, y, q in ((a, x, b), (b, -x, a)):
                p, q = find(p), find(q); r = out[p].get(y)
                if r is None: out[p][y] = q
                elif find(r) != q:
                    u, v = sorted((find(r), q)); par[v] = u; es = list(out[v].items()); out[v] = {}
                    for z, t in es: stack.append((u, z, t))
    for w in gens:
        if not w: continue
        at = 0
        for i, x in enumerate(w): nx = 0 if i == len(w)-1 else new(); link(at, x, nx); at = nx
    V = {find(i) for i in range(len(par))}; E = {(find(a), x, find(b)) for a in range(len(par)) if find(a) == a for x, b in out[a].items() if x > 0}
    return len(V), len(E), len(E)-len(V)+1
v, e, r = fold(K); print("1. the five words: points", v, "rank", r, "(all words with even counts make a graph of 4 points and rank 5)")
def sides(f):
    im = [std(loops(app(f, k))) for k in K]; return tuple(fold([tk.kill(x, j) for x in im])[2] for j in (1, 2, 3, 4))
print("2. moves that can be undone:", {n: sides(f) for n, f in (('nothing done', ((1,), (2,))), ('a to ab', ((1, 2), (2,))), ('exchange', ((2,), (1,))), ('a to aab, b to ab', ((1, 1, 2), (1, 2))))})
open_rules = []
for top in (3, 4):
    L = [w for n in range(1, top+1) for w in itertools.product((1, 2), repeat=n)]; c = collections.defaultdict(collections.Counter)
    for f in itertools.product(L, repeat=2):
        if max(map(len, f)) < top and top > 3: continue
        d = det(f)
        if not d or undoable(f): continue
        if len(fold(list(f))[0:1]) and fold(list(f))[2] < 2: continue
        s = sides(f); c['odd' if d % 2 else 'even']['some side sees all' if max(s) == 5 else 'no side sees all '+str(sorted(s))] += 1
        if max(s) < 5: open_rules.append((f, d, s))
    print("3. rules that cannot be undone, longest image of", "up to" if top == 3 else "just", top, "letters:", {k: dict(x) for k, x in c.items()}, round(time.time()-t0), "s", flush=True)
print("4. rules where no side sees all:", len(open_rules), open_rules[:12])
