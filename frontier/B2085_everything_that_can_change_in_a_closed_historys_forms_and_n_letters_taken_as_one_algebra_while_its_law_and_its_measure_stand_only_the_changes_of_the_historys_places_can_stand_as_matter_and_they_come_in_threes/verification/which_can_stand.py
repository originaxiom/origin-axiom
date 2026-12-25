"""B2085: which of the changes that stand can stand as matter in D further dimensions?  For every N, by whole sorts, from the charges; the cube by closed formulas for every N; and for N = 5 every set of pieces.
The places' changes are of degree one along the history, the letters' of degree nought, and the hand goes with the degree (B2083): so the two sorts have opposite hands.  Whole numbers.   python3 which_can_stand.py"""
import itertools, sys
from math import comb
def points(n): return [tuple(p) + (-sum(p),) for p in ([(3*a*a + b*a + 1) % 11 - 5 for a in range(n - 1)] for b in range(1, 5))]
def half(n, par): return [c for k in range(par, n + 1, 2) for c in itertools.combinations(range(n), k)]
def charges(n, x):
    """of the odd changes: of a place (an even set of letters), of the letters (an even set less one letter), and of what the measure takes from the letters' (an odd set, not all)"""
    q = lambda c: sum(x[i] for i in c); return [q(c) for c in half(n, 0)], [q(c) - x[a] for c in half(n, 0) for a in range(n)], [q(c) for c in half(n, 1) if len(c) < n]
def left(parts, D):
    """is nothing left of degree D/2 + 1, D/2 - 1, ... in the sum of (times) x (powers of the charges)?"""
    return all(sum(t*(sum(c**k for c in ch) if k else len(ch)) for t, ch in parts) == 0 for k in range(D//2 + 1, -1, -2))
def stand(n, which, top=20):
    X = points(n); S = [charges(n, x) for x in X]; kind = {'places': lambda s: [(3, s[0])], 'letters': lambda s: [(1, s[1])], 'letters, measure kept': lambda s: [(1, s[1]), (-1, s[2])], 'all': lambda s: [(3, s[0]), (-1, s[1]), (1, s[2])]}[which]
    return [D for D in range(2, top + 1, 2) if all(left(kind(s), D) for s in S)]
def A(n, k): return 0 if k in (0, n) else comb(n - 2, k - 1)*(n - 2*k)//(n - 2)                     # the cube of the k-th exterior power, in units of one letter's (n > 2)
def cube(n):
    """of the letters' odd changes, whole and with the measure kept, and of their pieces with the measure kept, by the number of letters"""
    even, odd = sum(A(n, k) for k in range(0, n + 1, 2)), sum(A(n, k) for k in range(1, n, 2)); whole = -2**(n - 1) + n*even; return whole, whole - odd, [-comb(n, k) + n*A(n, k) - (A(n, k - 1) if k else 0) for k in range(0, n + 1, 2)]
PLACES, LETTERS = {'1': (1, 0), '10': (10, 1), '5b': (5, -1)}, {'5b': (5, -1), '45': (45, -6), '15b': (15, -9)}
def sets():
    """N = 5, four dimensions, the measure kept: all sets of pieces without an anomaly, the places' up to three times each with the one hand, the letters' once with the other"""
    out = []
    for p in itertools.product(range(4), repeat=3):
        for l in itertools.product((0, 1), repeat=3):
            if sum(n*v[1] for n, v in zip(p, PLACES.values())) == sum(n*v[1] for n, v in zip(l, LETTERS.values())): out.append((p, l))
    return out
def greatest():
    S = sets(); return [(p, l) for p, l in S if not any((q, m) != (p, l) and all(a <= b for a, b in zip(p + l, q + m)) for q, m in S)]
if __name__ == '__main__':
    ok = []; print('N: the further dimensions up to 20 in which the odd changes stand, whole: the places\' | the letters\' | the letters\', the measure kept | all together, the measure kept')
    for n in range(3, 10): r = [stand(n, w) for w in ('places', 'letters', 'letters, measure kept', 'all')]; print('  %d: %s' % (n, ' | '.join(str(x or 'none') for x in r))); ok += [r[1:] == [[], [], []], r[0] == [D for D in range(4, 21, 4) if n % 2 == 0 or D <= 2*n - 6]]
    print('the cube of the letters\' odd changes, in units of one letter\'s: whole, the measure kept, and its pieces')
    for n in range(3, 14): w, k, P = cube(n); print('  %d: %d, %d, %s' % (n, w, k, P)); ok += [w == (-7 if n == 3 else -2**(n - 1)), k == (-8 if n == 3 else -2**(n - 1)), sum(P) == k]
    ok += [cube(n)[1] != 0 for n in range(3, 200)]
    G = greatest(); size = lambda p, l: sum(n*v[0] for n, v in zip(p, PLACES.values())) + sum(n*v[0] for n, v in zip(l, LETTERS.values()))
    print('five letters, four dimensions, the measure kept, a sort cut into pieces: greatest sets (1, 10, 5b of the places; 5b, 45, 15b of the letters), with their size:', [(p, l, size(p, l)) for p, l in sorted(G, key=lambda s: -size(*s))])
    ok += [sorted(size(*g) for g in G) == [43, 48], ((3, 3, 3), (0, 0, 0)) in G, not any(l[1] or l[2] for _, l in sets()), all(p[1] == p[2] for p, l in sets() if l == (0, 0, 0))]
    print('all as stated' if all(ok) else 'NOT as stated'); sys.exit(0 if all(ok) else 1)
