# CLAIM CARD — At level five the common letters reach and distinguish all five quaternion supports under transport of source and target

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, a501f39070c8f27a5a76ccd66ff559eb0d552b50
- kind: theorem
- touches: none
- effect: none
- scope: frame: based free pair with target G=SL(2,F5); object: all anticommuting ordered square roots of -I and their generated subgroups; reach: class; hypotheses: carry the target by inverse conjugation with the letter matrix while applying its Nielsen substitution, and retain a relative probe for the return test
- identifications: Support means the eight-element image subgroup. The finite comparison to the binary icosahedral group reduces phi to 3 mod 5, i to diag(2,3) and j to L R^(-1) L. Neither the target transport nor the interrogation is assigned a physical role.
- definitions: L,R are the upper and lower unit shears. Apply L:(A,B) to (A,AB) or R:(A,B) to (AB,B), followed by conjugating both outputs as g^(-1) x g for that letter g. The orbit has 120 frames on five supports, against 24 for substitution alone. W=L^4 cycles the supports. After W^t for t=0 through 4, U=L^(-4) R^4 L^(-4) returns both endpoints up to signs at exactly one t, separating all supports. U squared restores the exact frame. For two frames (A,B),(C,D) the conjugacy class of [AC,BD] survives common continuation and is central exactly on equal supports. Counts by order 1,2,4,6,10,10 are 1920,960,1920,5760,1920,1920 over all 14400 pairs. Proof in relays/claims/physical_five_supports/REPORT.md.
- imports: Elementary matrix and finite group operations, Sylow theory, Jadczyk quant-ph/0608117 Table 1 for the quaternion model, Goldman 0901.1404 formula (2.2.8) for the scalar interpretation. The group calculation uses neither real classification nor data.
- premises on main: GENESIS sections 2 and 3, B1600 letter convention, B1989 and B2000 finite frames, VERIFIED Q0106 collision definition. The finite-level hypothesis is explicit.
- decisive script: relays/claims/physical_five_supports/check.py, SHA-256 429a03bf62af21f4, depends on the standard library, run as python3 relays/claims/physical_five_supports/check.py, output SHA-256 83faf750ab6d2d08
- decisive lines: 3 lines marked "DECISIVE:", SHA-256 83faf750ab6d2d08
- failing control: python3 relays/claims/physical_five_supports/check.py --omit-transport
- second computation: B2000 verification/native.py independently gives the two-body scalar counts using unit quaternions. The joint orbit and response test have no independent review yet.
- already on main?: Searched main accc41a68 and seat reports for five cubes, Sylow, quaternion subgroups, conjugation and collisions. B1600 and B2000 supply the two precedents. The November 7 physical register join already separates the finite actions. The test here acts on maps and reads a relative change.
- what would make it fail: A missing frame, an indistinguishable support pair, a failed reset or covariance check, any changed conjugacy class under continued common action, or a mismatch of the counts or centrality criterion.
