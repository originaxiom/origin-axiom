# Fair Topology-First Root Comparator (`A2-STEP4-COMPARATOR`, Roadmap Step 4) — Observed Results (`0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-07`
- **Pre-registered expectations:** [`EXPECT_STEP4_COMPARATOR.md`](EXPECT_STEP4_COMPARATOR.md) (committed at `03ad83e1e` prior to run)
- **Script / Output / SHA-256:** [`a2_step4_comparator.py`](a2_step4_comparator.py) -> [`step4_comparator_out.json`](step4_comparator_out.json) (`sha256: cd5f4f8b95b159216ef0d80beb37fdb16066ff823baf29fb1c429f78610aa18b`, `3.93s`)
- **`plate-data/1` Figure (`0` validation issues in `plate.py:seat_data_problems`):**
  - [`step4_vol_vs_mahler_plate.json`](step4_vol_vs_mahler_plate.json)
- **Firewall:** Strictly `0 of 19`, zero Claim Cards, zero `Frame C`, zero fibration assumed, zero physics fitting. Executed solely over [`a2_frozen_census_1199_proj.json`](../a2_m81_frozen_census_refiles/a2_frozen_census_1199_proj.json).

---

## 1. Side-by-Side Comparison Across All 10 Root Candidates

Every manifold was run through the identical three-stage pipeline:
1. **Exact Fox Alexander topology** ($H_1$, degree, monicity $\Delta(0)=\pm 1$, Mahler measure $M(\Delta_M)$);
2. **Exact Thurston gluing geometry** (`gluing_rect` complex shapes $z_j$ with all $\operatorname{Im} z_j > 0$, volume $\operatorname{Vol}(M)$, and $S_3$-orbit mirror distance $d_{\text{mir}}$ between $\{z_j\}$ and $\{1/\overline{z_j}\}$, where `0.0` indicates shape-level amphichirality);
3. **Finite & $SU(2)$ `2T` representation tower** (`Aut(G)`-orbit counts onto `D_5`, `BD_5`, `2T`, `A_5`, `PSL(2, 7)` plus exact `2T < SU(2)` twisted Fox Reidemeister torsion $\tau_{2T}$ at $t=1$ and meridian trace $\operatorname{tr} \rho(m)$).

| Manifold | Tets | $H_1$ | $\deg \Delta$ | Monic | $M(\Delta_M)$ | $\operatorname{Vol}(M)$ | Gluing Res (`pos`) | $d_{\text{mir}}$ | `D_5` | `BD_5` | `2T` | `A_5` | `PSL(2,7)` |
|---|---:|---|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`m004`** | 2 | $\mathbb{Z}$ | 2 | True | 2.61803399 | 2.029883 | `1.18e-15` (`True`) | 0.0 | 1 | 1 | 2 | 0 | 4 |
| **`m015`** | 3 | $\mathbb{Z}$ | 2 | False | 2.00000000 | 2.828122 | `9.06e-13` (`True`) | 0.2821269634 | 0 | 0 | 0 | 1 | 2 |
| **`m016`** | 3 | $\mathbb{Z}$ | 10 | True | 1.17628082 | 2.828122 | `2.43e-14` (`True`) | 0.2821269634 | 0 | 0 | 0 | 1 | 2 |
| **`s447`** | 6 | $\mathbb{Z}$ | 18 | True | 1.44725882 | 4.765709 | `5.24e-12` (`True`) | 0.2030513513 | 1 | 1 | 2 | 1 | 4 |
| **`m003`** | 2 | $\mathbb{Z}/5 + \mathbb{Z}$ | — | — | — | 2.029883 | `6.48e-12` (`True`) | 0.0 | 0 | 0 | 2 | 0 | 2 |
| **`m207`** | 4 | $\mathbb{Z}/3 + \mathbb{Z}/3 + \mathbb{Z}$ | — | — | — | 4.059766 | `1.16e-15` (`True`) | 0.0 | 1 | 1 | 10 | — | — |
| **`m266`** | 5 | $\mathbb{Z}$ | 40 | True | 1.32920287 | 4.274168 | `1.11e-14` (`True`) | 0.1997444561 | 1 | 1 | 2 | 0 | 0 |
| **`s136`** | 6 | $\mathbb{Z}$ | 24 | True | 1.30648454 | 4.179145 | `1.38e-15` (`True`) | 0.3668487219 | 1 | 1 | 2 | 0 | 3 |
| **`s560`** | 6 | $\mathbb{Z}$ | 30 | True | 1.37035336 | 4.995583 | `1.35e-15` (`True`) | 0.1762893873 | 1 | 1 | 2 | 1 | 4 |
| **`s850`** | 6 | $\mathbb{Z}$ | 12 | True | 1.00000000 | 5.468920 | `4.69e-13` (`True`) | 0.1883886309 | 1 | 1 | 2 | 1 | 0 |

*(For `3`-generator `m207`, `A_5` and `PSL(2, 7)` exhaustive triple enumeration is omitted (`None`); `D_5 = 20`, `BD_5 = 40`, `2T = 240` surjections were enumerated exhaustively. Note `D_5 = 1`, `BD_5 = 1`, `2T = 2`, `A_5 = 1`, `PSL(2,7) = 4` orbits correspond to `20`, `40`, `48`, `120`, `1344` surjections respectively.)*

---

## 2. Exact `2T < SU(2)` Twisted Torsion & Meridian Trace Spectrum (`t = 1`)

| Manifold | Conjugacy Classes in `2T` | $\tau_{2T}$ at $t=1$ | $\operatorname{tr} \rho(m)$ |
|---|---:|---|---|
| **`m004`** | 4 | `[0.0, 0.0, 4.0, 4.0]` | `[1.0, 1.0, -1.0, -1.0]` |
| **`m015`** | 0 | `[]` | `[]` |
| **`m016`** | 0 | `[]` | `[]` |
| **`s447`** | 4 | `[12.0, 4.0, 12.0, 4.0]` | `[-1.0, 1.0, -1.0, 1.0]` |
| **`m003`** | 4 | `[2.0, 2.0, 2.0, 2.0]` | `[1.0, 1.0, 1.0, 1.0]` |
| **`m207`** | 20 | `[4.0, 2.0, 0.0, 2.0, 2.0, 0.0, 2.0, 4.0, 0.0, 4.0, 4.0, 0.0, 0.0, 4.0, 4.0, 0.0, 0.0, 4.0, 0.0, 4.0]` | `[0.0, 1.0, 0.0, -1.0, -1.0, 0.0, 1.0, 0.0, 2.0, -2.0, -2.0, 2.0, 2.0, -2.0, -2.0, 2.0, 0.0, 0.0, 0.0, 0.0]` |
| **`m266`** | 4 | `[2.0, 2.0, 2.0, 2.0]` | `[-1.0, -1.0, 1.0, 1.0]` |
| **`s136`** | 4 | `[0.0, 4.0, 4.0, 0.0]` | `[1.0, -1.0, -1.0, 1.0]` |
| **`s560`** | 4 | `[2.0, 2.0, 2.0, 2.0]` | `[1.0, -1.0, -1.0, 1.0]` |
| **`s850`** | 4 | `[2.0, 2.0, 6.0, 6.0]` | `[-2.0, -2.0, 2.0, 2.0]` |

---

## 3. Direct Intrinsic Comparison (Roadmap Step 4 Verdict, Strictly `0 of 19`)

1. **`m015` ($5_2$ knot complement) and `m016` (Lehmer twin) fail to carry the `D_5 -> BD_5 -> 2T` tower:** Both `m015` and `m016` share identical volume (`2.828122`), chirality (`d_mir = 0.2821269634`), `A_5` (`1` orbit) and `PSL(2,7)` (`2` orbits) surjections, yet both have **`0` surjections onto `D_5`, `BD_5`, and `2T`**. In addition, `m015` has non-monic Alexander polynomial `2t^2 - 3t + 2` (NOT fibred, $M = 2.0$), whereas `m016` is monic of degree `10` with Lehmer minimum $M = 1.17628082$. Neither can supply a `2T` or `BD_5` representation tower.
2. **`s447` and `s560` strictly outrank `m004` on finite-quotient breadth:** Both `s447` and `s560` (`6` tets, monic $H_1 = \mathbb{Z}$) match `m004` on `D_5` (`1`), `BD_5` (`1`), `2T` (`2`), and `PSL(2, 7)` (`4`), **AND carry `A_5` (`1` orbit = `120` surjections), where `m004` has `0`**. Both are chiral (`d_mir = 0.203051` and `0.176289`), with non-vanishing twisted `2T` Reidemeister torsion (`[12.0, 4.0, 12.0, 4.0]` on `s447`; `[2.0, 2.0, 2.0, 2.0]` on `s560`).
3. **`s850` achieves `M(\Delta) = 1.0` (`deg = 12` monic cyclotomic), while `s136` matches `m004`'s vanishing $\tau_{2T} = 0.0$:** `s850` has unit Mahler measure ($1.0$) and parabolic/central meridian trace $\operatorname{tr} \rho(m) = \pm 2.0$ with `PSL(2,7) = 0`. Meanwhile `s136` shares `m004`'s `[0.0, 4.0, 4.0, 0.0]` twisted torsion drop to `0.0` at $t=1$ with `PSL(2,7) = 3`.
4. **`m207` ($4$ tets, $H_1 = \mathbb{Z}/3 + \mathbb{Z}/3 + \mathbb{Z}$, exact $2 \times \operatorname{Vol}(\mathrm{m004}) = 4.059766$) maximizes `2T` (`10` orbits = `240` surjections, `20` classes):** Like `m004`, `m207` is amphichiral (`d_mir = 0.0`) and hits `D_5 = 1, BD_5 = 1`, while carrying five times as many `2T` quotient classes across `tr_mer` values `0, ±1, ±2`.
5. **What uniquely distinguishes `m004` intrinsically — and where the tie breaks:** `m004` is the **smallest orientable amphichiral** (`2` tets, `Vol = 2.029883`, `d_mir = 0.0`) $H_1 = \mathbb{Z}$ hyperbolic knot complement that simultaneously carries `D_5 = 1`, `BD_5 = 1`, `2T = 2`, and `PSL(2, 7) = 4`, with quadratic Mahler measure $\varphi^2 = 2.61803399$ and a `t = 1` twisted torsion drop `[0.0, 0.0, 4.0, 4.0]`. On finite-group richness and non-vanishing `2T` torsion, however, **`s447` and `s560` carry strictly more finite targets (`+A_5`), and `m207` carries `5x` more `2T` classes**. Intrinsic topology/geometry alone therefore places **`{m004, s447, s560, s136, m207}`** in a structured comparator cohort rather than singling out `m004` along every axis.
