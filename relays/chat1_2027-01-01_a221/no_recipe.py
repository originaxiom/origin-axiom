"""A221, fourth program: ways hidden after a rule, found without a recipe. Exact words.
Ways are words in the loops x1, x2, x3 where the rule goes along with the half turn, else words in the five words of K."""
import os, io, contextlib, itertools, collections, time
here = os.path.dirname(os.path.abspath(__file__)); ns = {'__file__': os.path.join(here, 'every_length.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(here, 'every_length.py')).read(), 'every_length', 'exec'), ns)
tk, red, inv, com, loops, std, app, K, det = (ns[k] for k in ('tk', 'red', 'inv', 'com', 'loops', 'std', 'app', 'K', 'det')); LOOP = ns['ns']['LOOP']; t0 = time.time()
def search(im, steps, cap):
    """im: images (in x1, x2, x3) of the free letters; all words up to so many steps, sorted by what four sides see"""
    n = len(im); lev = [((), ((),)*4)]; seen = {hash(((),)*4): ()}; side = [[tk.kill(x, j) for j in (1, 2, 3, 4)] for x in im]; sinv = [[inv(x) for x in s] for s in side]; kinds = collections.Counter(); ex = {}; cnt = 1
    def full(w): return red(tuple(y for i in w for y in (im[i-1] if i > 0 else inv(im[-i-1]))))
    for d in range(steps):
        nx = []
        for w, v in lev:
            for i in range(n):
                for s in (1, -1):
                    if w and w[-1] == -s*(i+1): continue
                    u = w+(s*(i+1),); g = side[i] if s > 0 else sinv[i]; x = tuple(red(a+b) for a, b in zip(v, g)); h = hash(x); cnt += 1
                    if h in seen:
                        r = red(u+inv(seen[h])); z = full(r)
                        if not r or not z: kinds['same way'] += 1; continue
                        if not tk.hid(z): kinds['?'] += 1; continue
                        k = tk.kind(z); kinds[k] += 1
                        if k not in ex or len(r) < len(ex[k]): ex[k] = r
                    else: seen[h] = u; nx.append((u, x))
            if cnt > cap: break
        lev = nx
        if cnt > cap: break
    return dict(kinds), {k: len(v) for k, v in ex.items()}, cnt
pal = lambda f: all(w == w[::-1] for w in f)
def phi_loops(f):
    """a rule whose images read the same both ways acts on the half turns: p1 -> f(a) p2, p2 -> p2, p3 -> p2 f(b); images of the loops as words in the loops"""
    def t(w):
        o = []
        for x in w:
            for p in {1: (1, 2), -1: (2, 1), 2: (2, 3), -2: (3, 2)}[x]: o.pop() if o and o[-1] == p else o.append(p)
        return o
    def rd(s):
        o = []
        for p in s: o.pop() if o and o[-1] == p else o.append(p)
        return o
    P = {1: rd(t(f[0])+[2]), 2: [2], 3: rd([2]+t(f[1]))}; out = []
    for X in ((1, 2, 3), (3, 1, 2), (2, 1, 2, 3, 2)):
        at = 0; o = []
        for p in rd([q for y in X for q in P[y]]):
            if at == 0: at = p
            elif at == p: at = 0
            else: o.append(LOOP[(at, p)]); at = 6-at-p
        if at: return None
        out.append(std(red(tuple(o))))
    return out
print("1. controls"); print("   no rule, words in the loops:", search([(1,), (2,), (3,)], 7, 400000))
print("   no rule, words in K:", search([std(loops(k)) for k in K], 6, 700000), round(time.time()-t0), "s", flush=True)
print("   a to ab, words in K:", search([std(loops(app(((1, 2), (2,)), k))) for k in K], 6, 700000), round(time.time()-t0), "s", flush=True)
print("2. rules that go along with the half turn, words in the loops")
L = [w for n in range(1, 5) for w in itertools.product((1, 2), repeat=n)]; P = [f for f in itertools.product(L, repeat=2) if pal(f) and det(f) % 2 and abs(det(f)) > 1]
for f in P[:12]:
    im = phi_loops(f); assert im; print("  ", f, "determinant", det(f), search(im, 8, 250000), round(time.time()-t0), "s", flush=True)
print("3. rules that do not, words in K")
for f in (((1,), (2, 2, 1, 2)), ((1, 1, 2), (1, 2, 2)), ((1,), (1, 2, 2, 2)), ((1, 2), (1, 1, 2, 2, 2)), ((1, 1, 2), (2, 2, 1, 1, 1)), ((1, 1, 1, 2), (1, 2))):
    if det(f) % 2 == 0 or pal(f): print("  ", f, "skipped", det(f)); continue
    print("  ", f, "determinant", det(f), search([std(loops(app(f, k))) for k in K], 7, 700000), round(time.time()-t0), "s", flush=True)
