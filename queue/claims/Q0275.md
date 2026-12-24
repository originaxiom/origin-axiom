# CLAIM CARD — Kempner 3-adic congruence tower law d_3..d_9 = [2, 2, 3, 7, 7, 7, 12] through mod 19683 = 3^9 with fast inline group-SLP and sparse GF(3)-RREF layer certificate stated on the card (B2007, B2014) (P-630, P-882) (0 of 19)

- card id: refiles Q0186
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 5e540cb5736589f9fef9d2bad30c5fc1c22e6830
- kind: theorem
- touches: P-630, P-882
- effect: conditions — P-630 and P-882 (refiles Q0186 per M51 scoped cleanly to k = 3..9 so independent verification completes well
  within 1800 seconds while still closing B2007 Open #1, refuting the naive-minus-wake k = 8 prediction 8, and establishing the k = 9
  dimension jump 7 -> 12 that refutes constant-rank 3-adic Lie saturation: proves that every word in G_k acts on each sheet of the
  Klein-four Hensel section S_k ~= {1, 2} x (Z / 3^(k - 2) Z)^2 by an integral power series obeying v_3(c_{r, s}) >= r + s - 1 for
  r + s >= 1, truncating exact action modulo 3^m (m = k - 2) at degree <= m where Kempner's falling-factorial null ideal adds
  +v_3(i!) + v_3(j!), states verbatim on the card the 24 G_2 Schreier coset words, 40 Hall basis recipes, 63 intra-layer Gauss-Jordan
  RREF steps, and all 40 sparse GF(3)-RREF layer vectors (2461 non-space ASCII bytes, canonical SHA-256 c0a5b8b05c44cab7), replays
  the inline certificate both in degree-<= 7 Hensel-Kempner coordinates through k = 9 (456 group compositions) and as literal
  permutations in Sym(52488) on the full unquotiented orbit O_729 (confirming exact fiber GF(3) ranks [2, 2, 3, 7] for k = 3..6 and
  exact identity action on O_729 for all 26 generators in k = 7..9 with zero Hensel or V_4 chart), and proves the matching upper
  bound by sifting all 96 Reidemeister-Schreier words, all 160 G_k-conjugates, all 40 cubes, and all 780 unordered basis-pair
  commutators to the identity with 0 unsifted residuals, establishing d_3..d_9 = [2, 2, 3, 7, 7, 7, 12], injective cubing ranks
  [2, 2, 3, 7, 7, 7], L_4 pure mod-9 translation structure, and |G_9| = 24 * 3^40 = 291783971017366291224)
- scope: frame: no frame (3-adic Vieta congruence permutation tower G_k = <L, R> <= Sym(O_{3^k}) through mod 19683 = 3^9); object:
  elementary abelian step kernels L_k = ker(G_k -> G_{k - 1}) ~= F_3^(d_k) (k = 3..9), cubing maps x -> x^3 : L_k -> L_{k + 1}, and
  card-embedded 456-composition group-SLP / Kempner GF(3)-RREF certificate; reach: class; hypotheses: exact integer, bivariate
  Hensel-Kempner polynomial, and Sym(52488) permutation verification in stdlib and numpy with zero external files read (0 AST
  float/complex literals, 0 JSON floats, zero Standard-Model nouns, strictly 0 of 19)
- identifications: none
- definitions: On O_{3^k} = <L, R> . (3, 3, 3) mod 3^k under L(x, y, z) = (x, z, x z - y) mod 3^k, R(x, y, z) = (z, y, y z - x) mod
  3^k, l = L^(-1)(x, y, z) = (x, x y - z, y) mod 3^k, and r = R^(-1)(x, y, z) = (x y - z, y, x) mod 3^k, put a_i = x_i / 3 mod
  3^(k - 1) (so a_1^2 + a_2^2 + a_3^2 == 3 a_1 a_2 a_3 mod 3^(k - 1)), G_k = <L, R> <= Sym(O_{3^k}) (G_2 ~= S_4 of order 24 on the
  8-point orbit O_9), K_k = ker(G_k -> G_2), and L_k = ker(G_k -> G_{k - 1}) ~= F_3^(d_k) for k >= 3. Modulo V_4 = {(1, 1, 1),
  (1, -1, -1), (-1, 1, -1), (-1, -1, 1)} (which commutes with L, R and acts freely on O_9, so every g in K_k carries trivial V_4 sign
  and lifts uniquely to O_{3^k}), S_k = {a in O_{3^k} / V_4 : a_1 == 1, a_2 == 1 mod 3} ~= {1, 2} x (Z / 3^m Z)^2 (m = k - 2) via
  a = (1 + 3 t_1, 1 + 3 t_2, A_eps(t_1, t_2)), where A_eps in (Z / 3^(k - 1) Z)[t_1, t_2]_{<= m} solves A_eps^2 - 3 a_1 a_2 A_eps +
  a_1^2 + a_2^2 == 0 mod 3^(k - 1) with A_eps(0, 0) == eps mod 3 (eps in {1, 2}). When w in {L, R, l, r} sends (a_1, a_2, A_eps) to
  (a'_1, a'_2, a'_3), choose (s_1, s_2) in {+1, -1}^2 with s_1 a'_1(0, 0) == 1 mod 3 and s_2 a'_2(0, 0) == 1 mod 3, set s_3 = s_1 s_2,
  target sheet eps' = (s_3 a'_3(0, 0)) mod 3 in {1, 2}, and degree-<= m series F_{w, 1, eps} = ((s_1 a'_1 - 1) / 3) mod 3^m,
  F_{w, 2, eps} = ((s_2 a'_2 - 1) / 3) mod 3^m; composition (g_2 o g_1)(eps, t_1, t_2) = g_2(g_1(eps, t_1, t_2)) truncates at total
  degree <= m. For g in L_k (m = k - 2), expanding the four shifts (F_{g, 1, 1} - t_1, F_{g, 2, 1} - t_2, F_{g, 1, 2} - t_1,
  F_{g, 2, 2} - t_2) in falling factorials t_1^{\underline{i}} t_2^{\underline{j}} via t^r = sum_{i=0}^r S(r, i) t^{\underline{i}}
  (S(0, 0) = 1, S(r, i) = S(r - 1, i - 1) + i S(r - 1, i)) in component order (1,1), (2,1), (1,2), (2,2) and pair order d = 0..m,
  i = 0..d, j = d - i with e = m - v_3(i!) - v_3(j!) > 0 gives Kempner residues 3^(e - 1) v mod 3^e with v in {0, 1, 2}, forming the
  exact F_3-coordinate vector of g. Inline certificate grammar (the block below between its start and end tags, whose 2461 non-space
  ASCII bytes from COSETS= through the closing bracket of k9[...] have UTF-8 SHA-256 prefix c0a5b8b05c44cab7): COSETS lists u_0..u_23
  (e = id; words in {L, R, l, r} composed right-to-left, e.g. RL = R o L; for c in 0..23 and w in {L, R, l, r}, w(c) is the unique
  c' in 0..23 with u_{c'} == w o u_c on O_9); GENS defines g_0..g_39 sequentially (tracking inverses via (a o b)^(-1) = b^(-1) o a^(-1)),
  where g<m>=[n]<seed>[:<steps>] sets cur from <seed> (u<c><w> = u_{w(c)}^(-1) o w o u_c; cb<i> = g_i^3; cj<w><i> = w o g_i o w^(-1);
  cm<i>_<j> = g_i o g_j o g_i^(-1) o g_j^(-1)), left-multiplies each comma-separated step in order (p<r>: cur <- g_r o cur; m<r>:
  cur <- g_r^(-1) o cur), and if prefix n is present inverts cur <- cur^(-1); RREF applies 63 sequential updates (g<a>p<b>: g_a <-
  g_b o g_a; g<a>m<b>: g_a <- g_b^(-1) o g_a); LAYERS lists k<level>[g<id>@<col>v<val>+..., ...] (all unlisted coordinates 0).
  BEGIN_SLP COSETS=e,L,R,l,r,LL,RL,rL,LR,RR,lR,Rl,rl,Lr,lr,RLL,rLL,LRL,RRL,lRL,LrL,lrL,LRR,RRLL | GENS=g0=nu3l; g1=nu4r; g2=u7r:p0,m1; g3=nu12l:p0,m1,p2; g4=u12r:p0,p2; g5=u14l:p1,m2,p3,p4; g6=u14r:p2,p5; g7=nu15L:m1,p2,p3,m5,p6; g8=u16l:m0,p1,p5,m6,m7; g9=u16r:p1,p2,p3,p4,m7; g10=nu17R:m2,m5,p6; g11=nu22L:m2,m3,p5,m6,m7,p10; g12=nu23L:m1,m2,m7,p9,m8; g13=cb0; g14=ncjR0:p0,m1,p9; g15=cb1; g16=ncm1_0:p2,p3,m4,p5,m6,p7,m9,m8,p14; g17=ncb2:m5,m6,m7,m9,p8,m14; g18=cjL2:p2,m3,m4,p5,m10,m11; g19=ncjl2:p2,p3,p4,m5,p6,m9,p8,m10,m18; g20=cjr2:p2,m3,p6,p14,m11,m18;
  g21=ncm2_0:m3,p4,m5,m6,m8,m12,m14,m11,p20; g22=cm2_1:p3,p4,m7,p9,p8,m12,m16,p17,p11,m18,m20,m21; g23=ncb3:m4,p5,m6,p8,m12,m14,m16,p17,p10,m11,p18,p20,m21,m22; g24=cjL3:p3,p4,m6,p9,m8,p12,p16,p17,p10,m11,p20,p19; g25=ncjR3:p3,m4,p5,m9,m8,p12,m16,p17,p11,p20,p21,p23,m19,p24; g26=cjl3:p3,p5,m7,p9,m8,p14,p16,m17,m11,m20,m21,p23,m19,p24,p25; g27=ncjr3:p3,m6,p7,m9,p8,m12,m14,m10,p20; g28=ncm3_0:m6,p7,m9,p8,p12,m17,m10,m11,p18,p20,p22,p19,p24,p25,m27; g29=ncm3_1:p4,m5,m6,p7,m8,m14,p16,p17,m11,p18,m20,m21,p23,p24,m26; g30=ncm3_2:m10,p11,p18,m19,p25;
  g31=ncb4:m8,p12,p14,m16,p17,p11,p18,p20,p21,p19,p24,m27,m28; g32=ncjL4:m4,m7,m9,m8,m12,m14,p16,m17,m10,p20,m21,m19,p25,m28,m29,m30; g33=cb13; g34=cb15:m3,p33,p9; g35=cb33:m6,p9; g36=cb34; g37=cb35; g38=cb36:m21,m23,p19,m24,m25,m26,m29,m30,p31; g39=ncb37:m21,p19,p24,p25,p26,p27,m28,m29,m30,p31,m32 | RREF=g3m33, g2m33, g4m35, g5p35, g34m35, g7p35, g9p35, g4p9, g6m9, g7p9, g5m7, g4p34, g5p34, g4m5, g16p37, g8m37, g36m37, g14m37, g12p37, g17p37, g8p17, g12p17, g8m12, g8m14, g8p36, g10p21, g11p21, g18m21, g11p22, g10p18, g11p18, g10m20, g11p23, g25p39, g19m39, g29m39, g26p39,
  g32m39, g27m39, g30m39, g28p39, g19m31, g29p31, g26p31, g28m31, g19m28, g24p28, g26m28, g27m28, g25p30, g19p30, g24m30, g26m30, g27p30, g19p27, g26p27, g19p32, g26p32, g25m26, g19p26, g24m26, g24p38, g19p29 | LAYERS=k3[g1@0v1+6v2,g0@3v1+9v2]; k4[g15@0v1+12v2,g13@6v1+18v2]; k5[g3@0v1+20v2,g2@1v1+2v2+11v1+12v2+20v2+21v1+22v2+30v1+31v1+32v2,g33@10v1+30v2]; k6[g4@0v1,g5@1v1+17v1+32v2+46v1+47v1,g34@2v1+16v2+17v2+32v2+46v1+47v1,g6@15v1,g7@30v1,g9@31v1+32v2+46v1+47v2,g35@45v1];
  k7[g16@0v1,g8@1v1+23v1+44v2+64v1+65v1,g36@2v1+22v2+23v2+44v2+64v1+65v1,g14@21v1,g12@42v1,g17@43v1+44v2+64v1+65v2,g37@63v1]; k8[g10@0v1,g11@1v1+30v1+58v2+85v1+86v1,g23@2v1+29v2+30v2+58v2+85v1+86v1,g20@28v1,g18@56v1,g22@57v1+58v2+85v1+86v2,g21@84v1]; k9[g25@0v1,g19@1v1,g29@2v1+37v2,g24@4v1+37v1+39v1+76v2+109v2+111v2,g38@5v1+37v1+40v1+77v2+109v2+112v2,g26@36v1,g32@38v1,g27@72v1,g30@73v1,g28@74v1+109v2,g31@108v1,g39@110v1] END_SLP.
  M51 timeout-scope disclosure: refiles Q0186 (AGY-C110, which timed out > 1800s on V2 at k = 10, 11) scoped to k = 3..9 so the
  producer runs in ~10s and a full clean-room countercheck from scratch runs in ~40s (both > 25x under the 1800s cap). The 2 decisive
  lines report E1 (cert_sha c0a5b8b05c44cab7, slp_ops 456, o729_ranks [2, 2, 3, 7], ker_g6 26, rref_ok) and E2 (dims, cubing,
  log3K9 40, G9, comms 780, unsifted 0).
- imports: none
- premises on main: B2006, B2007, B2009, B2014, P-630, P-882
- decisive script: relays/agy_2026-12-24_c119/c119_kempner_k9_inline_slp_producer.py,
  SHA-256 dce05d314b37f14a, depends on the standard library and numpy, run as
  python3 relays/agy_2026-12-24_c119/c119_kempner_k9_inline_slp_producer.py,
  output SHA-256 4604a5d28ba68d69
- decisive lines: 2 lines marked "DECISIVE:", SHA-256 4604a5d28ba68d69
- failing control: python3 relays/agy_2026-12-24_c119/c119_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-12-24_c119/c119_countercheck.py
  (SHA-256 1083c4852f113807, stdout SHA-256 41fc9e8521e4cf39, JSON output SHA-256 a6122906ee224a66, zero shared
  imports and zero external certificate files, replaying the card's inline COSETS + GENS + RREF certificate on the disjoint Klein-four
  chart S'_9 = {a_2 == 1, a_3 == 1 mod 3} solving a_1 = delta + 3 Psi_delta(t_2, t_3) with base-3 digit-sum Legendre valuations and
  direct integer poised-grid evaluation {(b_2, b_3) : v_3(b_2!) + v_3(b_3!) < k - 2} using zero Stirling numbers, plus independent
  full 780-commutator Hall polycyclic discovery from scratch on S'_9, confirming [2, 2, 3, 7, 7, 7, 12], cubing ranks
  [2, 2, 3, 7, 7, 7], and |G_9| = 24 * 3^40 with 0 discrepancies and 3/3 RPF gates passed)
- already on main?: git grep sweep for "c0a5b8b05c44cab7|291783971017366291224" on origin/main (c44f33ee8) returns 0 hits:
  refiles Q0186 per M51 scoped cleanly to k = 3..9 so independent verification finishes well within 1800 seconds, closing B2007
  Open #1 and B2014's unchecked k = 8, 9 ranks (d_8 = 7 refuting prediction 8; d_9 = 12 refuting constant-rank saturation)
- what would make it fail: any inline SLP generator failing g * g^(-1) = id, triviality mod 3^(k - 1), exponent 3 mod 3^k, or exact
  coordinate match with LAYERS, any of the 96 Schreier words, 160 conjugates, 40 cubes, or 780 commutators failing to sift to the
  identity (unsifted > 0), O_729 direct permutation ranks != [2, 2, 3, 7] or higher-layer ker(G_9 -> G_6) count != 26, or dims !=
  [2, 2, 3, 7, 7, 7, 12]; standalone c119_control.py verifies 0-jet origin truncation collapses L_6 rank from 7 to 4,
  linearized Vieta collapses mod-27 orbit from 72 to 8, and dropping g39 leaves unsifted = 1 on g37^3, exiting 1
