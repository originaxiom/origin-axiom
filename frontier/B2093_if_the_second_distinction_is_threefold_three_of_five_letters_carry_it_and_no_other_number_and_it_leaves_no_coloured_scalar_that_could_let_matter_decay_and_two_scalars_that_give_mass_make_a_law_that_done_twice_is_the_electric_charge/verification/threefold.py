"""The second distinction, if it is threefold.  A phase on the two records of a closed odd history that no place feels (B2087), carried by some of the five letters and not by the others, all that carry it the same; the letters' own integral is kept, so the phases multiply to one.
(1) How many letters can carry a phase of order n?  (2) A phase of order three on three letters: which parts of the scalars does it leave a constant for?  (3) The two scalars of the letters that can give mass: what is the law done twice when both have a value?   python3 threefold.py"""
import itertools
from collections import Counter
def carriers(N, n): return [m for m in range(1, N) if m % n == 0]                        # r^m = 1 for r of order n
C, Wk = (0, 1, 2), (3, 4)                                                               # colours and weak letters
Q6 = lambda s, minus=(): sum(-2 if i in C else 3 for i in s) - sum(-2 if i in C else 3 for i in minus)
def letter_to(k): return [(s, a) for s in itertools.combinations(range(5), k) for a in range(5)]
def pieces(k, moved):
    """products of k letters (moved: a letter that goes there, its opposite; the part with a divergence taken off): how many by (number of colour letters less colour letters moved) modulo three"""
    if not moved: return Counter(sum(i in C for i in s) % 3 for s in itertools.combinations(range(5), k))
    c = Counter((sum(i in C for i in s) - (a in C)) % 3 for s, a in letter_to(k)); c.subtract(Counter(sum(i in C for i in s) % 3 for s in itertools.combinations(range(5), k - 1)) if k else {}); return +c
LISTS = {'the turn leaves the letters: 24, 40-bar, three 5, three 10-bar, three 1': [(1, True, 1), (3, True, 1), (1, False, 3), (3, False, 3), (5, False, 3)],
         'the turn turns them: 24, 40-bar, 5-bar, 45, 15-bar': [(1, True, 1), (3, True, 1), (0, True, 1), (2, True, 1), (4, True, 1)],
         'changes of the law: 5-bar, 45, 15-bar, three 1, 10, 5-bar': [(0, True, 1), (2, True, 1), (4, True, 1), (0, False, 3), (2, False, 3), (4, False, 3)]}
def left(entries):
    tot = keep = 0
    for k, moved, n in entries: p = pieces(k, moved); tot += n*sum(p.values()); keep += n*p[0]
    return tot, keep
def mul(a, b): return (0, 0) if a & b else (a | b, -1 if sum(bin(a >> (i + 1)).count('1') for i in range(5) if b >> i & 1) & 1 else 1)
def act(D, f):
    out = Counter()
    for (m, a), x in D.items():
        for n, y in f.items():
            if n >> a & 1: r, t = mul(m, n ^ (1 << a)); out[r] += t*x*y*(-1)**bin(n & ((1 << a) - 1)).count('1') if t else 0
    return out
def bracket(D, E):
    """of two odd changes: D E + E D"""
    out = Counter()
    for A, B in ((D, E), (E, D)):
        for a in range(5):
            for m, x in act(A, {m: x for (m, b), x in B.items() if b == a}).items(): out[(m, a)] += x
    return {k: v for k, v in out.items() if v}
H5 = {(0, 4): 1}                                                                        # the neutral weak letter goes to a number
def two(b, c, a, x): r, t = mul(1 << b, 1 << c); return {(r, a): t*x}
H45 = {}; [H45.update(two(c, 4, c, 1)) for c in C]; H45.update(two(3, 4, 3, -3))         # the neutral weak letter turns the others, colours by 1, the charged weak letter by -3
if __name__ == '__main__':
    for n in range(2, 7): print('a phase of order %d can be carried by %s of five letters' % (n, carriers(5, n) or 'none'))
    print('other numbers of letters, order three:', {N: carriers(N, 3) for N in range(3, 9)})
    for name, e in LISTS.items(): print('%-75s %d states, %d of them with a constant when three letters carry a phase of order three: no colour, or eight colours' % ((name,) + left(e)))
    b = bracket(H5, H45); d = [b.get((1 << i, i), 0) for i in range(5)]; print('the 5-bar and the 45 with a value each: the law done twice is, on the letters,', d, '; all else nothing:', set(b) <= {(1 << i, i) for i in range(5)}, '; three times the electric charge -1/3, -1/3, -1/3, 1, 0:', d == [-1, -1, -1, 3, 0])
    print('each by itself:', bracket(H5, H5), bracket(H45, H45))
