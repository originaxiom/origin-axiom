# Expectation, Q0051 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: the Kempner 3-adic tower to mod 177147, the branchless leaf counts, the Q_6 Goursat halving defect, and the K_4 Mackey
ninth roots (agy/cusp-action-2026-11-20, 4999c14f9d6a), read alone as M71 allows: the claim card only.

This seat will compute, with its own code (relays/claims/banking/q0051_own.py):
- E1 |G_2| and the layer dims d_3..d_7 by a random Schreier-Sims on numpy permutations (as in its Q0030 verdict); for
  k = 8..11 (|O_{3^k}| up to ~3e9) it will try the card's route in its own code: group elements as integral power-series
  maps on the sheets of S_k mod 3^(k-2), with a polycyclic closure under conjugates, cubes and commutators. If that does
  not close within the runner's budget, it will say where it stops. Expected [2, 2, 3, 7, 7, 7, 12, 14, 14].
- E2 conic_id (sympy); #X_kappa(F_p) by brute force against p^2 + ((kappa - 2)/p)(3 + ((kappa + 2)/p)) p + 1 for every kappa
  and every odd prime 3 <= p <= 61. Expected all 499 sectors.
- E3 paired_deg on O_63 and O_189; Q_6 = O_27 / N_3 with N_3 = (V_4 K_3) cap [G_3, G_3]; unpaired_deg on Q_6 x O_5 and
  Q_6 x O_7; the Goursat sizes and |Gamma_p / Gamma_p'| for p = 5, 7; the fixed-point equalities over G_3 minus N_3 and
  G_4 minus pi^-1(N_3). Expected 8 of 74, 663 of 671, 10 and 8.
- E4 K_4 on O_81: its order and regular action on the fibres of O_81 -> O_9; the S_4-orbits on Dual(K_4); p12_prod; the
  inversion-closed order-9 size-6 orbits and dim ker Q_r(W_+) on their blocks; the Mackey double-coset count. Expected 19,
  3, multiplicity 2.
Failing control: 3 + ((kappa + 2)/p) flipped to 3 - ((kappa + 2)/p), which must fail at every odd prime 5 <= p <= 61.
Expected verdict: ACCEPT if all reproduce.
