"""M102 (sm3).  Exact or by ranks over a prime, no data.
1. five letters, every number k turned over, every sign, D = 2, 4, 6, 8:
   where do the sums at a point vanish?
2. an even history that is its own mirror: how many pairs stay light for any
   term that the mirror allows?
3. does the force respect the mirror?
--control spoils a sign in 1 and lets in a term that the mirror forbids in 2.
"""
import random
import sys
from itertools import combinations, product
import sympy as sp

CONTROL = "--control" in sys.argv
bad = []


def check(name, ok):
    print(("ok    " if ok else "FAILS ") + name)
    if not ok:
        bad.append(name)


def passes(N, k, eps, D):
    """powers D/2+1, D/2-1, ... of the charges, for all x with sum nothing"""
    y = sp.symbols("x1:%d" % N)
    x = list(y) + [-sum(y)]
    for p in range(D // 2 + 1, -1, -2):
        tot = 0
        for j, e in eps.items():
            for S in combinations(range(N), j):
                s = e * (-1) ** sum(1 for i in S if i < k)
                if CONTROL and S == (0, 1):
                    s = -s
                tot += s * sum(x[i] for i in S) ** p if p else s
        if sp.expand(tot) != 0:
            return False
    return True


print("1. five letters, even products")
table = {}
for D in (2, 4, 6, 8):
    got = [(k, e) for k in range(6) for e in product((1, -1), repeat=3)
           if e[1] == 1 and passes(5, k, dict(zip((0, 2, 4), e)), D)]
    table[D] = got
    print("   D=%d: (letters over, signs of none, two, four): %s" % (D, got))
check("two dimensions: one letter or four, all signs alike",
      table[2] == [(1, (1, 1, 1)), (4, (1, 1, 1))])
check("four dimensions: none or five, the neutral one's sign free",
      table[4] == [(k, (e, 1, 1)) for k in (0, 5) for e in (1, -1)])
check("six and eight: never", not table[6] and not table[8])

print("2. pairs of both hands on an even history that is its own mirror")
P = 1000003
random.seed(5)


def rank(M):
    M = [r[:] for r in M]
    r = 0
    for c in range(len(M[0]) if M else 0):
        piv = next((i for i in range(r, len(M)) if M[i][c] % P), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], P - 2, P)
        M[r] = [v * inv % P for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % P:
                f = M[i][c]
                M[i] = [(v - f * w) % P for v, w in zip(M[i], M[r])]
        r += 1
    return r


# Both hands have the same waves along the history, V.  The mirror has the sign
# r on a wave of V for the one hand and -r for the other, since the law along
# the history changes its sign under it.  A term joins a (one hand) with b (the
# other) only if r_a (-r_b) = +1.
for plus, minus in ((3, 0), (4, 1), (5, 2), (8, 5), (2, 2)):
    r = [1] * plus + [-1] * minus
    n = len(r)
    M = [[random.randrange(1, P) if (r[a] * -r[b] == 1 or CONTROL) else 0
          for b in range(n)] for a in range(n)]
    light = n - rank(M)
    folded = plus - minus
    print("   waves +%d -%d: light pairs that no allowed term takes away %d; families after folding %d"
          % (plus, minus, light, folded))
    check("light pairs = families after folding (+%d -%d)" % (plus, minus), light == abs(folded))

print("3. does the force keep the mirror?")
# waves that one unit of twisting of the force makes: one for a single letter,
# N - 2 for a product of two
for name, letters in (("five letters", 5),):
    per_family = (letters - 2) + 1
    for fam in (1, 2, 3):
        n = per_family * fam
        print("   %s, %d of the hand that changes sign: %d waves at each twist" % (name, fam, n))
        check("an even number, so the sign is kept (%d)" % fam, n % 2 == 0)
# after the force is parted: strong (three letters) and weak (two)
strong = 2 + 1 + 1          # Q twice, u, d
weak = 3 + 1                # Q three times, L
check("so also for the strong and the weak one alone", strong % 2 == 0 and weak % 2 == 0)

print("all as said" if not bad else "%d fail" % len(bad))
sys.exit(1 if bad else 0)
