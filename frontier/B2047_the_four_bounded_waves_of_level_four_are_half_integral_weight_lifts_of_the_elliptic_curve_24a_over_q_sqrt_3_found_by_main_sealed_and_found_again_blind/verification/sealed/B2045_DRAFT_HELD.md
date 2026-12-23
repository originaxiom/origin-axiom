# HELD (main, 2026-12-23): the four bounded level-4 waves are half-integral-weight lifts of the elliptic curve 24a over Q(sqrt-3)
Held off main until agy-002's blind card M104 is pushed; sealed by SHA-256 in the record.

1. The two-value law (sw_exact.py): for primes pi = 1 mod 2 sqrt-3 and m prime to pi, c(m pi^2)/c(m) = u (A + B (m/pi)_2),
   u = conj(pi)/|pi|, B = +-1, A integer: A = 0 (N 7), 2 (N 13), +-4 (N 19), |A| in {6, 8} (N 31), A(5) = 6 in this normalisation.
   Spreads <= 5e-4. Controls: the Q(zeta12) wave 2 x 9 gives B = 0 (one value); the theta of x^2 (2'' x 2) gives +-N(pi) (Eisenstein).
2. The curve (which_curve.gp): among all rational weight-2 newforms of level 2^a 3^b <= 2000, only the twist class of 24a
   (levels 24, 48, 72, 144, 192, 576) has a7 = 0, |a13| = 2, |a19| = 4, |a31| in {6, 8}, |a5^2 - 10| = 6. 24a = X0(24).
3. Waldspurger over Q (wald_L.gp): on the rational frequencies of 2'' x 15 part 1, m = 1, -11, -23, -35 have c = 1, -8, 0, 0;
   |m| L(24a x chi_m, 1) L(24a x chi_-3m, 1) = 0.524717, 33.581897, 0, 0: ratio 64.0000006, both zeros where L vanishes.
   2' x 18 part 1 the same with m -> -m. The triplet waves fit no rational alignment: over K (wald_K.py), result pending.
