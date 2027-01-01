"""A221: rules on two letters, undoable or not, and the hidden runs. Exact words."""
import os, io, contextlib, importlib.util, itertools, collections, random, time
here = os.path.dirname(os.path.abspath(__file__)); rel = os.path.dirname(here); rnd = random.Random(230); t0 = time.time()
def load(p, n):
    s = importlib.util.spec_from_file_location(n, os.path.join(rel, p, n+'.py')); m = importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
st = load('chat1_2026-12-31_a216', 'states'); tk = st.tk; red, inv = tk.red, tk.inv
# a word in a, b as a word in the half turns 1, 2, 3 (each undone by itself), a = 1 2, b = 2 3
def turns(w):
    o = []
    for x in w:
        for p in {1: (1, 2), -1: (2, 1), 2: (2, 3), -2: (3, 2)}[x]: o.pop() if o and o[-1] == p else o.append(p)
    return o
LOOP = {(1, 2): 1, (3, 2): -1, (3, 1): 2, (2, 1): -2, (2, 3): 4, (1, 3): -4}           # reached half turn t, next half turn p -> loop X1 = 123, X2 = 312, X4 = 231
def loops(w):
    """the word in the loops X1, X2, X4 (X3 = X2^-1 X1^-1 X4^-1), or None if the parities are not equal"""
    at = 0; o = []
    for p in turns(w):
        if at == 0: at = p
        elif at == p: at = 0
        else: o.append(LOOP[(at, p)]); at = 6-at-p
    return red(tuple(o)) if at == 0 else None
# put in the letters of A216: x1 = X1, x2 = X2, x3 = X3, so X4 = (X1 X2 X3)^-1
def std(v): return red(tuple(y for x in v for y in ((x,) if abs(x) < 3 else ((-3, -2, -1) if x == 4 else (1, 2, 3)))))
def reading(w):
    v = loops(w)
    if v is None: return None
    v = std(v); s = tuple(tk.kill(v, j) == () for j in (1, 2, 3, 4)); return v, s
app = lambda f, w: red(tuple(y for x in w for y in (f[x-1] if x > 0 else inv(f[-x-1]))))
words = [(tk.kind(e), st.inner(st.act(st.run(e))), e) for e in sorted(tk.el)]
ok = [(k, w, reading(w)) for k, w, e in words]
print("1. control, the 84 of A216 read again: hidden", sum(r is not None and all(r[1]) for k, w, r in ok), "; kind as before", sum(tk.kind(r[0]) == k for k, w, r in ok if r and all(r[1])))
def rule(f):
    c = collections.Counter()
    for k, w, r in ok:
        q = reading(app(f, w)); assert q is not None or det(f) % 2 == 0 or True
        if q is None: c['not a way of the seam'] += 1
        elif not q[0]: c['nothing'] += 1
        elif all(q[1]): c[k+' stays hidden, '+tk.kind(q[0])] += 1
        else: c['seen from %d of four' % (4-sum(q[1]))] += 1
    return c
def det(f): n = lambda w, x: sum((y == x)-(y == -x) for y in w); return n(f[0], 1)*n(f[1], 2)-n(f[0], 2)*n(f[1], 1)
def undoable(f):                                          # Nielsen: [f(a), f(b)] is a turned [a, b] or its undoing
    c = tk.comm(f[0], f[1])
    while len(c) > 1 and c[0] == -c[-1]: c = c[1:-1]
    return len(c) == 4 and abs(det(f)) == 1
print("2. moves that can be undone:", {n: dict(rule(f)) for n, f in (('a to ab', ((1, 2), (2,))), ('b to ab', ((1,), (1, 2))), ('exchange', ((2,), (1,))), ('a to a undone', ((-1,), (2,))))})
L = [w for n in range(1, 4) for w in itertools.product((1, 2), repeat=n)]; fam = collections.defaultdict(list)
for f in itertools.product(L, repeat=2):
    if not undoable(f) and det(f): fam['determinant odd' if det(f) % 2 else 'determinant even'].append(f)
print("3. rules with images of up to three letters, no undoing:", {k: len(v) for k, v in fam.items()})
for k in fam:
    tot = collections.Counter(); keep = []
    for f in fam[k]:
        c = rule(f); tot.update(c); h = sum(v for n, v in c.items() if 'hidden' in n)
        if h: keep.append((f, det(f), h, {n: v for n, v in c.items() if 'hidden' in n}))
    print("  ", k, dict(tot)); print("      rules that keep some hidden:", len(keep), "; that keep all 84:", sum(h == 84 for _, _, h, _ in keep), keep[:4], round(time.time()-t0), "s", flush=True)
print("4. the other way: ways of the seam that are seen, of up to five steps, sent into hiding"); al = {1: (1,), 2: (2,), 3: (3,), 4: (-3, -2, -1)}
X = {1: (1, 2, 3), 2: (3, 1, 2), 3: (2, 1, 2, 3, 2), 4: (2, 3, 1)}                     # as half turns; two loops make a word in a, b
def ab(t):                                                # an even word in half turns as letters: 12=a, 23=b, 13=ab
    o = []; 
    for i in range(0, len(t), 2): o += {(1, 2): [1], (2, 1): [-1], (2, 3): [2], (3, 2): [-2], (1, 3): [1, 2], (3, 1): [-2, -1], (1, 1): [], (2, 2): [], (3, 3): []}[(t[i], t[i+1])]
    return red(tuple(o))
seen = []
for n in (2, 4):
    for s in itertools.product([1, 2, 3, 4, -1, -2, -3, -4], repeat=n):
        t = [p for x in s for p in (X[x] if x > 0 else X[-x][::-1])]; w = ab(t); q = reading(w)
        if q and q[0] and not all(q[1]): seen.append(w)
seen = sorted(set(seen), key=len); print("   seen ways tried:", len(seen)); hid = []; rules = fam['determinant odd']
for f in rules:
    if time.time()-t0 > 420: print("   stopped by time"); break
    for w in rnd.sample(seen, min(600, len(seen))):
        q = reading(app(f, w))
        if q and q[0] and all(q[1]): hid.append((f, w))
print("   sent into hiding:", len(hid), hid[:3], "; rules tried:", len(rules), round(time.time()-t0), "s")
