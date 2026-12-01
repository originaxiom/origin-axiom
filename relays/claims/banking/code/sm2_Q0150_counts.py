#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0150, recomputed. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0150_counts.py            # identities, exhaustive counts, fibre law
    python3 relays/claims/banking/code/sm2_Q0150_counts.py --control  # the law with 3 - ((kappa + 2)/p): must exit 1

  * The two conic-fibration identities, expanded in Z[x, y, z, kappa] by sympy.
  * #X_kappa(F_p): every (x, y, z) in F_p^3 for each odd prime p <= 61 (the card's 17 primes, 499 sectors), tallied by
    the value of x^2 + y^2 + z^2 - xyz.
  * Independently, my own fibre law. With u = 2z - xy, the fibre over x is u^2 - D y^2 = c, where D = x^2 - 4 and
    c = 4(kappa + 2 - x^2), counted as (u, y) pairs:
      D != 0: p - (D/p) if c != 0, and p + (p - 1)(D/p) if c = 0;
      D = 0:  p (1 + (c/p)).
    Summed over x, this gives the count in O(p) per sector. It is checked against the exhaustive count up to p = 61 and
    against the card's closed form up to p = 151.
"""
import sys
import sympy as sp

CONTROL = "--control" in sys.argv
x, y, z, k = sp.symbols("x y z kappa")
lhs1 = (2 * z - x * y) ** 2 - (x ** 2 - 4) * (y ** 2 - 4) - 4 * (k - 2)
lhs2 = (2 * z - x * y) ** 2 - (x ** 2 - 4) * y ** 2 - 4 * (k + 2 - x ** 2)
rhs = 4 * (x ** 2 + y ** 2 + z ** 2 - x * y * z - (k + 2))
ident = sp.expand(lhs1 - rhs) == 0 and sp.expand(lhs2 - rhs) == 0
def leg(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1
def law(p, kap):
    s = 3 - leg(kap + 2, p) if CONTROL else 3 + leg(kap + 2, p)
    return p * p + leg(kap - 2, p) * s * p + 1
def fibre(p, kap):
    tot = 0
    for xx in range(p):
        D = (xx * xx - 4) % p; c = 4 * (kap + 2 - xx * xx) % p
        if D == 0: tot += p * (1 + leg(c, p))
        elif c != 0: tot += p - leg(D, p)
        else: tot += p + (p - 1) * leg(D, p)
    return tot
PR = [p for p in range(3, 62) if sp.isprime(p)]
sectors = fails = fibre_fails = 0; sums_ok = True; p3 = None
for p in PR:
    cnt = [0] * p
    for a in range(p):
        a2 = a * a
        for b in range(p):
            base = a2 + b * b; ab = a * b
            for c in range(p): cnt[(base + c * c - ab * c) % p] += 1
    counts = [cnt[(kap + 2) % p] for kap in range(p)]
    sums_ok &= sum(counts) == p ** 3
    for kap in range(p):
        sectors += 1; fails += counts[kap] != law(p, kap); fibre_fails += counts[kap] != fibre(p, kap)
    if p == 3: p3 = counts
far = [p for p in range(67, 152) if sp.isprime(p)]
far_fails = sum(fibre(p, kap) != law(p, kap) for p in far for kap in range(p))
far_sectors = sum(far)
print("identities in Z[x, y, z, kappa]: %s" % ident)
print("exhaustive: %d odd primes 3..61, %d sectors; disagreements with the law %d, with my fibre law %d; sum over kappa = p^3 on"
      " every prime: %s; p = 3 counts (kappa = 0, 1, 2): %s" % (len(PR), sectors, fails, fibre_fails, sums_ok, p3))
print("fibre law against the closed form on %d more primes 67..151 (%d sectors): disagreements %d" % (len(far), far_sectors, far_fails))
ok = ident and len(PR) == 17 and sectors == 499 and fails == 0 and fibre_fails == 0 and sums_ok and p3 == [16, 1, 10] and far_fails == 0
print("DECISIVE: the conic-fibration identities hold, and #X_kappa(F_p) = p^2 + ((kappa - 2)/p)(3 + ((kappa + 2)/p)) p + 1 on all"
      " 499 sectors of the 17 odd primes 3..61 (p = 3: [16, 1, 10]) and, by the fibre law, on 18 more primes to 151: %s" % ok)
good = ok and not CONTROL
print("RESULT: %s" % ("the card's law reproduces" if good else "the law does not reproduce as stated"))
sys.exit(0 if good else 1)
