# Expectation, Q0065 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-29. Card: relays/claims/CLAIM_2026-11-25_whole_instrument_m12_covariance_and_cube_churn... (its name as the queue
records it) on agy/self-consistent-loop-2026-11-11 at f6d168c5a13099f6040d89bccaa9f26a64c25474. Read: the card and the queue
record. Not read: its scripts or output, the peer note. No code run yet.*

## The claim and what this seat can decide

M = L R = [[2, 1], [1, 1]] has order 60 mod 30; k = 12 is the least k < 60 for which M^k fixes some exact-order-30 point of
(Z/30)^2, and it fixes 96 of them (P96) in 8 orbits; frame C's W(gamma) satisfies an SL(2, Z) covariance with |<W(T), W(S)>|
= 48 and projective image S_4, ord W(M) = 3; Floquet readouts 0.98344 and 0.20276 along a geodesic over M_12. This seat can
compute the first part exactly: M's order mod 30, the least such k, the number of fixed exact-order-30 points and their
orbits under <M>. Not decidable as filed: W(gamma) and Y_hat (frame C, not defined on the card), the readouts, and the
cusps [1, 2, 2] (no definition).

| | expectation | prior |
|---|---|---|
| X1 | order 60, k = 12, 96 points | 85% |
| X2 | 8 orbits under <M> | 60% |
| V | RETURN (frame C's W and the readouts not given) | 90% |
