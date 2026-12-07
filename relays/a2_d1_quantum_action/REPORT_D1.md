# Option D Stage 1 (`A2-D1-QUANTUM-ACTION`, `0 of 19`) — Native Quantum Invariants, Cusp Holonomy & Step 3 Boundary Action

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-07`
- **Pre-registered expectations:** [`EXPECT_D1.md`](EXPECT_D1.md) (committed prior at `7a8b85fa9`)
- **Script / Output / SHA-256:** [`a2_d1_quantum_action.py`](a2_d1_quantum_action.py) -> [`d1_quantum_action_out.json`](d1_quantum_action_out.json) (`sha256: c109f2612ea829597f2dc7fa0e75232b8530799114fd8735d7ad4c34704decfc`, `10.58s`)
- **`plate-data/1` Figure (`0` problems in `plate.py:seat_data_problems`):** [`d1_mirror_gap_vs_twisted_mahler_plate.json`](d1_mirror_gap_vs_twisted_mahler_plate.json)
- **Firewall & Guardrails:** Strictly `0 of 19`, zero Frame C, zero SM numbers, zero RNG, Guardrail #1 (`0` embedded target coordinates), Guardrail #3 (`U(2)` Haar basis-scrambling + column-deletion max error `<= 9.86e-14 < 1e-12` across all `8` `2T`-carrying manifolds).

---

## 1. Module D1 — Full $t$-Dependent Twisted `2T < SU(2)` Alexander Polynomials $\Delta_{M,\rho}(t)$

Computed exact Laurent polynomials $\Delta_{M,\rho}(t)$ via `N = 256` circle FFT (`r_ext = 1.03`), checked polynomial fidelity on `r = 0.94`, verified $U(2)$ unitary basis-scrambling (`6` deterministic non-trivial unitaries) and column-deletion invariance, and extracted exact degree, monicity, `t = 1` zero-mode multiplicity, palindrome chirality check, and exact root-product twisted Mahler measure $M(\Delta_{M,\rho})$.

| Manifold | `2T` Classes | `U(2)` / Col Max Err | $\deg \Delta_{M, 2T}$ | Lead Abs | `ord_{t=1}` | Palindrome Err | $M(\Delta_{M, 2T})$ | Unit-Circle `[min, max]` |
|---|---:|---|---:|---:|---|---:|---:|---|
| **`m004`** | 4 | `1.87e-14` / `0.0` | `2` | `1.0` | `[2, 2, 0, 0]` | `0.0` | **`1.00000000`** | `[0.0, 4.0]` |
| **`m015`** | 0 | — | — | — | — | — | — | — |
| **`m016`** | 0 | — | — | — | — | — | — | — |
| **`s447`** | 4 | `3.64e-14` / `8.88e-15` | `34` | `1.0` | `[0, 0, 0, 0]` | `0.0` | **`1.64861781`** | `[0.000357, 16.597486]` |
| **`m003`** | 4 | `3.33e-15` / `0.0` | `2` | `1.0` | `[0, 0, 0, 0]` | `0.0` | **`1.00000000`** | `[0.000871, 2.0]` |
| **`m207`** | 20 | `1.83e-14` / `0.0` | `2` | `1.0` | `{0, 2}` | `0.0` | **`1.00000000`** | `[0.0..0.000871, 2.0..4.0]` |
| **`m266`** | 4 | `8.17e-14` / `8.7e-14` | `78` | `1.0` | `[0, 0, 0, 0]` | `0.0` | **`1.76094059 / 1.76094060`** | `[0.003555, 16.441905]` |
| **`s136`** | 4 | `5.33e-14` / `2.13e-14` | `46` | `1.0` | **`[2, 0, 0, 2]`** | `0.0` | **`1.79016655`** | `[6.7e-05, 17.439033]` |
| **`s560`** | 4 | `6.57e-14` / `3.73e-14` | `58` | `1.0` | `[0, 0, 0, 0]` | `0.0` | **`1.81346625`** | `[0.006084, 14.178807]` |
| **`s850`** | 4 | `9.86e-14` / `2.04e-14` | `22` | `1.0` | `[0, 0, 0, 0]` | `0.0` | **`2.01559597`** | `[0.005533, 8.279723]` |

**Key findings (`D1`):**
1. **Exact `2d - 2` (`4g - 2`) degree law & universal monicity across all 6 `H_1 = Z` `2T`-manifolds:** Every single one obeys $\deg \Delta_{M, 2T} = 2 \deg \Delta_M - 2$ (`m004: 2`, `s850: 22`, `s447: 34`, `s136: 46`, `s560: 58`, `m266: 78`), with `lead = 1.0` and `palindrome_err = 0.0`.
2. **Untwisted vs. Twisted Mahler Inversion (`m004` vs `s850`):**
   - `m004` has untwisted $M(\Delta) = \varphi^2 = 2.61803399$, yet its `2T`-twisted polynomials collapse completely to $(t - 1)^2$ (`tr_mer = +1.0`) and $(t + 1)^2$ (`tr_mer = -1.0`), with trivial twisted Mahler measure **`M_tw = 1.0`**.
   - Conversely, **`s850`** had untwisted cyclotomic $M(\Delta) = 1.0$, yet twisting by `2T` promotes it to the **highest twisted Mahler measure in the cohort (`2.01559597`)**!
3. **`s136` matches `m004`'s $t=1$ zero-mode jump (`ord_{t=1} = 2`) while retaining hyperbolic twisted dynamics:** Both `m004` and `s136` carry an exact double zero $(t - 1)^2$ on their `tr_mer = +1.0` classes (`s136`: `poly = [1, -1, 0, 1, ..., 1, 0, -1, 1]`, `M_tw = 1.79016655`), whereas `s447, s560, m266, s850` stay non-vanishing at $t=1$.

---

## 2. Module D2 — 420-Digit Cusp Holonomy $\tau_{\text{cusp}}(M)$, Mirror-Wall Breaking & 1-Loop Step 3 Free Energy

Extracted exact 420-digit gluing shapes (`residual < 1e-250`) directly from `origin/main:data/census/census_le6_one_cusped.json` `.tri` triangulations (`zero` SnapPy) and reduced $\tau_{\text{cusp}}(M) = H_l / H_m$ into $\{0 \le \operatorname{Re}\tau \le 1/2, |\tau| \ge 1\}$ alongside the zero-parameter 1-loop torus spectral free energy $F_{1\text{-loop}}(\tau) = -\ln(\operatorname{Im}(\tau)^{1/2}|\eta(\tau)|^2)$.

- **Canonical FD critical baselines (`grad_F_norm = 0.0`):**
  - $\rho = e^{i\pi/3} = (0.5, 0.866025)$: **Global minimum**, `F_1loop = 0.51675964`, Hessian `[+0.33333333, +0.33333333]`.
  - $i = (0.0, 1.0)$: **Saddle**, `F_1loop = 0.52734414`, Hessian `[-0.14910566, +0.64910566]`.

| Manifold | $\tau_{\text{FD}} = (\operatorname{Re}\tau, \operatorname{Im}\tau)$ | Mirror-Wall Gap | Breaks Wall (`0` extra bit)? | $F_{1\text{-loop}}(\tau_{\text{FD}})$ | $\|\nabla F_{1\text{-loop}}\|$ (`dF/dy`) | 2D Hessian Eigs | Ray Min $y^*$ (`d2F/dy2`) |
|---|---|---:|:---:|---:|---|---|---|
| **`m004`** | `(0.000000, 3.464102)` | `0.000000` | False (`Re=0` wall) | 1.19257270 | `0.37926120` (`+0.37926120`) | `[-3e-8, +0.04166669]` | `1.001` (`+0.647163`) |
| **`m015`** | `(0.490245, 2.979447)` | `0.009755` | **True** | 1.01416595 | `0.35578250` (`+0.35578250`) | `[+5.8e-7, +0.05632409]` | `0.872585` (`+0.337024`) |
| **`m016`** | `(0.215080, 1.307141)` | **`0.215080`** | **True** | 0.55061413 | `0.14038507` (`+0.14034566`) | `[-0.00606846, +0.29870257]` | `0.977596` (`+0.558135`) |
| **`s447`** | `(0.057940, 1.585359)` | `0.057940` | **True** | 0.59977483 | `0.20765859` (`+0.20765849`) | `[-0.00349191, +0.20242852]` | `0.999320` (`+0.640301`) |
| **`m003`** | `(0.500000, 0.866025)` | `0.000000` | False (`Re=1/2, |t|=1`) | **0.51675964** | **`0.00000000`** (`0.0`) | `[+0.33333333, +0.33333333]` | `0.867025` (`+0.333830`) |
| **`m207`** | `(0.142857, 0.989743)` | `0.000000` | False (`|tau|=1` wall) | 0.52586422 | `0.01991881` (`+0.00284554`) | `[-0.11904365, +0.62946031]` | `0.990743` (`+0.606405`) |
| **`m266`** | `(0.110261, 1.241808)` | `0.110261` | **True** | 0.54255400 | `0.11705301` (`+0.11700687`) | `[-0.02598663, +0.35022261]` | `0.994903` (`+0.622606`) |
| **`s136`** | `(0.381750, 1.578924)` | `0.118250` | **True** | 0.59827838 | `0.20738258` (`+0.20738216`) | `[+0.00282243, +0.19773918]` | `0.925266` (`+0.410741`) |
| **`s560`** | `(0.479797, 1.365119)` | `0.020203` | **True** | 0.55878033 | `0.15967699` (`+0.15967671`) | `[+0.01471954, +0.25358553]` | `0.878379` (`+0.341311`) |
| **`s850`** | `(0.188324, 1.198533)` | `0.188324` | **True** | 0.53740606 | `0.10407035` (`+0.10388260`) | `[-0.01993235, +0.36800505]` | `0.983107` (`+0.577823`) |

**Key findings (`D2`):**
1. **Chiral manifolds dissolve `Q0147`'s Mirror Wall without any extra mirror bit:** `m004` (`0.0, 2\sqrt{3}`), `m003` ($\rho$), and `m207` (`|\tau|=1`) all lie exactly on $\mathrm{GL}(2,\mathbb{Z})$ mirror walls (`wall_gap = 0.0`), whereas all `7` chiral manifolds sit strictly in the fundamental-domain interior (`wall_gap = 0.009755..0.215080`, led by `m016`, `s850`, `s136`, `m266`, `s447`, `s560`).
2. **Genuine Step 3 No-Go for deep-cusp stabilization from 1-loop flat torus torsion alone:** On every manifold, `m003` uniquely realizes the global FD minimum ($\rho$, `|grad| = 0`), while `F_1loop` increases monotonically above `y ~ 1.0` (`dF/dy > 0` across all `7` deep points, `m004` sitting highest at `1.19257270`). Any genuine dynamical selection of a high cusp height $y > 1$ therefore requires an explicit opposing bulk/torsion/boundary-flux term beyond $F_{1\text{-loop}}(\tau)$.

---

## 3. Module D3 — Finite-Quotient Quantum Partition Function & Specific-Heat Peaks (`2T` & `PSL(2, 7)`)

Evaluated exact symmetric Cayley Laplacian spectra $\Delta_G$ and thermal Schottky peaks $C_V^{\max}$ across `2T` (`24` states) and `PSL(2, 7)` (`168` states):
- **`s447` is uniquely degenerate across all `4` `2T` classes:** `n_distinct_spectra = 1` (`spectral_gap = 1.438447`, `cv_peak = 1.974914` at `beta_peak = 1.4456`, `F(1) = -0.809731`), while its `PSL(2, 7)` quotient spreads widest (`spectral_gap = 0.171573..0.649827`, `cv_peak = 1.08837..2.949795`, lowest `F(1) = -3.239007`).
- **`s560` shifts both `2T` spectral sectors:** `spectral_gap = 1.55051` / `1.267949`, `max_eig = 6.44949` / `6.0`, lower `cv_peak = 1.862649` / `1.644944` vs `{m004, s136, m266, s850}` (`1.974914` / `1.849459`).
- **`m207` (`20` `2T` classes, `8` distinct spectra):** High-temperature shift (`beta_peak = 0.7976..0.8973`, `spectral_gap = 2.627719..3.627719`, `cv_peak = 2.01142..2.651369`).
