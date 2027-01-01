"""A220, second program: four points of one kind and the seam of another; every sign that obeys the crossing law. Exact, modulo two."""
import os, io, contextlib, itertools, collections, functools
here = os.path.dirname(os.path.abspath(__file__)); ns = {'__file__': os.path.join(here, 'their_sign.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(here, 'their_sign.py')).read().split("runs = [(tk.kind")[0], 'their_sign', 'exec'), ns)
pm, pinv, table, sh, tk, three, four = (ns[k] for k in ('pm', 'pinv', 'table', 'sh', 'tk', 'three', 'four'))
def reduce_by(rows, e):
    for p in sorted(rows, reverse=True):
        if e >> p & 1: e ^= rows[p]
    return e
def insert(rows, e):
    e = reduce_by(rows, e)
    if e: rows[e.bit_length()-1] = e
    return bool(e)
def act(T, back, word, c):                                # colours and the list of signs met, as a vector over pairs
    n = len(T); c = list(c); e = 0
    for k in word:
        i = abs(k)-1; x, y = c[i], c[i+1]
        if k > 0: e ^= 1 << (x*n+y); c[i], c[i+1] = T[x][y], x
        else: b = back[y][x]; e ^= 1 << (y*n+b); c[i], c[i+1] = y, b
    return tuple(c), e
runs = [(tk.kind(e), sh.walk(e)) for e in sorted(tk.el)]; rel = [(1, 2, 3, 4, 4, 3, 2, 1), (1, 2, 3, 4)*5]
for name, Q4, rest in (("four things, seam the other way round", four, sorted(pinv(p) for p in four)), ("three things, seam a third of a turn", three, [(1, 2, 0), (2, 0, 1)])):
    Q = list(Q4)+[r for r in rest if r not in Q4]; T = table(Q); n = len(Q); back = [{T[a][b]: b for b in range(n)} for a in range(n)]; one = tuple(range(len(Q[0])))
    laws = {}                                            # span of all sums that every lawful sign must make nothing
    for a in range(n): insert(laws, 1 << (a*n+a))
    for x in itertools.product(range(n), repeat=3):
        (c1, e1), (c2, e2) = act(T, back, (1, 2, 1), x), act(T, back, (2, 1, 2), x); assert c1 == c2; insert(laws, e1 ^ e2)
    print("1." if Q4 is four else "2.", name, ": colours", n, "; lawful signs 2^%d" % (n*n-len(laws)))
    cols = [c for c in itertools.product(range(len(Q4)), range(len(Q4)), range(len(Q4)), range(len(Q4)), range(len(Q4), n)) if functools.reduce(pm, (Q[i] for i in c)) == one]
    good = 0; tally = collections.Counter(); found = []; kinds = collections.Counter()
    for c in cols:
        L = dict(laws); ok = True                        # the sign must also be nothing on the relations of the sphere that bring this colouring back
        for w in rel:
            d, e = act(T, back, w, c); ok &= d == c; insert(L, e)
        good += ok; vec = {'odd': [], 'even': []}
        for k, w in runs:
            d, e = act(T, back, w, c); tally[(k, 'back' if d == c else 'moved')] += 1
            if d == c: vec[k].append(reduce_by(L, e))
        kinds[(len(set(vec['odd'])), len(set(vec['even'])), 'odd all nothing' if set(vec['odd']) <= {0} else 'odd something', 'even all nothing' if set(vec['even']) <= {0} else 'even something')] += 1
        # is there a sign s with s(even) = 0, s(odd) = 1: even span must miss odd, and the odds must agree modulo it
        E = dict(L); [insert(E, v) for v in vec['even']]; od = [reduce_by(E, v) for v in vec['odd']]
        if od:
            D0 = dict(E); [insert(D0, v ^ od[0]) for v in od]
            if reduce_by(D0, od[0]): found.append(c)
    print("   colourings with product one:", len(cols), "; relations of the sphere bring the colours back:", good); print("   runs:", dict(tally))
    print("   signs left by the runs that come back (different odd, different even):", dict(kinds)); print("   colourings with a sign that follows the kind:", len(found), found[:3])
