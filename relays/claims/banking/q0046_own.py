#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0046: an own recomputation of the card's arithmetic, standard library only,
sharing nothing with the producer's code. Frame C's 6Y pairs up (1, -4), down (1, 2), lep (-3, 6); sectors s and t tie at
level N when a unit k of Z/N carries s's pair p to t's pair q, k p = q mod N, directly or with q swapped, a sector against
itself only swapped; a whole-level tie allows every unit, a pointwise tie only k = 1 or -1. The tie table for N = 2..420,
the primes with a tie at some power, the multiplets' charge differences (Q 1, u -4, d 2, L -3, e 6) and their primes,
P1, P2, P3, and the units the rule finds for the card's four tested ties. The spectral agreement of those ties needs
frame C's coupling and is not recomputed here.
    python3 relays/claims/banking/q0046_own.py                 the decisive run
    python3 relays/claims/banking/q0046_own.py --plant-lep     the failing control: the lepton pair (-3, 5), whose ties
                                                               must fall elsewhere
Exit 0 when every value comes out as the card states; 1 otherwise."""
import sys
from math import gcd

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-lep"]):
    print("usage: no argument, or --plant-lep"); sys.exit(2)
PAIRS = {"up": (1, -4), "down": (1, 2), "lep": (-3, 5) if ARGS == ["--plant-lep"] else (-3, 6)}
ok = True
def show(label, got, want):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if got != want:
        ok = False


def units(N):
    return [k for k in range(1, N) if gcd(k, N) == 1] if N > 1 else []


def finds(s, t, N, pointwise=False):
    p, q = PAIRS[s], PAIRS[t]
    ks = [k for k in units(N) if (not pointwise or k in (1, N - 1))]
    out = []
    for k in ks:
        for swapped, target in ((False, q), (True, (q[1], q[0]))):
            if s == t and not swapped:
                continue
            if (k * p[0] - target[0]) % N == 0 and (k * p[1] - target[1]) % N == 0:
                out.append((k, swapped))
    return out


def ties(N, pointwise=False):
    names = list(PAIRS)
    return any(finds(s, t, N, pointwise) for s in names for t in names)

whole = [N for N in range(2, 421) if ties(N)]
point = [N for N in range(2, 421) if ties(N, True)]
show("T2 levels N = 2..420 with a whole-level tie", whole, [2, 3, 4, 5, 6, 7, 9, 15])
show("T2 levels with a pointwise tie", point, [2, 3, 4, 5, 6, 7, 9])
def primes_of(n):
    out, d = [], 2
    while n > 1:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    return out
tie_primes = sorted({p for N in whole for p in primes_of(N)})
prime_power = sorted({p for p in range(2, 421) if primes_of(p) == [p] and
                      any(N in whole for N in [p ** a for a in range(1, 10) if p ** a <= 420])})
show("T2 primes with a tie at some power; primes of the tie levels", (prime_power, tie_primes), ([2, 3, 5, 7], [2, 3, 5, 7]))
charges = [1, -4, 2, -3, 6]
diffs = sorted({abs(a - b) for i, a in enumerate(charges) for b in charges[i + 1:]})
dprimes = sorted({p for d in diffs for p in primes_of(d)})
show("T2 multiplet charge differences and their primes", (diffs, dprimes), ([1, 4, 5, 6, 9, 10], [2, 3, 5]))
prod = lambda xs: 1 if not xs else xs[0] * prod(xs[1:])
P1, P2 = prod(prime_power), prod(dprimes)
P3 = next(m for m in range(5, 10000, 5) if m not in whole)
least_free = next(N for N in range(2, 421) if N not in whole)
show("T3 P1, P2, P3; the least tie-free level >= 2; the three agree", (P1, P2, P3, least_free, len({P1, P2, P3}) == 1),
     (210, 30, 10, 8, False))
for N, s, t, want in ((5, "lep", "down", [(1, True)]), (6, "down", "up", [(1, False)]), (7, "lep", "up", [(6, True)]),
                      (15, "up", "up", [(11, True)])):
    show("C1 N = %d: %s against %s, the units k (and whether swapped) carrying the pair" % (N, s, t), finds(s, t, N), want)
sys.exit(0 if ok else 1)
