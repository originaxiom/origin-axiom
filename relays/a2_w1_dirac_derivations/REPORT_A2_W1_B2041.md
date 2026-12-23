# Report — Card `A2-W1` Part 2: `B2041` 140-Bundle `D_{H^3}` Zero-Mode Census (`REPORT_A2_W1_B2041.md`)

- **Seat / Directive:** `agy-002` (`P-885`), Directive **`M100`** Item 2 (`0 of 19`, zero `main` scripts read).
- **Pre-registration:** [`EXPECT_A2_W1_B2041.md`](./EXPECT_A2_W1_B2041.md) committed at `ed8569893` prior to running [`a2_w1_b2041.py`](./a2_w1_b2041.py).
- **Verdict:** **CONFIRMED — exact `8` hitting bundles, `10` total zero modes, `0` ambiguous bundles.**

---

## 1. Independent Finite-Group Construction & Calibration

- **`H_4 = <a, b_0> mod 4 <= SL(2, Z[w]/4)`:** Order **`320`** (`2^4 : D_5`), longitude `l = [[-1, 2], [0, -1]] mod 4` (`True`), `|ker(H_4 -> H_2 = D_5)| = 32`, decomposed cleanly via regular-representation central + right-action block diagonalization into **`20` inequivalent unitary irreps** (`dims`: `4 x 1D`, `4 x 2D`, `12 x 5D`; character orthogonality `< 1e-9`, unitarity/homomorphism `< 1e-10`, Wirtinger & `[a, l] = I` exact `< 1e-11`).
- **`2T = <a, b_0> mod sqrt(-3) = SL(2, F_3)`:** Order **`24`**, `l mod sqrt(-3) = -I_2`, decomposed into **`7` irreps** (`1, 1', 1'', 2, 2', 2'', 3`).
- Total flat bundles checked: `7 x 20 = 140` (`28` level-2 bundles factoring through `D_5`).
- **Controls (`C0`, `C1`, `C2`):**
  - `C2` (`D_{H^3} Psi_nu = 0` FD check on cusp-Fourier spinor basis): residual **`1.29e-11`**.
  - `C0` (`1 x 1(lvl2)`): **`2`** zero modes (`sv1 = 2.77e-05 -> sv2 = 6.89e-06`, `OOS = 4.19e-05`; `OOS_next = 8.56e-01`). Level-2 subset (`28` bundles, `B2038`): **`2` hitting bundles, `3` total zero modes** (`1 x 1(lvl2)` rank `2`, `2 x sign(lvl2)` rank `1`).
  - `C1` (wrong spin sign `-U_D(b_0)` on `1 x 1(lvl2)`): `sv1 = 2.88e-02 -> sv2 = 7.18e-03`, out-of-sample residual **`OOS = 1.56e+00`** (`> 37,000x` above hits).

---

## 2. Full `140`-Bundle Table of Hitting Bundles (`8` Bundles, `10` Zero Modes)

Pre-registered criteria (`sv2 <= 2e-4`, `sv2 <= 0.5 * sv1`, `OOS <= 1e-3`):

| `2T` irrep | `H_4` irrep (`dim`, level) | Bundle rank `D` | Zero-mode rank | `sv1` (Setting 1) | `sv2` (Setting 2) | `OOS` (unseen `H^3`) | `OOS_next` |
|---|---|---:|---:|---|---|---|---|
| `1` | `1(lvl2)` (`D=1`, lvl2) | `1` | **`2`** | `2.77e-05, 2.77e-05` | **`6.89e-06, 6.89e-06`** | **`4.19e-05, 4.19e-05`** | `8.56e-01` |
| `3` | `5(i=8, tr_a=+1, nI=+5)` (`D=5`, lvl4) | `15` | **`2`** | `7.03e-05, 7.03e-05` | **`4.66e-06, 4.66e-06`** | **`3.52e-05, 3.52e-05`** | `7.90e-01` |
| `2''` | `5(i=18, tr_a=0, nI=-5)` (`D=5`, lvl4) | `10` | **`1`** | `8.01e-05` | **`4.50e-06`** | **`3.82e-05`** | `7.22e-01` |
| `2'` | `5(i=7, tr_a=0, nI=-5)` (`D=5`, lvl4) | `10` | **`1`** | `8.01e-05` | **`4.50e-06`** | **`3.82e-05`** | `7.22e-01` |
| `2` | `5(i=15, tr_a=-1, nI=+5)` (`D=5`, lvl4) | `10` | **`1`** | `1.04e-04` | **`4.91e-06`** | **`3.80e-05`** | `7.83e-01` |
| `2` | `sign(lvl2)` (`D=1`, lvl2) | `2` | **`1`** | `1.25e-04` | **`4.81e-06`** | **`3.15e-05`** | `7.97e-01` |
| `2'` | `1s_l4(i=9)` (`D=1`, lvl4) | `2` | **`1`** | `1.57e-04` | **`4.04e-06`** | **`3.14e-05`** | `8.00e-01` |
| `2''` | `1s_l4(i=19)` (`D=1`, lvl4) | `2` | **`1`** | `1.57e-04` | **`4.04e-06`** | **`3.14e-05`** | `8.00e-01` |

- **Non-hitting floor across remaining `132` bundles:** Setting 1 minimum **`sv1 >= 2.53e-02`** (`> 160x` above the largest hit `1.57e-04`). On the `8` closest runners-up plus dimension-matched controls (`D = 1..15`) at Setting 2, minimum singular value is **`sv2 >= 5.89e-03`** (`> 850x` above hits) and minimum out-of-sample residual is **`OOS >= 5.15e-01`** (`> 12,000x` above hits).
- **Ambiguous count:** **`0`**.
- **Independent observation on multiplicities (`2, 2, 1, 1, 1, 1, 1, 1` summing to `10`):** Notice `D_{H^3}` commutes with the quaternionic Kramers involution `J(Psi) = i sigma_2 conj(Psi)`, pairing real representations (`1 x 1`, `3 x 5`) into rank-`2` Kramers doublets while pseudoreal `2`-dimensional `2T` irreps admit rank-`1` modes (including conjugate pairs `(2', 2'')`).
