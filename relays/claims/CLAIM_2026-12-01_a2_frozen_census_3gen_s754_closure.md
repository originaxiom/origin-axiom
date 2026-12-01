# CLAIM CARD — Frozen-census exhaustive 3-generator BD_5 C_4 SL(2, F_25) closure: s573 (0), s890 (0), and chiral 7th survivor s754 (4 hits, full 248-lock) (0 of 19)

- card id: new
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, 087131d2f2cdf5b915d255685ae59da4320d1433
- kind: computation
- touches: P-876, P-581
- effect: supports — P-876 and conditions — P-581 (computed directly from the 18 verbatim three-generator BD_5 C_4
  presentations in origin/main:data/census/census_le6_one_cusped.json at commit 5b3f8ecfb — m201, m207, m235, m261,
  s051, s426, s556, s573, s640, s733, s754, s788, s837, s854, s882, s890, s942, s961: verifies all 18 admit BD_5
  surjections with H_per = C_4, 10 admit 2T surjections, 4 have H_1 = Z, and exactly 3 have both H_1 = Z and 2T
  (s573, s754, s890); proves by 100% exhaustive presentation-level SL(2, F_25) full-2D parabolic search across all 672
  unipotent-centralizer orbits and exact linear F_25 conjugators (self-checked against brute-force scan over all
  15,600 matrices in SL(2, F_25)) that s573 admits 0 hits, s890 admits 0 hits, and s754 admits exactly 4 full-2D
  parabolic hits with sign pairs [(-1, -1), (1, -1)], kills_128 = kills_248 = True, and finite-field mod-5
  reflection-broken cusp spectrum {2 + d, 2 - d}, completing the <= 6-tetrahedron H_1 = Z + 2T + lock_248 count at
  exact 7 manifolds: 6 two-generator plus 3-generator s754)
- scope: frame: exact presentation-level BD_5, 2T, and SL(2, F_25) parabolic representation variety over main's M81
  frozen census (3-generator split of Q0047); object: all 18 three-generator BD_5 C_4 manifolds in
  origin/main:data/census/census_le6_one_cusped.json; reach: class; hypotheses: rests strictly on origin/main
  (5b3f8ecfbd4f171a74219032903ae893b0d81587) data/census/census_le6_one_cusped.json (SHA-256
  217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d), exact verbatim 18-manifold subset in
  relays/a2_m81_frozen_census_refiles/a2_frozen_18_3gen_presentations.json (SHA-256 b97ed5906d82d589), exact integer
  F_25, BD_5, and 2T arithmetic in the Python standard library only, brute-force 15,600-element self-check of the
  conjugator solver, standalone --control exit-1 check, zero AST/JSON float literals, strictly 0 of 19
- identifications: none
- definitions: The 18 three-generator presentations and homology strings are taken verbatim from origin/main (5b3f8ecfb)
  data/census/census_le6_one_cusped.json (SHA-256 217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d).
  BD_5 (order 20) and 2T = SL(2, F_3) (order 24) surjections are enumerated exhaustively modulo conjugacy on generator
  0. Over F_25 = F_5[d]/(d^2 - 2), conjugating a full-2D parabolic representation into upper-triangular peripheral
  gauge M = s_m [[1, 1], [0, 1]], L = s_l [[1, tau], [0, 1]] (s_m, s_l in {+1, -1}, tau in F_25 \ F_5) fixes generator
  a up to the 672 orbits of SL(2, F_25) under conjugation by {[[1, v], [0, 1]] : v in F_25}; peripheral words then
  determine (b, c) exhaustively: for s573 (m = ba, l = bcAA), b = M a^{-1} and c = b^{-1} L a^2; for s754 (m = Caabb,
  l = BBAAAAA), b^2 = a^{-5} L^{-1} (all square roots in SL(2, F_25)) and c = a^2 b^2 M^{-1}; for s890 (m = B,
  l = AbCAcB), b = M^{-1} and c ranges over all SL(2, F_25) solutions of a^{-1} c = c (M a L M^{-1}). Every candidate
  is checked for exact relators = I_2, |<a, b, c>| > 240 (proving SL(2, F_25) surjectivity), non-trivial alpha_Z =
  (1_{s_m=-1}, 1_{s_l=-1}), alpha_Z != beta_j (full 248-lock), and mod-5 reflection tau -> -Frob(tau).
- imports: frozen census presentations on origin/main (5b3f8ecfbd4f171a74219032903ae893b0d81587)
  data/census/census_le6_one_cusped.json (SHA-256 217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d),
  verbatim 18-manifold subset stored in relays/a2_m81_frozen_census_refiles/a2_frozen_18_3gen_presentations.json
  (SHA-256 b97ed5906d82d589; standard library only at rerun time)
- premises on main: B993, Q0019, P-581, P-876
- decisive script: relays/a2_m81_frozen_census_refiles/a2_q0047_frozen_3gen_s754_closure.py, SHA-256 a1cbc94838ddf85c,
  depends on the standard library, run as python3
  relays/a2_m81_frozen_census_refiles/a2_q0047_frozen_3gen_s754_closure.py, output SHA-256 6f0638952397c700
- decisive lines: 1 line marked "DECISIVE:", SHA-256 6f0638952397c700
- failing control: python3 relays/a2_m81_frozen_census_refiles/a2_q0047_frozen_3gen_s754_closure.py --control
- second computation: none
- already on main?: origin/main (cce748b99) has B993, Q0019, and the frozen census (M81); Q0047 bundled this 3-gen
  closure with shape fields and ran prior to M81; this card cleanly isolates the 3-gen presentation-level closure over
  data/census/census_le6_one_cusped.json
- what would make it fail: any of the 18 manifolds lacking BD_5 C_4, counts deviating from (with2T=10, withH1Z=4,
  H1Z_2T=3), exhaustive SL(2, F_25) hits deviating from (s573=0, s754=4, s890=0), s754 failing kills_248 or mod-5
  reflection breaking on {2 +- d}, conjugator solver failing the 15,600-element brute-force check, any AST/JSON float
  literal, or the --control exit-1 check failing
