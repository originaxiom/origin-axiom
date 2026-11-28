#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0046's tie table and principles, from its definitions. The standard library only. The spectra at
the ties (main's frame C) are not computed.

    python3 relays/claims/banking/code/sm2_Q0046_ties.py            # the table and P1, P2, P3
    python3 relays/claims/banking/code/sm2_Q0046_ties.py --control  # the card's control: the lepton pair (-3, 5)
"""
import sys
from math import gcd
CONTROL = "--control" in sys.argv
pairs = {"up": (1, -4), "down": (1, 2), "lep": (-3, 5) if CONTROL else (-3, 6)}
def ties(N):
    units = [k for k in range(1, N) if gcd(k, N) == 1] or [1]
    names = list(pairs)
    for i, s in enumerate(names):
        for t in names[i:]:
            p, q = pairs[s], pairs[t]
            for k in units:
                direct = ((k * p[0] - q[0]) % N == 0 and (k * p[1] - q[1]) % N == 0)
                swapped = ((k * p[0] - q[1]) % N == 0 and (k * p[1] - q[0]) % N == 0)
                if (s != t and (direct or swapped)) or (s == t and swapped):
                    return True
    return False
levels = [N for N in range(2, 421) if ties(N)]
def primes(n):
    out, d = set(), 2
    n = abs(n)
    while n > 1:
        while n % d == 0: out.add(d); n //= d
        d += 1
    return out
tie_primes = sorted({p for N in levels for p in primes(N) if any(N == p ** j for j in range(1, 10))})
P1 = 1
for p in tie_primes: P1 *= p
Y = {"Q": 1, "u": -4, "d": 2, "L": -3, "e": 6}
diff_primes = sorted(set().union(*[primes(a - b) for a in Y.values() for b in Y.values() if a != b]))
P2 = 1
for p in diff_primes: P2 *= p
P3 = next(n for n in range(5, 1000, 5) if n not in levels)
print("DECISIVE: tie levels for N = 2..420: %s" % levels)
print("DECISIVE: P1 = %d (primes %s), P2 = %d (primes %s), P3 = %d; they agree: %s" % (P1, tie_primes, P2, diff_primes, P3, len({P1, P2, P3}) == 1))
print("NOT COMPUTED: the normalised spectra at the four ties (main's frame C, copied in the card's folder)")
ok = levels == [2, 3, 4, 5, 6, 7, 9, 15] and (P1, P2, P3) == (210, 30, 10) and not CONTROL
print("RESULT: the table and the principles %s; the card is not decidable as filed" % ("hold" if ok else "do not come out as the card says"))
sys.exit(0 if ok else 1)
