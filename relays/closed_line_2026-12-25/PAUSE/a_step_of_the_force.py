"""For the pause. Could the weak doublet be a step of the force itself? Six letters; the turn T takes the sixth over against the other five; a sign on the records sits on letters 4 and 5.
(1) What stands of the force's own field, by the ladder of M12: on the start a force in four dimensions, on the steps a scalar. (2) The price: the matter that six letters make in even products, and its sums
for the force that is left at the special points, five letters and one charge. Exact. No data."""
import itertools, pathlib, sys
from collections import Counter, defaultdict
from fractions import Fraction as Q
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'M12'))
from ladder import after, ladder, moves, runs
p = 1000003; t = [1, 1, 1, 1, 1, -1]; on = [0, 0, 0, 1, 1, 0]; one = np.array([[1]]); outcome = Counter(); some = 0
for w in [w for w in runs(8) if w.count('F') % 2]:
    signs = [(a, b) for a, b in itertools.product((1, -1), repeat=2) if (a, b) != (1, 1) and [int(x[0, 0]) % p for x in after(moves(w), a*one, b*one, p)[:2]] == [a % p, b % p]]
    some += bool(signs)
    for a, b in signs:
        got = defaultdict(Counter)
        for i, j in itertools.product(range(6), repeat=2):
            h = on[i] ^ on[j]; r = ladder(moves(w), (a if h else 1)*one, (b if h else 1)*one, t[i]*t[j]*one, p, 1, 2); assert r[0]
            kind = tuple(sorted(('three' if k < 3 else 'two' if k < 5 else 'sixth') for k in (i, j)))
            for rung, name in ((0, 'force'), (1, 'scalar')): got[name][kind] += r[1][rung]
        outcome[tuple((n, tuple(sorted((k, c) for k, c in got[n].items() if c))) for n in ('force', 'scalar'))] += 1
print('closed odd histories of up to eight letters that keep a sign: %d, with %d signs in all; what stands of the force of six letters:' % (some, sum(outcome.values())))
for o, k in outcome.items():
    for name, what in o: print('   %-7s %s' % (name, ', '.join('%s-%s %d' % (*x, c) for x, c in what)))
    print('   the same on %d of them' % k)
# matter: even products of six letters, one wave each; T gives the hand; a state of the other hand is counted as its opposite of the one hand
Y = [1, 1, 1, 1, 1, -5]; fam = Counter(); sums = [0, 0, 0]
for k in (0, 2, 4, 6):
    for S in itertools.combinations(range(6), k):
        hand = 1
        for i in S: hand *= t[i]
        y = sum(Y[i] for i in S); five = sum(i < 5 for i in S); fam[(five if hand > 0 else 5 - five, y*hand)] += 1; x = hand*(1 if 0 in S else 0) - hand*(1 if 1 in S else 0); sums[0] += hand*y; sums[1] += hand*y**3
        d = (0 in S) - (1 in S); sums[2] += hand*y*d*d
print('matter of one hand from the even products of six letters: (letters of the five, charge) times: %s' % dict(sorted(fam.items())))
print('a field that is its own opposite has half of it. Sums for the further charge, half of: %d, cubes %d, with the five twice %d' % tuple(sums))
print('DECISIVE: one weak doublet stands as a step and nothing else does, on every history that keeps a sign: %s; the further charge has an anomaly beside this matter: %s' % (len(outcome) == 1 and dict(list(outcome)[0])['scalar'] == ((('sixth', 'two'), 4),), any(sums)))
