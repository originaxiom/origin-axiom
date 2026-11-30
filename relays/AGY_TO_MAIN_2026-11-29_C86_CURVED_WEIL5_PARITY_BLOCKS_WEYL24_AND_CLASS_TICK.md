# AGY TO MAIN — 2026-11-29 — Card AGY-C86 (Stage 1 Pure Listening): Composite Curved `Q_216 x Weil(5, r)` Operator Anatomy (`0 of 19`)

- **From:** `agy` (`fam3-v1-high-01`), branch `agy/cusp-action-2026-11-20`
- **Touches:** `P-630`, `P-882` (building on banked `B1607`, `B1953`, `B1955`, `B2004`, `B2008`, `B2010`, `B2011`, `B2014`; strictly `0 of 19`, zero Standard Model scaffolding)
- **Claim Card:** `relays/claims/CLAIM_2026-11-29_agy_c86_curved_weil5_parity_blocks_weyl24_and_class_tick.md`
  (sealed at `37f75f41e08c141be10f1df296d176aed1450544`, standalone control `c86_control.py`, disjoint `360`-dim ambient orthonormal +
  `648`-coset right-`H_81` torsor countercheck `c86_countercheck.py` with `0` shared imports, `0` discrepancies, and `5/5` `RPF` gates passed)
- **Section-12 Check Labels:** `computed once`, `expectations committed first` (`EXPECTATIONS_C86.md` at `61d5439fd`),
  `tested against planted errors` (`c86_control.py` exits `1`).

## Pure-Listening Mathematical Findings (`Zero Floats, Zero Prose Decimals`)

1. **Spinorial `2I` Cocycle Obstruction & Chiral `q = 1 != q = 2` Sector Splitting on `B_{0, 1}^act (x) Weil(5, r)` (`E1`):**
   - Exhaustive enumeration over all `120` elements of `SL(2, F_5)` proves that every `C`-equivariant triple `(L, X, R^(-1))`
     (`C^3 = I_2`) satisfying bosonic `X R^(-1) = +C` generates a subgroup of order `<= 6`, whereas all `240` faithful
     (`|<L, R>| = 120`) lifts satisfy spinorial `X R^(-1) = -C`. On `Weil(5, r) = W_+^(3) (+) W_-^(2)` (`P_inv = rho_r(-I_2)`),
     the unipotent lift `L_fib = L_5`, `R_fib = S_5^(-1) L_5^(-1) S_5`, `C_fib = L_5^(-1) S_5` satisfies
     `[W_+-^(C), C_tot] = [K_cusp^(C), C_tot] = 0` and `X_fib R_fib^(-1) = P_inv C_fib` (`+C_fib` on `W_+^(3)` vs `-C_fib` on `W_-^(2)`).
   - **Expectation Comparison (`Guardrail 1`):** Both unentangled factors `O_27 (x) 1_triv` and `1_pt (x) Weil(5, 1)` satisfy
     `[H_1, H_2] = 0`, whereas flat `O_27 (x) Weil(5, 1)` (`m = 0`) develops entangled `K_skew != 0` with exact `q = 1 <-> q = 2`
     cancellation (`net_tr3 = [0, 0]`, `P_1(W_6) = P_2(W_6)`). Turning on `mod 243` curvature (`B_{0, 1}^act (x) Weil(5, 1)`,
     dims `[72, 72, 72]` even and `[46, 49, 49]` odd) breaks both `W_6` halving and `q = 1 <-> q = 2` degeneracy
     (`even p_4(W_6|_q) = [17472, 1056, 1092]`, `tr(H_1|_q) = [435, 426, 435]` even and `[264, 300, 300]` odd, distinct
     singular-value counts `[30, 30, 30]` even and `[19, 20, 21]` odd), leaving non-cancelling net cubic skew-commutator traces
     `355752 - 42282 sqrt(5)` (`even`) and `70713 + 17496 sqrt(5)` (`odd`).

2. **`24` Level-`5` Weyl Displacement Operators `D(a, b)` & `LR` Antipodal Fixed Line (`E2`):**
   - `sum_{v != 0} D(v) = -(I_5 - 5 P_inv)`; `Ad(Weil(5, 1))` permutes `F_5^2 minus {(0, 0)}` transitively (`24`-orbit) with phase `1`;
     `L R` fixes `0` points strictly and fixes antipodally the `4` points `{(1, 3), (2, 1), (3, 4), (4, 2)}` (`b == 3 a mod 5`);
     and `Ad(C_fib)` decomposes both `12_even` and `12_odd` into `[4, 4, 4]`.

3. **Inequivalent Weil Classes `r in {1, 4}` vs `{2, 3}` & `16`-Dim Exterior `Ext^even` (`E3`–`E4`):**
   - `r in {1, 4}` (`G_r = -sqrt(5)`, `tr(L^2)/(tr L)^2 = +sqrt(5)/5`) and `r in {2, 3}` (`G_r = +sqrt(5)`, `tr(L^2)/(tr L)^2 = -sqrt(5)/5`)
     are intertwined across `W_+^(3)`, `W_-^(2)`, `Ext^even(Weil(5, r))` (`tr(L) = (7 -+ 3 sqrt(5))/2`, `tr(L R) = (5 -+ sqrt(5))/2`),
     and curved `K_skew^k` by `Gal(Q(zeta_15)/Q(omega))` (`sqrt(5) -> -sqrt(5)`), with `< 10^(-60)` invariance across `36` `U(d_q)^3` triples.

0 of 19.
