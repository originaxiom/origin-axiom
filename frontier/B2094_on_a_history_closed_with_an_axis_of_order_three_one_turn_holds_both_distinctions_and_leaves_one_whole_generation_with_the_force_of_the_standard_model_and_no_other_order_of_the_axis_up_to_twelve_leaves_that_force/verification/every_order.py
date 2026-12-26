"""A closed odd history closed with an axis of order n: T done 2 n times is nothing.  T may do to five letters whatever closes: five angles, whole multiples of 1/2n.
At a special point T takes the three directions to the opposite of their turn by j/n, j = 0, 1, -1.  A product of letters stands on a direction if T leaves the two together (an even rung) or takes them to their opposite (an odd rung).
Matter is what is odd: an even number of letters on an odd rung, of the one hand (-1), an odd number on an even rung, of the other (+1).
For every n and every way: the measure stands on the history itself (the phases of the letters multiply to -1), something charged stands, no anomaly in four further dimensions (the parts of degree one and three of the sum over charges).
For every order at once (agy-exp, M130): the lemma, that pairs and fours of five letters with no cubic anomaly stand equally often; and the rule, what T does to a letter, and to two, times -1 for each letter, is one of the three things that a direction brings.   python3 every_order.py"""
import itertools, random
from collections import Counter
from fractions import Fraction as F
CHARGES = ((1, 2, 4, -3, -4), (3, -1, 5, -9, 2))
SETS = [s for r in range(6) for s in itertools.combinations(range(5), r)]
SUMS = [[sum(x[i] for i in s) for s in SETS] for x in CHARGES]
def stands(angles, n):
    """for each product of letters: (as matter, as force or scalar), numbers with their sign"""
    out = []
    for s in SETS:
        a = sum(angles[i] for i in s); up = sum((n + 2*j + a) % (2*n) == 0 for j in (0, 1, -1)); down = sum((n + 2*j + a) % (2*n) == n for j in (0, 1, -1)); out.append((-down, up) if len(s) % 2 == 0 else (up, -down))
    return out
def sound(matter): return all(sum(m*c**k for m, c in zip(matter, q)) == 0 for q in SUMS for k in (1, 3))
def ways(n):
    """[(angles, blocks of equal letters, how often a product of letters stands, how many even things of places)]"""
    out = []
    for angles in itertools.combinations_with_replacement(range(2*n), 5):
        if sum(angles) % (2*n) != n: continue
        r = stands(angles, n); m = [x[0] for x in r]
        if sound(m) and any(m[i] for i, s in enumerate(SETS) if 0 < len(s) < 5): out.append((angles, tuple(sorted(Counter(angles).values(), reverse=True)), tuple(sorted(set(map(abs, m)))), sum(abs(x[1]) for x in r)))
    return out
def lemma():
    """ten pairs and five fours of five letters, charges adding up to nothing: the rank of the cubic parts, whole numbers"""
    rng = random.Random(1); pairs = list(itertools.combinations(range(5), 2)); M = []
    for _ in range(40): x = [rng.randrange(-9, 10) for _ in range(4)]; x.append(-sum(x)); M.append([F((x[i] + x[j])**3) for i, j in pairs] + [F(-x[i]**3) for i in range(5)])
    assert all(sum(row) == 0 for row in M); r = 0
    for c in range(15):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; M[r] = [v/M[r][c] for v in M[r]]
        for i in range(r + 1, len(M)):
            if M[i][c]: f = M[i][c]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        r += 1
    return r
def rule(n):
    """an order above two: what T does to each letter, times -1, as a multiple of 1/n; each and each two together among 0, 1, -1; all five adding up to nothing"""
    C = {0, 1, n - 1}; return [a for a in itertools.combinations_with_replacement(sorted(C), 5) if sum(a) % n == 0 and all((p + q) % n in C for p, q in itertools.combinations(a, 2))]
def letters_changes(angles, n, colour=(0, 1, 2)):
    """a letter goes to a product of letters, no direction and no divergence: on the closed history there is just the constant, which T leaves, and the volume, which T takes to its opposite; so it stands just if T does +1 or -1 to it.
    {(how many letters it goes to, colours less colours moved, modulo three): number}, and how many there are in all"""
    ang = lambda s: sum(angles[i] for i in s) % (2*n); tri = lambda s: sum(i in colour for i in s); out = Counter(); tot = 0
    for k in range(5):
        ps = [s for s in SETS if len(s) == k]; lower = [s for s in SETS if len(s) == k - 1]; tot += 5*len(ps) - len(lower)
        for s in ps:
            for a in range(5):
                if (ang(s) - angles[a]) % n == 0: out[(k, (tri(s) - (a in colour)) % 3)] += 1
        for s in lower:
            if ang(s) % n == 0: out[(k, tri(s) % 3)] -= 1
    return +out, tot
if __name__ == '__main__':
    for n in range(1, 13):
        w = ways(n); print('axis of order %2d, T done %2d times is nothing: %d ways' % (n, 2*n, len(w)))
        for a, b, often, even in w: print('      angles %s of %d; letters alike in %s; every product of letters stands %s; even changes of places %d' % (' '.join(map(str, a)), 2*n, ' '.join(map(str, b)), '/'.join({1: 'once', 3: 'three times'}.get(o, str(o)) for o in often), even))
    print('the lemma: rank %d of 15, and all alike is the one way' % lemma()); print('the rule, orders three to sixty: %s ways' % ', '.join('%d: %d' % (n, len(rule(n))) for n in range(3, 61)))
    a = (1, 1, 1, 3, 3); r = stands(a, 3); print('order three, three letters with angle 1 and two with 3 of 6: the cube takes all five over: %s; the square leaves the two: %s; matter:' % (all(3*x % 6 == 3 for x in a), [2*x % 6 == 0 for x in a]), {('%dc%dw' % (sum(i < 3 for i in s), sum(i > 2 for i in s))): r[k][0] for k, s in enumerate(SETS)})
    c, tot = letters_changes(a, 3); print('   the letters\' own changes there: %d of %d stand, %s; with the colour of a quark: %d' % (sum(c.values()), tot, {k: v for (k, r), v in sorted(c.items())}, sum(v for (k, r), v in c.items() if r)))
    c, tot = letters_changes((1,)*5, 1); print('   with no axis and all letters alike: %d of %d; with the colour of a quark: %d' % (sum(c.values()), tot, sum(v for (k, r), v in c.items() if r)))
