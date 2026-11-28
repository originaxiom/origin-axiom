# Expectation, Q0048 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-28. Card: relays/claims/CLAIM_2026-11-28_a2_weave_e8_weil_seam.md on agy-002/verify at
52c6af180abe510762c21a647ae2401562ddb139 (the queue's record). Read: the card, its four recorded decisive lines, the queue
record. Not read: the decisive and control scripts' bodies, the peer note. No code run yet.*

## What the card decides

S1: J = 0 under SL(2, F_3) and the flux-free Heisenberg walk on L_15, L'_15 and across, and the |J| values 0.011776...,
0.0055363..., 0.00071640..., 0.0075956... under the chiral flux. S2: |G_E8| = 156 000 with abelianisation of order 2; over
F_25 the moves keep kappa, <L, R> has 2 global fixed points, P maps orbits to orbits on all 25 leaves, and the cusp leaf
kappa = -2 splits into <L, R>-orbits of 600, 60, 40, 1 (labelled SL(2, F_25), 2I.2, 2I, Q_8). S3: every homomorphism
Q_3 -> BD_5 has image of order 1 or 2; BD_5 and 2T embed in SL(2, F_5); Q_3 cannot embed in G_E8 (v_3 = 1); the degree-8
and degree-4 polynomials are irreducible and give the multiquadratic fields.

## What this seat can decide, and how

S2 and S3 are fixed by the card's definitions, and this seat will recompute them with its own code: F_25 and the 15 625
points, the leaves, the fixed points, the orbits on every leaf and P's action on them, the cusp leaf's orbits and which
points they hold; the orders of SL(2, F_25), the central product and its abelianisation by construction (SL(2, F_25)
perfect checked by commutators); all homomorphisms Q_3 -> BD_5 enumerated; BD_5 as the Borel subgroup of SL(2, F_5) and
2T inside SL(2, F_5); the polynomials by sympy's irreducibility and minimal polynomials. S1's numbers rest on a tau and on
where the flux unitaries act (on the CRT matrix's 3-index, on the even and odd sectors with opposite signs), and the card
states neither the tau nor the action precisely; this seat expects S1 not to be decidable as filed.

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | S2's counts: 156 000, abelianisation 2, 2 fixed points, P invariance, [600, 60, 40, 1] | 75% |
| X2 | S3 in full | 85% |
| X3 | S1's |J| values not reproducible from the card's text alone | 75% |
| V | RETURN (S1 not decidable as filed), with S2 and S3 recomputed | 65%; ACCEPT 25% |
