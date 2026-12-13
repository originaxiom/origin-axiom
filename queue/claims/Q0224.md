# CLAIM CARD — Six trace moves lift to signed exchanges of three primitive directions on the positive integral Markoff sector

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, 22789f8ebf3e2c86bfa139497f1afa7f2dd9fc6b
- kind: theorem
- touches: none
- effect: none
- scope: frame: oriented integer lattice with marked signed columns and the unit shear, inverses allowed; object: ordered triples of primitive vectors up to simultaneous SL(2,Z), their three signed determinant coordinates and six exchanges; reach: class; hypotheses: retain the factorization, use the specified exchange sign convention, and impose x²+y²+z²=xyz with positive integral entries for uniqueness
- identifications: A primitive column is a coprime pair of integers. We identify the labelled polynomial action on determinant coordinates with the six maps of Listening 37. The matrices realizing a trace triple in Q0208 are separate objects. The three marked directions, exchange convention and positive sector are supplied. No physical clock or interaction is inferred.
- definitions: Write [a,b]=det(a,b), T_b a=a+[b,a]b and (x,y,z)=(-[u,v],-[v,w],-[w,u]). Exchange (a,b) to (-b,T_b a) in cyclic positions 12,23,31 or take the inverse. The forward maps are (x,xy-z,y), (z,y,yz-x), (xz-y,x,z). Their inverses complete the six labels. The trace of T_w T_v T_u is 2-x²-y²-z²+xyz. A nonzero integer triple lifts exactly if all pairwise gcds equal the common gcd g and, for even g, the three divided entries are not all odd. Fix u=(1,0), write v=(a,-x), w=(b,z), and solve az+bx=-y with coprime columns. The residual shear shifts a by multiples of x. At (3,3,3) this gives a single class, represented by (1,0),(1,-3),(-2,3). Each exchange bijects lift classes. Replacing the largest value C in the sorted positive Markoff triple A,B,C by AB-C and permuting descends to (3,3,3), proving uniqueness throughout. Both 48-state Q0208 examples are obstructed modulo 3. Proof and further scope in relays/claims/physical_three_directions/REPORT.md.
- imports: Elementary determinant and Bezout identities, Chinese remaindering and Vieta descent. The torus transvection convention follows Niebrzydowski and Przytycki, arXiv 0805.2743, proof of Theorem 3.1. The finite source checks the formulas, inverses, lift classes and obstructions. The proof supplies the unbounded argument.
- premises on main: P-887. Move definitions in docs/figures/listening-37/posthoc2.py at accc41a68.
- decisive script: relays/claims/physical_three_directions/check.py, SHA-256 36f07835892672f2, depends on the standard library, run as python3 relays/claims/physical_three_directions/check.py, output SHA-256 9f0c54b7d2ca3d97
- decisive lines: 3 lines marked "DECISIVE:", SHA-256 9f0c54b7d2ca3d97
- failing control: python3 relays/claims/physical_three_directions/check.py --omit-twist
- second computation: Same author reconstructed twist matrices using basis completion and tested total transport and pair readings in response.py at 59a8eebb2. No independent review yet.
- already on main?: The six trace moves and the Markoff sector are existing work. A search for Hurwitz moves, torus transvections and triple twists in main and the active listening reports found no matching lift criterion for this labelled action. No literature priority claim.
- what would make it fail: A sign or inverse discrepancy on any label, a missed primitive lift or obstruction, a positive integral point escaping descent or a second inequivalent primitive lift on that sector.
