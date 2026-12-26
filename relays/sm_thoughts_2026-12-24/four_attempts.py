"""FOUR_ATTEMPTS.md: the exact core of each sentence. No data; the charges are those of five letters, three of one kind and two of another. python3 four_attempts.py"""
import itertools
import random
from fractions import Fraction as F
random.seed(1226)
# 1. no part of a family is nothing, and the whole is
fam = {"Q": (3, 2, F(1, 6)), "u": (-3, 1, F(-2, 3)), "d": (-3, 1, F(1, 3)), "L": (1, 2, F(-1, 2)), "e": (1, 1, F(1))}
def sums(S): return [sum((1 if c > 0 else -1) * w for c, w, y in S if abs(c) == 3), sum(w * y for c, w, y in S if abs(c) == 3), sum(abs(c) * y for c, w, y in S if w == 2), sum(abs(c) * w * y ** 3 for c, w, y in S), sum(abs(c) * w * y for c, w, y in S)]
ok = [set(s) for n in range(1, 6) for s in itertools.combinations(fam, n) if not any(sums([fam[x] for x in s]))]
print("1. of the 31 collections made of Q, u, d, L and e those whose sums all vanish:", [sorted(x) for x in ok])
# 2. the least crowd of charges that is nothing together (sum and cubes) and has no two that cancel
for n in range(1, 6):
    B = 7 if n < 5 else 9; hits = [c for c in itertools.combinations_with_replacement([q for q in range(-B, B + 1) if q], n) if sum(c) == 0 and sum(q ** 3 for q in c) == 0 and not any(-q in c for q in c)]; print("2. %d charges up to %d, none the opposite of another, sum and cubes nothing: %d%s" % (n, B, len(hits), "" if not hits else ", for instance %s" % (max(hits),)))
# 3. the mirror image and the opposite: a list of one hand is its own mirror image just if it is its own opposite; the two at once give the list back
opp = lambda S: sorted((-c if abs(c) == 3 else c, w, -y) for c, w, y in S); L = sorted(fam.values())
print("3. one family is alike to its opposite: %s; to its opposite's opposite, which is the mirror image of the opposite: %s" % (opp(L) == L, opp(opp(L)) == L))
# 4. masses: with one doublet the third attempt fails just if some word in the two kinds of mass differs from the word backwards
def mm(A, B): return [[sum(x * y for x, y in zip(r, c)) for c in zip(*B)] for r in A]
class G:                                                                            # whole complex numbers
    def __init__(s, a, b=0): s.a, s.b = a, b
    def __add__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __mul__(s, o): return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
def herm(n):
    M = [[None] * n for _ in range(n)]
    for i in range(n):
        M[i][i] = G(random.randint(1, 5))
        for j in range(i): a, b = random.randint(-3, 3), random.randint(-3, 3); M[i][j], M[j][i] = G(a, b), G(a, -b)
    return M
for n in (1, 2, 3):
    told = 0
    for _ in range(200):
        A, B = herm(n), herm(n); found = False
        for w in itertools.chain.from_iterable(itertools.product((A, B), repeat=k) for k in range(1, 7)):
            P = w[0]
            for M in w[1:]: P = mm(P, M)
            if sum((P[i][i] for i in range(n)), G(0)).b: found = True; break
        told += found
    print("4. %d famil%s, one doublet: worlds that can be told from their mirrored opposite, of 200 tried at random: %d" % (n, "y" if n == 1 else "ies", told))
print("   numbers that tell, after everything has been renamed that can be: (N - 1)(N - 2)/2 =", [(n - 1) * (n - 2) // 2 for n in range(1, 6)])
