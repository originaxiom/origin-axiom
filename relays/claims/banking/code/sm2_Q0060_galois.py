#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0060's Galois arithmetic on the quadratic Gauss sums. The standard library only.

    python3 relays/claims/banking/code/sm2_Q0060_galois.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0060_galois.py --control  # g_5 acted on by (a/3) in place of (a/5): the kernel must change
"""
import cmath, math, sys
CONTROL = "--control" in sys.argv
def gauss(p): return sum(cmath.exp(2j * math.pi * x * x / p) for x in range(p))
leg = lambda a, p: 0 if a % p == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)
g3, g5 = gauss(3), gauss(5); g15 = g3 * g5
sq = (abs(g3 ** 2 + 3) < 1e-12, abs(g5 ** 2 - 5) < 1e-12, abs(g15 ** 2 + 15) < 1e-12)
units = [a for a in range(1, 15) if math.gcd(a, 15) == 1]
act = lambda a: (leg(a, 3), leg(a, 3) if CONTROL else leg(a, 5))      # sigma_a(g_3) = (a/3) g_3, sigma_a(g_5) = (a/5) g_5
kernel = [a for a in units if act(a) == (1, 1)]
print("DECISIVE: g_3^2 = -3, g_5^2 = 5, g_15^2 = -15: %s; Galois kernel on (g_3, g_5, g_15) = %s, quotient of order %d"
      % (all(sq), kernel, len(units) // len(kernel)))
u105 = [a for a in range(1, 105) if math.gcd(a, 105) == 1]
rows = [[0 if leg(a, p) == 1 else 1 for a in u105] for p in (3, 5, 7)]
def rank2(M):
    M = [r[:] for r in M]; r = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c]: M[i] = [(x + y) % 2 for x, y in zip(M[i], M[r])]
        r += 1
    return r
print("DECISIVE: F_2-rank of the quadratic characters mod 3, 5, 7 on (Z/105)^x: %d" % rank2(rows))
print("NOT COMPUTED: B446's cat map U_15 and its moments, the Hecke commutant, the word-reversal theta")
ok = all(sq) and kernel == [1, 4] and len(units) // len(kernel) == 4 and rank2(rows) == 3
print("RESULT: the Galois arithmetic %s; the card is not decidable as filed" % ("holds" if ok and not CONTROL else "does not come out"))
sys.exit(0 if ok and not CONTROL else 1)
