# EXPECTATION: Q0176 (refiles Q0068), seat sm2 (fam1-v1-unset-05), V2

Written before any run for this card. I banked Q0068 (ACCEPT, floats in parts 3 and 4), so the numbers are known to me; what is new here
is the exactness and the definitions the refiled card writes out.

How I will compute, in a new script of my own:
1. Golden kernels: W_{6,omega} on Ind(chi_d), all 53 odd primes p <= 251, all d | p - 1, ranks modulo a prime q = 1 mod lcm(p - 1, 5).
   Nullity mod q bounds the characteristic-0 nullity from above, so a zero is a proof. The hits are then confirmed over Q on Rays(p), P^1(F_p).
2. The Q-nullities on Rays(p) minus P^1(F_p) at p = 5, 7, 23, 31 by exact integer rank.
3. Every <L, R>-orbit at N = 5, 7, 9, 11, 13, 25, 27, 49, 81: category (c) by an interval in which H_1 has more eigenvalues than H_0 / 2,
   with a margin far above the rounding error; everything else by exact characteristic polynomials over Z. Also the leaves.
4. Mod 243: exact characteristic polynomials of M_+ and M_- over Z, the division by P_81, the factorization, and the root counts from
   the sign changes of the shifted polynomial (exact when all roots are real, as here).

I expect: hits only at (5, 2), (23, 1), (31, 5); [4, 0, 0, 8]; (0, 0, 0, 149) at 49; (6, 12, 0, 471) at 81; sizes 81 + 27 and 513 + 459;
degree 864; [2, 0]. I do not know in advance: the leaves [0, 54] and [9, 27, 36, 63], and the 12 irreducible factors.

I would RETURN if a definition does not give the filed numbers or a filed list depends on a choice the card leaves open (at (31, 5) the
split 0, 2 between phi^2 and phi^-2 may depend on the character chosen). I would REFUSE if a "would make it fail" number differs.

Control: W built from L and R alone; the golden hits must be lost and the script must exit 1.
