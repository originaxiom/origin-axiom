# Pre-Declared Expectations for Card AGY-C87 (Pure-Listening Stage 1 Forward Remediation of Unpushed C86, 0 of 19)

Committed prior to authoring or running any `AGY-C87` script (`identifications: none`, `imports: none`, zero Standard Model
scaffolding, strictly `0 of 19`). Discloses and forward-remediates unpushed `AGY-C86` (`61d5439fd..2e7501682`, which remains
unrewritten in git history) to resolve pre-push referee audit findings `D1`–`D5` (`c87_control.py` testing both unentangled
factors, Box-Muller Haar unitaries + all three pairwise distances + unitarity assertions, `|spec(Y_1)| == |spec(Y_2)|`
verification on both `H_1` and `H_2`, uniform `S_5 = (G_r / 5)(z^(r a c))` symbol naming, and `STATUS_AGY.md` sync).

## Mathematical Objects & Hypotheses Tested

On `Q_216 = O_243 / K_27`, let `B_{0, 1}^act` (`dim 72`, `C`-sector dims `[26, 23, 23]`) be the active `mod 243` curved
Clifford-Mackey block (`AGY-C75`/`C83`), and for `r in {1, 2, 3, 4}` let `Weil(5, r)` (`dim 5` over `Q(zeta_5)`) have
`G_r = sum_{b=0}^4 z^(-3 r b^2 mod 5)` (`G_r^2 = 5`), `L_5 = diag(z^(3 r j^2 mod 5))`, `S_5 = (G_r / 5)(z^(r a c mod 5))`
(`= rho_r([[0, 1], [-1, 0]])`, `(S_5 L_5)^3 = I_5`), `S_5^(-1) = (G_r / 5)(z^(-r a c mod 5))` (`= rho_r([[0, -1], [1, 0]])`),
and central parity `P_inv = S_5^2` splitting `C^5 = W_+^(3) (+) W_-^(2)`. Under the `C`-equivariant unipotent `SL(2, Z)` lift
`L_fib = L_5`, `R_fib = S_5 L_5^(-1) S_5^(-1)`, `C_fib = L_5^(-1) S_5^(-1)` (`C_fib^3 = I_5`), `X_fib = C_fib L_fib C_fib^2`,
and `K_cusp,fib = R_fib^(-1) L_fib^(-1) R_fib L_fib`:

1. **E1 (Spinorial `2I` Cocycle Obstruction, Entangled Flat Cancellation, & Curved Chiral `q = 1 != q = 2` Splitting):**
   - Over `SL(2, F_5)` (`order 120`), every `C`-equivariant triple `(L, X, R^(-1))` (`C^3 = I_2`) with bosonic `X R^(-1) = +C`
     generates a subgroup of order `<= 6`, whereas all `240` faithful (`|<L, R>| = 120`) lifts satisfy `X R^(-1) = -C`, realized
     on `Weil(5, r)` by `X_fib R_fib^(-1) = P_inv C_fib` with `[W_+-^(C), C_tot] = [K_cusp^(C), C_tot] = 0`.
   - Unentangled factors `O_27 (x) 1_triv` and `1_pt (x) Weil(5, 1)` satisfy `[H_1, H_2] = 0`, whereas flat `O_27 (x) Weil(5, 1)`
     (`m = 0`) develops opposite-sign `q = 1, 2` cubic skew-commutator traces summing to `[0, 0]` with `P_1(W_6) = P_2(W_6)`,
     and curved `B_{0, 1}^act (x) Weil(5, 1)` (`[72, 72, 72]` even, `[46, 49, 49]` odd) breaks both `W_6` halving and `q = 1 <->
     q = 2` degeneracy, producing non-cancelling net cubic traces `355752 - 42282 sqrt(5)` (even) and `70713 + 17496 sqrt(5)` (odd).

2. **E2 (`24` Level-`5` Weyl Displacement Operators `D(a, b)` & `LR` Antipodal Fixed Line `b == 3 a mod 5`):**
   - `sum_{v != 0} D(v) = -(I_5 - 5 P_inv)`, `Ad(Weil(5, 1))` acts transitively (`24`-orbit) with phase `1`, `Ad(L_fib R_fib)`
     fixes `0` points strictly and fixes antipodally the `4` points `{(1, 3), (2, 1), (3, 4), (4, 2)}` (`b == 3 a mod 5`), and
     `Ad(C_fib)` decomposes both `12_even` and `12_odd` into `[4, 4, 4]`.

3. **E3 (Inequivalent Weil Classes `r in {1, 4}` vs `r in {2, 3}` & `16`-Dim Exterior `Ext^even`):**
   - `r in {1, 4}` (`G_r = -sqrt(5)`, `tr(L^2)/(tr L)^2 = +sqrt(5)/5`) and `r in {2, 3}` (`G_r = +sqrt(5)`, `tr(L^2)/(tr L)^2 =
     -sqrt(5)/5`) are intertwined by `Gal(Q(zeta_15)/Q(omega))` (`sqrt(5) -> -sqrt(5)`) across `W_+^(3)`, `W_-^(2)`,
     `Ext^even(Weil(5, r))`, and curved `K_skew^k`.

4. **E4 (Genuine Box-Muller Haar `U(d_q)^3` Scrambling, Pairwise Distinctness, & `|spec(Y_1)| == |spec(Y_2)|`):**
   - Both `Y_1` and `Y_2` have identical distinct singular-value counts `[30, 30, 30]` (even) and `[19, 20, 21]` (odd), and all
     distinct singular values and traces hold to `< 10^(-60)` across `1` Householder + `5` Box-Muller Haar pairwise-distinct
     unitary triples (`d12, d23, d13 > 1/10`, `||U U^dag - I|| < 10^(-65)`); standalone `c87_control.py` verifies `[H_1, H_2] = 0`
     on both `O_27 (x) 1_triv` and `1_pt (x) Weil(5, 1)` and exits `1`.
