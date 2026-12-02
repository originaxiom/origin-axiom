# CLAIM CARD — Kempner 3-adic congruence tower law d_3..d_11 = [2, 2, 3, 7, 7, 7, 12, 14, 14] through mod 177147 = 3^11 with inline group-SLP and sparse GF(3)-RREF layer certificate stated on the card (B2007, B2014) (P-630, P-882) (0 of 19)

- card id: refiles Q0155
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, fa29417d9e1e4ba8305547a806c8824c49883827
- kind: theorem
- touches: P-630, P-882
- effect: conditions — P-630 and P-882 (refiles Q0155 per M40 by stating the complete 1214-composition group-SLP and all 68 sparse
  GF(3)-RREF layer vectors directly on the card with zero external branch data files read under K2: proves for B2007 Open #1 and B2014
  that every word in G_k acts on each sheet of the Klein-four Hensel section S_k ~= {1, 2} x (Z / 3^(k - 2) Z)^2 by an integral power
  series obeying v_3(c_{r, s}) >= r + s - 1 for r + s >= 1, truncating exact action modulo 3^m (m = k - 2) at degree <= m where
  Kempner's falling-factorial null ideal adds +v_3(i!) + v_3(j!), states verbatim on the card the 24 G_2 Schreier coset words, 68 Hall
  basis recipes, 154 intra-layer Gauss-Jordan RREF steps, and all 68 sparse GF(3)-RREF layer vectors (canonical SHA-256
  77f5dc85b6d8199f), replays the inline certificate both in Hensel-Kempner coordinates through k = 11 and as literal permutations in
  Sym(52488) on the full unquotiented orbit O_729 (confirming exact fiber GF(3) ranks [2, 2, 3, 7] for k = 3..6 and exact identity
  action on O_729 for all 54 generators in k = 7..11 with zero Hensel or V_4 chart), and proves the matching upper bound by sifting all
  96 Reidemeister-Schreier words, all 272 G_k-conjugates, all 68 cubes, and all 2278 unordered basis-pair commutators to the identity
  with 0 unsifted residuals, establishing d_3..d_11 = [2, 2, 3, 7, 7, 7, 12, 14, 14], injective cubing ranks [2, 2, 3, 7, 7, 7, 12, 14],
  L_4 pure mod-9 translation structure, and |G_11| = 24 * 3^68 = 6675081346648644270174858629562264, refuting both the k = 8
  naive-minus-wake prediction 8 and constant-rank 3-adic Lie saturation)
- scope: frame: no frame (3-adic Vieta congruence permutation tower G_k = <L, R> <= Sym(O_{3^k}) through mod 177147 = 3^11); object:
  elementary abelian step kernels L_k = ker(G_k -> G_{k - 1}) ~= F_3^(d_k) (k = 3..11), cubing maps x -> x^3 : L_k -> L_{k + 1}, and
  card-embedded 1214-composition group-SLP / Kempner GF(3)-RREF certificate; reach: class; hypotheses: exact integer, bivariate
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
  exact F_3-coordinate vector of g. Inline certificate grammar (the block below between its start and end tags, whose 6155 non-space
  ASCII bytes from COSETS= through the closing bracket of k11[...] have UTF-8 SHA-256 prefix 77f5dc85b6d8199f): COSETS lists u_0..u_23 (e = id; words in {L, R, l, r} composed right-to-left,
  e.g. RL = R o L; for c in 0..23 and w in {L, R, l, r}, w(c) is the unique c' in 0..23 with u_{c'} == w o u_c on O_9); GENS defines
  g_0..g_67 sequentially (tracking inverses via (a o b)^(-1) = b^(-1) o a^(-1)), where g<m>=[n]<seed>[:<steps>] sets cur from <seed>
  (u<c><w> = u_{w(c)}^(-1) o w o u_c; cb<i> = g_i^3; cj<w><i> = w o g_i o w^(-1); cm<i>_<j> = g_i o g_j o g_i^(-1) o g_j^(-1)),
  left-multiplies each comma-separated step in order (p<r>: cur <- g_r o cur; m<r>: cur <- g_r^(-1) o cur), and if prefix n is present
  inverts cur <- cur^(-1); RREF applies 154 sequential updates (g<a>p<b>: g_a <- g_b o g_a; g<a>m<b>: g_a <- g_b^(-1) o g_a); LAYERS
  lists k<level>[g<id>@<col>v<val>+..., ...] (all unlisted coordinates 0).
  BEGIN_SLP COSETS=e,L,R,l,r,LL,RL,rL,LR,RR,lR,Rl,rl,Lr,lr,RLL,rLL,LRL,RRL,lRL,LrL,lrL,LRR,RRLL | GENS=g0=nu3l; g1=nu4r; g2=u7r:p0,m1; g3=nu12l:p0,m1,p2; g4=u12r:p0,p2; g5=u14l:p1,m2,p3,p4; g6=u14r:p2,p5; g7=nu15L:m1,p2,p3,m5,p6; g8=u16l:m0,p1,p5,m6,m7; g9=u16r:p1,p2,p3,p4,m7; g10=nu17R:m2,m5,p6; g11=nu22L:m2,m3,p5,m6,m7,p10; g12=nu23L:m1,m2,m7,p9,m8; g13=cb0; g14=ncjR0:p0,m1,p9; g15=cb1; g16=ncm1_0:p2,p3,m4,p5,m6,p7,m9,m8,p14; g17=ncb2:m5,m6,m7,m9,p8,m14; g18=cjL2:p2,m3,m4,p5,m10,m11; g19=ncjl2:p2,p3,p4,m5,p6,m9,p8,m10,m18; g20=cjr2:p2,m3,p6,p14,m11,m18;
  g21=ncm2_0:m3,p4,m5,m6,m8,m12,m14,m11,p20; g22=cm2_1:p3,p4,m7,p9,p8,m12,m16,p17,p11,m18,m20,m21; g23=ncb3:m4,p5,m6,p8,m12,m14,m16,p17,p10,m11,p18,p20,m21,m22; g24=cjL3:p3,p4,m6,p9,m8,p12,p16,p17,p10,m11,p20,p19; g25=ncjR3:p3,m4,p5,m9,m8,p12,m16,p17,p11,p20,p21,p23,m19,p24; g26=cjl3:p3,p5,m7,p9,m8,p14,p16,m17,m11,m20,m21,p23,m19,p24,p25; g27=ncjr3:p3,m6,p7,m9,p8,m12,m14,m10,p20; g28=ncm3_0:m6,p7,m9,p8,p12,m17,m10,m11,p18,p20,p22,p19,p24,p25,m27; g29=ncm3_1:p4,m5,m6,p7,m8,m14,p16,p17,m11,p18,m20,m21,p23,p24,m26; g30=ncm3_2:m10,p11,p18,m19,p25;
  g31=ncb4:m8,p12,p14,m16,p17,p11,p18,p20,p21,p19,p24,m27,m28; g32=ncjL4:m4,m7,m9,m8,m12,m14,p16,m17,m10,p20,m21,m19,p25,m28,m29,m30; g33=cjR4:m4,p7,p9,m8,p10,m11,p18,p19,p31; g34=ncjl4:m5,p6,p7,p9,p12,p16,p17,m10,m11,m18,p20,p19,m24,p27,m31; g35=ncjr4:p4,p5,m6,m7,m9,m12,m16,m17,m18,m20,m21,p19,m24,m26,p27,m29,p30,m31,p32,p33,m34; g36=cm4_0:m4,p5,m6,p7,p9,m8,p12,p14,p16,p17,p18,m21,p25,p26,m29,p30,m31,m32,p33,p34,p35; g37=cm4_1:p4,m5,p6,m7,m9,p8,p12,p16,p17,p10,m20,m21,m25,m26,m29,p32,m36; g38=ncm4_2:p10,p19,p26,m27,p30,p32,p33,m34,m35,p36,p37;
  g39=cm4_3:p19,p25,m26,p27,p28,m30,m31,m32,m35,p36,p37,p38; g40=cb5:m8,p14,m17,p11,p18,m25,m26,p27,m28,m30,p31,m32,p33,p34,m36,p37,m38,p39; g41=cjL5:m4,p5,m7,m9,m14,p16,p10,p18,p20,m21,m23,p19,p24,p25,p27,p28,m29,p32,p34,m37,p38,m40; g42=cjR5:p6,p8,p12,m14,p17,p10,m11,p18,p20,m21,p23,m19,m24,m25,m26,m27,p32,m33,m34,m37; g43=cjl5:m4,p5,p8,p12,p14,m16,p17,m10,p20,p23,p19,p24,p26,p27,p31,m32,m33,p34,m35,p37,m38,p39,m40,p41,p42; g44=ncjr5:p6,m7,m9,m8,m10,m11,p18,p20,m23,m19,m25,m26,p27,p28,p32,m33,m34,m35,m36,m37,p38,p41,m42;
  g45=cm5_0:m4,p5,m6,m7,m9,p11,p18,m21,m23,m24,p25,p26,m27,m28,p29,m30,p31,m34,m36,m37,p39,m40,p41; g46=ncm5_1:p4,m5,p6,p7,p9,m8,p16,m10,p11,m18,m20,p23,p19,m25,m26,m28,m29,p30,p31,p32,m33,m34,m35,m36,p37,m39,m41,p42,p43,p44,m45; g47=cm5_2:m10,m19,p26,p27,m28,m30,p32,p35,p36,p38,p39,p40,p41,m42,p43; g48=ncm5_3:m25,m26,p27,m28,m30,p31,m32,p36,m37,p38,m39,p42,m43,p44,p45,m46,m47; g49=ncm5_4:p25,m27,p28,p31,m33,p34,p35,p37,p39,m40,m42,p44,p46,p47; g50=ncb6:m14,m17,p10,m11,p27,m31,p32,p33,p35,m36,m37,m38,p39,p42,m43,m44,p47,p48,m49;
  g51=ncjL6:p4,p6,m8,p12,p17,p10,p18,m20,m23,p19,m24,m25,p26,p27,m28,m29,m32,p33,m34,p35,m36,p37,p38,p40,m42,m43,p44,p45,p47,m48,m50; g52=cjR6:m4,m5,m6,m7,m9,p16,p17,p10,m18,m20,p23,p19,m25,p26,p27,m28,p29,m30,p31,m32,m33,p34,m37,m38,m39,p40,m42,p43,p44,m45,m46,p47,m48,p50,m51; g53=cjl6:p5,m7,m9,m8,p12,p14,m16,p17,p11,p18,m20,p23,m24,p25,p26,p27,m28,m29,p30,m33,m35,p36,m37,m39,m40,p41,p42,m43,p44,m45,p46,m47,m49,m50,m51,p52; g54=ncjr6:p5,p8,m10,m11,m18,p21,m23,p19,p24,p26,p28,m29,m30,m31,p33,m34,m36,p39,p40,p42,m43,p44,p45,p46,m47,p49,p53;
  g55=ncm6_0:p7,p9,p8,p16,p11,m18,m23,m25,p26,p28,m29,m30,m31,m32,p33,m34,m35,m37,m38,m40,p41,p43,m44,m46,p47,p48,m54; g56=cm6_1:m7,m9,p8,m12,m16,m17,p10,p11,p20,p21,p23,m27,m28,m29,m32,p34,m36,p37,m38,p41,p44,p45,m47,m48,p49,m51,m53,p54; g57=ncm6_3:m19,p25,p28,m31,m33,m34,m35,p36,p37,p38,m39,p40,m45,p46,m47,p48,m49,p50,p51,m54; g58=cb13; g59=cb15:m3,p58,p9; g60=ncm15_13:p8,m12,m14,p17,m11,m20,p21,p22,m19,m24,p25,m26,m27,m28,p29,p31,m32,m34,m35,p36,p38,p40,p42,m43; g61=cb58:m6,p9; g62=cb59;
  g63=cjL59:p59,m61,m8,m12,m14,m16,p17,p10,m11,m18,m20,m21,m22,m19,p24,p28,m29,p30,p31,p32,m35,p36,p37,p38,m39,m40,p41,p42,m45,m46,p49,p50,m51,p53,p54,p56,m57; g64=cb61; g65=cb62:m21,m23,p19,m24,m25,m26,m29,m30,p31; g66=ncb64:m21,p19,p24,p25,p26,p27,m28,m29,m30,p31,m32; g67=cb65 | RREF=g3m58, g2m58, g4m61, g5p61, g59m61, g7p61, g9p61, g4p9, g6m9, g7p9, g5m7, g4p59, g5p59, g4m5, g16p64, g8m64, g62m64, g14m64, g12p64, g17p64, g8p17, g12p17, g8m12, g8m14, g8p62, g10p21, g11p21, g18m21, g11p22, g10p18, g11p18, g10m20, g11p23, g25p66, g19m66, g29m66, g26p66,
  g32m66, g27m66, g30m66, g28p66, g19m31, g29p31, g26p31, g28m31, g19m28, g24p28, g26m28, g27m28, g25p30, g19p30, g24m30, g26m30, g27p30, g19p27, g26p27, g19p32, g26p32, g25m26, g19p26, g24m26, g24p65, g19p29, g34m44, g35m44, g36m44, g37p44, g33p44, g39p44, g41m44, g43p44, g35m43, g38p43, g33p43, g39p43, g40p43, g42m43, g41p43, g36m60, g38p60, g39m41, g40p41, g34p42, g35p42, g34m40, g35p40, g36m40, g38m40, g34m39, g38m39, g33m39, g35m67, g37p67, g38p67, g36p38, g35p37, g36m37, g34p36, g35p36, g34p35, g47m56, g48p56, g49p56, g50m56, g52p56, g54m56, g45m57,
  g47p57, g48m57, g50m57, g51m57, g52m57, g55p57, g54p57, g45m63, g46p63, g49p63, g45m54, g47m54, g49m54, g50m54, g51p54, g53m54, g47p53, g46m53, g48m53, g49m53, g51m53, g52m53, g45p55, g47m55, g46p55, g49p55, g50m55, g51m55, g52p55, g47p52, g46p52, g48p52, g49p52, g50p52, g51p52, g47p51, g48m51, g49p51, g50m51, g45p50, g47m50, g46m50, g48m50, g49m50, g45p49, g46m49, g45m47 | LAYERS=k3[g1@0v1+6v2,g0@3v1+9v2]; k4[g15@0v1+12v2,g13@6v1+18v2]; k5[g3@0v1+20v2,g2@1v1+2v2+11v1+12v2+20v2+21v1+22v2+30v1+31v1+32v2,g58@10v1+30v2];
  k6[g4@0v1,g5@1v1+17v1+32v2+46v1+47v1,g59@2v1+16v2+17v2+32v2+46v1+47v1,g6@15v1,g7@30v1,g9@31v1+32v2+46v1+47v2,g61@45v1]; k7[g16@0v1,g8@1v1+23v1+44v2+64v1+65v1,g62@2v1+22v2+23v2+44v2+64v1+65v1,g14@21v1,g12@42v1,g17@43v1+44v2+64v1+65v2,g64@63v1]; k8[g10@0v1,g11@1v1+30v1+58v2+85v1+86v1,g23@2v1+29v2+30v2+58v2+85v1+86v1,g20@28v1,g18@56v1,g22@57v1+58v2+85v1+86v2,g21@84v1]; k9[g25@0v1,g19@1v1,g29@2v1+37v2,g24@4v1+37v1+39v1+76v2+109v2+111v2,g65@5v1+37v1+40v1+77v2+109v2+112v2,g26@36v1,g32@38v1,g27@72v1,g30@73v1,g28@74v1+109v2,g31@108v1,g66@110v1];
  k10[g34@0v1,g35@1v1,g36@2v1+46v2,g37@3v1+50v1+93v2+140v2,g38@4v1+46v1+48v1+95v2+136v2+139v2,g67@5v1+46v1+49v1+95v2+136v2+139v2,g33@45v1,g39@47v1,g40@90v1,g42@91v1,g41@92v1+136v2,g60@94v1+95v2+138v1+139v2,g43@135v1,g44@137v1]; k11[g45@0v1,g47@1v1,g46@2v1+56v2,g48@3v1+60v1+113v2+170v2,g49@4v1+56v1+58v1+115v2+166v2+169v2,g50@5v1+56v1+59v1+115v2+166v2+169v2,g51@55v1,g52@57v1,g55@110v1,g53@111v1,g54@112v1+166v2,g63@114v1+115v2+168v1+169v2,g57@165v1,g56@167v1] END_SLP.
  Custody disclosure: EXPECTATIONS_C110.md (ce4be605e) was committed prior to c110 scripts (fa29417d9), refiling Q0155 (AGY-C99,
  3a69f2e97) per M40, which refiled Statement 1 of Q0051 per M36 (all kept unrewritten in git history). The 2 decisive lines report E1
  (cert_sha 77f5dc85b6d8199f, slp_ops 1214, o729_ranks [2, 2, 3, 7], ker_g6 54, rref_ok) and E2 (dims, cubing, log3K11 68, G11, comms
  2278, unsifted 0).
- imports: none
- premises on main: B2006, B2007, B2009, B2014, P-630, P-882
- decisive script: relays/agy_2026-12-02_c110/c110_kempner_inline_slp_producer.py,
  SHA-256 d29f1f7230a3f531, depends on the standard library and numpy, run as
  python3 relays/agy_2026-12-02_c110/c110_kempner_inline_slp_producer.py,
  output SHA-256 f54b4a95fd1a1f93
- decisive lines: 2 lines marked "DECISIVE:", SHA-256 20a521d46c6c3cec
- failing control: python3 relays/agy_2026-12-02_c110/c110_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-12-02_c110/c110_countercheck.py
  (SHA-256 b77cbcc4a8474cf9, stdout SHA-256 12c14dbacc51ee8a, JSON output SHA-256 ffe7e4bbbb503c76, zero shared
  imports and zero external certificate files, replaying the card's inline COSETS + GENS + RREF certificate on the disjoint Klein-four
  chart S'_11 = {a_2 == 1, a_3 == 1 mod 3} solving a_1 = delta + 3 Psi_delta(t_2, t_3) with base-3 digit-sum Legendre valuations and
  direct integer poised-grid evaluation {(b_2, b_3) : v_3(b_2!) + v_3(b_3!) < k - 2} using zero Stirling numbers, plus independent
  full 2278-commutator Hall polycyclic discovery from scratch on S'_11, confirming [2, 2, 3, 7, 7, 7, 12, 14, 14], cubing ranks
  [2, 2, 3, 7, 7, 7, 12, 14], and |G_11| = 24 * 3^68 with 0 discrepancies and 3/3 RPF gates passed)
- already on main?: git grep sweep for "77f5dc85b6d8199f|6675081346648644270174858629562264" on origin/main (4ebe19606) returns 0 hits:
  refiles Q0155 per M40 by embedding the complete 24-coset, 68-generator, 154-RREF-step group-SLP and all 68 sparse GF(3)-RREF layer
  vectors verbatim on the card (replayable with allowed packages and zero branch files under K2), closing B2007 Open #1 and B2014's
  unchecked k >= 8 ranks and adding k = 10, 11 = [14, 14]
- what would make it fail: any inline SLP generator failing g * g^(-1) = id, triviality mod 3^(k - 1), exponent 3 mod 3^k, or exact
  coordinate match with LAYERS, any of the 96 Schreier words, 272 conjugates, 68 cubes, or 2278 commutators failing to sift to the
  identity (unsifted > 0), O_729 direct permutation ranks != [2, 2, 3, 7] or higher-layer ker(G_11 -> G_6) count != 54, or dims !=
  [2, 2, 3, 7, 7, 7, 12, 14, 14]; standalone c110_control.py verifies 0-jet origin truncation collapses L_6 rank from 7 to 4,
  linearized Vieta collapses mod-27 orbit from 72 to 8, and dropping g63 leaves unsifted = 1, exiting 1
