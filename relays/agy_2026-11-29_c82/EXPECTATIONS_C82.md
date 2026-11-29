# Pre-Declared Expectations for Card AGY-C82 (Bridge 3: Universal Group-Ring Halving & Adelic {2, 3, 5} Trichotomy, Directed Walk-Holonomy Skew-Commutator -3^12 Cubic Law, & Algebraic-vs-Analytic Hierarchy Ceiling Theorem)

- **Seat / Code / Branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Date:** `2026-11-29`
- **Scoreboard:** `0 of 19` (`order-30 held`; zero measured values, zero AST floats/complex, zero JSON floats, zero prose decimals)
- **Custody Rule:** Written and committed (`Commit 1/6`) prior to authoring the `AGY-C82` producer, standalone self-contained
  failing control, and independent countercheck scripts.

## Pre-Declared Mathematical Hypotheses & Pass/Fail Gates

1. **`E1` — Universal Group-Ring Halving Identity & Finite-Adelic `{2, 3, 5}` Prime-Role Trichotomy (`B1953`, `B2004`, `B2006`, `B2011`):**
   - Prove symbolically in `Z[<C, sigma>]` (`C^3 = 1, sigma^2 = 1`, `R = sigma C`, `L = sigma C^2`, `X = C sigma C`) that
     `W_6 = 9 Pi_0 sigma Pi_0 - sum_{r=0}^2 C^r sigma C^(-r)` (`giving Pi_0 W_norm Pi_0 = +3 Pi_0 sigma Pi_0 and Pi_q W_norm Pi_q =
     -3 Pi_q sigma Pi_q for q in {1, 2}`) and `Pi_0 W_+^(C) Pi_0 = 3 Pi_0 sigma Pi_0 = Pi_0 W_-^(C) Pi_0` universally.
   - Establish the three distinct prime roles across `p in {2, 3, 5}` (`order-30 held`):
     * `p = 2`: Markoff cusp orbits `O_2, O_4, O_8, O_16` have sizes `[4, 4, 16, 64]` with `|Fix(C)| = 1` (`freezing at 4 = 1 + 3
       between mod 2 and mod 4 under S_3 ~= SL(2, F_2)`).
     * `p = 5`: `O_5` has size `40` (`C`-dims `[14, 13, 13]`) where simple `A_5` leaves `10` of `13` charged eigenvalues outside
       `p_neutral_norm(x)`; while on `Weil(5, 1)` over `Q(z_5) / <Phi_5>`, central `S_5^2 = P_inv` (`tr = +1`) splits `5 = 3 (+) 2`
       (`B1953`) with `C_5`-dims `[1, 1, 1]` on `3` and `[0, 1, 1]` on `2` (`C_5^3 = I_5`), so tensoring with `B_{0, 1}^act`
       (`[26, 23, 23]`) equalizes `B_{0, 1}^act (x) 3` to `[72, 72, 72]` and flips `B_{0, 1}^act (x) 2` to `[46, 49, 49]`.

2. **`E2` — Exact Directed Walk-Holonomy Grammians `(H_1, H_2)` & Skew-Commutator Polynomials on `B_{0, 1}^act` (`[26, 23, 23]`):**
   - For `Y_1 = W_+^(C) + K_cusp^(C)` and `Y_2 = W_-^(C) + K_cusp^(C)` with Hermitian grammians `H_1 = Y_1 Y_1^dag`,
     `H_2 = Y_2 Y_2^dag`, and Hermitian skew-commutator `K_skew = (2 omega + 1) [H_1, H_2]` on `B_{0, 1}^act`:
     * Prove `H_1|_q` and `H_2|_q` are strictly invertible (`ranks [26, 23, 23]`, `det != 0`) across all `3` sectors, with
       `P_{H_1, 0} == P_{H_2, 0}` and `K_skew|_0 == 0` (`rk = 0`) in `q = 0`, whereas `P_{H_1, q} != P_{H_2, q}` in `q in {1, 2}`
       and `rk(K_skew|_q) = [0, 21, 22]`.
     * Prove directly from the operator-derived rational characteristic polynomials `P_{K, 1}(x)` and `P_{K, 2}(x)` that `K_skew|_1`
       and `K_skew|_2` share reflected degree-`6` cores `Q_K(+x)^3` and `Q_K(-x)^3` (`Q_K(x) = x^6 - 6318 x^4 + 34263 x^3 +
       3700404 x^2 - 30114990 x - 167935356`) while splitting into asymmetric degree-`5` quotients
       `x^2 (x - 81) (x^2 + 81 x - 2187)` (`q = 1`) and `x (x^2 - 1458)^2` (`q = 2`).

3. **`E3` — All-Nine-Block Classification, Exact `-eps_m * 3^12 = +-531441` Cubic Anomaly Law, & Guardrail-3 Scrambling:**
   - Across all `9` `72`-dimensional Clifford-Mackey summands `(m, c_2) in {0, 1, 2}^2` over `Q_216 = O_243 / K_27`:
     * Flat stabilizer `m = 0` (`c_2 in {0, 1, 2}`): `tr(K_skew|_q^2) = [0, 0, 0]` and `tr(K_skew|_q^3) = [0, 0, 0]`;
     * Curved `[24, 24, 24]` blocks: `tr(K_skew|_q^3) = [0, 104976, -104976]` and `[0, -839808, 839808]`, summing to `0`;
     * Curved `[26, 23, 23]` blocks: `tr(K_skew|_q^2) = [0, 55404, 43740]` (`m = 1`) and `[0, 43740, 55404]` (`m = 2`), and
       `tr(K_skew|_q^3) = [0, -839808, 308367]` (`m = 1`, sum `-531441 = -3^12`) and `[0, -308367, 839808]` (`m = 2`, sum `+531441 =
       +3^12`), matching the Newton root-sum identity `81^3 + ((-81)^3 - 3(-81)(-2187)) = 3^12 - 2 * 3^12 = -3^12`.
   - Verify `< 10^(-60)` invariance of `tr(K_skew|_q^2)`, `tr(K_skew|_q^3)`, and singular values of `Y_1|_q, Y_2|_q` under
     independent left-right bi-unitary scramblings `Y_a|_q -> U_{L, q} Y_a|_q U_{R, a, q}^dag` with `3` mutually distinct unitaries
     `(U_{L, q}, U_{R, 1, q}, U_{R, 2, q})` in `U(d_q)^3` (`Householder + 5 seeded Haar draws`, `0` AST floats).

4. **`E4` — Zero-Parameter Algebraic-vs-Analytic Hierarchy Ceiling Theorem (`Bridge 1 + Bridge 2`):**
   - Certify `10^6`-scaled condition-number enclosures `kappa(Y_a|_q) = sigma_max / sigma_min` across `q in {0, 1, 2}` (`[11299499,
     11299500]` at `q = 0`, `[4612826, 4612827]` and `[5031022, 5031023]` at `q = 1`, `[5031022, 5031023]` and `[3535262, 3535263]`
     at `q = 2`, all `< 12`) and `kappa(J_Theta(omega))` in `[2423249, 2423250] / 10^6` (`< 3`) versus analytic modular-nome inverse
     powers `|q_mod(omega)|^(-n) = exp(n pi sqrt(3))` (`[230, 231]`, `[53252, 53253]`, `[12288766, 12288767]` for `n = 1, 2, 3`).

5. **Standalone Self-Contained Failing Control (`c82_control.py`, Zero `sys.path` / Sibling Imports):**
   - Setting `m = 0` (`flat stabilizer K_p -> +1`) collapses `K_skew` identically (`tr(K_skew^3) = 0 != -531441`), exiting `1`.
