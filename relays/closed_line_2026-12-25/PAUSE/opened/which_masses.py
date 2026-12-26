"""Which matter can meet through a step of the force? Six letters, the even products, T = (-1) on the sixth. The step's value turns letter 5 into letter 6 and back. Exact, no data."""
import itertools
from collections import Counter
L = range(6); S = [frozenset(c) for k in (0, 2, 4, 6) for c in itertools.combinations(L, k)]
hand = lambda s: -1 if 5 in s else 1
swap = lambda s: (s ^ {4, 5}) if len(s & {4, 5}) == 1 else None          # letters 0-2 three, 3-4 two, 5 the sixth; the value sits on letter 4 and 5
em = lambda s: sum(-1 if i < 3 else 3 if i == 3 else 0 for i in s)       # three times the electric charge, up to the overall sign; it leaves the value alone
def kind(s):
    q, c = em(s)*hand(s), sum(i < 3 for i in s) % 3
    return {0: 'neutral', 1: 'd', 2: 'u', 3: 'e'}[abs(em(s))]
met, alone = Counter(), Counter()
for s in S:
    o = swap(s)
    if o is None: alone[kind(s)] += 1
    else: assert hand(o) == -hand(s) and em(o) == em(s) and o in S; met[kind(s)] += 1
print('even products: meet a partner of the other hand', dict(met), '| stay without a mass', dict(alone), '(halve both for a field that is its own opposite)')
odd = [frozenset(c) for c in itertools.combinations(L, 3)]; print('three letters (not in the even half): meet', dict(Counter(kind(s) for s in odd if swap(s))))
# the even products of six are the thirty-two products of five, with the turn (-1)^k
print('the turn on them is (-1)^(letters of the five):', all(hand(s) == (-1)**len(s - {5}) for s in S), len({s - {5} for s in S}))
# charges that the value leaves alone, in SU(6): diagonal, equal on letters 4 and 5, sum nothing
import numpy as np
print('charges left beside colour once the step has a value:', 6 - np.linalg.matrix_rank(np.array([[1,-1,0,0,0,0],[0,1,-1,0,0,0],[0,0,0,0,1,-1],[1,1,1,1,1,1]])))
fam = [(2, 10, 3), (4, 5, 1)]; print('further charge, one family: sum', sum(y*n for y, n, _ in fam), 'cubes', sum(y**3*n for y, n, _ in fam), 'with the five twice (index 3 for 10, 1 for 5-bar)', sum(y*t for y, _, t in fam))
