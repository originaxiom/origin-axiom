# CLAIM CARD — P-630, part B, refiled: at V = 0 every metallic trace map T_m (m = 1 to 8) has the spectrum y = 0, −2, +2 at its cone point, T_1's six-cycle keeps the eigenvalue 1 with multiplier φ⁶ at V = 0, rising with V, and B1788's exponents on B1785's 41 slopes, pinned on main, match its closed form; whether they lie in that spectrum is reported post hoc, outside the verdict

- card id: refiles Q0109
- seat code: fam1-v1-unset-03
- seat, branch, commit: fam1-v1-unset-03, chat1/web-seat, 05628fea39d1cda86cde8a00588a5dd998cca2bb
- kind: computation
- touches: P-630
- effect: conditions — P-630's lead (Q1): at the free chain's end of B181's critical surfaces (V = 0) the cone points'
  spectrum of T_1 to T_8 is y = 0, ±2, so the lead's comparison reduces to two tests on B1788's exponents (all equal;
  odd multiples of one divisor), each slope's set pooling the readings S and S~, whose outcomes the sealed run of
  2026-11-25 already printed and this card reports post hoc only; inside the surfaces (V > 0) the comparison is not
  posed
- scope: frame: B471's metallic trace maps T_1 to T_8 on B181's critical surfaces I = V, at V = 0; object: the
  linearised spectrum at the cone point (1, 1, 1), T_1's six-cycle multiplier, and B1788's exponent table on B1785's
  41 slopes taken from main's code at 88a1e9474; reach: class; hypotheses: B1 to B3 are the sealed cells C1, C2 and C4
  of 2026-11-25, written before that run, which they passed; B1788's general-case prediction slope by slope, its
  degenerate lines (classify.py) and excluded lines (domain.py) not treated; data-free
- identifications: none
- definitions: T_m(x, y, z) = (y, U_{m−1}(y) z − U_{m−2}(y) x, U_m(y) z − U_{m−1}(y) x), U_n the Chebyshev polynomials
  of the second kind (U_{−2} = −1, U_{−1} = 0), preserves I = x² + y² + z² − 2xyz − 1; y = ln|μ| / ln λ_m per step for
  an eigenvalue μ of the Jacobian at a periodic point, λ_m = (m + √(m² + 4))/2. The six-cycle is T_1's orbit of
  (0, 0, √(1 + V)); its multiplier is the largest |μ| of the Jacobian of T_1⁶ there. B1788's exponents on a slope α
  (tropical.py, generic coefficients, ties assumed not to cancel): in a sector (q_L, q_R) = (Q, u), (Q, d) or (L, e),
  with charges Q 1, u −4, d 2, L −3, e 6, and a reading S = [[s, p], [r, −s]] or S~ = [[s, r], [p, −s]], the 3 × 3
  matrix Y_ab = Σ_ij (B_aᵀ ε S B_b)_ij M_ij, with B = (j, i, k) the quaternion units as 2 × 2 matrices and ε = j; each
  monomial of an entry, a 2 × 2 minor or the determinant gets the weight of its exponents against s = 1/8, p = −1/8,
  r = 3/8 and M_ij = ||q_L α + i/2||² + ||q_R α + j/2||² − 1/8 (|| || the distance to the nearest integer), and e1, e12
  and e123 are the least weights over the entries, the minors and the determinant; m2/m3's exponent is e12 − 2 e1 and
  m1/m3's is e123 − e12 − e1. B1788's closed form for the first is 1/2 − (||2 q_L α|| + ||2 q_R α||)/2
- imports: none
- premises on main: B181 (permanent criticality), B160 (κ = 2 + λ², so I = λ²/4), B471 (the metallic family), B1788
  (the closed form; tropical.py at 88a1e94745efd703a4768d8e8324651774cfce56, file SHA-256 82a0da54bb122908, lines 11
  to 52, copied verbatim into the decisive script), B1785 (the 41 slopes; exponents.json at the same commit, file
  SHA-256 541552c89269f6bc, 662 lines over 41 distinct slopes)
- decisive script: relays/chat1_2026-11-29_p630_refile/p630b_check.py, SHA-256 7f182cc9355bad4b, depends on the
  standard library, numpy and sympy, run as python3 relays/chat1_2026-11-29_p630_refile/p630b_check.py, output
  SHA-256 8535f9f4687b901a
- decisive lines: 5 lines marked "DECISIVE:", SHA-256 4ff6210a383bf951
- failing control: python3 relays/chat1_2026-11-29_p630_refile/p630b_check.py --control
- second computation: none that shares no code. B3 checks the copied m2/m3 exponents against B1788's closed form in
  all 246 cases, a check of the copy and not a second route; the m1/m3 exponents rest on the verbatim block alone. The
  cone point's spectrum is exact symbolic algebra
- already on main?: topic_sweep.py at 150453c4d: "deviation spectrum|deviation direction", no arc and P-630's own
  row; "metallic trace map", no arc and one register row (P-320); "cone.point spectrum|cone point", no arc and one row
  (P-846); "tropical", two arcs, B1788 (this card's premise) and B1945 (frame C's cusp exponents), and one row
  (P-859). No arc gives the trace maps' cone-point spectrum or compares it with B1788's exponents
- what would make it fail: a cone-point spectrum other than y = 0, 2, −2, or an I not preserved, for some m of 1 to 8
  (B1); a six-cycle without the eigenvalue 1, a multiplier at V = 0 other than φ⁶, or one that does not increase on
  [0, 10] (B2); a pinned m2/m3 exponent off the closed form (B3). The control makes one input wrong for each: T_(m+1)
  for T_m (B1), V + 1 for V (B2), the sign of p's weight (B3); each check then fails and it exits 1. The first control
  run planted s = 1/4 for B3, which leaves every exponent unchanged; it was replaced and is kept
  (p630b_control_run1_out.txt). A first version of the script (5ac10bbb5) also put two comparison tests in its verdict
  (B4, B5); they were the returned card's own conditions, with outcomes in the sealed output, and print now as
  information: of 41 slopes, the m2/m3 set is all equal on 5 and odd multiples of its gcd on 14 (the sealed C5 expected
  at most 3, C6 fewer than 10; both failed), with m1/m3 joined on 0 and 0 (the first version's B5: no slope's m2/m3
  and m1/m3 sets together all equal); over all slopes with one unit, neither set is odd multiples of one divisor (its
  B4). Each slope's sets pool the two readings: each holds six values, for the sectors up, down and lepton in turn,
  each in the reading S then S~ (the table's columns: up S, up S~, down S, down S~, lepton S, lepton S~), and B4's
  sets over all slopes pool them too. Every slope is counted with its values as B1788's general-case prediction gives
  them, the slopes 0 and 1/2 (m2/m3 = 1/2 exactly in all six) included. With one reading alone these counts are not
  claimed (refiled on main's settlement of Q0109, 2026-11-30; B3, the verdict and every output are unchanged)
