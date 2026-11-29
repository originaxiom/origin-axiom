# Expectation, Q0055 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: the mod-243 Hensel stabilizer, the native bundles B_{j, m}, the K_27 block, the mod-3125 5-adic cover and the Hensel
fibres (agy/cusp-action-2026-11-20, 39885513448f), read alone as M71 allows: the claim card only.

This seat will compute, with its own code (relays/claims/banking/q0055_own.py), numerically where the card is exact:
- S |G_k| and H_k = Stab(3, 3, 3) for k = 3, 4, 5 (orders); C in <L, R>; K_p as the card names it (the generator of
  ker(G_5 -> G_4) in H_5 with K_p(3, 3, 6) = (165, 84, 6)), its fixed points, tau C tau = C^-1, tau K_p tau = K_p^-1.
  Expected 216, 1944, 52488; 3, 3, 9; 972.
- B B_{j, m} = Ind_{H_5}^{G_5}(psi_{j, m}) built on O_243 with coset representatives, psi_{j, m}(C^a K_p^b) = omega^(j a + m b)
  ("zero outside phase" read as no further phase); W_6 compressed to the C-sectors (q = 0 halved); for m in {1, 2} the
  common core across the three sectors and each sector's remainder against M_0, M_+, M_-. Expected core 1939 and the
  stated quotients.
- D the cover O_3125 -> O_625: its deck group order, and the sorted 16-step column-sum l^1 norms of 5 (W_+ Pi_line)^16 over
  the six order-5 lines, against 5 (197/100)^16. Expected 25 and [43376, 46256, 46256, 51104, 51104, 238456].
- H the Hensel fibre sizes of each Casimir sheet for p = 5, 7, 11, k = 3. Expected p^2.
The A_243 dual-orbit statements (17 C-free orbits, the kernel-81 and kernel-27 orbits, the [26, 23, 23] block) will be
computed as far as this seat can build them from the card, and said where it cannot.
Failing control: psi_{j, m} taken with m = 0 (no K_p character), which must lose the M_+ / M_- asymmetry.
Expected verdict: ACCEPT if all reproduce.
