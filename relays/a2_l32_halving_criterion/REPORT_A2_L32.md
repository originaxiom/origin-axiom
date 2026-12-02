# Card A2-L32 — Blind Second Computation Report (`B2025` / `M89` + `M90`, `0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-02`
- **Verdict:** **`SAME`** — **12 / 12 table cells match `B2025` identically (`0` discrepancies, `0` failures of the full criterion across all `118` mod-27 and `426` mod-81 orbits $\le 2,400$ points, exact `1 + 4` failure match for the weaker form without `"factors"`).**
- **No Claim Card:** Filed as a blind relay verification report per `M89`, `M90`, and `M87` item 3. Strictly `0 of 19`.

---

## 1. Blind Custody Chain (Commit Order Proves Zero Look at `B2025`)

1. **Definitions consulted before run:** ONLY `M89`/`M90` and `B2017` (`census.py`) + `B2011` (`sectors_exact.py`) for exact definitions of moves, leaves, orbits, and categories `(a), (a'), (b), (c)`. Zero code imported from `frontier/`; `B2025` was **not opened** until after step 3 below.
2. **Expectations sealed prior to run:** `relays/a2_l32_halving_criterion/EXPECT_A2_L32.md` committed at `74d7e9663` (SHA-256 `018fcac35e38c4d5`).
3. **Standalone blind script & raw output committed unread vs `B2025`:** committed at `f5e988a28`:
   - Script: `relays/a2_l32_halving_criterion/a2_l32_blind.py` (SHA-256 `598f792a07548206`, run in `55.0s`, exact compiled-`libgap` membership tests `sigma not in N_2` & `C not in N_3` + `Orbit(N_p, 1)` stabilizer-image order cross-checked identically against direct Schreier-graph loop-weight subgroup `K_O <= Z/6Z`, paired with standalone `python-flint` 61-bit `GF(p)` CRT over $\mathbb{Z}[x]$ for $|O| \le 1200$ and orthonormal-symmetrized `float64` `eigvalsh` for $1200 < |O| \le 2400$).
   - Raw output: `relays/a2_l32_halving_criterion/a2_l32_out.json` (SHA-256 `eaccf06c30a1dcc7`).
4. **Comparison against `origin/main:frontier/B2025_.../FINDINGS.md`:** performed strictly after commit `f5e988a28`.

---

## 2. Blind Comparison Against `B2025` (`|O| <= 1200` Exact + `1201..2400` Numeric)

### 2.1 Overall Orbit & Category Counts (`<= 2400`)

| Level | Residues | Total Orbits | Left Out (`> 2400`) | `(a)` exact | `(a')` exact | `c` exact | `c` (num, `1296`) | `(b)` | Full-Law Failures | Weak-Law Failures | Match vs `B2025` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **mod 27** | `19,683` | `118` | `0` | `2` | `1` | `109` | `6` | `0` | **`0 / 118`** | **`1 / 118`** | **EXACT MATCH** |
| **mod 81** | `531,441` | `489` | `63` | `6` | `12` | `402` | `6` | `0` | **`0 / 426`** | **`4 / 426`** | **EXACT MATCH** |

*(In `B2025`, `no halving = 115` at mod 27 = `109 exact + 6 num`, and `no halving = 408` at mod 81 = `402 exact + 6 num`. Zero `(b)` orbits occur at either level.)*

### 2.2 Cell-by-Cell Comparison of `B2009`'s Criterion Table (`|O| <= 1200`: `112` at mod 27, `420` at mod 81)

| `(category, rho on the orbit)` | `agy-002` Blind (mod 27) | `B2025` (mod 27) | `agy-002` Blind (mod 81) | `B2025` (mod 81) | Status |
|---|---|---|---|---|---|
| `(a)`, factors, `psi` of order `3` (all have `fix_C = 3`) | `2` | `2` | `6` | `6` | **MATCH** |
| `(a')`, factors, `psi` trivial (all have `fix_C = 0`) | `1` | `1` | `12` | `12` | **MATCH** |
| no halving, `rho` does not factor | `51` | `51` | `200` | `200` | **MATCH** |
| no halving, factors, `psi` of order `2` | `19` | `19` | `70` | `70` | **MATCH** |
| no halving, factors, `psi` of order `3` (all have `fix_C = 0`) | `3` | `3` | `36` | `36` | **MATCH** |
| no halving, factors, `psi` of order `6` | `36` | `36` | `96` | `96` | **MATCH** |
| **Total exact (`<= 1200`)** | **`112`** | **`112`** | **`420`** | **`420`** | **`12/12` MATCH** |

### 2.3 Extension to `1200 < |O| <= 2400` (Double Precision, Symmetrized `Q_sym` & Hermitian `H_1`)

At **both** mod 27 and mod 81, there are exactly `6` orbits in `(1200, 2400]`, all of size `1296`:
- **Mod 27 (`6` orbits of size `1296`):** all `6` are category `c (num)`, `factors = True`, `|rho(Stab)| = 6`, `fix_C = 0` (`full_ok = True`, `weak_ok = True`, `0` failures).
- **Mod 81 (`6` orbits of size `1296`):** all `6` are category `c (num)`, `factors = True`, `|rho(Stab)| = 6`, `fix_C = 0` (`full_ok = True`, `weak_ok = True`, `0` failures).

---

## 3. Complete Halving-Orbit Inventory Verified Blind

- **Mod 27 (`3` orbits, all size `72`, leaf `k = 0`):**
  - `(a)` (`fix_C = 3`, `factors = True`, `|psi| = 3`): `(3, 3, 3)`, `(3, 3, 12)`.
  - `(a')` (`fix_C = 0`, `factors = True`, `|psi| = 1`): `(3, 3, 15)`.
- **Mod 81 (`18` orbits = `9` of size `216` + `9` of size `648`):**
  - **`9` new `(a')` orbits of size `216`** (`fix_C = 0`, `factors = True`, `|psi| = 1`):
    - `k = 9`: `(3, 9, 9)`, `(9, 9, 24)`, `(9, 9, 30)`;
    - `k = 36`: `(6, 9, 9)`, `(9, 9, 21)`, `(9, 9, 33)`;
    - `k = 63`: `(9, 9, 12)`, `(9, 9, 15)`, `(9, 9, 39)`.
  - **`6` `(a)` orbits of size `648`** (`fix_C = 3`, `factors = True`, `|psi| = 3`):
    - `k = 0`: `(3, 3, 3)`, `(3, 3, 30)`, `(3, 3, 33)`;
    - `k = 54`: `(3, 3, 12)`, `(3, 3, 24)`, `(3, 3, 39)`.
  - **`3` `(a')` orbits of size `648`** (`fix_C = 0`, `factors = True`, `|psi| = 1`):
    - `k = 27`: `(3, 3, 15)`, `(3, 3, 21)`, `(3, 3, 42)`.
- Notice the sharp `fix_C` split inside `factors = True, |psi| = 3`:
  - `fix_C = 3` $\implies$ `100%` category `(a)` (`2/2` at mod 27, `6/6` at mod 81);
  - `fix_C = 0` $\implies$ `100%` category `c` (`3/3` at mod 27, `36/36 = 27 (size 72) + 9 (size 648)` at mod 81).
  - No orbit at mod 27 or mod 81 has `factors = True, |psi| = 3` with `fix_C not in {0, 3}`.

---

## 4. Weaker Form (Without `"factors"`) Failure Audit

Testing the Schreier-graph loop-weight subgroup `K_O <= Z/6Z` alone (ignoring whether `rho` factors through `G_O`) fails on **exactly 1 orbit at mod 27** and **exactly 4 orbits at mod 81**, matching `B2025` identically:

| Level | Size | Leaf `k` | Representative | Actual Category | `rho2_factors` | `rho3_factors` | `|K_O|` | `fix_C` | Weak Prediction | Full Prediction |
|---|---|---|---|---|---|---|---|---|---|---|
| mod 27 | `8` | `0` | `(9, 9, 9)` | `c` | `True` | `False` | `3` | `2` | `a` (**FAIL**) | `no_halving` (**OK**) |
| mod 81 | `8` | `0` | `(9, 9, 9)` | `c` | `True` | `False` | `3` | `2` | `a` (**FAIL**) | `no_halving` (**OK**) |
| mod 81 | `8` | `0` | `(18, 18, 18)` | `c` | `True` | `False` | `3` | `2` | `a` (**FAIL**) | `no_halving` (**OK**) |
| mod 81 | `8` | `0` | `(27, 27, 27)` | `c` | `True` | `False` | `3` | `2` | `a` (**FAIL**) | `no_halving` (**OK**) |
| mod 81 | `8` | `0` | `(36, 36, 36)` | `c` | `True` | `False` | `3` | `2` | `a` (**FAIL**) | `no_halving` (**OK**) |

**Mechanism confirmed (as pre-predicted in `EXPECT_A2_L32.md`):** On these 8-point orbits, $xy \equiv 0 \pmod{N}$ on the coordinates, so $R = \sigma C$ has order 4 ($R^4 = \mathrm{id}_O$ while $\rho(R^4) \equiv 2 \not\equiv 0 \pmod 6$). Hence $\rho_3$ fails to factor through $G_O$ (order `24`, $G_O \cong S_4$? Check: $|G_O| = 24$, $\rho_2$ factors via sign, $\rho_3$ collapses because $C \in A_4 = [G_O, G_O]$), even though $C$ fixes `2` points (`±(m, m, m)`) and the Schreier loop-weight subgroup `K_O` has order `3`.

---

## 5. Additional Structural Note (Atlas Restatements Completed per `M89`)

Per `M89` (author's ruling at `56fbac2be`), both `relays/pure_listening_campaign/EXHAUSTION_ATLAS.md` (committed at `74d7e9663`) and `relays/foundations_listening_campaign/FOUNDATIONS_EXHAUSTION_ATLAS.md` have been updated to drop all physics-selection "walls" and state each voice/arc's last word strictly in the object's own terms (`"new behaviour at step X"` vs `"no new behaviour from step X on"`).

0 of 19.
