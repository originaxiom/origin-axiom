# Expectation, Q0151 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0151.md on the queue's branch (fam3-v1-high-01, agy/cusp-action-2026-11-20, 7a0ed8ebf8e7; refiles
Q0051), read alone as M71 allows: the claim card only, with its queue record.

The card defines C, sigma, the base point (3, 3, 3) and the moduli but not L and R; this seat reads L = sigma C^-1 and
R = sigma C (the lane's convention, written out on Q0111), which generate the same group, and says so. With its own code
(relays/claims/banking/q0151_own.py), exactly (integers, python-flint), it will compute:
- G_3 on O_27: |G_3| = 216, [G_3, G_3] (36), V_4 K_3 = ker(G_3 -> G_2 -> G_2/V_4) (36), N_3 = their meet (12), Q_6 = O_27/N_3
  (6 sites), |Fix_{Q_6}(C)| = 3; |Fix_{O_27}(g)| = |Fix_{Q_6}(g)| on all 204 elements of G_3 \ N_3, of which 48 fix 3 points and
  are conjugate to C or C^-1; the same on all 1836 elements of G_4 \ pi^-1(N_3) acting on O_81;
- for p = 5, 7: |G_p / [G_p, G_p]| = 2 and |O_9p| = 8 |O_p|; |O_27p| = 72 |O_p|;
- W_tot = sum_j C^j (L + L^-1) C^-j on O_45, O_63, O_135, O_189: the H_1 charpoly (the square root of the charpoly on
  ker(1 + C + C^2)), its factors, and the 2x pairing against the charpoly on Fix(C); expected paired modes 4 (O_45), 8 (O_63,
  with the card's factors), 663 of 671 (O_189), and unpaired 10 (O_135) and 8 (O_189).
Not re-derived: the stabilization for every k >= 3 (checked at k = 3 only).
Failing control: W_tot built from L + R in place of L + L^-1, which must change the pairing counts, exit 1.
Expected verdict: ACCEPT if all reproduce under this reading.
