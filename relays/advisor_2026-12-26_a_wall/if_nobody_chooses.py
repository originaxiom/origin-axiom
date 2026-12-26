"""If nobody chooses the history: how often does its number of phases leave 0, 1 or 4, 2 or 3 by five? (The advisor seat, 2026-12-26.)

    python3 if_nobody_chooses.py

A history is a word in L = (1 1; 0 1) and F = (1 1; 1 0), an odd number of F; it keeps as many phases as its trace (B2120). Read modulo five the words wander over a finite group, and long
ones are spread evenly over the half with determinant minus one. So the shares are a count in that half. Beside it all words of a length, by whole numbers."""
import collections, itertools
from fractions import Fraction as Q
G = [(a, b, c, d) for a, b, c, d in itertools.product(range(5), repeat=4) if (a*d - b*c) % 5 == 4]
by = collections.Counter({0: 0, 1: 0, 2: 0})
for a, b, c, d in G: by[min((a + d) % 5, -(a + d) % 5)] += 1
print("in the half with determinant -1, %d elements: leaves nothing %s, one or four %s, two or three %s" % (len(G), *(Q(by[k], len(G)) for k in (0, 1, 2))))
S = collections.Counter({((1, 0, 0, 1), 0): 1}); mul = lambda m, n: ((m[0]*n[0] + m[1]*n[2]) % 5, (m[0]*n[1] + m[1]*n[3]) % 5, (m[2]*n[0] + m[3]*n[2]) % 5, (m[2]*n[1] + m[3]*n[3]) % 5)
for n in range(1, 41):
    T = collections.Counter()
    for (m, o), k in S.items(): T[mul(m, (1, 1, 0, 1)), o] += k; T[mul(m, (1, 1, 1, 0)), 1 - o] += k
    S = T
    if n in (6, 8, 10, 14, 20, 40):
        c = collections.Counter()
        for (m, o), k in S.items():
            if o: c[min((m[0] + m[3]) % 5, -(m[0] + m[3]) % 5)] += k
        t = sum(c.values()); print("all words of %2d letters with an odd number of F: %.4f %.4f %.4f" % (n, *(c[k]/t for k in (0, 1, 2))))
