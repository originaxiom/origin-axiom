"""Where the longer odd runs of K lie in its homology: which classes come up first, and which runs carry a whole generation for a copy along an axis. All positive words in L, R, P up to a size, from the base position of the cube (the moves carry the rest)."""
import itertools, runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): ns = runpy.run_path('four_paths.py')
gens, mult, GX, ID3, cls, solve3, A3 = (ns[k] for k in ('gens', 'mult', 'GX', 'ID3', 'cls', 'solve3', 'A3'))
def necklace(w): return min(w[i:] + w[:i] for i in range(len(w)))
rows = {}
for swaps in (1, 3, 5, 7):
    for n in range(1, 12):                                       # n moves L or R in all, each swap after a move; as words in L and the tick up to L <-> R: put P after some of n letters L
        for pos in itertools.combinations(range(n), swaps) if swaps <= n else ():
            w = ''.join('L' + ('P' if k in pos else '') for k in range(n))
            M = ID3
            for x in w: M = mult(M, GX[x])
            if M != ID3 or necklace(w) != w: continue
            c = tuple(sorted(abs(int(v)) for v in solve3(A3, cls(w)))); rows.setdefault((n, swaps), {}).setdefault(c, []).append(w)
tot = {}
for (n, s), d in sorted(rows.items()):
    print('size', n, 'swaps', s, ':', {c: len(v) for c, v in d.items()}, '  e.g.', next(iter(d.values()))[0])
    for c, v in d.items(): tot[c] = tot.get(c, 0) + len(v)
print('all together, by class up to sign and order:', dict(sorted(tot.items())))
A = lambda n: {0: 0, 1: 0, 4: 0, 2: 1, 3: -1}[n % 5]              # ten and five-bar of opposite hands at 2 and 3: not consistent
import itertools as it
ok1 = ok3 = 0; N = 0; net = {}
for c, k in tot.items():
    for sg in it.product((1, -1), repeat=3):
        for pm in set(it.permutations(c)):
            d = tuple(a * b for a, b in zip(sg, pm)); N += 1; ok1 += A(d[0]) == 0; good = sum(A(x) for x in d) == 0; ok3 += good
print('of the %d directions these runs take, one copy along an axis is consistent on %d, the ring of three on %d' % (N, ok1, ok3))
