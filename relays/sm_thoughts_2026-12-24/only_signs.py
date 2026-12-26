"""NONE_WITHOUT_A_SIGN.md: which phases can a field carry on the two records, if it is to be there on the single tick with no more crease than its own spin needs; and what the sums then leave. Exact. No data. python3 only_signs.py"""
import itertools
from fractions import Fraction as F
from math import gcd
step = lambda c, N: (c[1], (c[0] + c[1]) % N)                          # the tick on a pair of phases: a to b, b to ab
seen, home, handed = 0, [], []
for N in range(1, 61):
    todo = {c for c in itertools.product(range(N), repeat=2) if gcd(gcd(*c), N) == 1 or N == 1}
    while todo:
        c = min(todo); orb = [c]
        while (d := step(orb[-1], N)) != c: orb.append(d)
        todo -= set(orb); seen += 1; L = len(orb)
        # on the tick the turn done six times has to be nothing on the field; it moves the pieces round by one, so L divides six
        if 6 % L == 0:
            home.append((N, L)); net = sum(F(2, 6) * (L if j % L == 0 else 0) for j in (1, 3, 5))                                    # each of the two points counts a sixth of the traces of the odd powers
            if net: handed.append((N, L, net))
print("phases of every order up to sixty: %d orbits under the tick | at home on the single tick with a crease of order three: %s | with a hand: %s" % (seen, home, [(N, L, "net %s" % n) for N, L, n in handed]))
# the sums on the tick, turn of order six, for the 60 ways that leave the known forces: k0 fields with no sign, k1 with a sign (three pieces, one of each third)
kinds = [(c, w) for c in range(4) for w in range(3) if (c + w) % 2 == 0]
def sums(S):
    o = [F(0)] * 5
    for c, w in S: y, col, wk = F(-c, 3) + F(w, 2), (1, 3, 3, 1)[c], (1, 2, 1)[w]; o[0] += (0, 1, -1, 0)[c] * wk; o[1] += (0, 1, 1, 0)[c] * wk * y; o[2] += (w == 1) * col * y; o[3] += col * wk * y ** 3; o[4] += col * wk * y
    return o
good = None
for a, b in itertools.permutations(range(3), 2):                        # three letters carry the third a, two the third b; ten choices of the three, all alike
    third = {k: (a * k[0] + b * k[1]) % 3 for k in kinds}; g = {(k0, k1) for k0, k1 in itertools.product(range(7), repeat=2) if k0 + k1 and not any(sums([k for k in kinds for _ in range(k1 + (k0 if third[k] == 0 else 0))]))}; good = g if good is None else good & g; assert g == good
print("k0 fields without a sign and k1 with one, up to six each; the sums vanish for:", sorted(good))
print("families: with a crease k1, without one 3 k1 | everything that can be there, each once: k1 = 1, so one and three; the field without a sign cannot be there, so never four")
for n in range(1, 16, 2): print("  %2d ticks: %d strand(s) of the field with a sign, each closing after %2d ticks: %d families" % (n, gcd(n, 3), n * 3 // gcd(n, 3), gcd(n, 3)))
