"""B2152: what stands beside the known things, by kind, where the force's own matter gives three whole families (L L P closed with an axis of six; sm3, row 2774; B2059).  E8 = 248 kinds, under the force of five letters and what is left beside it.
Phases of the turn on the five others: a sixth three times, nought, a half; the records do nothing on the first three and mix the last two (at the second point these two are changed over).
For each sort: how many kinds, does it hear a known force, what stands of one hand, and the sign s = -1 on the last two.   The sign is an element of what is left over (its determinant is one).
Asked: is every kind that stands of one hand plus under s, and are there kinds with minus that hear no known force?     No measured number.      python3 what_is_left_over.py [plant]      the plant gives the minus to one of the three, and then the known matter hears it"""
import itertools, sys
from fractions import Fraction as F
PLANT = "plant" in sys.argv
A = [F(1, 6)] * 3 + [F(0), F(1, 2)]; POINTS = (A, A[:3] + [A[4], A[3]]); PART = [0, 0, 0, 1, 1]; SIGN = [1, 1, -1, 1, -1] if PLANT else [1, 1, 1, -1, -1]


def c(x): x = x % 1; return int(F(1, 8) < x < F(3, 8)) - int(F(5, 8) < x < F(7, 8))
hand = lambda f: F(sum(c(f(p)) for p in POINTS), 2)


def sorts():
    """(name, known kinds each, what it hears, [(phase function, sign, parts)])"""
    pairs = list(itertools.combinations(range(5), 2)); apart = list(itertools.permutations(range(5), 2)); name = lambda *i: "".join("ab"[PART[k]] for k in i)
    yield "force", 24, "known forces", [(lambda p: F(0), 1, "")]
    yield "ten", 10, "known forces", [(lambda p, i=i: p[i], SIGN[i], name(i)) for i in range(5)]
    yield "ten, opposite", 10, "known forces", [(lambda p, i=i: -p[i], SIGN[i], name(i)) for i in range(5)]
    yield "fivebar", 5, "known forces", [(lambda p, i=i, j=j: p[i] + p[j], SIGN[i] * SIGN[j], name(i, j)) for i, j in pairs]
    yield "fivebar, opposite", 5, "known forces", [(lambda p, i=i, j=j: -p[i] - p[j], SIGN[i] * SIGN[j], name(i, j)) for i, j in pairs]
    yield "beside", 1, "ONLY what is left over", [(lambda p, i=i, j=j: p[i] - p[j], SIGN[i] * SIGN[j], name(i, j)) for i, j in apart] + [(lambda p: F(0), 1, "-")] * 4


if __name__ == "__main__":
    total = 0; odd_free = 0; clean = True; stand = {}
    for what, each, hears, L in sorts():
        tab = {}
        for f, s, part in L: tab.setdefault((part, s), []).append(hand(f))
        for (part, s), h in sorted(tab.items()):
            n = each * len(h); total += n; print("%-18s %-3s %3d kinds | hears %-23s | sign %+d | of one hand, net: %s" % (what, part, n, hears, s, sum(h)))
            if sum(h): stand[(what, part)] = (sum(h), s); clean &= s == 1
            if each == 1 and s == -1: odd_free += n
    print("all together", total, "| of one hand:", ", ".join("%s %s: %s" % (k[0], k[1], v[0]) for k, v in stand.items()))
    print("every kind that stands of one hand is plus: %s | kinds with minus that hear no known force: %d" % (clean, odd_free)); sys.exit(0 if total == 248 and clean and odd_free == 12 else 1)
