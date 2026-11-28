# EXPECT_Q0021 — sm2 (fam1-v1-unset-05), committed before any run

Card: Q0021, the queue record's card on agy-002/verify at 080441e86287d7edf5b961d73f9a6ce656380b3a: a second computation
of fam1-v1-unset-04's SM-C11 and SM-R610 (banking seat V1's code; D8 may bar V1 from banking it). Written from the card and
its queue record alone, before reading or running its scripts and before running any code for this card. Not read: the
peer's note, the other banking seat's branch, the producer's scripts.

## By hand, before any run
- SU(3)^2: x = 2s_Q + s_u + s_d, n = 9x mod 24 = 0 iff x = 0 (x in [-4, 4]): 2 of 8, so 16 of 64. SU(2)^2: x = 3s_Q + s_L in
  {+-2, +-4}, 9x mod 24 in {6, 12, 18}: never 0. Gravity given SU(3)-free: 6s_Q + 3(s_u + s_d) = 0, so x = 2s_L + s_e + s_nu
  = 0: 2 of 8, 4 of 16; without nu^c, 2s_L + s_e is never 0. I-31 (all +1): n_SU3 = 36 = 12 mod 24; m = -36 = 12, so
  6 K_W = 12 mod 24 and K_W = 2 mod 4; cubic A = 16; cubic-free A = 0 needs a negative set of weight 8 in
  (6, 3, 3, 2, 1, 1): {6,2}, {6,1,1}, {3,3,2}, {3,3,1,1}: 4 of 64. E_8 admissibility: 3(r + m) = 15 mod 24 iff
  r + m = 5 mod 8; for r in {0, 4, ..., 20} (0 or 4 mod 8) and m = 24n, never: whole units excluded. All as the card says.

## What I will compute
G_T = <rho_T(t), rho_T(s)>: its order (card: 96), its scalars (card: mu_4), det rho_T against chi_eta^9; the 64-dictionary
sweep as above, including F_c (Z-phases zeta^(3 sum w_G s_f) for zeta in mu_4; card: 8 of 64 free, I-31 free); the
admissibility rule over the allowed twists. Not computable from the card: rho_H (Halphen-Serre construction by reference),
SM-R610's rho(S) = zeta_8 P and rho(T) = zeta_8 L^-1 (P and L not defined), the B1641 pieces (Q_I, Q_J not defined), the
W134 index and so the 17/24 three-27 floor and C8's 3n, and the E_8 -> E_6 x A_2 roots alpha_G (not given).

## Expectation
RETURN, with SM-C11's group and sweep recomputed (REFUSE if they differ), and the labels (the kind "theorem", "proves")
named against the finite and numerical checks they cover.
