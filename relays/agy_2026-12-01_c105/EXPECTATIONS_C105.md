# EXPECTATIONS — AGY-C105: Clean-Room Second Computation of Frame C's Four Declared Options on the Whole Modular Surface (Roadmap Step 2, SM-C15, P-845, P-850, P-853, P-887) (0 of 19)

- **Seat / code / branch:** `agy` / `fam3-v1-high-01` / `agy/cusp-action-2026-11-20`
- **Date committed (before running against committed values):** `2026-12-01` (`Commit 1/6`)
- **Roadmap bearing (P-887 Exit Gate Rule 4):** Executes **Roadmap Step 2** (`docs/THE_ROADMAP_2026-12-01.md`
  Section 4 Step 2, `SM-C15`); bears on Frame C whole-domain joints `C01` (whole-surface measure:
  cutting-sequence move-count `(a)` versus hyperbolic area `(b)`), `C04` (`W_-` versus `W_+` Serre-quaternion
  null-vector branch), `C05` (canonical length-`2` horocycle end `L_2`), `C06` (Theorem `90` exact horoball
  channel weight), and flat-bundle ansatz `S01`; rows of the nineteen: `none` (`strictly 0 of 19`, `-
  identifications: none`, `- imports: none`).
- **Clean-room and exposure disclosure (B1889, B1937, P-887 Rule 6):** All operator, interpolation, geodesic,
  quadrature, control, and disjoint countercheck scripts for `AGY-C105` are written from scratch by
  `fam3-v1-high-01` solely from the declarative mathematical formulas in `B1656`, `B1659`, `B1667`, `B1788`,
  `B1906`, `B1919`, `B1927`, `B1928`, `B1932`, `B1937`, `B1940`, and `B1945`. Zero Python scripts from `B1928`,
  `B1932`, `B1937`, `B1940`, or `B1944` were read; zero banking branches or empirical target files were read;
  and zero numerical entries of `BIG_RUN_VALUES_v2.json` or `BIG_RUN_VALUES.json` were printed or inspected
  prior to committing `EXPECTATIONS_C105.md` (`Commit 1/6`) and
  `c105_frame_c_four_options_second_computation_producer.py` + `c105_control.py` (`Commit 2/6`). Historical lane
  exposure in `B1889` Section 2 is noted per `P-887` Section 2 Rule 6. Zero Standard-Model nouns and zero
  `card_form.NINETEEN` tokens appear anywhere in this pre-registration, code, or claim card.

## Pre-Registered Mathematical Definitions

1. **Quaternion Algebra, Bilinear Pencil, and Serre Null-Vector Branches (`B1659`, `B1788`, `B1937`):**
   - In `M_2(C)`, let `q_1 = I_2`, `q_i = diag(i, -i)`, `q_j = [[0, 1], [-1, 0]] = eps`, `q_k = [[0, i], [i,
     0]]`, and ordered pure-quaternion basis `C = (q_j, q_i, q_k)`.
   - From direct branch-cut-free Jacobi half-period series `t_2, t_3, t_4` (`q_4 = exp(pi i tau / 4)`, `q_1 =
     exp(pi i tau)`, `q_2 = q_1^2`) and quasi-modular `E_2(tau)`, set `den = pi t_2 t_3 t_4`, `(r_i, r_j, r_k) =
     (-t_2^2, -t_4^2, i t_3^2) / den`, `a_m = pi r_m (2 D_q t_match / t_match - E_2 / 12)` (`(t_2, t_4, t_3)`
     for `(i, j, k)`), `S(tau) = a_i q_i + a_j q_j + a_k q_k`, and `S_tilde(tau) = conj(a_i) q_i + conj(a_j) q_j
     + conj(a_k) q_k` (`satisfying q(S) = a_i^2 + a_j^2 + a_k^2 == 0` identically by Jacobi's identity).
   - For any `S_op, M in M_2(C)`, the `3 x 3` bilinear pencil is `Y(S_op, M)_{a, b} = tr_elem((C_a^T eps S_op
     C_b) o M) = sum_{r, c} (C_a^T eps S_op C_b)_{r, c} M_{r, c}`.
2. **Level-`5` Torsion Matter Operator and Theorem-`90` Channel Weight (`B1906`, `B1919`, `B1932`, `B1940`):**
   - At each of the `24` non-zero `5`-torsion points `(alpha, beta) = (m_1 / 5, m_2 / 5) != (0, 0)` and charge
     pairs `Sector A: (q_L, q_R) = (1, -4)` and `Sector B: (q_L, q_R) = (1, 2)`, let `a_+- = (q_L +- q_R)
     alpha`, `b_+- = (q_L +- q_R) beta`, and `e_ph = exp(-2 pi i q_L alpha)`.
   - Across the four channels `(1, i, j, k)` with prefactors `(-i e_ph, -1, -e_ph, +i)` and half-period shifts
     `((1/2, 1/2), (1/2, 0), (0, 1/2), (0, 0))` added to `(a_+, b_+)` for `c_s` and `(a_-, b_-)` for `d_s`,
     exact rational zeros are tested mod `10` in tenths (`c_s == (1/2, 1/2) mod Z^2` or `d_s == (1/2, 1/2) mod
     Z^2`).
   - Non-zero channels carry `R_s = pref_s * J_char(c_s; 0 | tau) * J_char(d_s; 0 | tau) / den`, Kronecker
     constant term `a_{0, s} = d/dz log J_char(c_s; z | tau)|_{z=0}`, Kronecker limit constant `c_s(tau)`
     (`B1919`), Theorem-`90` weight `N_s = 2 pi L_2(tau) + c_s(tau) - pi |a_{0, s}|^2 exp(-2 L_2(tau))`, `u_s =
     sqrt(N_s) R_s`, and `2 x 2` matrix `M = [[ -u_j - i u_k, u_1 + i u_i ], [ -u_1 + i u_i, -u_j + i u_k ]] /
     2`.
   - Branch `W_-` pairs `(Sector A: S_tilde, Sector B: S)`; branch `W_+` pairs `(Sector A: S, Sector B:
     S_tilde)`. Sorting singular values ascending `s_1 <= s_2 <= s_3` (`Y = U diag(s) V^H`) and setting `V_ov =
     U_A^H U_B`, the `7` outputs at `(tau, (alpha, beta))` are `[s_{A, 2}/s_{A, 3}, s_{A, 1}/s_{A, 3}, s_{B,
     2}/s_{B, 3}, s_{B, 1}/s_{B, 3}, |V_{ov, 0, 1}|, |V_{ov, 1, 2}|, |V_{ov, 0, 2}|]`, averaged linearly over
     the `24` torsion points to define `F_bar(tau)`.
3. **Canonical End `L_2(tau)` and Whole-Surface Measures `(a)` and `(b)` (`B1667`, `B1927`, `B1928`, `B1932`,
   `B1940`):**
   - `L_2(tau)` on `F_+ = {0 <= x <= 1/2, x^2 + y^2 >= 1, y <= 6}` is interpolated from the committed `5`-column
     `B1927 + B1667` `L_2` tables (`x_j = (2 j + 1) / 20`, `j = 0..4`) via exact `5`-mode DCT-II in `x`
     (`enforcing d_x L_2 == 0` at mirror lines `x = 0, 1/2`) and natural cubic splines in `u = 1 / y`, verified
     against all `5` held-out `B1667` boundary/corner points.
   - **Option `(a)` (Move-count measure):** `2000` deterministic unconstrained `40`-letter words in `{L, R}^40 \
     {L^40, R^40}` (`L = [[1, 1], [0, 1]]`, `R = [[1, 0], [1, 1]]`) integrated by length-weighted periodic
     midpoint rule (`40` unit-speed nodes/word reduced into `F_+` at `36`-digit `mpmath` precision) over a `15 x
     37` sheared `(x, xi)` log-bilinear `F_+` table (`y <= 6`) plus `17`-height extended-precision cusp table
     (`6 < y <= 45`), with `20`-block jackknife standard error `e_seat`.
   - **Option `(b)` (Hyperbolic area measure `(6 / pi) dx dy / y^2` on `F_+`):** `14 x 22` (`versus 10 x 16`
     coarse) 2D Gauss-Legendre quadrature in `(x, u = 1 / y)` for `y <= 6` + `17` (`versus 9` coarse) log-spaced
     extended-precision heights on `y in [6, 45]` (`dps = 32 + 2 floor(y)`) averaged over `5` midpoint columns
     `(2 j + 1) / 20` on `y <= 10` and `2` Chebyshev columns `(2 j + 1) / 8` on `y > 10` with piecewise-linear-in-`u`
     exact `dy / y^2 = -d(1 / y)` weights (`Bracket 1: L_2 held at L_2(6)`; `Bracket 2: L_2(y) = A + B / y` from
     `y = 5, 6`) + held tail `y > 45`, taking Bracket 1 on the `17` heights as primary and quadrature-combining
     bulk refinement, height refinement (`17 vs 9`), and `L_2` bracket (`held vs trend`) differences for `e_seat`.

## Pre-Registered Verification Gates

- **Gate E1 (Operator identities & `B1656`/`B1659`/`B1667` benchmarks):**
  - `B1659` determinant identity `|det Y(S_gen, M) - 4 q(S_gen) (g . u_pure) det M| < 10^(-60)` and null-cone `det
    Y(R(tau), M) == 0` (`< 10^(-60)`) + rank-`1` adjugate check.
  - `B1656` cell `E7` at `tau = exp(pi i / 3)`, `(alpha, beta) = (1/9, 1/9)`: `round(10^6 * c_1) == -3575627`,
    `round(10^6 * c_perp) == 2231269`, `round(10^6 * |a_0|) == 2428651`.
  - Held-out `5` `B1667` boundary/corner `L_2` points reproduced within `< 4 * 10^(-4)`; bulk `float64` `F_bar`
    matches `80`-digit `mpmath` across `10` `F_+` points (`y <= 6`) to `< 10^(-12)`.
- **Gate E2 (Extended-precision cusp symmetries, `5/12, 7/12` limits, & `U(3)^3` Haar scrambling):**
  - `B1940` `V2`: `max |F_bar(tau + 1) - F_bar(tau)| < 10^(-50)` at `y in {12, 20, 45}`, `SL(2, Z)`
    `S`-invariance `< 10^(-50)`, and mirror `F_bar(-conj(tau)) == F_bar(tau)` `< 10^(-50)`.
  - At `y = 45`, `W_-` overlap moduli lie within `< 10^(-5)` of `(5 / 12, 5 / 12, 7 / 12)` and `W_+` overlap
    moduli within `< 10^(-5)` of `(7 / 12, 7 / 12, 5 / 12)`, with `max(s_2 / s_3) < 10^(-11)` and
    `max(s_1 / s_3) < 10^(-50)`.
  - Across `12` independent Haar QR `U(3)^3` basis rotations (`Y_A -> U_L Y_A U_{R, A}^H`, `Y_B -> U_L Y_B U_{R,
    B}^H`, all `66` pairwise distances `> 1 / 10`), all `7` outputs are invariant to `< 10^(-60)`.
- **Gate E3 (Convergence, direct-node interpolation check, & area normalization):**
  - Option `(a)`: mean length per letter within `1 / 100` of `792 / 1000`, `120`-node direct uninterpolated
    audit has median `max |Delta ln| < 3 / 1000`, and combined jackknife + grid `max e_{seat, ln} < 6 / 1000`.
  - Option `(b)`: constant-`1` hyperbolic measure integrates to `1` within `< 10^(-14)`, and combined quadrature
    + cusp-bracket `max e_{seat, ln} < 12 / 1000`.
- **Custody note:** Forward-remediates `AGY-C103` (`6fbc2e2bb..5de51dae8`, kept unrewritten in git history), whose blind run achieved `e1 = True`, `e2 = True`, `v2_pass = 28 / 28`, `v1_move = True`, and `ctrls = 6 / 6` on the first run before printing any numerical value, and forward-remediates unpushed `AGY-C104` (`82e181a7e..7dc1a0363`,
  kept unrewritten in git history) to (i) declare `C01, C04, C05, C06` in `touches` per `M103`
  `card_form.py`, (ii) compute `c105_countercheck.py`'s Option `(b)` log-error directly from `8 x 22`
  versus `4 x 11` bulk midpoint, `12` versus `6` uniform-`u` cusp midpoint, and exact `(5 / 12, 7 / 12)`
  versus held-`u_0` tail differences with zero literal boolean or error flags, and (iii) tighten `ctrl3`
  in code to match the pre-registered `> 1 / 10` threshold.
- **Gate E4 (Pre-declared `B1937` tolerance check on all `28` committed values):**
  - Against `B1940` `BIG_RUN_VALUES_v2.json` (`SHA-256
    9ece85e154238ae9c1fc3dc1664fbb3230a818096a3fcb608a5e22efca168115`), all `28` values (`4` options `x 7`
    positions) satisfy `|ln(v_seat / v_main)| <= 3 * sqrt(e_{main, ln}^2 + e_{seat, ln}^2 + (54 / 10000)^2)`
    (`28 / 28` ratios `<= 1`).
  - Against `B1932` `BIG_RUN_VALUES.json` (`SHA-256
    df1c9bee002ecf5eeb7f1f360e497a5c091bf092cdbaa499352ea3201d02b536`), `W_-|a` and `W_+|a` pass (`14 / 14`
    ratios `<= 1`), while `W_-|b` and `W_+|b` exceed `1` on the cusp-corrupted overlap positions (`confirming
    B1940's repair`).
- **Gate E5 (`6 / 6` active planted-fault controls + standalone exit-`1` `c105_control.py`):**
  - `15`-digit cusp breakdown at `y = 20` (`> 1 / 50`), omitted Theorem-`90` term (`> 5 / 1000` in `ln`),
    mismatched left unitaries `U_{L, A} != U_{L, B}` (`> 1 / 10`), swapped `W_- <-> W_+` (`ratio > 3`), swapped
    `(a) <-> (b)` (`ratio > 5`), and uncorrected `B1932` area values (`ratio > 1`).
