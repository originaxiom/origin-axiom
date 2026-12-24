"""If consistency is asked on longer runs of K too, what can stand on the tick's own run? Collections kept by the tick, with whole numbers of copies (mirror copies count negative): an integer lattice cut out by one condition per class.
Classes from longer_runs.py: up to size 3: (1,1,1); 7: (1,1,3); 9: (1,3,3) as well; 11: (1,1,5). All starts: every order and sign."""
import itertools, runpy, io, contextlib
from math import gcd
from flint import fmpz_mat
with contextlib.redirect_stdout(io.StringIO()): ns = runpy.run_path('least_copies.py')
orbits, net, tick, D = ns['orbits'], ns['net'], ns['tick'], ns['D']
def odd(shape): return {tuple(a * b for a, b in zip(p, s)) for p in set(itertools.permutations(shape)) for s in itertools.product((1, -1), repeat=3)}
def upto_tick(S):                                                 # conditions of a collection kept by the tick are the same at d and tick(d), and at -d
    out = []; seen = set()
    for d in sorted(S):
        c = {d, tick(d), tick(tick(d))}; c |= {tuple(-x for x in y) for y in c}
        if not (c & seen): out.append(d)
        seen |= c
    return out
# one variable per orbit, but copies that agree on every odd class up to sign are one: group the orbits by their values on all odd classes modulo 10
allodd = [d for d in itertools.product((1, 3, 5, 7, 9), repeat=3)]
def sig(o): return tuple(net(o, d) for d in allodd[::7]) + tuple(net(o, d) for d in allodd[:12])
V = {}
for o in orbits:
    s = sig(o); m = tuple((-a, -b) for a, b in s)
    if s not in V and m not in V and any(x != (0, 0) for x in s): V[s] = o
O = list(V.values()); print('independent orbits:', len(O), '(rings %d, single %d)' % (sum(len(o) == 3 for o in O), sum(len(o) == 1 for o in O)))
S = set()
for name, new in (('four starts of the tick three times', (1, 1, 1)), ('and size 7', (1, 1, 3)), ('and size 9', (1, 3, 3)), ('and size 11', (1, 1, 5)), ('and (3,3,3), three times round', (3, 3, 3)), ('and (1,3,5)', (1, 3, 5)), ('and (3,3,5)', (3, 3, 5)), ('and (1,5,5), (3,5,5)', (1, 5, 5))):
    S |= odd(new) | (odd((3, 5, 5)) if new == (1, 5, 5) else set()); C = upto_tick(S); M = fmpz_mat([[net(o, d)[0] - net(o, d)[1] for o in O] for d in C]); n = len(O)
    # integer kernel by the Hermite form of the transpose with an identity beside it
    A = fmpz_mat([[int(M[i, j]) for i in range(len(C))] + [int(j == k) for k in range(n)] for j in range(n)]).hnf(); ker = [[int(A[i, len(C) + k]) for k in range(n)] for i in range(n) if all(A[i, j] == 0 for j in range(len(C)))]
    N = [sum(a * net(o, D)[0] for a, o in zip(v, O)) for v in ker]; g = 0
    for x in N: g = gcd(g, x)
    print('%-38s conditions %3d, free %3d; the net number on the tick\'s own run is a multiple of %d' % (name, len(C), len(ker), g))
