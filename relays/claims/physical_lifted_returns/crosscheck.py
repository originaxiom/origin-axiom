"""Secondary calculation on marked words, over the integers."""
from fractions import Fraction
from itertools import product
import sys


def word_matrix(word):
    a, b, c, d = 1, 0, 0, 1
    for letter in word:
        if letter == "L":
            a, b = a+c, b+d
        else:
            c, d = c+a, d+b
    return a, b, c, d


def coordinates(mat, x, y):
    a, b, c, d = mat
    u, v = a*x+b*y, c*x+d*y
    # Complete p=(x,y) modulo five to det(p,q)=1.
    h, k = (0, pow(x, -1, 5)) if x else (-pow(y, -1, 5), 0)
    for s in (1, -1):
        if (s*u-x) % 5 or (s*v-y) % 5:
            continue
        # First component from gq-q along p. Second from det(p,gp)/5.
        return ((s*(a*h+b*k)-h)*k - (s*(c*h+d*k)-k)*h) % 5, (s*(x*v-y*u)//5) % 5
    return None


def two_blocks(w):
    for cut in range(1, len(w)):
        m, n = word_matrix(w[:cut]), word_matrix(w[cut:])
        for x, y in product(range(5), repeat=2):
            if x == y == 0:
                continue
            p, q = coordinates(m, x, y), coordinates(n, x, y)
            if p and q and (p[0]*q[1]-p[1]*q[0]) % 5:
                return True
    return False


total = special = Fraction()
witnesses = set()
for n in range(2, 13):
    for s in product("LR", repeat=n):
        w = "".join(s)
        if w in (w+w)[1:-1]:
            continue
        swapped = "".join("R" if a == "L" else "L" for a in w)
        weight = Fraction(1 + int(swapped in w+w), 2*n)
        total += weight
        a, b, c, d = word_matrix(w)
        if (a+d)**2 % 5 == 4 and any(j % 5 for j in (b, c, a-d)):
            special += weight
        if n <= 6 and two_blocks(w):
            witnesses.add(min(v[j:]+v[:j] for v in (w, swapped) for j in range(n)))
if (total, special, witnesses) != (379, 153, {"LLLLLR", "LLLRLR"}):
    sys.exit(f"FAIL: {total}, {special}, {sorted(witnesses)}")
print(f"Weighted class counts {total} and {special}, two-block classes {sorted(witnesses)}")
