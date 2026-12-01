# CLAIM CARD — f(d) = 2 on FR-FIB's sampled rows, the frame written out and its code pinned on main's files: on all 3 328 rows sampled (8 lines, 2 values of τ, 208 rows each) two gradients in τ of the ten outputs are not parallel, so on those rows the ten obey 8 relations per branch (P-596, P-568's first half; refiled on main's M105)

- card id: refiles Q0045
- seat code: fam1-v1-unset-03
- seat, branch, commit: fam1-v1-unset-03, chat1/web-seat, 8fb4787d05e00ccb85d4be7306b084657009007b
- kind: computation
- touches: P-596, P-568; the 19, through the values they would be read from: the frame's mass ratios (its six
  within-sector ratios) and mixings (its three CKM moduli and J), whose number of independent functions of τ this card
  counts on its sampled rows
- effect: adds — P-596 (f(d) = 2 on FR-FIB's sampled rows, by a sealed script) and P-568's first half (the relation
  count, 8 per branch), on the sampled rows only
- scope: frame: FR-FIB's branches and frame C as defined below, computed by main's code pinned below; object: the ten
  outputs of one branch as functions of τ, on each of the 3 328 sampled rows only (no claim for other lines, other
  values of τ, or the class); reach: single; hypotheses: c by hand and H = I (FR-FIB's settings, read here as the lepton
  factor c set by hand and the generations' metric the identity; neither enters the code pinned here: no factor
  multiplies an output, and a constant factor would leave the log-gradients unchanged, and no metric enters (7)); the 8
  lines (1/7, 2/7), (3/8, 3/8), (4/9, 1/3), (2/5, 1/10), (3/11, 5/11), (1/12, 0), (5/12, 1/4), (1/4, 1/8) at τ = 0.13 +
  2.2i and 0.31 + 3.1i; gradients by central differences at step 1e-5; the log of a ratio or modulus below 1e-6 dropped
  from its row's gradients (J is always kept), and a gradient below 1e-8 dropped. Nothing is compared with data: no
  output's value is read against a measured value, only the rank of the outputs' gradients
- identifications: none
- definitions: (1) The units: QI = diag(i, −i), QJ = [[0, 1], [−1, 0]], QK = QI QJ, ε = QJ, the units C_s of the
  quaternions for s = 1, i, j, k (the identity, QI, QJ, QK), and the generations' blocks (QJ, QI, QK). (2) A line (p1,
  p2) gives the holonomy w = p1 τ − p2. Each sector has charges (q_l, q_r): up (1, −4), down (1, 2), lepton (−3, 6); its
  twists are x = t(q_l w) and y = t(q_r w), with t(v) = (a, 2 (Re v − a Re τ)), a = Im v / Im τ. (3) The kernel: from
  the theta functions θ_{a,b}(u | 2τ) and θ_1(u | τ), each summed over |n| ≤ 24, the 2 × 2 matrix bil(x, y, u, τ) and
  K_s(u) = Σ (ε C_s) ∘ bil, for each unit s; R_s is K_s's residue at u = 0 (the mean of K_s(u) u on |u| = 0.01, 256
  points) and c_s its regularised norm (the integral of |K_s / R_s|^2 over the cell with vertices ±1/2 ± τ/2 less the
  disc |u| < 1e-5, by Gauss-Legendre 96 × 64 on each angular sector, minus 2π log 1e5, plus π 1e-10 |k_s|^2, k_s the
  constant term of K_s / R_s − 1/u, the mean on |u| = 0.05, 128 points); c_s is not defined, and u_s below is 0, where
  |R_s| ≤ 1e-12. (4) θ2, θ3, θ4 are the Jacobi theta constants (mpmath's jtheta(k, 0, e^(iπτ))); E_2, E_4 are the
  Eisenstein series; the q-series are exact in x = q^(1/8), q = e^(2πiτ), to q^30, and D_k f = q df/dq − (k/12) E_2 f
  with that q. A direction a = (a_0, a_1, a_2) is one of 13: the q-series vectors of B1691, R = (−θ2^2, −θ4^2, i θ3^2) /
  (θ2 θ3 θ4), DR = D_{−1/2} R, a0 = D_{3/2} DR − (1/48) E_4 R and t=−5/288 = D_{3/2} DR − (5/288) E_4 R; and F_n = (e_n
  θ2^n, e_n θ4^n, i θ3^n), e_n = i^((n + 2)/2), for n = −10, −6, −2, 6, 10, 14, 18, 22, 26 (e_n does not multiply the
  third component). (5) The radius rule L is L_max or L_2, interpolated linearly in Im τ between the 13 points of
  B1667's canonical cusp at Re τ = 1/4 (Im τ = 1 to 4 in steps of 1/4). (6) The reading, per sector, is S or S~, with S
  = a_0 QI + a_1 QJ + a_2 QK and S~ = ε conj(S) ε^T. (7) Per sector: u_s = sqrt(2πL + c_s) R_s (0 where 2πL + c_s ≤ 0);
  M = Σ_s u_s E^s, E^s the basis dual to the C_s under the pairing Σ (ε C_t) ∘ C_s; Y_ab = Σ (B_a^T ε S B_b) ∘ M over
  the blocks B_a; Y's singular values s_0 ≤ s_1 ≤ s_2 give the sector's two ratios s_0/s_2 and s_1/s_2, and its left
  singular vectors U. V = U_up^† U_down; the outputs are the logs of the six ratios and of |V_us| = |V_01|, |V_cb| =
  |V_12|, |V_ub| = |V_02|, and J = Im(V_01 V_12 conj(V_02) conj(V_11)). A branch is (line, direction, radius rule,
  reading): 13 × 2 × 8 = 208 per line. A row is one branch at one τ with V defined (no two singular values of up or down
  within 1e-8 of each other, relative to s_2) and every ratio and modulus above 1e-300, at τ and at τ ± h and τ ± ih (h
  = 1e-5) (the decisive lines call a row a branch). (8) f(d) is the rank of the ten outputs as functions of (Re τ, Im τ)
  on a branch: 2 when two kept gradients are not parallel, read here as the largest |sin| of the angle between two kept
  unit gradients being above 1e-3. A rank of 2 among ten functions of two variables leaves 10 − 2 = 8 relations. These
  definitions are main's code's, pinned below, which decides any difference of wording; the objects that
  cm_zero_line.py's mods() builds from main's files (the four q-series directions, mpmath's 30 digits) are written in
  fd_rank.py's own glue, pinned with it by its SHA-256 and checked against main's code only by validate_fd_rank.py's
  comparison
- imports: main's frame code, five files at 88a1e9474, unchanged at main's 00816d66d (equal git blob ids), copied byte
  for byte into relays/chat1_2026-12-01_p596_refile/main_frame/ and checked by the decisive script by SHA-256
  (fd_rank.py too, 7ee9b7152570c2cb93796a1604c1c978dbcc52cc9681611a8ad2929959051463): B1691's verification/qseries.py
  113b36d3da004a8a0b69d6f3fd8a38776f56ecbd14254e843c41232741ff1e6d, its verification/the_exponents.py
  a8d4ea9bae79dde894b192b7c3645685c1c97890665c96123be20ea6e9073aac and its verification/correction/b1656_funcs.py
  31f09c433c14312d9cee8cfa29a632a72ce13fc46ae838757bf9b22958f22528; B1821's verification/cm_zero_line.py
  78bf389b52f7a515e5a0f342476846959b1de24d3dcf1b1199cb1785e63901f4; B1667's verification/the_canonical_cusp.json
  688152749777970f21a85b3278a39ae33884b9ae99623d5eec541f41de34a774. fd_rank.py copies seven line ranges of the four .py
  files (qseries.py 1-88; the_exponents.py 24-29 and 102-104; b1656_funcs.py 19-69, 86 and 119-126; cm_zero_line.py
  37-82) and the json's 13 points at Re τ = 1/4, each checked against the pinned file
- premises on main: none read as premises: the frame is defined on this card and its code pinned. B1825 (FR-FIB's typing
  of a branch), B1809 (f(d)), B1821, B1691 and B1667 are where the definitions and code come from
- decisive script: relays/chat1_2026-12-01_p596_refile/card_p596_pinned.py, SHA-256 89903842d9ff9c81, depends on the
  standard library, numpy and mpmath, run as python3 relays/chat1_2026-12-01_p596_refile/card_p596_pinned.py, output
  SHA-256 000ab2b0ff69198c
- decisive lines: 20 lines marked "DECISIVE:", SHA-256 577e454101709b9c
- failing control: python3 relays/chat1_2026-12-01_p596_refile/card_p596_pinned.py --control
- second computation: none that shares no code. The decisive script checks the pins, then runs the sealed fd_rank.py
  (beside it, byte for byte the old card's, SHA-256 7ee9b7152570c2cb, at b53dce702) unchanged. validate_fd_rank.py
  (relays/chat1_2026-11-25_p596/) compared fd_rank.py's copied frame with main's own modules at 20 points: 4 160 rows,
  difference 0. Main's own run of the rank is owed (P-596)
- already on main?: topic_sweep.py "f\(d\)|rank of the ten|relations per branch" at 68b04c69d: 0 of 1760 arcs, 4
  register rows (P-596 and P-568 QUEUED; P-406 and P-418 DONE, on other subjects); the closest are P-596 and P-568. At
  main's 00816d66d, no arc verdict's claim matches the same pattern (1,714 read)
- what would make it fail: a pinned file or copied block not matching (the code would not be main's); a row whose
  largest |sin| between two kept gradients is at most 1e-3 (rank one there); a sample whose count, least value or count
  below 0.1 differs from the sealed output; or main's own code finding rank one on a row counted here as rank two. The
  control: (a) Re τ frozen, so every output depends on Im τ alone: the same measure then sees rank one on all 416 rows
  of two lines, and the claim's verdict fails there (a weak control: with Re τ frozen the gradient in Re τ is zero by
  construction, so it shows the check can fail, not that it sees a near-degenerate rank); (b) one byte of a pinned file
  changed: the pins fail. Disclosed: the refile (M105) answers V2's return of Q0045 at banking, the frame having been
  given by reference only; it changes the card's form, not its computation. The count is a rerun of a sealed script
  whose output this seat had seen: its 18 count lines are byte for byte the old card's, and only the pin line and the
  verdict's wording ("on the sampled rows") are new. Run 1 (outputs at 4dad302b5, its files renamed run1) pinned the
  five files and the copied blocks but not fd_rank.py itself, so its own glue could have changed unseen; its cold
  referee found this, and run 2, committed before its run (da4c69076), also pins fd_rank.py by its SHA-256, nothing else
  changed; its 19 lines after the pin line are run 1's
