# CLAIM CARD — Frozen-census 1,199-manifold D_5/BD_5/C_4, Thurston F_25 gluing, and Fricke SL(2, F_25) two-register lock census over main's M81 frozen census (0 of 19)

- card id: new
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, 087131d2f2cdf5b915d255685ae59da4320d1433
- kind: computation
- touches: P-876, P-581, I-9
- effect: supports — P-876 and conditions — P-581, I-9 (computed across all 1,199 orientable one-cusped hyperbolic
  census manifolds with <= 6 ideal tetrahedra frozen on origin/main at commit 5b3f8ecfb in
  data/census/census_le6_one_cusped.json — 1,041 two-generator and 158 three-generator presentations: exactly 431
  admit D_5 surjections, 151 of 431 fail to lift to BD_5 with 100% carrying even H_1 torsion, 280 lift to BD_5, and
  163 (145 two-generator and 18 three-generator) realize peripheral subgroup H_per = C_4, separating m004 cleanly from
  m003 which has D_5 = BD_5 = 0 despite 4 full-2D SL(2, F_25) hits; exact Z/24Z Thurston F_25 gluing across all 1,199
  frozen triangulations finds 326 with F_5 solutions and 634 with strict F_25 solutions, including 9 of the 18
  three-generator BD_5 C_4 manifolds; exhaustive triangulation-independent Fricke SL(2, F_25) parabolic search over all
  14,999 irreducible triples on all 235 BD_5-surjective two-generator manifolds finds exactly 57 of 1,041 achieving the
  128-spinor lock, splitting strictly into 38 full-248 locks (alpha_Z != beta_j; tetrahedron breakdown 1/0/2/7/28 at
  t = 2/3/4/5/6) and 19 cohomologically obstructed manifolds (alpha_Z == beta_j), narrowing to exactly 10 with 2T
  surjections (m004, m247, m266, s070, s099, s136, s447, s560, s820, s850) and exactly 6 with H_1 = Z and 2T
  (m004, m266, s136, s447, s560, s850), all 6 carrying exactly 2 Aut(2T)-classes)
- scope: frame: group-level D_5/BD_5/2T surjections, Thurston F_25 gluing, and Fricke SL(2, F_25) parabolic character
  variety over main's M81 frozen census (split from Q0026 into its own census card); object: all 1,199 orientable
  one-cusped hyperbolic census manifolds with <= 6 tetrahedra in origin/main:data/census/census_le6_one_cusped.json;
  reach: class; hypotheses: rests strictly on origin/main (5b3f8ecfbd4f171a74219032903ae893b0d81587)
  data/census/census_le6_one_cusped.json (SHA-256 217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d),
  projected losslessly to relays/a2_m81_frozen_census_refiles/a2_frozen_census_1199_proj.json (SHA-256
  e61328063976fa76, 0/1,199 presentation, peripheral, homology, and gluing-equation differences), exact integer F_25,
  D_5, BD_5, 2T, and Z/24Z arithmetic in the Python standard library only, 2 planted controls plus standalone --control
  exit-1 check, zero AST/JSON float literals, strictly 0 of 19
- identifications: I-9 (2T/E_6 route count evaluated inside the coupled two-register lock census)
- definitions: The census is the 1,199 orientable one-cusped manifolds with <= 6 tetrahedra in origin/main (5b3f8ecfb)
  data/census/census_le6_one_cusped.json (SHA-256 217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d).
  From each frozen SnapPy triangulation string, edge-gluing equations sum corner parameters z_0 = z, z_1 = 1/(1 - z),
  z_2 = -(1 - z)/z around every edge class giving a_j = c_{j,0} - c_{j,2}, b_j = c_{j,2} - c_{j,1}, sgn =
  (-1)^{sum_j c_{j,2}}; peripheral equations read right-handed curve arrays arr[4v+f] at each vertex v with edge-type
  vertices (u_0, u_1, u_2) via a_t = sum_v (-sgn(v, u_0, u_1, u_2)) arr[4v+u_1], b_t = sum_v (-sgn(v, u_0, u_1, u_2))
  arr[4v+u_0], and cusp sign (-1)^{L + sum_t (a_t + b_t)} where L = (sum |arr|)/2. D_5 (order 10), BD_5 = <r, j |
  r^5 = 1, j^2 = -1, j r j^{-1} = r^{-1}> (order 20), and 2T = SL(2, F_3) (order 24, |Aut(2T)| = 24) surjections are
  counted exhaustively by generator evaluation (modulo conjugacy on generator 0 for 3-gen). A BD_5 surjection has
  H_per = C_4 iff <rho(m), rho(l)> has order 4, with character beta_j = (1_{ord(m)=4}, 1_{ord(l)=4}) in F_2^2. Over
  F_25 = F_5[d]/(d^2 - 2), irreducible 2-gen Fricke triples (x, y, z) satisfy x^2 + y^2 + z^2 - x y z != 4 (14,999
  classes); a full-2D parabolic hit satisfies relator = I_2, tr(M) = 2 s_m, tr(L) = 2 s_l (s_m, s_l in {+1,-1}),
  non-central M, L with L - s_l I = tau (M - s_m I), tau in F_25 \ F_5, and |<A, B>| > 240 (proving surjectivity onto
  SL(2, F_25) of order 15,600 by Dickson's theorem). A 128-lock requires H_per = C_4 and a hit with (s_m, s_l) !=
  (+1, +1); a full-248 lock requires alpha_Z = (1_{s_m=-1}, 1_{s_l=-1}) != beta_j for some pair of hits and C_4 lifts.
- imports: frozen census on origin/main (5b3f8ecfbd4f171a74219032903ae893b0d81587)
  data/census/census_le6_one_cusped.json (SHA-256 217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d;
  1,199 orientable one-cusped <= 6-tet manifolds from SnapPy 3.3.2 via data/census/freeze_census.py), projected
  losslessly to relays/a2_m81_frozen_census_refiles/a2_frozen_census_1199_proj.json (SHA-256 e61328063976fa76; standard
  library only at rerun time)
- premises on main: B993, Q0019, P-581, P-876, I-9
- decisive script: relays/a2_m81_frozen_census_refiles/a2_q0026_frozen_census_e8_lock.py, SHA-256 d66b580bf5b70d71,
  depends on the standard library, run as python3 relays/a2_m81_frozen_census_refiles/a2_q0026_frozen_census_e8_lock.py,
  output SHA-256 81ca8686c2ff361e
- decisive lines: 2 lines marked "DECISIVE:", SHA-256 81ca8686c2ff361e
- failing control: python3 relays/a2_m81_frozen_census_refiles/a2_q0026_frozen_census_e8_lock.py --control
- second computation: none
- already on main?: origin/main (cce748b99) has B993 (400-manifold 2T census), Q0019 (m004 two-register), and the
  frozen 1,199-manifold census (M81); Q0026 ran before M81 froze the census and bundled pure algebra with the census;
  this card cleanly isolates the frozen-census computation over data/census/census_le6_one_cusped.json
- what would make it fail: any discrepancy against data/census/census_le6_one_cusped.json, any count mismatch from
  (D5=431, BD5=280, obst=151, even_tor=True, C4_2g=145, C4_3g=18, m003_BD5=0, m003_sl2=4, glueF5=326, glueF25=634,
  c4_3g_glue=9, lock128=57, lock248=38, cohom120=19, tet248=(1,0,2,7,28), lock248_2T=10, lock248_H1Z_2T=6,
  all6_2Teq2=True), any AST/JSON float literal, or the --control exit-1 check failing
