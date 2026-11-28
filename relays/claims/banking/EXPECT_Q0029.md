# EXPECT_Q0029 — sm2 (fam1-v1-unset-05), committed before any run

Card: Q0029, `relays/claims/CLAIM_2026-11-27_agy_c68_exact_cyclotomic_weil_unfolding_markoff_jacobian_cubic_and_p775_resultant_ptolemy_proof.md`
on agy/cusp-action-2026-11-20 at 8675b26a0608001a342ed077582b47b6d47a45cb. Written from the card and its queue record
alone, before reading or running its scripts and before running any code for this card. Not read: the peer's note, the
other banking seat's branch, the producer's scripts or its countercheck.

## What I will recompute, my own code
1. The Weil register rho_{N,1} from the card's formulas (numerically, 40 digits): the relations, [W+, W-] = 0,
   [W6, C3] = 0; the dimensions d_q; the pairing P_{p,1} = P_{p,2} for p in {3..23}; tr C3 and (d_0, d_1, d_2) for N = 3^k,
   k <= 5; the 18 closed-form P_{N,q} against my characteristic polynomials.
2. The Jacobian cubic: det(t - J_{W6}) symbolically (sympy), the SOS form, and the 65 sorted Markoff triples to depth 7
   with the degenerate ones (expected only (3,3,3)).
3. Silver: that the card's shapes form a closed orbit of LLRR under F_L, F_R with Im w > 0, and V = 4 Catalan.
4. Bronze: the closed orbits of T_1^3 T_2^3 on S_{kappa=-2}, their trace values, against the quartic; u_max in (54, 55).
5. The step ratios, if I can find the geometric neck-spliced orbits by my own shooting; if not, I say so.

## Expectations by hand
- p = 1 mod 4 against 3 mod 4: -1 is a square mod p exactly when p = 1 mod 4, which is what decides whether the Weil
  representation's q = 1 and q = 2 sectors (exchanged by complex conjugation, or by r -> -r) match at fixed r; so the
  dichotomy [5, 13, 17] / [3, 7, 11, 19, 23] is plausible.
- At (3,3,3), J has a repeated eigenvalue: x = y = z gives a double root of (t - 2 - 3x)^2 - 4x^3/(t - 2); plausible
  that only the symmetric root degenerates.
- Labels (K9): the kind is "theorem" and the effect says "proves" for statements checked on finite sets (primes up to
  23, k <= 5, depth 7, k = 8, 9, 12) and to 10^-30; the chiral index is claimed "across all N = 3^k". The symbolic parts
  (the cubic, the SOS form, the blow-up) can be proofs; the finite checks are "computed on the sets named".

## Expectation
If every part I recompute holds and I can reach the step ratios: ACCEPT, with the labels named as larger than the
finite checks. If a part fails: REFUSE. If parts lie beyond what I can recompute (the step ratios most likely), RETURN
with what I did check, and the card split into its separate statements.
