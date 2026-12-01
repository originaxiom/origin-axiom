# CLAIM CARD — Kempner 3-adic congruence tower law d_3..d_11 = [2, 2, 3, 7, 7, 7, 12, 14, 14] through mod 177147 = 3^11 with frozen 2350-node SLP and GF(3)-RREF layer certificates (B2007, B2014) (P-630, P-882) (0 of 19)

- card id: refiles Q0051
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 3a69f2e973d54478409193a865516ce14b996f32
- kind: theorem
- touches: P-630, P-882
- effect: conditions — P-630 and P-882 (refiles Statement 1 of Q0051 as a single-theorem card with frozen layer certificates per M36: proves
  for B2007 Open #1 and B2014 that every word in G_k acts on each sheet of the Klein-four Hensel section S_k ~= {1, 2} x (Z / 3^(k - 2) Z)^2
  by an integral power series obeying v_3(c_{r, s}) >= r + s - 1 for r + s >= 1, truncating exact action modulo 3^m (m = k - 2) at degree <=
  m where Kempner's falling-factorial null ideal adds +v_3(i!) + v_3(j!), commits the frozen 2350-operation Straight-Line-Program DAG and
  GF(3)-RREF pivot/row certificates c99_kempner_tower_frozen_certificates.json (SHA-256 8d5ed04ee6756f0c, covering all 24 G_2 Schreier coset
  representatives, 540 explicit poised-grid surface triples mod 3^11, and all 68 forward/inverse Hall RREF basis generators across k =
  3..11), verifies the lower bound directly both in O(|SLP|) Hensel-Kempner coordinates through k = 11 and as literal permutations in
  Sym(52488) on the full unquotiented orbit O_729 (confirming exact fiber GF(3) ranks [2, 2, 3, 7] for k = 3..6 with zero Hensel or V_4
  chart), and proves the matching upper bound by sifting all 96 Reidemeister-Schreier words, all 272 G_k-conjugates, all 68 cubes, and all
  2278 unordered basis-pair commutators with 0 unsifted residuals, establishing d_3..d_11 = [2, 2, 3, 7, 7, 7, 12, 14, 14], injective cubing
  ranks [2, 2, 3, 7, 7, 7, 12, 14], L_4 pure mod-9 translation structure, and |G_11| = 24 * 3^68 = 6675081346648644270174858629562264,
  refuting both the k = 8 naive-minus-wake prediction 8 and constant-rank 3-adic Lie saturation)
- scope: frame: no frame (3-adic Vieta congruence permutation tower G_k = <L, R> <= Sym(O_{3^k}) through mod 177147 = 3^11); object:
  elementary abelian step kernels L_k = ker(G_k -> G_{k - 1}) ~= F_3^(d_k) (k = 3..11), cubing maps x -> x^3 : L_k -> L_{k + 1}, and frozen
  2350-node SLP / Kempner GF(3)-RREF certificate bundle; reach: class; hypotheses: exact integer, bivariate Hensel-Kempner polynomial, and
  Sym(52488) permutation verification in stdlib and numpy (0 AST float/complex literals, 0 JSON floats, zero Standard-Model nouns, strictly
  0 of 19)
- identifications: none
- definitions: On O_{3^k} = <L, R> . (3, 3, 3) mod 3^k (a_i = x_i / 3 mod 3^(k - 1) satisfying a_1^2 + a_2^2 + a_3^2 == 3 a_1 a_2 a_3 mod
  3^(k - 1)), G_k = <L, R> <= Sym(O_{3^k}) (G_2 ~= S_4 of order 24), K_k = ker(G_k -> G_2), and L_k = ker(G_k -> G_{k - 1}) ~= F_3^(d_k) for
  k >= 3. Modulo V_4 = {(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)} (which acts freely on O_9, so every word fixing O_9 carries
  trivial V_4 sign), S_k = {a in O_{3^k} / V_4 : a_1 == 1, a_2 == 1 mod 3} ~= {1, 2} x (Z / 3^m Z)^2 (m = k - 2) via a = (1 + 3 t_1, 1 + 3
  t_2, eps + 3 Phi_eps(t_1, t_2)). Expanding each sheet component in falling factorials t_1^{\underline{i}} t_2^{\underline{j}} via Stirling
  numbers S(r, i) yields Kempner canonical residues mod 3^max(0, m - v_3(i!) - v_3(j!)), which vanish iff the polynomial vanishes on all of
  (Z / 3^m Z)^2. Frozen certificate c99_kempner_tower_frozen_certificates.json (8d18f8bf0, SHA-256 8d5ed04ee6756f0c) stores atoms ["id",
  "L", "R", "Li", "Ri"], 2350 DAG pairs [left, right], 24 G_2 coset pairs, 540 poised-grid triples mod 3^11, and for k = 3..11 the exact
  fwd_nodes, inv_nodes, kempner_pivots, and kempner_rref_rows. Custody disclosure: EXPECTATIONS_C99.md (2318157cb) stands unedited and forward-remediates unpushed AGY-C95 (04833ce95..0993ac948, kept unrewritten in git history, verifying all 68 frozen generator cubes across k = 3..11 and pairwise distinctness + sheet-polynomial consistency of all 540 poised-grid triples). The 2
  decisive lines report E1 (cert_sha, slp_ops 2350, o729_ranks [2, 2, 3, 7], rref_ok) and E2 (dims, cubing, log3K11 68, G11, comms 2278,
  unsifted 0).
- imports: none
- premises on main: B2006, B2007, B2009, B2014, P-630, P-882
- decisive script: relays/agy_2026-11-30_c99/c99_kempner_3adic_tower_producer.py,
  SHA-256 03ae75595ce15dac, depends on the standard library and numpy, run as
  python3 relays/agy_2026-11-30_c99/c99_kempner_3adic_tower_producer.py,
  output SHA-256 a41472c428380d0c
- decisive lines: 2 lines marked "DECISIVE:", SHA-256 84fa364da8c94b34
- failing control: python3 relays/agy_2026-11-30_c99/c99_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-11-30_c99/c99_countercheck.py
  (SHA-256 c135780bf0cbf078, stdout SHA-256 12c14dbacc51ee8a, JSON output SHA-256 1ad9b308a51a841e, zero shared
  imports, evaluating the producer's frozen 2350-node SLP bottom-up on the disjoint Klein-four chart S'_11 = {a_2 == 1, a_3 == 1 mod 3}
  solving a_1 = delta + 3 Psi_delta(t_2, t_3) with base-3 digit-sum Legendre valuations and direct integer poised-grid evaluation {(b_2, b_3)
  : v_3(b_2!) + v_3(b_3!) < k - 2} using zero Stirling numbers, plus independent full 2278-commutator Hall polycyclic discovery on S'_11,
  confirming [2, 2, 3, 7, 7, 7, 12, 14, 14], cubing ranks [2, 2, 3, 7, 7, 7, 12, 14], and |G_11| = 24 * 3^68 with 0 discrepancies and 3/3
  RPF gates passed)
- already on main?: git grep sweep for "8d5ed04ee6756f0c|6675081346648644270174858629562264" on origin/main (cce748b99) returns 0 hits:
  splits and refiles Statement 1 of returned Q0051 per M36 with frozen SLP + Kempner GF(3)-RREF certificates for every layer k = 3..11 (and
  direct Sym(52488) permutation verification on O_729), closing B2007 Open #1 and B2014's unchecked k >= 8 ranks and adding k = 10, 11 =
  [14, 14]
- what would make it fail: any frozen SLP generator failing triviality mod 3^(k - 1), exponent 3 mod 3^k, or exact Kempner RREF row match,
  any of the 96 Schreier words, 272 conjugates, 68 cubes, or 2278 commutators failing to sift to the identity (unsifted > 0), O_729 direct
  permutation ranks != [2, 2, 3, 7], or dims != [2, 2, 3, 7, 7, 7, 12, 14, 14]; standalone c99_control.py verifies 0-jet origin evaluation
  collapses L_6 rank from 7 to 4 and linearized Vieta collapses mod-27 orbit to 8, exiting 1
