#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0042's failure conditions (SM-R384, the line class (2/5, odd/10)). The standard library only.

    python3 relays/claims/banking/code/sm2_Q0042_lines.py            # the conditions
    python3 relays/claims/banking/code/sm2_Q0042_lines.py --control  # K with (2/5, 1/5) for (2/5, 1/2): one cusp must fail
"""
import sys
from fractions import Fraction as Fr
from math import gcd
CONTROL = "--control" in sys.argv
norm = lambda v: min((v[0] % 1, v[1] % 1), ((-v[0]) % 1, (-v[1]) % 1))
lines = {}
for N in range(1, 13):
    for A in range(N):
        for B in range(N):
            if N > 1 and gcd(gcd(A, B), N) != 1: continue
            lines.setdefault(norm((Fr(A, N), Fr(B, N))), N)
bs = [Fr(1, 10), Fr(3, 10), Fr(1, 5) if CONTROL else Fr(1, 2), Fr(7, 10), Fr(9, 10)]
K = {norm((Fr(2, 5), b)) for b in bs}
T = lambda v: norm((v[0], v[1] - v[0]))
cusp = {next(iter(K))}; fr = list(cusp)
while fr:
    nx = []
    for v in fr:
        w = T(v)
        if w not in cusp: cusp.add(w); nx.append(w)
    fr = nx
one_cusp = cusp == K
closure = {norm((u * a, u * b)) for a, b in K for u in (1, 3, 7, 9)}
lvl_eq = next(N for N in range(5, 200, 5) if not ((-3 - 2) % N == 0 and (6 - 1) % N == 0))
lvl_mul = next(N for N in range(5, 200, 5) if not any((-3 - 2 * l) % N == 0 and (6 - l) % N == 0 for l in range(N)))
o10 = [v for v, n in lines.items() if n == 10]
Pi = {v for v in o10 if (3 * v[0]) % 1 in (Fr(1, 5), Fr(4, 5))}
print("   lines of order <= 12: %d; K: %d lines" % (len(lines), len(K)))
print("DECISIVE: K one <T, -I>-cusp: %s; its unit closure: %d lines (equal to K: %s), so no unit-invariant rule selects exactly K: %s"
      % (one_cusp, len(closure), closure == K, closure != K))
print("DECISIVE: least level (either reading of 'transposed'): %d, %d; Pi selects exactly K: %s" % (lvl_eq, lvl_mul, Pi == K))
ok = len(lines) == 266 and len(K) == 5 and one_cusp and len(closure) == 10 and lvl_eq == lvl_mul == 10 and Pi == K
print("RESULT: none of the card's failure conditions %s" % ("occurs" if ok else "is absent: one occurs"))
sys.exit(0 if ok else 1)
