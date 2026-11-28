# Expectation, Q0019 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-28. Card: relays/claims/CLAIM_2026-11-27_a2_peer_phys_c8_two_registers_verification.md on agy-002/verify at the
queue's record commit. Read: the card, its folder listing and four recorded decisive lines, the queue record. Not read:
the decisive and control scripts' bodies, the physical seat's card or code, the peer note. No code run yet.*

## The claim

In SL(2, F_25), F_25 = F_5[d]/(d^2 - 2): m = U(1) of order 5 and l = Z U(-2d) of order 10 commute; on the 13-dim even Weil
module (weights Tr(2 v x^2)) the order-5 spin lift (half-weights 4 (3w mod 5) mod 20) gives 64 spinor weights, 4 of them
zero; in E_8's 248 = Lambda^2(16) + 64 x 2 the torus spin kernel is (periodic, antiperiodic) = (8, 0) under the geometric
holonomy and (0, 0) with the dihedral sheet lift j in BD_5 (meridian-square phases on the 128 move to {2, 6, 10, 14, 18}
mod 20); (-1, -1) acts trivially on the 248; BD_5 has order 20; pi_1(m004) has surjective lifts onto BD_5 with m^2 = -1 and
the bounding longitude trivial (20 in the Wirtinger count).

## How this seat will recompute

Own code, standard library: F_25 and SL(2, F_25) exactly; the Weil weights of U(1) and U(-2d) on the pairs {+-x}, the
2-planes {x, 2x} (2 squares to -1 mod 5, so their joint weights are opposite), the 64 spinor weights by the stated lift,
the 120 and 128 weights in Z/20 for m and l with and without j, and the kernel counts. BD_5 in its normal form s r^a j^b.
For m004, this seat's own two-generator Wirtinger presentation, checked to be the figure-eight's by its Alexander
polynomial (Fox calculus), and its longitude found by search and checked to commute with the meridian in every
homomorphism to S_5; then the surjective homomorphisms onto BD_5 counted. The count's convention (which meridian images
are counted) may differ from the card's; what is banked is that every surjective lift has m^2 = -1 and the longitude
trivial, and the count as found.

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | orders (5, 10), commuting; 4 zero spinor weights | 90% |
| X2 | kernels (8, 0) and (0, 0); the meridian-square phases {2, 6, 10, 14, 18}; (-1, -1) trivial | 80% |
| X3 | surjective lifts exist, each with m^2 = -1 and the longitude trivial | 75% |
| X4 | the lift count equals 20 under some natural convention | 60% |
| V | ACCEPT | 70% |
