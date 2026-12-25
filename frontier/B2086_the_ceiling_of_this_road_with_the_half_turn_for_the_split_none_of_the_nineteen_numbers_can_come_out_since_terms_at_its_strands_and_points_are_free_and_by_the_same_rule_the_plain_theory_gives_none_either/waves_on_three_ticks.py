"""Three ticks, flat: what stands is the same everywhere.  Fields that are forms (0..3) without and with a direction, with each of the three signs on the records; T (space turned round a point) has to be +1.  a, b, ab are the half-turns about 1, 2, 3."""
import itertools
turn = {'a': (1, -1, -1), 'b': (-1, 1, -1), 'ab': (-1, -1, 1)}
signs = {'none': {'a': 1, 'b': 1, 'ab': 1}, 'kept by the half-turn about 1': {'a': 1, 'b': -1, 'ab': -1}, 'about 2': {'a': -1, 'b': 1, 'ab': -1}, 'about 3': {'a': -1, 'b': -1, 'ab': 1}}
forms = [f for p in range(4) for f in itertools.combinations(range(3), p)]
def standing(direction, sign, T=1):
    out = []
    for f in forms:
        for d in (range(3) if direction else [None]):
            idx = f + (() if d is None else (d,)); ok = all(sign[g]*eval('*'.join(['1'] + ['(%d)' % turn[g][i] for i in idx])) == 1 for g in turn)
            if ok and (-1)**len(idx) == T: out.append((''.join('dx%d' % (i + 1) for i in f) or '1') + ('' if d is None else ' along %d' % (d + 1)))
    return out
for name, s in signs.items():
    print('%-32s forms: %-18s forms with a direction: %s' % (name, standing(False, s), standing(True, s)))
print('a step along the history (a form of degree one, T turns it round):', {n: [w for w in standing(False, s, -1) if w.count('dx') == 1] for n, s in signs.items()})
assert all(len(standing(False, s)) == 1 and len(standing(True, s)) == 3 for s in signs.values())
