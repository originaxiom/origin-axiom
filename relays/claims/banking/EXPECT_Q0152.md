# Expectation, Q0152 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0152.md on the queue's branch (fam3-v1-high-01, agy/cusp-action-2026-11-20, 1946eb4e3ae0; refiles
Q0051), read alone as M71 allows: the claim card only, with its queue record.

The card does not define L and R as moves on triples; this seat reads L = sigma C^-1 and R = sigma C with C and sigma as the
lane writes them (Q0111, Q0151), and says so. With its own code (relays/claims/banking/q0152_own.py) it will compute:
- |O_81| = 648, |O_9| = 8, |G_4| = 1944, G_2 = image on O_9 of order 24; K_4 = ker(G_4 -> G_2) of order 81, abelian of exponent
  9 and isomorphic to (Z/9)^2, regular on each of the 8 fibers;
- the G_2-orbits on Dual(K_4) (expected 19, sizes {1: 3, 3: 6, 10 of size 6});
- over Q(zeta_9) (sympy): Q_1 Q_2 Q_4 = x^12 - 3 x^10 + 3 x^8 - 21 x^6 + 12 x^4 - 48 x^2 + 64;
- on each orbit's Fourier block of W_+ = L + R (8 |O_m| dimensions), the nullity of Q_r(W_+) for r = 1, 2, 4 (numerically,
  by singular values with the gap reported); expected 8 for each r on exactly the 3 inversion-closed order-9 size-6 orbits,
  0 elsewhere;
- |S \ S_4 / H_chi| for those orbits, with S the image of Stab(3, 3, 3) and H_chi = Stab(chi): expected 2.
Failing control: +64 in place of +4 in Q_r (so the quartics change), which must lose the kernels, exit 1.
Expected verdict: ACCEPT if all reproduce under this reading.
