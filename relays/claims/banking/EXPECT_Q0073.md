# Expectation, Q0073 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-29. Card: relays/claims/CLAIM_2026-11-29_a2_chiral_marker_weil_coupling.md on agy-002/verify at
733046983d4206c8e3ef533f97fe59d31f2b5f96 (the queue's record). Read: the card and the queue record. Not read: its scripts or
output, the peer note. No code run yet. This seat banked Q0052 and Q0075 (the native bundles) and Q0025 (the Weil
lattices) with its own code, which bears on its expectation.*

## The claim

|G_3| = 216, |G_4| = 1 944, |G_5| = 52 488; on the native bundles B_j at mod 27 and 81, Tr_{q=1} W_6^r - Tr_{q=2} W_6^r is 0
on B_0 and +-[3, 0, 18, 0, 162, 0, 1458] on B_1, B_2 (r = 0..6), with the doubled sector q = 0; curved bundles B_{j,m} at
mod 243 split by Delta_r = +-[0, 0, 0, 0, 36, 0, 324] and others; on rho_{3,2} (L_15) and rho_{3,1} (L'_15), S^2 = (S T)^3
= -P_flip, the even block H_3^+ is spinorial and Hom(H_3^+, B_j) = 0 for all j, while Hom(H_3^-(L_15), B_j) = [0, 0, 1] and
Hom(H_3^-(L'_15), B_j) = [0, 1, 0]; and every S^2-preserving contraction of a canonical Gram pair forces J = 0.

## What this seat can decide, and how

With its own code: G_k as permutation groups of the orbit (orders by closure or Schreier-Sims); the bundles B_j at mod 27
and 81 as in its Q0052 verdict, the trace differences for r = 0..6 exactly to rounding; the Weil register at N = 3, r = 2
and 1 (the card's Q0072-style definitions: rho(L) diagonal, rho(S), rho(R) = rho(S) rho(L)^dag rho(S)^dag), S^2 and
(S T)^3 against -P_flip, the blocks H_3^+- as P_flip's eigenspaces; and the intertwiner spaces as the null space of
X rho_H(g) = rho_B(g) X for g = L, R (the Markoff moves induced on B_j at mod 27). Not decidable as filed: the curved
bundles (K_p is not defined), the 'canonical' Gram pair and its contractions, and the three-lock theorem built on them.

| | expectation | prior |
|---|---|---|
| X1 | the three group orders | 85% |
| X2 | the trace differences on B_0, B_1, B_2 at mod 27 and 81 | 80% |
| X3 | S^2 = (S T)^3 = -P_flip at N = 3, r = 1, 2 (in some sign convention) | 70% |
| X4 | the Hom dimensions [0, 0, 0], [0, 0, 1], [0, 1, 0] | 50% |
| V | RETURN (curved bundles and the Gram pair undefined), with the rest recomputed | 75% |
