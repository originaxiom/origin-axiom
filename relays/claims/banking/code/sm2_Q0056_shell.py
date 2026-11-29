#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0056's checkable part: the primitive order-6 shell E[6]_prim, its GL(2, Z) invariance and its cyclic
subgroups, and K_5^* = ker(LR + I)_prim on E[5]. The standard library only.

    python3 relays/claims/banking/code/sm2_Q0056_shell.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0056_shell.py --control  # 2p != 0 dropped from the shell's definition: the counts must change
"""
import sys
from math import gcd
CONTROL = "--control" in sys.argv
pts6 = [(a, b) for a in range(6) for b in range(6)]
prim = [v for v in pts6 if (6 * v[0]) % 6 == 0 and (CONTROL or ((2 * v[0]) % 6, (2 * v[1]) % 6) != (0, 0)) and ((3 * v[0]) % 6, (3 * v[1]) % 6) != (0, 0)]
gens = [((1, 1), (0, 1)), ((1, 0), (1, 1)), ((0, 1), (1, 0)), ((1, 0), (0, -1))]          # generators of GL(2, Z)
act = lambda M, v, n: ((M[0][0] * v[0] + M[0][1] * v[1]) % n, (M[1][0] * v[0] + M[1][1] * v[1]) % n)
inv = all(act(M, v, 6) in set(prim) for M in gens for v in prim)
cyc = {frozenset(((k * v[0]) % 6, (k * v[1]) % 6) for k in range(6)) for v in prim}
LRI = ((3, 1), (1, 2))                                                                      # LR + I
K5 = [(a, b) for a in range(5) for b in range(5) if (a, b) != (0, 0) and act(LRI, (a, b), 5) == (0, 0)]
print("DECISIVE: |E[6]_prim| = %d, GL(2, Z)-invariant %s; cyclic subgroups of order 6 %d; K_5^* = ker(LR + I)_prim on E[5] has %d points"
      % (len(prim), inv, len(cyc), len(K5)))
print("NOT COMPUTED: the Frame C holomorphic Szego Yukawa matrices W_d, W_e averaged over K_5^* and E[6]_prim, their determinants and the "
      "11.41% to 67.98% splits, the k5-only tie below 1e-40, and the zero-bit statement: the card names Frame C's kernel without writing it")
ok = len(prim) == 24 and inv and len(cyc) == 12 and len(K5) == 4
print("RESULT: the shell arithmetic %s; the card is not decidable as filed" % ("holds" if ok and not CONTROL else "does not come out"))
sys.exit(0 if ok and not CONTROL else 1)
