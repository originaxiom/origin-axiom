#!/usr/bin/env python3
"""A186 after the cold reader. Line 12 does not fall: without it five letters do in two dimensions as well.
Exact whole numbers. The even half of the products of N letters (N odd), t of them taken over by the turn.
In D further dimensions the sums asked for are the powers p = D/2 + 1, p - 2, ... of the charges (0 included).
u = the one of t, N - t that is even or odd as p is. Rule: the sums vanish just if u > p."""
import itertools, random
random.seed(1862)
def subs(N): return [S for k in range(N + 1) for S in itertools.combinations(range(N), k)]
def pts(N, m):
    for _ in range(m):
        x = [random.randint(-40, 40) for _ in range(N - 1)]; yield x + [-sum(x)]
def ps(D): return list(range(D // 2 + 1, -1, -2))
def vanish(N, D, t):
    ev = [S for S in subs(N) if len(S) % 2 == 0]
    return all(sum((-1) ** sum(i < t for i in S) * sum(x[i] for i in S) ** p for S in ev) == 0 for x in pts(N, 10) for p in ps(D))
bad = 0
for N in (3, 5, 7, 9):
    line = []
    for D in range(2, 17, 2):
        p = D // 2 + 1
        got = [t for t in range(N + 1) if vanish(N, D, t)]
        rule = [t for t in range(N + 1) if (t if (t - p) % 2 == 0 else N - t) > p]
        bad += got != rule; line.append(f"D={D}:{got}")
    print(f"N = {N}  " + "  ".join(line))
print("places where the rule fails:", bad)
print("five letters, two dimensions, one turned, charges at x = (-4,1,1,1,1):")
x = (-4, 1, 1, 1, 1); a, b = [], []
for S in subs(5):
    if len(S) % 2 == 0: (b if 0 in S else a).append(sum(x[i] for i in S))
print("  one hand", sorted(a), "squares", sum(q * q for q in a)); print("  other   ", sorted(b), "squares", sum(q * q for q in b))
print("a hand in two dimensions is a charge and its opposite added (they have the same hand there):")
net = {}
for S in subs(5):
    if len(S) % 2 == 0:
        q = sum(x[i] for i in S); net[abs(q)] = net.get(abs(q), 0) + (-1) ** (0 in S)
print("  net by size of charge", {k: v for k, v in sorted(net.items()) if v})
