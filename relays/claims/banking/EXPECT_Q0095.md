# Expectation for Q0095 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: relays/claims/CLAIM_2026-11-25_whole_instrument_m12_covariance_and_cube_churn.md on
agy/self-consistent-loop-2026-11-11 at 25fa5c41a9 (refiles Q0082).

What I will compute, with my own code (exact arithmetic; my own frame C in mpmath, the one I built for Q0020, Q0038
and Q0041 and checked against B1945's published numbers):
 1. On the 576 points of exact order 30 under v -> v M mod 1, M = [[2, 1], [1, 1]]: ord(M mod 30) = 60, the least
    divisor k < 60 of 60 with a fixed point of M^k (expected 12), the fixed set against P96 = {(j/5, 2j/5)} + (E[2] \ 0)
    + (E[3] \ 0) (expected 96 = 96) and its M-orbits (expected 8 of length 12).
 2. W(T), W(S), W(M) as the card gives them: |<W(T), W(S)>| = 48, its quotient by +-I of order 24, ord W(M) = 3, and
    whether W(M) lies in <W(T), W(S)>.
 3. Frame C's matrix law Y(g tau, p g^-1; L + ln|c tau + d|) = e^(i phi) W(g) Y(tau, p; L) W(g)^T for g = T, S, M,
    per sector, at several moduli and points (expected below 1e-28).
 4. The D5 cover's data from the card's m004 presentation <a, b | a B A b a B a b A B>, l = b A B a^2 B A b and the
    permutations p_a = (0, 4, 3, 2, 1), p_b = (1, 0, 4, 3, 2): the relator and p_l = id, transitivity, and the cusps'
    meridian degrees (expected [1, 2, 2]).
What I cannot compute: the cut-free Floquet operator G_cf's readouts (CKM 0.98344, up ratio 0.20276), because the
card does not define the projector P_j0 nor which node and point each of the 24 slices uses; nor the 72-matrix Haar
check (the scrambled object is not defined), nor the churn statement. So, unless a computed item fails (then REFUSE),
I expect to RETURN the card for those readouts, with what would make them decidable.
