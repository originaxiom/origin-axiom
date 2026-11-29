# CLAIM CARD — P-630, part B, refiled: at V = 0 every metallic trace map T_m (m = 1 to 8) has the spectrum y = 0, −2, +2 at its cone point, and with one unit for every line B1788's exponents over B1785's 41 lines, pinned on main, do not lie in the cone points' spectrum, and no line's set lies in one direction's spectrum

- card id: refiles Q0012
- seat code: fam1-v1-unset-03
- seat, branch, commit: fam1-v1-unset-03, chat1/web-seat, f9a8de2ef2b13996f5480b807abc72add6459e94
- kind: negative
- touches: P-630
- effect: conditions — P-630's lead (Q1): at the free chain's end of B181's critical surfaces (V = 0), with one unit
  for every line, B1788's exponent set (m2/m3 alone, and with m1/m3) is not in the cone points' spectrum of T_1 to
  T_8, and on no line do the two sets together lie in one direction's spectrum; the six-cycle's eigenvalue 1 and
  multiplier φ⁶ are checked and not compared with the exponents; inside the surfaces (V > 0) the comparison is not posed
- scope: frame: B471's metallic trace maps T_1 to T_8 on B181's critical surfaces I = V, at V = 0; object: the
  linearised spectrum at the cone point (1, 1, 1) and the six-cycle's multiplier, against B1788's exponent set on
  B1785's 41 line slopes, the set taken from main's code at 88a1e9474 and not recomputed by another route; reach:
  class; hypotheses: one unit u > 0 for every line, converting Im τ to the substitution's units; the m2/m3 set alone
  and with the m1/m3 set; the criteria B1 to B5 were written in the script's docstring and committed (5ac10bbb5)
  before its run, by a seat that knew the returned card's sealed outputs (5 of 41 and 14 of 41 lines one at a time),
  which are now information lines outside the verdict; nothing is compared with data
- identifications: none
- definitions: T_m(x, y, z) = (y, U_{m−1}(y) z − U_{m−2}(y) x, U_m(y) z − U_{m−1}(y) x), with U_n the Chebyshev
  polynomials of the second kind (U_{−2} = −1, U_{−1} = 0), preserves I = x² + y² + z² − 2xyz − 1; at a periodic
  point, y = ln|μ| / ln λ_m per step for an eigenvalue μ of its Jacobian, λ_m = (m + √(m² + 4))/2. The six-cycle is
  T_1's orbit of (0, 0, √(1 + V)), its multiplier the largest |μ| of the Jacobian of T_1⁶ there. B1788's exponents on
  a line of slope α are, in the up (Q, u), down (Q, d) and lepton (L, e) sectors and in the readings S and S~, the
  leading exponents e2 of m2/m3 and e3 of m1/m3 of its tropical prediction: the sector's 3 × 3 matrix
  Y_ab = Σ (B_aᵀ ε S B_b) ∘ M over the quaternion basis B = (j, i, k), its entries, 2 × 2 minors and determinant
  read tropically with weights s = 1/8, p = −1/8, r = 3/8 and, for M, the four values ||q_L α||² + ||q_R α||² − 1/8
  with q_L α and q_R α each shifted by 0 or 1/2 (|| || the distance to the nearest integer, q the six-fold charges
  Q 1, u −4, d 2, L −3, e 6); e2 = e12 − 2 e1 and e3 = e123 − e12 − e1. Their closed form for e2 is
  1/2 − (||2 q_L α|| + ||2 q_R α||)/2. A set lies in one direction's spectrum if every positive exponent is u·y for
  one u and y in {2, −2}, so if they are all equal; in the cone points' spectrum of T_1 to T_8 together only if each
  is an odd multiple of their greatest common divisor. The 41 slopes are the distinct values of "alpha" in B1785's
  exponents.json
- imports: that ln λ_m / ln λ_n, for the metallic means λ_m, is rational only when λ_m and λ_n lie in one quadratic
  field, and is then a ratio of odd integers (the metallic means are odd powers of the field's unit of norm −1);
  standard number theory, not re-derived
- premises on main: B181 (permanent criticality), B160 (κ = 2 + λ², so I = λ²/4), B471 (the metallic family), B107
  (the single scale), B1788 (the closed form; its tropical.py at 88a1e94745efd703a4768d8e8324651774cfce56, file
  SHA-256 82a0da54bb122908, lines 11 to 52, copied verbatim into the decisive script), B1785 (the 41 line slopes; its
  exponents.json at the same commit, file SHA-256 541552c89269f6bc)
- decisive script: relays/chat1_2026-11-29_p630_refile/p630b_check.py, SHA-256 573725c080ff5065, depends on the
  standard library, numpy and sympy, run as python3 relays/chat1_2026-11-29_p630_refile/p630b_check.py, output
  SHA-256 9ef15d4e3cec1c3a
- decisive lines: 7 lines marked "DECISIVE:", SHA-256 78cc421053f65d84
- failing control: python3 relays/chat1_2026-11-29_p630_refile/p630b_check.py --control
- second computation: none that shares no code. B3 checks the pinned tropical exponents against B1788's closed form
  in all 246 cases, a check of the copy and not a second route; the cone point's spectrum is exact symbolic algebra
- already on main?: topic_sweep.py at 150453c4d: "deviation spectrum|deviation direction", no arc and P-630's own
  row; "metallic trace map", no arc and one register row (P-320, GENESIS's currency); "cone.point spectrum|cone
  point", no arc and one row (P-846); "tropical", one arc, B1945 (frame C's cusp exponents), which compares no trace
  map's spectrum. No arc compares a trace map's spectrum with B1788's exponents
- what would make it fail: a cone-point spectrum other than y = 0, 2, −2 for some m of 1 to 8 (B1); a six-cycle
  without the eigenvalue 1, or a multiplier at V = 0 other than φ⁶, or one that does not increase on [0, 10] (B2); a
  pinned m2/m3 exponent off B1788's closed form (B3); a unit under which every positive exponent over the 41 lines is
  an odd multiple of one divisor (B4); a line whose m2/m3 and m1/m3 positive exponents are all equal (B5). The
  control makes one input wrong for each: T_(m+1) in place of T_m (B1), V + 1 in place of V (B2), the weight p's sign
  (B3), and 1/2 for every exponent (B4, B5), a set that lies in the spectrum; each check then fails and it exits 1.
  The first control run planted s = 1/4 for B3, which leaves every m2/m3 exponent unchanged, so B3 held; that plant
  was replaced before the second run, and the run is kept (p630b_control_run1_out.txt)
