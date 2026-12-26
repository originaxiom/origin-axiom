"""K13: five letters, a sign carried by k of them, and a scalar in the five that has a light wave only where the sign is heard. What is left when it has a value: forces, charges, and which of matter finds a partner.
Exact. No data."""
import itertools, sys
from collections import Counter
from fractions import Fraction as Q
import numpy as np
def world(N, k, h_hears=True):
    """sign on the first k letters; the value sits on one letter: the first if it hears the sign, the last if not"""
    h = 0 if h_hears else N - 1; rest = [i for i in range(N) if i != h]; parts = [p for p in ([i for i in rest if i < k], [i for i in rest if i >= k]) if p]
    forces = sum(len(p)**2 for p in parts) - 1; return h, sorted((len(p) for p in parts), reverse=True), forces, parts
def masses(N, k, second=True):
    """even products of five letters; the couplings 10 10 5 and 10 5bar 5bar, 1 5bar 5 with the value on letter h: S and S' with no letter in common that make all but h, or that make all and h twice"""
    h, sizes, f, parts = world(N, k); big = max(parts, key=len); q = [Q(0)]*N
    if len(parts) == 2:
        a, b = parts
        for i in a: q[i] = Q(1, len(a))
        for i in b: q[i] = Q(-1, len(b))
        lone = [p for p in parts if len(p) == min(map(len, parts))][0][0]; q = [x/q[lone] for x in q]          # the lone letter has charge one
    E = [S for r in range(0, N + 1, 2) for S in itertools.combinations(range(N), r)]; full = Counter(range(N)); pairs = {S: set() for S in E}; deg = set()
    for S, T in itertools.combinations_with_replacement(E, 2):
        c = Counter(S) + Counter(T); up = Counter(full); up[h] -= 1; dn = Counter(full); dn[h] += 1
        for want in ((+up, dn) if second else (+up,)):
            if c == want:
                pairs[S].add(T); pairs[T].add(S); hear = [sum(i < k for i in x) % 2 for x in (S, T)]; deg.add(2*sum(hear) + 1)                    # a wave that hears the sign is of degree two, the step of degree one
    show = Counter()
    for S in E: show[(sum(i in big for i in S), str(sum((q[i] for i in S), Q(0))), 'tied' if pairs[S] else 'free')] += 1
    return dict(sorted(show.items())), deg, [str(x) for x in q]
a, b = masses(5, 2), masses(5, 4); ok = True
for k in (2, 4): h, s, f, p = world(5, k); print('sign on %d letters, the value on one that hears it: letters alike at the end %s, forces %d; charges of the letters %s' % (k, s, f, masses(5, k)[2])); ok &= s == [3, 1] and f == 9
for k in (2, 4): h, s, f, p = world(5, k, False); print('sign on %d letters, the value on one that does not hear it: %s, forces %d' % (k, s, f)); ok &= s != [3, 1]
print('matter at the end (letters of the three, charge, tied or free): the same for two and for four: %s' % (a[0] == b[0])); [print('   %s: %d' % x) for x in a[0].items()]
a1, b1 = masses(5, 2, False), masses(5, 4, False); print('by the product of the algebra alone, without the rule that the scalar\'s opposite takes a letter away: tied %d and %d of 16, the same: %s' % (sum(n for x, n in a1[0].items() if x[2] == 'tied'), sum(n for x, n in b1[0].items() if x[2] == 'tied'), a1[0] == b1[0])); ok &= a1[0] == b1[0]
print('degrees along the history of every mass term add up to three: %s and %s' % (a[1], b[1])); ok &= a[0] == b[0] and a[1] == b[1] == {3} and all('free' not in x or x[1] == '0' for x in a[0])
print('forces that the sign leaves and the value breaks: %d for two (the weak ones), %d for four (six turn colour into the lone letter, one is neutral)' % ((9 + 4 - 1) - 9, (16 + 1 - 1) - 9))
for N in range(3, 14, 2): w = sorted({tuple(world(N, k)[1]) for k in range(2, N, 2)}); print('%2d letters: at the end %s' % (N, ' or '.join(' + '.join(map(str, x)) for x in w)))
print('DECISIVE: five letters leave three alike and one alone whichever way the sign is carried, with the same charges and masses: %s' % ('yes' if ok else 'NO')); sys.exit(0 if ok else 1)
