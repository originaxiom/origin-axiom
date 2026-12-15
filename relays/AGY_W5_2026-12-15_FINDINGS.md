# AGY-W5 Findings — Roadmap Step 5 Closure: Joined Mirror-Wall Pairing & Scale-Class Obstruction (`0 of 19`, No Claim Card)

- **Seat / branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Scope:** Voluntary Roadmap Step 5 closure (`docs/THE_ROADMAP_2026-12-01.md` §4 Step 5 & §5 mirror-wall dispute), directly extending `AGY-W4`, `AGY-C109`, `AGY-C93`, and `AGY-C83`, with **no claim card**, **zero Standard-Model labels (`0 of 19`)**, and exact algebraic + arbitrary-precision verification.
- **Check methods (protocol section twelve):**
  - `expectations committed first`: [EXPECTATIONS_AGY_W5.md](agy_2026-12-15_w5/EXPECTATIONS_AGY_W5.md) committed at `bf378eaeb` prior to authoring or running any script (`0` edits thereafter).
  - `tested against planted errors, with the count`: `3` independent planted errors in [w5_control.py](agy_2026-12-15_w5/w5_control.py) (`Fault 1`: linear `W_1(S)` conjugation without `K` or `r -> -r` fails to map `W_1(L)` to `W_1(R)`; `Fault 2`: tuning `z = 599/100 < 6` breaks coercivity of `z I - W_6` on the constant mode; `Fault 3`: adding non-modular `+y` to `F_1loop` breaks `S: tau -> -1/tau` invariance), all `3` detected, exiting with status `1` and `0` bytes on stderr under both `python3 -B` and `python3 -I -B`.
  - `recomputed independently`: [w5_countercheck.py](agy_2026-12-15_w5/w5_countercheck.py) shares zero modules or
    algorithms with [w5_mirror_scale_producer.py](agy_2026-12-15_w5/w5_mirror_scale_producer.py), independently
    verifying `Weil(5, r)` `P_sl` and `S o K` intertwining via SymPy polynomial remainder mod `1 + z + z^2 + z^3 +
    z^4`, solving the full unblocked `1,080 x 1,080` `Q_216 x C^5` system directly via `flint.acb_mat` (`dps = 25`,
    zero `C`-block assumption), rebuilding exact `O_27` (`pure-Python Fraction Gaussian elimination`) and `O_81`
    (`C`-orbit-collapsed `215 x 215` SymPy `DomainMatrix` over `QQ`, zero `flint`) Schur complements, and checking
    `E*(tau, 3)` horizontal curvature via direct `2D` lattice summation (`zero Bessel K`) (`PASS`, `0`
    discrepancies).
  - **Plate data (`M45`):** `1` validated `plate-data/1` JSON file ([w5_schur_spectral_ceiling.plate_data.json](agy_2026-12-15_w5/w5_schur_spectral_ceiling.plate_data.json), `0` problems under `plate.py:seat_data_problems`) generated directly from `w5_out.json` via [make_w5_plate_data.py](agy_2026-12-15_w5/make_w5_plate_data.py).
  - **Hygiene:** Zero AST float/complex literals or casts, zero `BoolOp` bool constants, zero `lambda`, zero JSON floats, zero prose decimals, `0` `NINETEEN` hits, `0` `FIREWALL` hits (`0 of 19`).

---

## Evaluation of Pre-Registered Expectations (`bf378eaeb`)

### 1. `M1` — Joined Mirror-Wall Pairing (`Q_216 x Weil(5, r)` & `Q_216 x Q0008`) — **STRONGER-THAN-EXPECTED EXACT INNER SYMMETRY**
- **Exact algebraic discovery in `SL(2, F_5)`:** Because `-1 == 2^2 (mod 5)` is a quadratic residue in `F_5`, the orientation-reversing mirror matrix `P_gl = [[0, 1], [1, 0]]` (`det = -1`) lifts directly to an **inner** matrix `P_sl = [[0, 2], [2, 0]] = L^2 R^2 L^2` inside `SL(2, F_5)` (`det = +1`, order `4`).
- **Full `1,080 x 1,080` exact `Q(zeta_5)` intertwining across all `r in {1, 2, 3, 4}`:**
  1. **Linear unitary `P_lin = qP tensor W_r(P_sl)`** maps `Y_join(r) -> Y_join(r)^dagger` identically at **fixed `r`** (no `r -> -r` swap required!).
  2. **Anti-unitary `P_anti = qP tensor (W_r(S) o K)`** independently maps `Y_join(r) -> Y_join(r)^dagger` identically at fixed `r`.
  3. **Galois `sigma_2` (`zeta_5 -> zeta_5^2`)** maps `W_r -> W_{2r mod 5}`, pairing `{1, 4}` with `{2, 3}`.
- **Explicit `15 x 15` `Fix(C) x C^5` Schur complement `S_join(r)` (`dps = 50`, `flint.acb_mat` solve residual `< 10^(-50)`):**
  - Both `P_lin` and `P_anti` intertwine `S_join(r) -> S_join(r)^dagger` (`err < 10^(-48)`).
  - Because **linear** `P_lin` maps `S_join(r) -> S_join(r)^dagger`, it **anti-commutes** with the Hermitian skew-part `H_skew(r) = (S_join(r) - S_join(r)^dagger) / (2i)` (`err < 10^(-48)`), locking `spec(H_skew(r)) = -spec(H_skew(r))` and forcing **`Tr(H_skew(r)^3) == 0` identically (`err < 10^(-49)`)** across `r in {1, 2, 4}`, even though `Tr(H_skew(1)^2) = 4,726,395 / 10^6 != 0` (`and 1,877,617 / 10^6 for r = 2`, matching the unblocked `1,080 x 1,080` countercheck identically).
  - Unitary `U(3) x U(5)` Cayley basis-scrambling preserves `Tr(H_skew^2)` and `Tr(H_skew^3)` to `< 10^(-49)`.
- **Joined Kramers spinor (`Q_216 x Q0008` `Y_1 tensor T_3`):** Explicitly constructed `6 x 6` matrices `S_spin = S_{Y_1} tensor T_3`, `H_spin = (S_spin - S_spin^dagger) / (2i)`, and `P_J = P_3 tensor (i sigma_2)` confirm `||P_J conj(H_spin) P_J^-1 + H_spin|| = 0` (`neglog10 = 999`) and `Tr(H_spin^3) = 0` (`neglog10 = 999`).
- **Step 5 Mirror-Wall Verdict:** Tensoring `Q_216`'s directed operator `Y_1` with `Weil(5, r)` or `Q0008` does **not** break mirror symmetry `P: L <-> R`; any nonzero chiral skew orientation remains strictly a `1`-bit mirror convention.

### 2. `M2` — Multi-Step Resolvent & Schur Spectral Ceiling (`O_27`, `O_81`, `Q_216`) — **HELD IN FULL (`max kappa < 11/10`)**
- Across all three tower levels (`O_27`, `O_81`, `Q_216`) and all `6` integer spectral parameters `z in {6, 7, 8, 9, 10, 12}`:
  - `Sigma_DN(z I - W_6)` has `0` skew on every level; `Sigma_DN(z I - Y_1)` has `0` skew on flat `O_27` and `O_81`, and exact nonzero rational skew on curved `Q_216` (`skew / re = 22,164 / 10^6` at `z = 6`).
  - The maximum condition ratio across the entire `(level, operator, z)` grid is **`kappa_max = 1,071,764 / 10^6`** (`O_27`, `Y_1`, `z = 7`), strictly below `12` (`< 2` everywhere; `O_81`: `1,000,042 / 10^6`; `Q_216`: `1,005,366 / 10^6` at `z = 7`).
  - Normalized boundary transfer eigenvalues `lambda_sub` of `T = I - Sigma_DN(6I - W_6) / 6` are exact rationals in `(0, 1)`: `17 / 33` (`O_27`), `6884677253 / 10378932597` (`O_81`), and `269071 / 446568` (`Q_216`). Multi-decade ratios from graph/Schur operators therefore require either tuning continuous `z` into the spectral pole or choosing an explicit integer step depth `k`.

### 3. `M3` — Class-Wide Monotonic Modular Potential Obstruction (`SL(2, Z) \ H`) — **HELD IN FULL**
- Exact `S: tau -> -1/tau` invariance verified to `50–51` digits for `F_1loop`, `E*(tau, 2)`, and `E*(tau, 3)`.
- Across all `5` non-negative combinations `(a, b, c) in {(1,0,0), (0,1,0), (0,0,1), (1,1,0), (1,1,1)}` and heights `y in {1, 3/2, 2, 3}`: `|dV/dx| < 10^(-35)` (`actual min -log10 = 38`) on `Re(tau) in {0, 1/2}`, `dV/dy > 0` for every `y >= 3/2`, **`d^2 V/dx^2 < 0` everywhere on `Re(tau) = 0` (`universal horizontal ridge`)**, and **`d^2 V/dx^2 > 0` everywhere on `Re(tau) = 1/2` (`universal horizontal valley`)**.
- For inverse-balanced `S_gamma(tau) = F_1loop(tau) + gamma / E*(tau, 2)`, every tested `gamma in {1, 2, 5, 10}` attains a `2D`-stable minimum **exclusively on `Re(tau) = 1/2`** (`ridge_at_zero = True` at every `gamma`) with strictly monotonic heights `y*(gamma) * 10^6 = [3511980, 4389710, 5882110, 7343438]`, confirming a strict `1`-for-`1` trade of depth `y*` against the free continuous parameter `gamma`.

0 of 19.
