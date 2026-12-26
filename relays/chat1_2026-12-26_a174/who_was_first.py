#!/usr/bin/env python3
"""A174. Two rows x, y of two letters. Write x then y, and y then x. How many letters go by until it is seen which was first?
Expected before the run (by hand): if it is ever seen, then at the latest by the last letter but one; and the pairs for which it takes that long are just
those that come from (a, b) or (b, a) by writing one row before the other, again and again: none missing and none more. For lengths m, n
without a common factor there are just two such pairs, one the other with its letters renamed; with a common factor none."""
from itertools import product
from math import gcd
N = 15
def seen(x, y):
    p, q = x + y, y + x
    return next((i for i in range(len(p)) if p[i] != q[i]), None)       # letters that agree before the first difference
made, front = set(), [("a", "b"), ("b", "a")]
while front:
    x, y = front.pop()
    if len(x) + len(y) > N or (x, y) in made: continue
    made.add((x, y)); front += [(x, x + y), (y + x, y)]
late, over, best = set(), 0, {}
for s in range(2, N + 1):
    for w in product("ab", repeat=s):
        w = "".join(w)
        for m in range(1, s):
            x, y = w[:m], w[m:]; k = seen(x, y)
            if k is None: continue
            best[m, s - m] = max(best.get((m, s - m), -1), k); over += k > s - 2
            if k == s - 2: late.add((x, y))
print("pairs up to", N, "letters together: seen later than the last but one:", over)
print("as late as can be:", len(late), " made by writing one before the other:", len(made), " the same set:", late == made)
print("latest for lengths m, n is m + n - 1 - (greatest common factor):", all(v == m + n - 1 - gcd(m, n) for (m, n), v in best.items()))
print("pairs for lengths without a common factor:", {sum(1 for x, y in late if (len(x), len(y)) == (m, n)) for m, n in best if gcd(m, n) == 1},
      " with one:", {sum(1 for x, y in late if (len(x), len(y)) == (m, n)) for m, n in best if gcd(m, n) > 1})
print("renaming the letters and naming the other row first:", all((y.translate(str.maketrans("ab", "ba")), x.translate(str.maketrans("ab", "ba"))) in late for x, y in late))
for x, y in sorted((p for p in late if p[0][0] == "a"), key=lambda p: len(p[0] + p[1]))[:8]: print("  ", x, y, "->", x + y, "|", y + x)
