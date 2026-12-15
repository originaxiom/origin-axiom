# `AGY-W7` Findings — Roadmap Step 7 Closure: The Dimension & Action Gate (`0 of 19`, No Claim Card)

- **Seat / branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Pre-registered expectations:** `relays/agy_2026-12-15_w7/EXPECTATIONS_AGY_W7.md` (committed first at
  `6d3907f2c`, prior to any script or run).
- **Producer, control, countercheck, plate:**
  - `relays/agy_2026-12-15_w7/w7_dimension_action_producer.py` (`SHA-256 0aeec383eacce885`, zero AST
    float/complex/`BoolOp`-bool/`lambda`; outputs `w7_out.json` with `0` JSON floats + `w7_run.txt`),
  - `relays/agy_2026-12-15_w7/w7_control.py` (pure-stdlib standalone `3`-fault control, exits `1` with `0` stderr
    under both `python3 -B` and `python3 -I -B`),
  - `relays/agy_2026-12-15_w7/w7_countercheck.py` (disjoint verification via Cartesian `R^{1,3}` and `5D`
    hyperboloid immersions, conformal-time ODE, `s = sinh(u/L)` substitution, `F_3` Gaussian elimination, and
    pure-`Fraction` arithmetic in `Q[w]/(w^2 + w + 1)` -> `PASS`, `0` discrepancies),
  - `relays/agy_2026-12-15_w7/make_w7_plate_data.py` -> `w7_dimension_gate_profiles.plate_data.json` (`0` issues
    under `plate.py:seat_data_problems`).
- **Roadmap target:** `docs/THE_ROADMAP_2026-12-01.md` Step 7 (*"The dimension gate: where the fourth dimension
  comes from, or a proved obstruction"*), directly resolving the choice boundary posed in `chat1`'s `A107` cold
  read of `Q0159` and completing the picture alongside `Q0193` (static cusp-lapse no-go) and `physical_milne_probe`
  (Milne conformal transport).

---

## Executive Verdict (Two-Branch Closure of Step 7)

1. **Branch 7-I (Holonomy-Cone Realization & Signature Selection):** A hyperbolic `3`-manifold's holonomy `Gamma ->
   PSL(2, C) = SO^+(1, 3)` canonically acts on Hermitian `2 x 2` Minkowski space `Herm_2(C) = R^{1, 3}` (`det X =
   T^2 - X_1^2 - X_2^2 - X_3^2`). Moreover, under the unified warped Einstein equations `R_{ab} = Lambda g_{ab}` on
   `ds_4^2 = sigma du^2 + f(u)^2 h_3` (`Ric(h_3) = -2 h_3`, `sigma in {-1, +1}`), **imposing the scale-free vacuum
   `Lambda = 0` algebraically forces Lorentzian signature `sigma = -1`** (obstructing Euclidean `sigma = +1` via
   `(f')^2 = -1`) and uniquely locks onto the Riemann-flat Milne cone `f(u) = +- u`. On `m004`, this realization
   costs **exactly `3` structural postulates** (cone-arena promotion `H^3 -> I^+`, scale-free `Lambda = 0`, radial
   `tau = sqrt(det X)` read as time) plus **`2` discrete bits** (`Z/2Z` cone half `I^+ / I^-`, `Z/2Z = H^1(m004;
   Z/2Z)` `SL(2, C)` spin lift), while fixing **`0` continuous scales** and remaining identical across every
   hyperbolic `3`-manifold.
2. **Branch 7-II (Class-Wide Metric & Topological Obstructions):**
   - **Global Static Hyperbolic NEC No-Go:** Any homogeneous static hyperbolic slice `a(t) = a_0 > 0` in `4D`
     Einstein gravity forces `rho + p = -2 / a_0^2 < 0` independently of `Lambda in R`, strictly violating the Null
     Energy Condition (`NEC`) for every `Lambda` and every `a_0 > 0` (global companion to `Q0193`'s static
     cusp-lapse obstruction).
   - **Euclidean `Lambda >= 0` Warped Obstruction:** No real warped Euclidean hyperbolic vacuum solution `R_{ab} =
     Lambda g_{ab}` exists for any `Lambda >= 0`; the unique real Euclidean vacuum branch (`Lambda = -3 / L^2 < 0`,
     `f(u) = L cosh(u / L)`) leaves both `L` and the finite collar span `L_4` completely unfixed.
   - **Backreacting Boundary Radiation Singularity:** Any nonzero trace-free radiation density `rho = C_rad / a^4`
     (`p = rho / 3`, `C_rad > 0`, `Lambda = 0`) breaks vacuum Milne into the singular expanding cosmology `a(t) =
     sqrt(t^2 + 2 sqrt(C_rad / 3) t)` (`K = 8 C_rad^2 / (3 a^8)` diverging as `t^{-4}` at `t -> 0+`, `a'(t) > 1`
     everywhere, zero static equilibrium radius, free initial constant `C_rad`).
   - **Topological Double-Gluing Scale/Signature Blindness (`Q0225`):** The untwisted `Z/3Z` BF / Dijkgraaf–Witten
     partition sum `Z_BF(g) = (1 / 3) |Hom(D(g), Z/3Z)|` on all `98` signed torus gluings `+- S^n` (`-24 <= n <=
     24`) cleanly separates `3 | n` (`34` gluings at `Z_BF = 1`) from `3 \nmid n` (`64` gluings at `Z_BF = 1 / 3`)
     while remaining identically independent of both signature `sigma` and every continuous length scale.

---

## Pre-Registration Outcome & Exact Discrepancy Note

- **Every prediction across `D1`–`D4` held verbatim**, with one transparent display-sign typo caught during
  symbolic computation in `D1`:
  - `EXPECTATIONS_AGY_W7.md` (`D1.1`) wrote the intermediate spatial Ricci display as `R_{ij} = (-2 + sigma (f f''
    + 2 (f')^2)) h_{ij}`, whereas the exact symbolic Ricci tensor computed by `w7_dimension_action_producer.py` has
    a **minus** sign:
    `R_{ij} = (-2 - sigma (f f'' + 2 (f')^2)) h_{ij}` (`R_{uu} = -3 f'' / f`).
  - Crucially, the reduced first integral `f'(u)^2 + sigma (1 + Lambda f(u)^2 / 3) = 0`, the Euclidean `Lambda >=
    0` obstruction, all four vacuum/radiation/static branches, and every falsifier in `EXPECTATIONS_AGY_W7.md`
    matched the exact symbolic derivation with **`0` residuals**.

---

## Module-by-Module Exact Results

### `D1` — Unified Signature-Warped `4D` Hyperbolic Einstein Classification
Computed symbolically in `SymPy` from `g = diag(sigma, f(u)^2, f(u)^2 e^{-2r}, f(u)^2 e^{-2r})` (`sigma^2 = 1`):
- Exact Ricci components: `R_{uu} = -3 f'' / f`, `R_{ii} / h_{ii} = -2 - sigma (f f'' + 2 (f')^2)` (`0`
  off-diagonal nonzero entries).
- Eliminating `f'' = -(sigma Lambda / 3) f` from `R_{uu} = Lambda sigma` yields the exact first integral `f'(u)^2 +
  sigma (1 + Lambda f(u)^2 / 3) = 0`.
- **Vacuum `Lambda = 0` (`f'(u)^2 = -sigma`):**
  - Lorentzian (`sigma = -1`): `f(u) = u` gives **`0 / 256` nonzero Riemann components**, **`0 / 16` nonzero Ricci
    components**, and **`K = 0`** (verified independently by explicit global isometric immersion of `ds^2 = -d
    tau^2 + tau^2 h_3` into flat Cartesian `R^{1, 3}`).
  - Euclidean (`sigma = +1`): `f'(u)^2 + 1 = 0` has **`0` real roots** (and `f'(u)^2 + 1 + (Lambda / 3) f^2 >= 1`
    for all `Lambda >= 0`).
- **Vacuum `Lambda != 0` (`0` Ricci residuals, `K = 24 / L^4`, independently verified via `5D` ambient hyperboloid
  immersions in `R^{1, 4}` and `R^{2, 3}`):**

| Branch | `sigma` | `Lambda` | Exact `f(u)` | Ricci residuals | Kretschmann `K` | Free scale |
|---|---|---|---|---:|---|---|
| Lorentzian `dS_4` | `-1` | `+3 / L^2` | `L sinh(u / L)` | `0` | `24 / L^4` | `L > 0` |
| Lorentzian `AdS_4` | `-1` | `-3 / L^2` | `L sin(u / L)` | `0` | `24 / L^4` | `L > 0` |
| Euclidean `H^4` | `+1` | `-3 / L^2` | `L cosh(u / L)` | `0` | `24 / L^4` | `L > 0` |

- **Global Static Hyperbolic NEC Obstruction (`sigma = -1`, `f(u) = a_0 > 0`):**
  - Exact Friedmann densities: `rho = -3 / a_0^2 - Lambda`, `p = 1 / a_0^2 + Lambda`, giving **`rho + p = -2 /
    a_0^2 < 0`** (`d(rho + p)/d Lambda = 0`).
- **Backreacting Trace-Free Radiation (`sigma = -1`, `Lambda = 0`, `p = rho / 3`, `rho = C_rad / a^4`, `C_rad > 0`):**
  - Exact solution `a(t) = sqrt(t^2 + 2 sqrt(C_rad / 3) t)` satisfies `G^0_0 = -C_rad / a^4`, `G^i_i = +C_rad / (3
    a^4)`, **`R = 0`**, **`K(t) = 8 C_rad^2 / (3 a(t)^8) = 216 C_rad^2 / (t^4 (2 sqrt(3 C_rad) + 3 t)^4)`**, and
    `(a'(t))^2 - 1 = C_rad / (t (2 sqrt(3 C_rad) + 3 t)) > 0` strictly for all `t > 0` (`0` equilibrium point).
  - Independently verified in conformal time `eta` via `a(eta) = sqrt(C_rad / 3) sinh(eta)` and `t(eta) =
    sqrt(C_rad / 3) (cosh(eta) - 1)`.
  - At `C_rad = 3`, `a(t)^2 = t (t + 2)` and `K(t) = 24 / (t (t + 2))^4` (e.g., `t = 1`: `a^2 = 3`, `rho = 1 / 3`,
    `K = 8 / 27`; `t = 2`: `a^2 = 8`, `rho = 3 / 64`, `K = 3 / 512`; `t = 12`: `a^2 = 168`, `rho = 1 / 9408`, `K =
    1 / 33191424`).

### `D2` — Transverse Collar `X_4 = M_3 x [0, L_4]` Conformal-Weight & Free-Modulus No-Go
- Under `g_{ab} -> c^2 g_{ab}` (`c > 0`), symbolic `4D` computation confirms `0` change in `R_{ab}` and `G_{ab}`,
  exact Einstein–Hilbert scaling `(sqrt(|g|) R)(c^2 g) / (sqrt(|g|) R)(g) = c^2`, and exact Yang–Mills conformal
  invariance across all `6` index pairs (`[1, 1, 1, 1, 1, 1]`).
- For `u`-independent `3D` curvature `2`-forms on Euclidean `X_4 = M_3 x [0, L_4]`, the radial measure is `1 / f(u)`:
  - Flat product collar (`f = 1`): `I_YM(L_4) = L_4`.
  - Unique Euclidean vacuum `H^4` foliation (`f(u) = L cosh(u / L)`): `I_YM(L_4) = 2 atan(tanh(L_4 / (2 L))) =
    atan(sinh(L_4 / L))`, with derivative `d I_YM / d L_4 = 1 / (L cosh(L_4 / L)) > 0` everywhere (`limit_{L_4 ->
    oo} = pi / 2`, zero stationary point fixing `L_4`).

### `D3` — Double-Gluing (`Q0225`) `Z/3Z` Discrete Topological Partition Sum
- Across all `98` signed torus gluings `g = +- S^n` (`-24 <= n <= 24`, `S = ((2, 1), (-1, 0))`, `Lambda = <(1, 0),
  (3, -3)>`), direct `mod 3` character enumeration and independent `F_3` Gaussian elimination give:
  - `34` gluings (`3 | n`) with `|Hom(D(g), Z/3Z)| = 3` -> **`Z_BF = 1`**,
  - `64` gluings (`3 \nmid n`) with `|Hom(D(g), Z/3Z)| = 1` -> **`Z_BF = 1 / 3`**,
  - **Exact `4D` BF action density invariance:** Symbolic evaluation of `L_BF = sqrt(|det(g)|) * (1 / sqrt(|det(g)|)) B_{01} F_{23}` under `g -> c^2 g` and `sigma in {-1, +1}` confirms ratio `L_BF(c^2 g, sigma) / L_BF(g, +1) = 1`, `d L_BF / dc = 0`, and `L_BF(sigma = -1) - L_BF(sigma = +1) = 0` (metric-scale and signature blind).

### `D4` — Exact `m004` `SL(2, Z[omega])` Holonomy Cone & Step 7 Choice-Count Ledger
- Over `Q(sqrt(-3))` (`omega = (-1 + i sqrt(3)) / 2`, independently cross-checked in pure-`Fraction` `Q[w] / (w^2 +
  w + 1)`), `A = [[1, 1], [0, 1]]` and `B = [[1, 0], [-omega, 1]]` satisfy `det A = det B = 1`, `W A == B W` (`W =
  A B^{-1} A^{-1} B`), and canonical longitude `L_lon = rev(W) W = [[-1, -2 i sqrt(3)], [0, -1]]` commuting with
  `A`, with `tr(A) = +2`, `tr(L_lon) = -2`, and `tau_cusp = 2 i sqrt(3)`.
- On `Herm_2(C) = R^{1, 3}`, all `6` tested words `{A, B, W, L_lon, AB, AB^{-1}}` preserve Hermiticity, preserve
  `det(X) = T^2 - X_1^2 - X_2^2 - X_3^2`, preserve the future light cone `I^+` (`det(Lambda) = 1`, exact
  orthochronous entries `Lambda_{00} = 3/2, 3/2, 5/2, 7, 3, 2`), commute identically with positive dilations `X ->
  c X` (`0` dilation-breaking generators), and yield identical `SO^+(1, 3)` matrices under `M -> -M`.
- Both `SL(2, C)` spin lifts (`H^1(m004; Z/2Z) = Z/2Z`: `s = +1` giving `tr(A) = +2`, `s = -1` giving `tr(A) = -2`)
  satisfy `W A == B W`, preserve `tr(L_lon) = -2`, and induce the exact same Lorentz action on spacetime.
- **Exact Branch 7-I Cost:** `3` structural postulates (`cone_arena_promotion_H3_to_I_plus`,
  `scale_free_principle_Lambda_eq_0`, `radial_coordinate_tau_identified_as_time`) + `2` discrete bits
  (`cone_half_I_plus_vs_I_minus_Z2`, `SL2C_spin_lift_H1_m004_Z2`), with `0` fixed continuous scales.

---

## Verification Ledger

- **Standalone `3`-fault control (`w7_control.py`):** Exits `1` with `0` bytes on `stderr` under both `python3 -B`
  and `python3 -I -B`, catching: (1) static hyperbolic NEC violation `rho + p = -1/2 < 0`, (2) backreacting
  radiation breaking vacuum Milne (`G^0_0 = -3/64 != 0`), and (3) Euclidean `Lambda = 0` slope obstruction `(f')^2
  + 1 >= 1 > 0`.
- **Disjoint countercheck (`w7_countercheck.py`):** `D1_diffs=0 D2_diffs=0 D3_diffs=0 D4_diffs=0`, `PASS (0
  discrepancies, 0 of 19)`.
- **`M45` plate data (`w7_dimension_gate_profiles.plate_data.json`):** `5` exact integer series, `0` JSON floats,
  `plate.py:seat_data_problems == []`.

0 of 19.
