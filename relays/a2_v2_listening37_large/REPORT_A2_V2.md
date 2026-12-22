# Card `A2-V2` — Pure Listening on Census Orbits `> 1200` (`N = 27, 81`)

- **Seat / Directive:** `agy-002` (`P-885`), Directive **`M99`** (`origin/main:docs/seats/agy-002.md` @ `2c28d2598`)
- **Mode:** Pure Mathematical Listening — **strictly `0 of 19`**, **no Claim Card filed**, zero non-relay diffs.
- **Pre-registration (`EXPECT_A2_V2.md`):** committed prior at `677d8067b` (SHA-256 `0ca805451ff4acfd`).
- **Script & Raw Output:**
  - [a2_v2_large_orbits.py](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-stage3-branch/relays/a2_v2_listening37_large/a2_v2_large_orbits.py) (SHA-256 prefix `7b395c96b675142f`)
  - `a2_v2_out.json` (SHA-256 `9d035883766bd4d2025db5b2ec17585fc3dbed4b1d112f91127219e74c689a33`, runtime `541.03 s`)
- **Validated `plate-data/1` JSONs (`0` problems in `origin/main:scripts/figures/plate.py:seat_data_problems`):**
  - `a2_v2_spectral_extremes_plate.json` (`9e9259c99be9b6fd`)
  - `a2_v2_gap_vs_leaf_plate.json` (`12f270a25af14d0a`)

---

## 1. Census Scope & Controls

Using `B2025` `all_orbits(N)` filtered strictly to `size > 1200`:

| `N` | Total census orbits | Orbits `> 1200` | Exact size breakdown (`count`) | Leaves `k mod 3` present (`> 1200`) |
| --- | ---: | ---: | --- | --- |
| `27` | `118` | `6` | `1296` (`6`) | `k = 2 mod 3` (`6`); `k = 0, 1 mod 3` (`0`) |
| `81` | `489` | `69` | `1296` (`6`), `2916` (`9`), `3888` (`27`), `10368` (`9`), `11664` (`18`) | `k = 1 mod 3` (`36`), `k = 2 mod 3` (`33`); `k = 0 mod 3` (`0`) |
| **Total** | `607` | **`75`** | `48` orbits `<= 3888` (full `eigvalsh`), `27` orbits `> 3888` (`eigsh k=40 LA/SA` + exact integer `Tr(W^2..6)`) | `0 mod 3`: **`0`**; `1 mod 3`: `36`; `2 mod 3`: `39` |

- **Control `C0` (`75 / 75`):** BFS from each census representative under `B2015`'s six moves visits the exact census cardinality, preserves leaf `k = (x^2 + y^2 + z^2 - xyz) mod N`, satisfies exact symmetry `max |W - W^T| = 0.0`, exact `6`-regularity `max |row_sum - 6| = 0.0`, and simple top eigenvalue `+6` (`min(6 - lambda_2) = 0.084193719 > 0`). Notice `W` is genuinely a multigraph adjacency matrix on orbits with coalescing moves (`nnz < 6|O|`).
- **Control `C1` (`N = 27`, `6 / 6`):** Full `np.linalg.eigvalsh` agrees with `scipy.sparse.linalg.eigsh` (`k = 40`, `tol = 1e-12`) to max error `5.33e-14`.
- **Lanczos Residual (`27 / 27` on `10368, 11664`):** `max ||W v - lambda v||_2 = 4.98e-12`.

---

## 2. Measurement 1 — Spectra & Ramanujan Bound ($2\sqrt{5} \approx 4.472135955$)

- Across **all `75 / 75` large orbits**, both $\lambda_2$ and $|\lambda_{\min}|$ strictly exceed the `6`-regular Ramanujan bound $2\sqrt{5} = 4.472135955$:
  - $\lambda_2 \in [5.600824941,\; 5.915806281]$ (spectral gap $6 - \lambda_2 \in [0.084193719,\; 0.399175059]$).
  - $\lambda_{\min} \in [-5.714999351,\; -5.236067977]$.
- On all `48` orbits computed with full `np.linalg.eigvalsh`:
  - `N = 27, |O| = 1296`: `109` (`k = 5, 14, 23`; `+58, -51`) or `112` (`k = 8, 17, 26`; `+58, -54`) non-trivial eigenvalues exceed $2\sqrt{5}$ in magnitude.
  - `N = 81, |O| = 1296`: `116` (`+61, -55`).
  - `N = 81, |O| = 2916`: `258` (`+134, -124`).
  - `N = 81, |O| = 3888`: `321`–`357` non-trivial eigenvalues exceed $2\sqrt{5}$ (e.g. `321` on `k = 1`, `357` on `k = 4, 7`, `333` on `k = 10`, `331` on `k = 13`). Notably on `3888`, `k in {4, 31, 58}` exhibits top/bottom edge pairing `lambda_2 = -lambda_min = 5.605911106` (mult `4` each, though non-bipartite and asymmetric deeper in the bulk), `k in {7, 34, 61}` exhibits `lambda_2 = -lambda_min = 5.606600990` (mult `4` each), and `k in {10, 37, 64}` hits $\lambda_{\min} = -5.236067977 = -(3 + \sqrt{5})$.

---

## 3. Measurement 2 — Value-Space Test of `B2015` Rate Law (`P1`)

Testing $\lambda_2$ (`all 75 >= 2 - 1e-9`) directly in value space against $2\sqrt{5 + 4\cos(\pi a / b)}$ (`|diff| < 1e-9`, `gcd(a, b) = 1` or `(0, 1)`):

- **`N = 27` (`6` applicable, `0` below `2`):** **`0 / 6` fit** for `b | 2N` (`6 / 6` fail; also **`0 / 6`** for `b | 6N`; closest `2N` gaps `0.016172` at `5/27` on `[5, 14, 23]` and `0.015674` at `11/54` on `[8, 17, 26]`).
- **`N = 81` (`69` applicable, `0` below `2`):** **`0 / 69` fit** for `b | 2N` (`69 / 69` fail; also **`0 / 69`** for `b | 6N`; e.g. `1296` `k = 11` closest `29/162` differs by `0.002613`).
- `B2015`'s discrete cosine-angle form (`b | 2N`) does **not** hold on any census orbit above `1200` points at `N = 27` or `N = 81`.

---

## 4. Measurement 3 — Occurrence of `-6` (Bipartiteness) vs Leaf `k mod 3`

- None of the `75` census orbits `> 1200` sit on a `0 mod 3` leaf (`0` at `N = 27`, `0` at `N = 81`).
- **`0 / 75` orbits are bipartite** and **`0 / 75` contain `-6` in their spectrum** (`mult(-6) = 0`, `max |lambda_min| = 5.714999351 < 6`).
- Every one of the `75` orbits fails exact integer BFS 2-coloring with an explicit short odd-cycle length witness:
  - Length `5`: all `6` (`N=27, 1296`), all `6` (`N=81, 1296`), all `9` (`N=81, 2916`), `9` (`N=81, 3888`), `1` (`N=81, 10368`), all `18` (`N=81, 11664`).
  - Lengths `7, 9, 11, 13, 15`: remaining `18` orbits of `N=81, 3888` (`9`: `11`, `13`: `5`, `7`: `1`, `11`: `1`) and `8` orbits of `N=81, 10368` (`13`: `4`, `7`: `1`, `9`: `1`, `11`: `1`, `15`: `1`).
- Consistent with Listening 37 (`H68`): `-6` occurs on zero non-`0 mod 3` orbits in the large-orbit sector as well.

---

## 5. Measurement 4 — Spectral Classes & Move-Preserving Bijections (`posthoc1`)

Grouping the `75` orbits by rounded (`1e-8`) full spectrum (for `size <= 3888`) and rounded (`1e-8`) `(top-40, bottom-40, Tr(W^2..6))` signature (for `10368, 11664`) yields **`28` spectral equivalence classes**: **`19` multi-orbit cross-leaf classes** (`66` orbits, `0` within-leaf-only multi-orbit classes) and **`9` singletons** (all `9` orbits of size `10368`).

| `N` | Size | `#` Classes | Orbits per class & leaf sets | `lambda_2` (range) | `lambda_min` (range) | `labelled_iso` (`ok / pairs`) |
| ---: | ---: | ---: | --- | --- | --- | --- |
| `27` | `1296` | `2` | `3` orbs `[5, 14, 23]`; `3` orbs `[8, 17, 26]` | `5.760315498`, `5.745767824` | `-5.623386484`, `-5.607335356` | **`4 / 4`** (`2/2 + 2/2`) |
| `81` | `1296` | `1` | `6` orbs `[11, 20, 38, 47, 65, 74]` | `5.793621399` | `-5.697559894` | **`5 / 5`** |
| `81` | `2916` | `1` | `9` orbs across `[13, 40, 67]` (`3` per leaf) | `5.879414397` | `-5.612847952` | **`8 / 8`** |
| `81` | `3888` | `9` | `3` orbs `[r, r+27, r+54]` (`r in {1,4,7,10,13,16,19,22,25}`) | `5.600824941..5.915806281` | `-5.714999351..-5.236067977` | **`18 / 18`** (`2/2` each) |
| `81` | `10368` | `9` | `9` singletons: `k in {2, 11, 20, 29, 38, 47, 56, 65, 74}` | `5.663212806..5.779886964` | `-5.679181652..-5.649300336` | N/A (all distinct) |
| `81` | `11664` | `6` | `3` orbs `[r, r+27, r+54]` (`r in {5,8,14,17,23,26}`) | `5.752490724..5.775326057` | `-5.668668019..-5.651198273` | **`12 / 12`** (`2/2` each) |

### Key Structural Observations

1. **100% Move-Action Equivalence on Every Shared-Spectrum Class (`47 / 47` pairs):** Whenever two orbits `> 1200` share their spectrum across leaves (or within the `9`-orbit `[13, 40, 67]` class at `2916`), they carry the **exact same labelled action of the six moves** (`labelled_iso = True`, and therefore unlabelled graph isomorphism holds trivially too). Zero pairs required an unlabelled-only fallback.
   - At `N = 27` (`1296`) and `N = 81` (`11664`, `k -> k+27`; `2916`; and `3888` `1 -> 28`), explicit `labelled_iso` witnesses satisfy `phi(u) equiv u (mod N/3)` (`diff in (N/3)*F_3^3 \ {0}`), whereas at `N = 81` (`1296` `11 -> 20`, `3888` `1 -> 55`, `4 -> 31`, `10 -> 37, 64`), additional `mod N/3`-non-trivial move automorphisms carry `k` to `k+9` (`1296`) or `3`-scaled shifts on `0 mod 3` coordinates (`3888`, where every triple has two coordinates divisible by `3`).
2. **Broken `k + 27` Symmetry & Shared-`lambda_2` Splitting at `N = 81`:**
   - All `9` orbits of size **`10368`** (`k = 2 mod 9`) have distinct `lambda_min` values (and therefore distinct spectra), breaking the `k -> k + 27` spectral collapse seen on `1296, 2916, 3888, 11664`.
   - Four pairs/triplets of **distinct** spectral classes still match in $\lambda_2$ to `1e-8` while splitting cleanly in $\lambda_{\min}$ (and `Tr(W^2..6)` where distinct):
     - `3888`: `[1, 28, 55]` vs `[19, 46, 73]` share `lambda_2 = 5.801723411` (`lambda_min = -5.554558742` vs `-5.553876569`).
     - `11664`: `[5, 32, 59]` vs `[23, 50, 77]` share `lambda_2 = 5.760315498` (also `N=27` `[5, 14, 23]`'s `lambda_2`, projecting via `mod 27`; `lambda_min = -5.668373911` vs `-5.667680274`).
     - `10368`: `(11, 38, 65)` share `lambda_2 = 5.779886964` and `Tr(W^2..6) = [62244, 1296, 936540, 64800, 20020284]` (`lambda_min = -5.654474991, -5.662935952, -5.674644086`); `(20, 47, 74)` share `lambda_2 = 5.774055305` and the same `Tr(W^2..6)` (`lambda_min = -5.679181652, -5.649300336, -5.665454145`). Notice `2, 29, 56` (`k = 2 mod 27`) have `Tr(W^2) = 62208 = 6 * 10368` (zero multi-edges / self-loops), whereas `k in {11, 20, 38, 47, 65, 74}` have `Tr(W^2) = 62244`.

**`0 of 19`.**
