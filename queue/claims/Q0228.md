# CLAIM CARD — The shear braid eliminates closed records from endpoint-only transport on five positions, while retaining the move permits faithful returns

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, 9a36ceae75c83c4e40f26d73a877b8d8aca37e02
- kind: theorem
- touches: none
- effect: none
- scope: frame: X of five positions with G=A5, fixed receiver at 0 with an ordering of the other four labels; object: reversible transport on receiver orderings coupled to source motion on X; reach: class; hypotheses: covariance under H=Stab_G(0), commuting with receiver slot changes, and either endpoint-only updates respecting reversal and braid or a full G action with the move specified
- identifications: The letters act by conjugation on the five quaternion subgroups of SL(2,F5). The labels are fixed by the matrix check. Returning to a position differs from returning the full group action to identity.
- definitions: Let K=S4 fix 0, L=(01234), J=(12)(34), R=LJL, r=R^(-1). All updates lie in K and transform by H conjugation. Of 30 endpoint rules E(a,b) with trivial self edge and reverse given by inverse, only three respect LrL=rLr and all telescope. For D(g,x) with D(hg,x)=D(h,gx)D(g,x), D(1,x)=1, six rules exist. Up to covariant changes of receiver frame at each x there are two, with D(h,0) for h in H either identity throughout or h throughout. The latter has 1,3,8 stabilizer elements of orders 1,2,3. Requiring K covariance leaves one rule of each type. Full proof in relays/claims/physical_return_laws/REPORT.md.
- imports: Finite permutations and elementary matrix operations, transitive action cocycles reconstructed explicitly. No physical clock or probabilistic rule assumed.
- premises on main: GENESIS sections 2 and 3 and B1600 for shear conventions. No pending card used. H19 is background for the separate stationary versus idempotent comparison.
- decisive script: relays/claims/physical_return_laws/check.py, SHA-256 58846669210729ff, depends on the standard library, run as python3 relays/claims/physical_return_laws/check.py, output SHA-256 32eb5c24b92bdd2f
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 32eb5c24b92bdd2f
- failing control: python3 relays/claims/physical_return_laws/check.py --retain-plant
- second computation: Producer only. Direct braid proof and stabilizer classification compared with finite enumeration. No independent review yet.
- already on main?: Searched accc41a68 and the lane records for braid relations, stabilizer cocycles, double transpositions and idempotent closure. B1641 treats a different braid representation. The earlier registration controls do not classify these transports.
- what would make it fail: A nonflat endpoint rule satisfying the braid, another loop type, failure of any claimed covariance or composition, disagreement with the matrix permutations, or an accepted nonflat plant.
