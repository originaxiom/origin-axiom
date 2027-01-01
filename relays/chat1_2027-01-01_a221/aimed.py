"""A221, fifth program: ways hidden after a rule, of the shape of the simplest odd run. Exact words."""
import os, io, contextlib, itertools, collections, time, random
here = os.path.dirname(os.path.abspath(__file__)); ns = {'__file__': os.path.join(here, 'no_recipe.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(here, 'no_recipe.py')).read().split('print("1. controls")')[0], 'no_recipe', 'exec'), ns)
tk, red, inv, com, loops, std, app, K, det, phi_loops, pal = (ns[k] for k in ('tk', 'red', 'inv', 'com', 'loops', 'std', 'app', 'K', 'det', 'phi_loops', 'pal')); t0 = time.time(); rnd = random.Random(232)
def root(w):
    """w = g u^n g^-1 with u no power: a name for the way it runs along, the same for all that commute with it"""
    g = []; v = list(w)
    while len(v) > 1 and v[0] == -v[-1]: g.append(v[0]); v = v[1:-1]
    for m in range(1, len(v)+1):
        if len(v) % m == 0 and v[:m]*(len(v)//m) == v: break
    u = tuple(v[:m]); t = red(tuple(g)+u+inv(tuple(g))); return min(t, inv(t))
def aimed(im, steps, lists=90, tries=6000, find=60):
    n = len(im); full = lambda w: red(tuple(y for i in w for y in (im[i-1] if i > 0 else inv(im[-i-1])))); L = []
    for j in (1, 2, 3, 4):
        g = [tk.kill(x, j) for x in im]; seen = {(): ()}; lay = [((), ())]; got = {}
        for d in range(steps):
            nx = []
            for w, v in lay:
                for i in range(n):
                    for s in (1, -1):
                        if w and w[-1] == -s*(i+1): continue
                        u = w+(s*(i+1),); x = red(v+(g[i] if s > 0 else inv(g[i])))
                        if x in seen:
                            r = red(u+inv(seen[x]))
                            if r and len(r) <= 2*steps: got[r] = 1
                        else: seen[x] = u; nx.append((u, x))
            lay = nx
            if len(got) > 600: break
        S = sorted(got, key=len)[:lists]; L.append(S)
    if not all(L): return 'some side loses nothing short'
    kinds = collections.Counter(); ex = {}; side = lambda w, j: tk.kill(full(w), j)
    for a, b, c, d in itertools.permutations(range(4)):
        if b > c: continue
        by = collections.defaultdict(list)
        for _ in range(tries//12):
            w = red(com(rnd.choice(L[a]), rnd.choice(L[b]))); k = side(w, d+1) if w else ()
            if k: by[root(k)].append(w)
        done = 0
        for _ in range(tries//12):
            w = red(com(rnd.choice(L[a]), rnd.choice(L[c]))); k = side(w, d+1) if w else ()
            if not k: continue
            for v in by.get(root(k), [])[:3]:
                r = com(v, w); z = full(r)
                if not z or len(z) > 3000: continue
                assert tk.hid(z) or True
                if not tk.hid(z): kinds['not hidden?'] += 1; continue
                q = tk.kind(z); kinds[q] += 1; done += 1
                if q not in ex or len(r) < len(ex[q]): ex[q] = r
            if done > find: break
    return dict(kinds), {k: len(x) for k, x in ex.items()}
print("1. controls"); print("   no rule, in the loops:", aimed([(1,), (2,), (3,)], 4), round(time.time()-t0), "s", flush=True)
print("   no rule, in K:", aimed([std(loops(k)) for k in K], 4), round(time.time()-t0), "s", flush=True)
print("   a to ab, in K:", aimed([std(loops(app(((1, 2), (2,)), k))) for k in K], 4), round(time.time()-t0), "s", flush=True)
L4 = [w for n in range(1, 5) for w in itertools.product((1, 2), repeat=n)]
print("2. rules that go along with the half turn, in the loops"); tot = collections.defaultdict(collections.Counter)
for f in [f for f in itertools.product(L4, repeat=2) if pal(f) and det(f) and abs(det(f)) > 1]:
    if time.time()-t0 > 290: print("   stopped by time"); break
    im = phi_loops(f)
    if im is None: tot['even determinant']['does not act on the loops'] += 1; continue
    r = aimed(im, 5, tries=3600); g = 'determinant %d' % abs(det(f))
    if isinstance(r, str): tot[g][r] += 1
    else: tot[g]['rules that make odd' if r[0].get('odd') else ('rules that make even only' if r[0] else 'rules where nothing was found')] += 1; tot[g].update(r[0])
for k in sorted(tot): print("  ", k, dict(tot[k]))
print("3. rules that do not, in K", round(time.time()-t0), "s", flush=True); tot = collections.defaultdict(collections.Counter); R = [f for f in itertools.product(L4, repeat=2) if not pal(f) and det(f) and abs(det(f)) > 1]; rnd.shuffle(R)
for f in R:
    if time.time()-t0 > 560: break
    r = aimed([std(loops(app(f, k))) for k in K], 4, tries=3600) if all(loops(app(f, k)) is not None for k in K) else 'not a way of the seam'; g = 'determinant odd' if det(f) % 2 else 'determinant even'
    if isinstance(r, str): tot[g][r] += 1
    else: tot[g]['rules that make odd' if r[0].get('odd') else ('rules that make even only' if r[0] else 'rules where nothing was found')] += 1; tot[g].update(r[0])
for k in sorted(tot): print("  ", k, dict(tot[k]))
print(round(time.time()-t0), "s")
