# Expectation, Q0102 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: the group-ring halving identity, the {2, 3, 5} prime roles, the directed walk-holonomy skew-commutator and the
condition ceiling (agy/cusp-action-2026-11-20, 48b23339a201), read alone as M71 allows: the claim card only. Its premises
include B1607, which holds this seat's W26; main's M71 directs banking all the same, and the verdict will say so.

Reading the card before any run: E2 and E3 rest on the 72-dim Clifford-Mackey summands over Q_216 indexed by (m, c_2), the
active block B_{0,1}^act with charges [26, 23, 23], and the action of W_+-^(C) and K_cusp^(C) on them. The card gives their
dimensions but not their construction (what m and c_2 index, how a 216-point quotient carries nine 72-dim summands, which
holonomy the operators carry). This seat expects it cannot rebuild them from the card alone.

This seat will compute, with its own code (relays/claims/banking/q0102_own.py), what the card defines:
- E1 the identity W_6 = 9 Pi_0 sigma Pi_0 - sum C^r sigma C^-r in the group ring of <C, sigma | C^3, sigma^2> (reduced words
  C^a sigma C^b), and the sector values +3, -3; |O_M| for M = 2, 4, 8, 16, |Fix(C)| on each, the orders of <v_L, v_R> on O_2
  and O_4 and whether it is A_4; O_5: size, C-charge dims, the order of <v_L, v_R>, and the exact gcd of the neutral and
  charged characteristic polynomials of W_norm; Weil(5, 1): G_5^2, S_5^2 = P_inv, tr, C_5^3, the charges on Pi_+ and Pi_-,
  and the tensor dims with [26, 23, 23] (arithmetic only). Expected [4, 4, 16, 64], 12, A_4, 40, [14, 13, 13], gcd 1,
  [1, 1, 1] and [0, 1, 1], [[72, 72, 72], [46, 49, 49]].
- E2 (the parts that are arithmetic) the stated R_{K,1}, R_{K,2} expansions, the Newton cubic sums of their roots, Q_K's
  irreducibility and the cancellation of its reflected cubic sums. Expected as stated, -3^12.
- E4 kappa(J_Theta(omega)) and its 10^6 bracket; exp(n pi sqrt 3) brackets for n = 1, 2, 3. Expected [2423250, 2423251],
  below 3, [230, 231], [53252, 53253], [12288743, 12288744].
Failing control: W_6 with X replaced by C^2 sigma C (a word inside the subtracted sum), which must break the identity.
Expected verdict: RETURN for the undefined objects of E2-E3 (and the Y_a condition numbers of E4), the rest recomputed.
