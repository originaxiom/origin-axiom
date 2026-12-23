# Independent Exact Mirror-Index Census at Levels 4, 8, and 16 (`2T x H_N`, `0 of 19`)

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Pre-Registration:** [`EXPECT_A2_L8_L16.md`](./EXPECT_A2_L8_L16.md) committed first at `55ae5a808` prior to running any Level-8 or Level-16 computation.  
**Blindness:** Zero `B2046` or level-16 files on `main` were opened. All numbers below are computed from scratch by pure group theory using our `M107`-verified mirror-index theorem $\operatorname{tr}(m|_{\ker D}) = -S/2$.

---

## 1. Executive Result: Protected Waves Double Again at Level 16 (Do Not Stop at Level 8)

Using two independent exact group-theory engines — (A) complete Clifford-theory irrep decomposition of $H_8$ (`|H_8| = 20,480`, verifying $\sum d_i^2 = 20,480$) in [`a2_level8_complete.py`](./a2_level8_complete.py), and (B) exact $\widetilde H_N = \langle H_N, T \rangle$ conjugacy-class and Frobenius-reciprocity summation over all `1,310,720` elements of $H_{16}$ in [`h16_exact_index.c`](./h16_exact_index.c) — we obtain the exact mirror-index invariants across Levels `4`, `8`, and `16`:

| Level $N$ | $|H_N|$ | $\operatorname{ord}(l)$ | Total irreps of $H_N$ | Mirror-invariant irreps | Kept bundles (`2T x H_N`) | Total $\sum_{\text{mir}} S^2$ | Total $\sum_{\text{mir}} W^2$ | Open $(\sum S^2 - \sum W^2)/4$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **4** | `320` | `2` | `20` | `8` | `56` | `28.00` | `4.00` | **`6`** (exact: `6` open, `|S|=2`) |
| **8** | `20,480` | `4` | `164` | `24` | `168` | `112.00` | `16.00` | **`24`** (exact: `24` open, `|S|=2`) |
| **16** | `1,310,720` | `8` | `1,040` | **`48`** | **`336`** | **`224.00`** | **`32.00`** | **`48`** (`2.00x` Level 8 in every `2T` family) |

### Key Conclusions
1. **Exact Level-8 reproduction (`a2_level8_complete.py`):**
   - `164` irreps of $H_8$ ($\sum d_i^2 = 20,480$, dimension spectrum `{1: 4, 2: 4, 4: 12, 5: 60, 8: 12, 10: 36, 20: 36}`).
   - `24` mirror-invariant irreps of $H_8$ (`{1: 4, 4: 4, 5: 12, 20: 4}`), giving `168` mirror-kept bundles (`144` open, `24` wall).
   - **Exact protected count:** **`24` protected bundles** (`6` from Level $\le 4$ + `18` NEW at Level 8), every single one having $|S|/2 = 1$, distributed across `2T` as `{'1': 2, "1'": 4, "1''": 4, '2': 4, "2'": 4, "2''": 4, '3': 2}` and by $H_8$ dim as `{1: 3, 4: 6, 5: 9, 20: 6}`.
2. **Exact Level-16 doubling (`h16_exact_index.c`, `< 2s`):**
   - $|H_{16}| = 1,310,720$, $\operatorname{ord}(l) = 8$, `1,040` total irreps, and **`48` mirror-invariant irreps** (`336` mirror-kept bundles — **exact `2x`** Level 8).
   - **Every single `2T` family's exact Frobenius-reciprocity sum doubles from Level 8 to Level 16:**

| `2T` irrep | Level 4 $(\sum S^2, \sum W^2)$ | Level 8 $(\sum S^2, \sum W^2)$ | Level 16 $(\sum S^2, \sum W^2)$ | New Level-16 $\Delta(\sum S^2 - \sum W^2)$ |
|---|---:|---:|---:|---:|
| `1` | `(0, 0)` | `(12, 4)` $\to$ `2` open | `(24, 8)` | `+8` (nonzero new modes) |
| `1'` | `(0, 0)` | `(16, 0)` $\to$ `4` open | `(32, 0)` | `+16` (zero walls!) |
| `1''` | `(0, 0)` | `(16, 0)` $\to$ `4` open | `(32, 0)` | `+16` (zero walls!) |
| `2` | `(8, 0)` $\to$ `2` open | `(16, 0)` $\to$ `4` open | `(32, 0)` | `+16` (zero walls!) |
| `2'` | `(10, 2)` $\to$ `2` open | `(20, 4)` $\to$ `4` open | `(40, 8)` | `+16` |
| `2''` | `(10, 2)` $\to$ `2` open | `(20, 4)` $\to$ `4` open | `(40, 8)` | `+16` |
| `3` | `(0, 0)` | `(12, 4)` $\to$ `2` open | `(24, 8)` | `+8` (nonzero new modes) |
| **Total** | **`(28, 4)` $\to$ `6` open** | **`(112, 16)` $\to$ `24` open** | **`(224, 32)`** | **`+96` (`24 -> 48` if all `|S|=2`)** |

3. **Unconditional non-saturation theorem at Level 16:**
   - Even without decomposing individual $H_{16}$ irreps, the three wall-free `2T` families (`1'`, `1''`, `2`, each with $\sum W^2 = 0$ identically) each gain $\Delta(\sum S^2) = +16 > 0$ purely from the `24` NEW mirror-invariant irreps of $H_{16}$, and all 7 `2T` families double identically (`(sum S^2, sum W^2): (112, 16) -> (224, 32)`).
   - By the `M107`-verified mirror-index theorem ($\operatorname{tr}(m|_{\ker D}) = -S/2$ on every open bundle), **new mirror-protected zero modes unconditionally appear at Level 16 in all 7 `2T` families** (totalling `48` protected waves if all open $|S| = 2$, i.e. doubling `24 -> 48`, vs our pre-registered expectation of `4x` = `96`). The protected-wave tower does **not** saturate at Level 8.

---

## 2. Files Delivered

- [`EXPECT_A2_L8_L16.md`](./EXPECT_A2_L8_L16.md) (committed first at `55ae5a808`)
- [`a2_level8_complete.py`](./a2_level8_complete.py) & [`a2_level8_complete_run.txt`](./a2_level8_complete_run.txt) — complete Clifford-theory irrep & mirror-index census of $H_8$ (`164` irreps, $\sum d_i^2 = 20,480$)
- [`h16_exact_index.c`](./h16_exact_index.c) & [`h16_exact_index_run.txt`](./h16_exact_index_run.txt) — exact Frobenius-reciprocity $\widetilde H_N$ index engine across Levels `4`, `8`, and `16` (`|H_{16}| = 1,310,720`)
- [`REPORT_A2_L8_L16.md`](./REPORT_A2_L8_L16.md) — this report (`0 of 19`, `ZERO_NON_RELAY_DIFFS`)
