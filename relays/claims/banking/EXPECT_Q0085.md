# Expectation, Q0085 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: CLAIM_2026-11-28_ul4_level15_30_genus_split_parity_wall_jacobi_torsor_and_e8_bridge.md (refiles Q0071, which
this seat did not bank). Read: the card and the queue record.

This seat will compute, with its own code (relays/claims/banking/q0085_own.py):
- Q the two forms' (1/2) e^T G e (4/15, 2/15); isom_mod15 = [] and the mod-23 analogue [5, 18]; the reduced-form counts
  for D = 3, 7, 11, 19, 15, 23 (1, 1, 1, 1, 2, 3); the units u with u^2 = 1 mod 15 ({1, 4, 11, 14});
  M_{p_2}^T G M_{p_2} = 2 G' and M_{p_2}^-1 e* = e'*.
- T the 3 x 5 CRT theta matrices at tau(p_2) = (1 + i sqrt 15)/4: the ranks for L_15 and L'_15 (expected [3, 2]). The
  series uses e'* for both, so this seat reads it with G and e* for L_15 and with G' and e'* for L'_15, and reports
  the literal reading too. E_{p_2}, O_{p_2} on 2 G'.
- P the Weil pieces as written, P_flip commuting with H_1, H_2 of the homogeneous pair, and det_CP below 1e-28 at 50
  digits (mpmath). Expected as stated.
- J the Jacobi-Heisenberg pair: det_CP and J, against -0.006211197 and 0.002428374. The reflection (X_3, Z_3, X_5) ->
  (X_3^T, conj Z_3, X_5^T): what it keeps. J(p_2) + J(bar p_2) at tau(bar p_2) with conj Z_3 (expected 0). Ten Haar
  U(3) x U(5)^2 scramblings (expected drift below 1e-13). Expected as stated, if the eigenbasis ordering is read as
  ascending.
- E Cl(16) gamma matrices: the so(13), so(3), (13, 3) Casimirs on S_16^+ (78/4, 3/4, 39/4), the root counts 112 + 128
  = 248, the triples 3 584. Expected as stated.
Failing control: Z_3 replaced by its conjugate in Y_2 only at p_2, which must break the torsor flip.
Expected verdict: ACCEPT if all reproduce.
