"""A220, third program: long hidden runs on the coloured five points. Exact, modulo two."""
import os, io, contextlib, itertools, collections, functools, random, time
here = os.path.dirname(os.path.abspath(__file__)); ns = {'__file__': os.path.join(here, 'seam_apart.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(here, 'seam_apart.py')).read().split("\nruns = [(tk.kind")[0], 'seam_apart', 'exec'), ns)
pm, pinv, table, sh, tk, three, four, reduce_by, insert, act = (ns[k] for k in ('pm', 'pinv', 'table', 'sh', 'tk', 'three', 'four', 'reduce_by', 'insert', 'act'))
rnd = random.Random(229); red, inv, com = tk.red, tk.inv, tk.comm; loops = [(1,), (2,), (3,), (-3, -2, -1)]; o0 = com(com((1,), (2,)), com((1,), (2, 3)))
rw = lambda m: red(tuple(rnd.choice((1, 2, 3, -1, -2, -3)) for _ in range(m))); turn = lambda q, w: red(q+w+inv(q))
def even():
    p = rnd.sample(range(4), 4); q = [turn(rw(rnd.randrange(3)), loops[i]) for i in p]
    w = com(com(com(q[0], q[1]), q[2]), q[3]) if rnd.random() < .6 else com(com(q[0], q[1]), com(q[2], q[3])); return turn(rw(rnd.randrange(3)), w)
pool = []
while len(pool) < 700:
    w = even()
    if rnd.random() < .4: w = red(w+even())
    if rnd.random() < .5: w = red(w+turn(rw(rnd.randrange(3)), o0))
    if w and len(w) < 90: assert tk.hid(w); pool.append((tk.kind(w), sh.walk(w)))
print("long runs:", dict(collections.Counter(k for k, _ in pool)), "; strands crossed, most:", max(len(w) for _, w in pool)); t0 = time.time()
for name, Q4, rest in (("four things, seam the other way round", four, sorted(pinv(p) for p in four)), ("three things, seam a third of a turn", three, [(1, 2, 0), (2, 0, 1)])):
    Q = list(Q4)+rest; T = table(Q); n = len(Q); back = [{T[a][b]: b for b in range(n)} for a in range(n)]; one = tuple(range(len(Q[0])))
    laws = {}; [insert(laws, 1 << (a*n+a)) for a in range(n)]
    for x in itertools.product(range(n), repeat=3): insert(laws, act(T, back, (1, 2, 1), x)[1] ^ act(T, back, (2, 1, 2), x)[1])
    cols = [c for c in itertools.product(*[range(len(Q4))]*4, range(len(Q4), n)) if functools.reduce(pm, (Q[i] for i in c)) == one]
    seen = set(); reps = []                              # one of each, up to a common turn
    for c in cols:
        if c in seen: continue
        reps.append(c); fr = [c]; seen.add(c)
        while fr:
            x = fr.pop()
            for a in range(n):
                y = tuple(T[a][b] for b in x)
                if y not in seen: seen.add(y); fr.append(y)
    tally = collections.Counter(); follow = 0; could = 0; clash = 0
    for c in reps:
        vec = {'odd': [], 'even': []}
        for k, w in pool:
            d, e = act(T, back, w, c); tally[(k, 'back' if d == c else 'moved')] += 1
            if d == c: vec[k].append(reduce_by(laws, e))
        E = dict(laws); [insert(E, v) for v in vec['even']]; od = [reduce_by(E, v) for v in vec['odd']]
        if od:
            could += 1; D0 = dict(E); [insert(D0, v ^ od[0]) for v in od]; ok = bool(reduce_by(D0, od[0])); follow += ok; clash += not ok
    print(name, ": colourings up to a common turn:", len(reps), "; runs:", dict(tally)); print("   colourings that some odd run brings back:", could, "; with a lawful sign that follows the kind:", follow, "; where none can:", clash, round(time.time()-t0), "s", flush=True)
