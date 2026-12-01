# CLAIM CARD — Coupled E_8 two-register group G_E8 (order 156,000, abelianization Z/2), complete 15,625-point F_25 Markoff variety with cusp-leaf 4-orbit subgroup and Frobenius/swap partition, Q_3/2T/BD_5 Hom table and Lagrange obstruction, and B704 Q-irreducibility (refiles Q0142, 0 of 19)

- card id: refiles Q0142
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, df8871627e2221c198de32028f7f7cf811091b41
- kind: theorem
- touches: P-882, P-876, P-374
- effect: conditions — P-882, P-876, and P-374 (roadmap exit-gate bearing: none, native pure-algebra structural law with
  zero identifications, refiling Q0142 and Q0048 cleanly separated from the discriminant-15 Weil-lattice and Heisenberg
  chiral-flux bundle and fixing Q0142's normalized decisive hash: proves exact finite-group structure
  |SL(2, F_25)| = 15,600 (perfect, -I_2 realized as a single Q_8 commutator), |BD_5| = 20 (BD_5^ab = Z/4), and central
  product G_E8 = SL(2, F_25) *_{Z/2} BD_5 with |G_E8| = 156,000, |Z(G_E8)| = 2, |[G_E8, G_E8]| = 78,000, and
  |G_E8^ab| = 2 (central identification pulling (I_2, j^2) into the commutator subgroup and collapsing Z/4 to Z/2);
  proves across all 15,625 points and all 25 leaves kappa in F_25 of x^2 + y^2 + z^2 - x y z = 2 + kappa exact kappa
  conservation under Fricke moves L, R, and swap P, exactly 2 global <L, R> fixed points, swap-P orbit invariance across
  all 25 leaves, and the exact 4-orbit partition [600, 60, 40, 1] of the 701-point cusp leaf (kappa = -2) into generated
  subgroups [SL(2, F_25), 2I.2, 2I, Q_8] with m004's Riley fiber triple in the unique 600-point SL(2, F_25) orbit, every
  orbit setwise fixed by Frobenius Fr and swap P, and exact fixed-point triples (size, |Fix(Fr)|, |Fix(P o Fr)|) =
  (1, 1, 1), (40, 40, 4), (60, 0, 2), and (600, 0, 12); proves exact Hom/Surj tables across Q_3 = S_3 x Z_3 (18),
  2T = SL(2, F_3) (24), and BD_5 (20) showing Q_3 and BD_5 communicate exclusively through Z/2 (image sizes {1, 2} only,
  Hom(2T, BD_5) = {1}), explicit faithful embeddings BD_5 and 2T inside SL(2, F_5) <= SL(2, F_25) contrasted with the
  prime-3 Lagrange obstruction v_3(156000) = 1 < 2 preventing Q_3 from embedding in G_E8; and symbolically proves over Q
  the B704 multiquadratic Galois cube Gal(Q(sqrt(-3), sqrt(5), sqrt(-7))/Q) = (Z/2)^3 via irreducible deg-8 minimal
  polynomial x^8 + 20 x^6 + 382 x^4 - 3900 x^2 + 19881 and V_4 plane Q(sqrt(-3), sqrt(5)) via irreducible deg-4
  polynomial x^4 - 4 x^2 + 64 with Kronecker multiplicativity verified across all 22 odd primes 7 <= p <= 97)
- scope: frame: exact finite-field arithmetic over F_25 = F_5[d]/(d^2 - 2), finite groups G_E8 = SL(2, F_25) *_{Z/2} BD_5,
  Q_3 = S_3 x Z_3, 2T = SL(2, F_3), and BD_5, and exact symbolic number fields over Q; object: exact group structure of
  G_E8, complete 25-leaf F_25 Markoff-Fricke variety and cusp-leaf 4-orbit subgroup and Frobenius/swap classification,
  finite-group Hom/embedding/Lagrange audit, and B704 Q-irreducibility; reach: class; hypotheses: pure standard library
  and sympy exact integer/polynomial arithmetic, zero float literals, read-only, strictly 0 of 19 (replaces Q0142/Q0048
  with normalized decisive hash 57ae47e87066cb7a verified against origin/main rerun.py)
- identifications: none
- definitions: F_25 = F_5[d]/(d^2 - 2) with Frobenius Fr(a + b d) = a - b d; Fricke leaf invariant
  kappa(x, y, z) = x^2 + y^2 + z^2 - x y z - 2; moves L(x, y, z) = (x, z, x z - y), R(x, y, z) = (z, y, y z - x),
  P(x, y, z) = (y, x, z); G_E8 = (SL(2, F_25) x BD_5)/<(-I_2, j^2)>; BD_5 = <r, j | r^5 = 1, j^2 = -1, j r j^{-1} = r^{-1}>
  (order 20); Q_3 = S_3 x Z_3 (order 18); 2T = SL(2, F_3) (order 24); m004 geometric Riley matrices A_0 = [[1, 1], [0, 1]],
  B_0 = [[1, 0], [w, 1]] with w^2 - w + 1 = 0 in F_25 and fiber generators u = A_0 B_0^{-1}, v = B_0^{-1} A_0.
- imports: none
- premises on main: B704, B1983, P-374, P-876, P-882
- decisive script: relays/a2_clean_pure_refiles/a2_q0048_f25_markoff_ge8_b704.py, SHA-256 937fc3f8bdb54f2d, depends on
  the standard library and sympy, run as python3 relays/a2_clean_pure_refiles/a2_q0048_f25_markoff_ge8_b704.py, output
  SHA-256 042669c3ba3ebab8
- decisive lines: 3 lines marked "DECISIVE:", SHA-256 57ae47e87066cb7a
- failing control: python3 relays/a2_clean_pure_refiles/a2_q0048_f25_markoff_ge8_b704.py --control
- second computation: none
- already on main?: git grep across origin/main (aee35ccb3) finds B704 (multiquadratic Galois seam), B1983 (F_p Markoff
  orbits for prime p <= 47 only, not F_25), and P-876; no banked arc computes G_E8 = SL(2, F_25) *_{Z/2} BD_5 (156,000,
  abelianization Z/2), the complete 15,625-point F_25 Markoff variety with [600, 60, 40, 1] cusp-leaf subgroup and
  Frobenius/swap fixed-point partition, or the Q_3/BD_5/2T Hom table and v_3(156000) = 1 Lagrange obstruction
- what would make it fail: any deviation from |SL(2, F_25)| = 15,600 (perfect), |G_E8| = 156,000, |G_E8^ab| = 2,
  exact kappa conservation across all 15,625 points, 2 global <L, R> fixed points, swap-P orbit invariance across all 25
  leaves, cusp-leaf partition [600, 60, 40, 1] into [SL(2, F_25), 2I.2, 2I, Q_8] with m004 in the 600-orbit and
  (size, |Fix(Fr)|, |Fix(P o Fr)|) = (1, 1, 1), (40, 40, 4), (60, 0, 2), (600, 0, 12), any Q_3 <-> BD_5 homomorphism
  with image size outside {1, 2}, failure of B704 deg-8 or V_4 deg-4 irreducibility over Q, any AST float literal, or
  the --control planted fault failing to exit 1
