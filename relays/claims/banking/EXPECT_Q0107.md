# Expectation, Q0107 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: CLAIM_2026-11-26_mixed_towers_base6_halving_2adic_halves_and_hasse_obstructions.md at e09bf163c (refiles Q0097,
Q0084). Read: the card, the queue record, and this seat's own verdict and script on Q0084.

This seat will compute, with its own code (relays/claims/banking/q0107_own.py, built on q0084_own.py):
- T the new S_k (a, b, c < 3^(k-1), a^2 + b^2 + c^2 - 3abc = 0 mod 3^(k-1)) against 8 * 3^(2k-4) and against O_{3^k},
  k = 3, 4, 5. Expected equal. The Chebyshev identities and the 3-adic powers trivial on O_{3^k} with their shifts, as
  in Q0084. 2-adic: L^(12*2^(m-4)), R^(12*2^(m-4)) trivial mod 2^(m-1) on all of O_{2^m}; L^(6*2^(m-4)), R^(6*2^(m-4))
  fixing v mod 2^(m-1) exactly when the pivot is 3 mod 4 (this seat's Q0084 finding); their shifts of (3,3,3) spanning
  the 4-point Hensel fibre above (3,3,3). The sizes, and |O_{p^2}| = p^2 |O_p| = p^3 (p + 3 (-1/p)) for p = 5..23.
- J the 1-jet group on the corrected O_4: 18 432 and 4 096, as in Q0084.
- B with the card's explicit B_6 generators (L, R, C, S as tuples) on the diagonal orbit: M_0 and M_12 as written,
  det(x I - M_12) a perfect square p_1^2, and deg(p_1 / gcd(p_0, p_1)) for M = 1, 2, 4, 8, 16, 5, 7, 11, exactly over Z.
  Expected [0, 0, 0, 0, 0, 10, 8, 26] if the card's normalisations (3/|C_j| and -3) pair the roots as stated; this is
  the uncertain part. |O_1215|, |O_1701|.
- E the 2-adic halves as in Q0084. H the leaves by this seat's descent bound, and the five exceptional orbits, their
  levels, and the witness words: each evaluated right to left under L -> [[1, 0], [1, 1]], R -> [[1, 1], [0, 1]] (l, r the
  inverses) mod N, expected +I, and as moves on the orbit, the points moved, expected [12, 28, 32, 32, 72]. Which move
  each letter is on the orbit is a reading: this seat takes the letter's own move, and reports.
Failing control: the prime 3 dropped from the local tests, as in Q0084.
Expected verdict: ACCEPT if all reproduce.
