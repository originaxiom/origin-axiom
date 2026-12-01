#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0150: an own recomputation from the claim card's definitions alone, sharing nothing
with the producer's code. Derivation only: no value is compared with a measured one. Exact.
  E1 the two conic-fibration identities in Z[x, y, z, kappa];
  E2 #X_kappa(F_p) by exhaustive enumeration against the law, for the 17 odd primes 3 <= p <= 61 and out of sample at
     67, 71, 73; the sums over kappa; the p = 3 counts.
    python3 relays/claims/banking/q0150_own.py               the decisive run
    python3 relays/claims/banking/q0150_own.py --control     the failing control: 3 - ((kappa + 2)/p) in the law
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
import numpy as np
import sympy as sp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


x, y, z, k = sp.symbols("x y z kappa")
rhs = 4 * (x ** 2 + y ** 2 + z ** 2 - x * y * z - (k + 2))
id1 = sp.expand((2 * z - x * y) ** 2 - (x ** 2 - 4) * (y ** 2 - 4) - 4 * (k - 2) - rhs) == 0
id2 = sp.expand((2 * z - x * y) ** 2 - (x ** 2 - 4) * y ** 2 - 4 * (k + 2 - x ** 2) - rhs) == 0
show("E1 both conic-fibration identities hold in Z[x, y, z, kappa]:", (id1, id2), id1 and id2)


def leg(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def counts(p):
    r = np.arange(p, dtype=np.int64)
    X, Y, Z = np.meshgrid(r, r, r, indexing="ij")
    val = (X * X + Y * Y + Z * Z - X * Y * Z) % p
    return np.bincount(((val - 2) % p).ravel(), minlength=p)       # index kappa = value - 2


def check(primes):
    fails, sectors, sums = 0, 0, True
    for p in primes:
        c = counts(p)
        sums &= int(c.sum()) == p ** 3
        for kap in range(p):
            law = p * p + leg(kap - 2, p) * (3 + (-1 if CONTROL else 1) * leg(kap + 2, p)) * p + 1
            sectors += 1
            fails += int(c[kap]) != law
    return sectors, fails, sums


P17 = list(sp.primerange(3, 62))
s17, f17, sum17 = check(P17)
sOut, fOut, sumOut = check([67, 71, 73])
c3 = [int(v) for v in counts(3)]
show("E2 primes, sectors, failures, sums = p^3 (3..61); out of sample 67, 71, 73 (sectors, failures); p = 3 counts kappa = 0, 1, 2:",
     (len(P17), s17, f17, bool(sum17), (sOut, fOut, bool(sumOut)), c3),
     len(P17) == 17 and s17 == 499 and f17 == 0 and sum17 and fOut == 0 and sumOut and c3 == [16, 1, 10])
sys.exit(0 if not CONTROL else (1 if not ok else 0))
