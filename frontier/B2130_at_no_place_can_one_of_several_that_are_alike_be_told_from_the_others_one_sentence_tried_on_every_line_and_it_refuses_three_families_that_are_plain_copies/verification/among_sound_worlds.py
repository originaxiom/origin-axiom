"""B2130, section 5, P-981: least cost by the number of letters, among all numbers and among those whose world is there and sound in four dimensions.  The eight weights on curved histories are agy-002's (row 2568), its program run again by main with the same output.  Fractions.   python3 among_sound_worlds.py"""
import itertools
from fractions import Fraction as Q
def even(n): return [s for k in range(0, n + 1, 2) for s in itertools.combinations(range(n), k)]
def xs(n): return [tuple(range(1, n)) + (-n * (n - 1) // 2,), tuple((-2)**j for j in range(n - 1)) + (-sum((-2)**j for j in range(n - 1)),), (1, -1) + (0,) * (n - 2)]
def world(n):
    """four dimensions, one half of the products: what is left that has a charge and no partner, and whether the sums vanish"""
    st = even(n); w = [tuple(sum(x[i] for i in s) for x in xs(n)) for s in st]; left = sorted(w) != sorted(tuple(-q for q in v) for v in w)
    return "empty" if not left else ("sound" if all(sum(v[j]**p for v in w) == 0 for j in range(len(xs(n))) for p in (1, 3)) else "unsound")
W = {n: world(n) for n in range(2, 14)}; ALL = list(W); SOUND = [n for n in ALL if W[n] == "sound"]
heads = lambda c: (lambda n: c * 2**(n - 1) - (n * n - 1)); index = lambda n: Q(0) if n == 2 else Q(2)**(n - 4)
fade = lambda g: (lambda n: Q(2, 3) * g * index(n) - Q(11, 3) * n); bulk = lambda m: (lambda n: Q(m, 3) * index(n) - Q(19, 6) * n)
least = lambda f, ns: min(ns, key=f)
print("worlds of n letters in four dimensions:", W)
print("weight of a head of matter against one of the force: least among all / among the sound")
for c in (Q(1, 4), Q(1, 2), Q(51, 100), Q(11, 16), Q(1), Q(9, 8), Q(21, 8), Q(3), Q(16, 5), Q(24, 5), Q(48, 5)): print("   %-7s %2d  %2d" % (c, least(heads(c), ALL), least(heads(c), SOUND)))
for name, c in (("FLFLFLLL", 4.1849), ("LLFFLFFF", 3.6853), ("LLFLLFLF", 1.7046), ("FFFFFL", .9690), ("LFLFFFF", .1492), ("LLFLFFFF", 2.8339), ("LFLFLF", -.7218), ("LFLFLFFF", .2264)): print("   on %-9s %7.4f  %2d  %s" % (name, c, least(heads(c), ALL), least(heads(c), SOUND) if c > 0 else "no least"))
print("how fast the force fades, by the number of families: least among all / among the sound:", {g: (least(fade(g), ALL), least(fade(g), SOUND)) for g in range(1, 8)})
print("the same in all seven dimensions, weights 24 and 48:", {m: (least(bulk(m), ALL), least(bulk(m), SOUND)) for m in (24, 48)})
print("five before seven just if a head weighs more than", Q(48 - 24, 64 - 16), "; among all just between", Q(11, 16), "and", Q(9, 8))
