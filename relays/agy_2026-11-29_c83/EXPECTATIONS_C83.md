# Pre-Declared Expectations for Card AGY-C83 (Bridge 3, Superseding Unpushed C82: Universal Group-Ring Halving & Adelic {2, 3, 5} Trichotomy, Skew-Commutator -3^12 Cubic Law & j-Multiplet Cancellation, & Algebraic-vs-Analytic Hierarchy Ceiling)

- **Seat / Code / Branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Date:** `2026-11-29`
- **Scoreboard:** `0 of 19` (`order-30 held`; zero measured values, zero AST floats/complex, zero JSON floats, zero prose decimals)
- **Custody Rule:** Written and committed (`Commit 1/6`) prior to authoring the `AGY-C83` producer, standalone self-contained
  failing control, and independent countercheck scripts (superseding unpushed `AGY-C82` `e0fe4e6d4..c1a6564fa` forward under
  `M23`/`M24`).

## Pre-Declared Mathematical Hypotheses & Pass/Fail Gates

1. **`E1` — Universal Group-Ring Halving Identity & Finite-Adelic `{2, 3, 5}` Prime-Role Trichotomy (`B1953`, `B2004`, `B2006`, `B2011`):**
   - Prove symbolically in `Z[<C, sigma>]` (`C^3 = 1, sigma^2 = 1`, `R = sigma C`, `L = sigma C^2`, `X = C sigma C`) that
     `W_6 = 9 Pi_0 sigma Pi_0 - sum_{r=0}^2 C^r sigma C^(-r)` (`giving Pi_0 W_norm Pi_0 = +3 Pi_0 sigma Pi_0 and Pi_q W_norm Pi_q =
     -3 Pi_q sigma Pi_q for q in {1, 2}`) and `Pi_0 W_+^(C) Pi_0 = 3 Pi_0 sigma Pi_0 = Pi_0 W_-^(C) Pi_0` universally.
   - Establish the three distinct prime roles across `p in {2, 3, 5}` (`order-30 held`):
     * `p = 2`: Markoff cusp orbits `O_2, O_4, O_8, O_16` have sizes `[4, 4, 16, 64]` with `|Fix(C)| = 1` and transitive tetrahedral
       group `A_4` (`order 12`) on `O_2` and `O_4`.
     * `p = 5`: `O_5` has size `40` (`C`-dims `[14, 13, 13]`) where simple `A_5` gives `gcd(p_0, p_1) = 1` (`all 13 of 13 charged
       eigenvalues un-halved`); while on `Weil(5, 1)` over `Q(z_5) / <Phi_5>`, central `S_5^2 = P_inv` (`tr = +1`, `C_5^3 = I_5`)
       splits `5 = 3_[1,1,1] (+) 2_[0,1,1]` (`B1953`), so tensoring with `B_{0, 1}^act` (`[26, 23, 23]`) equalizes `B_{0, 1}^act (x) 3`
       to `[72, 72, 72]` and flips `B_{0, 1}^act (x) 2` to `[46, 49, 49]`.

2. **`E2` — Exact Directed Walk-Holonomy Grammians `(H_1, H_2)` & Serialized Skew-Commutator Factorizations on `B_{0, 1}^act`:**
   - For `Y_1 = W_+^(C) + K_cusp^(C)` and `Y_2 = W_-^(C) + K_cusp^(C)` with Hermitian grammians `H_a = Y_a Y_a^dag` and Hermitian
     skew-commutator `K_skew = (2 omega + 1) [H_1, H_2]` on `B_{0, 1}^act`:
     * Prove `H_1|_q` and `H_2|_q` have full ranks `[26, 23, 23]` (`det != 0`), with `P_{H_1, 0} == P_{H_2, 0}` and `K_skew|_0 == 0`
       (`rk = 0`) in `q = 0`, whereas `P_{H_1, q} != P_{H_2, q}` in `q in {1, 2}` and `rk(K_skew|_q) = [0, 21, 22]`.
     * Extract and serialize in JSON the exact integer coefficients of the irreducible degree-`6` core `Q_K(x) = x^6 - 6318 x^4 +
       34263 x^3 + 3700404 x^2 - 30114990 x - 167935356` (`[1, 0, -6318, 34263, 3700404, -30114990, -167935356]`) and the factored
       degree-`5` quotients `R_{K, 1}(x) = x^2 (x - 81) (x^2 + 81 x - 2187)` (`[1, 0, -6561, 177147, 0, 0]`) and
       `R_{K, 2}(x) = x (x^2 - 1458)^2` (`[1, 0, -2916, 0, 2125764, 0]`), verifying both their `sp.factor_list` structure and
       Newton cubic root sum `-531441 = -3^12`.

3. **`E3` — All-Nine-Block `-3^12` Cubic Law, `j`-Multiplet Anomaly Cancellation, & Full-Spectrum `U(d_q)^3` Scrambling:**
   - Across all `9` `72`-dim summands `(m, c_2) in {0, 1, 2}^2` over `Q_216 = O_243 / K_27`:
     * Flat `m = 0` (`3` blocks): `tr(K_skew|_q^2) = tr(K_skew|_q^3) = [0, 0, 0]`;
     * Curved `[24, 24, 24]` blocks: serialized sector `tr3` vectors `[[0, -839808, 839808], [0, 104976, -104976]]` summing to `0`;
     * Active `[26, 23, 23]` blocks: `tr(K_skew|_q^2) = [0, 55404, 43740]` (`m = 1`), `tr(K_skew|_q^3) = [0, -839808, 308367]`
       (`m = 1`, sum `-531441 = -3^12`) and `[0, -308367, 839808]` (`m = 2`, sum `+531441 = +3^12`), total `216`-dim bundle trace
       `[-531441, +531441]`, and across `j in {0, 1, 2}` at `m = 1` active net cubic traces `[-531441, -531441, +1062882]` summing to `0`.
   - Under `1` deterministic Householder + `5` seeded Haar triples `(U_{L, q}, U_{R, 1, q}, U_{R, 2, q})` in `U(d_q)^3` (`all 3
     pairwise distinct by > 1/10`), verify `< 10^(-60)` invariance of `tr(K_skew|_q^2)`, `tr(K_skew|_q^3)`, `|det Y_a|_q|`,
     power sums `tr(H_{a, s}^k)` (`k = 1..4`), and extreme singular-value ratios `kappa(Y_{a, s})`.

4. **`E4` — Zero-Parameter Algebraic-vs-Analytic Hierarchy Ceiling Theorem (`Bridge 1 + Bridge 2`):**
   - Certify `10^6` Sturm condition-number brackets `kappa(Y_a|_q)` (`[11299499, 11299500]`, `[4612826, 4612827]`, `[5031022, 5031023]`,
     `[3535262, 3535263]`, all `< 12`) and `kappa(J_Theta(omega))` in `[2423250, 2423251] / 10^6` (`< 3`) versus analytic cusp
     modular-nome inverse powers `|q_mod(omega)|^(-n) = exp(n pi sqrt(3))` (`[230, 231]`, `[53252, 53253]`, `[12288743, 12288744]`).

5. **Standalone Self-Contained Failing Control (`c83_control.py`, Zero `sys.path` / Sibling Imports):**
   - Flat `O_27` (`m = 0`) collapses `[H_1, H_2] == 0` identically (`cubic_trace = 0 != -531441`), printing to `stdout` and exiting `1`.
