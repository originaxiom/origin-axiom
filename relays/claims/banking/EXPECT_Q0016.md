# EXPECT_Q0016 — sm2 (fam1-v1-unset-05), committed before any run

Card: Q0016, `relays/claims/CLAIM_2026-11-28_...m3...` (the queue record's card_path) on chat1/web-seat at
8de29cc2ded4e79796fbc0de56cc041f939915ca. Written from the card and its queue record alone, before reading or running its
script and before running any code for this card. Not read: the peer's note, the other banking seat's branch, the sealed
m3_scope.py, the other seat's M3 test.

## What I will recompute, my own code (numpy)
Y_f[a, b] = Tr(sigma_a H_f sigma_b M_f)/2 with sigma_1..3 the Pauli matrices, H_f = h.sigma or conj(h).sigma, M_f complex
2 x 2; rho, r, t, s_L, a = |V33|, S and F exactly as the card defines them. My own sampler: generic Gaussian draws and the
card's five special modes as I read them (h nearly null, h.h ~ 0; h nearly real; M nearly rank one; equal and orthogonal
top right vectors of M_u, M_d), at least the card's 120 000 trials per reading, my own seed.

## Expectation
- Reading (i): no violation rho < F - 1e-9. Reading (ii): violations exist, with rho well below F at |V33| near 1.
- The counts (0 and 58) depend on the sampler and the seed (K7): I will not expect to match 58; the claim I hold the card
  to is "none in (i), some in (ii)", and the negative in (i) is NOT FOUND in the trials drawn (K9), not a proof of M3.
- ACCEPT if (i) shows none and (ii) shows some. REFUSE if I find a violation in reading (i) (that would refute M3, against
  the card), or none in (ii) after a larger search than the card's.
