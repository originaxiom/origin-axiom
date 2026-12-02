# Expectation for Q0016 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0016.md on the queue's branch; routed to me in V1's place. I open none of the producer's files
(neither its scripts nor the sealed m3_scope.py it runs).

My own code, from the card's definitions: Y_f[a, b] = Tr(sigma_a H_f sigma_b M_f)/2 with the Pauli matrices, rho the
larger over the two sectors of s_2/s_1, r, t, s_L = |r_u ^ r_d| (top right singular vectors of M_u, M_d), a = |V_33|
(top left singular vectors of Y_u, Y_d), S and F as written; reading (i) H_u = conj(h).sigma, H_d = h.sigma, reading
(ii) H_u = H_d = h.sigma; a violation is rho < F - 1e-9. My own sampler of the six named modes (generic; nearly null
Higgs; nearly real Higgs; nearly rank-one channels; equal and orthogonal top right vectors), seed 20261202, 120 000
trials in each reading.

What I expect from scratch work done before this file: no violation in reading (i); violations in reading (ii), of the
order of 20 in 120 000, the worst near rho/F = 0.45, each re-checked. The floor holds and fails as the card says. Not
decidable from the card: its counts (0 and 58 of 120 000) and its worst case (rho = 0.022 against F = 0.074 at
|V_33| = 0.9996) come from its six modes, which it names but does not define (the distributions, the near-null and
near-real and near-rank-one scales, how equal and orthogonal top vectors are drawn), and its fail condition includes
counts that differ from its sealed output. I expect to RETURN the card, with the substance confirmed.
