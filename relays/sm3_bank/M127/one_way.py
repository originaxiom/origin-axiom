"""Hostile on B2143, section 2: five letters, phases that an odd ring keeps, product one, what gives weight light in one group alone.
sm3, data-free, exact.   --control: the product of the phases is not asked to be one."""
import sys, itertools
from collections import Counter
CONTROL = '--control' in sys.argv
bad = []
def say(n, ok):
    print(('ok   ' if ok else 'FAIL ') + n)
    if not ok: bad.append(n)
def ways(t, N=5):
    """phases in t-th parts of a round; the group with none is where a plain scalar is light: it must be there, and not be all"""
    out = {}
    for ph in itertools.combinations_with_replacement(range(t), N):
        if (sum(ph) % t and not CONTROL) or ph.count(0) in (0, N): continue
        c = Counter(ph); rest = tuple(sorted((v for k, v in c.items() if k), reverse=True))
        out.setdefault((c[0], rest), []).append(ph)
    return out
total = {}
for t in (3, 5, 7, 9, 11, 13, 15):
    w = ways(t); total[t] = w
    print(f'trace {t}: (letters with nothing; the others by like phase): cases', {k: len(v) for k, v in sorted(w.items(), reverse=True)})
say('with cube roots three ways and not one: 2+3, 3+1+1, 1+2+2', set(total[3]) == {(2, (3,)), (3, (1, 1)), (1, (2, 2))})
say('at trace five there are ways, though three does not divide it', len(total[5]) > 0 and (2, (2, 1)) in total[5])
say('two letters may carry a phase, and its opposite', all((3, (1, 1)) in w for w in total.values()))
say('four that carry nothing and one that carries something: never', all((4, (1,)) not in w for w in total.values()))
say('if there are just two groups: three with a cube root, two with nothing, where three divides the trace, and nothing else',
    all({k for k in w if len(k[1]) == 1} == ({(2, (3,))} if t % 3 == 0 else set()) for t, w in total.items()))
say('if two letters carry nothing and the phase is a cube root: only three alike', {k for k in total[3] if k[0] == 2} == {(2, (3,))})
say('if two letters carry nothing and the order is free: three ways', {k for w in total.values() for k in w if k[0] == 2} == {(2, (3,)), (2, (2, 1)), (2, (1, 1, 1))})
print('DECISIVE: three and two is the one way only if there are to be just two groups, or a cube root and a doublet' if not bad else 'NOT AS FORETOLD')
sys.exit(1 if bad else 0)
