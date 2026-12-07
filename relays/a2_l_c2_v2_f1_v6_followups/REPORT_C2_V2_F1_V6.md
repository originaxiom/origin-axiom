# Pure Listening Follow-Up `A2-L-C2-V2-F1-V6` — Extended Report for `H19` (Projector Self-Map), `H4/H5` ($\mathrm{End}(F_2)$), `H23` (Dessins `d = 1..12`), and `H11` (`1,199`-Manifold Census) (`0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-07`
- **Custody:** Pre-registered expectations [EXPECT_C2_V2_F1_V6.md](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-stage3-branch/relays/a2_l_c2_v2_f1_v6_followups/EXPECT_C2_V2_F1_V6.md) committed prior (`f5e3243dc`); standalone driver [a2_l_c2_v2_f1_v6.py](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-stage3-branch/relays/a2_l_c2_v2_f1_v6_followups/a2_l_c2_v2_f1_v6.py) (`2ec089eeb0546a24`); raw output [c2_v2_f1_v6_out.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-stage3-branch/relays/a2_l_c2_v2_f1_v6_followups/c2_v2_f1_v6_out.json) (`sha256: 68f806f67851bfdf`, [OUTPUT_SHA256.txt](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-stage3-branch/relays/a2_l_c2_v2_f1_v6_followups/OUTPUT_SHA256.txt)); four schema-validated `plate-data/1` JSONs attached beside output (`c2_subgroups_vs_order_plate.json`, `v2_haar_decay_plate.json`, `f1_dessins_growth_plate.json`, `f1_chiral_fraction_plate.json`).
- **Firewall:** Strictly pure mathematics in the objects' own terms, **no Claim Card**, **0 of 19**.

---

## 1. Module C2 (`H19`) — Spectral-Projector Self-Map Across `C_2..S_4`

Across all `11` finite groups (`C_2, C_3, C_4, V_4, S_3, Q_8, D_4, D_5, A_4, 2T, S_4`), totaling `97` distinct subgroups (`60` conjugacy classes) and `440` deterministic simplex trajectories (`40` seeds per group):
- **100% super-attracting subgroup locking (`BASELINE SILENCE` on non-subgroup attractors):** Every single subgroup $H \le G$ is an exact fixed point of $\Phi(\mu)_g = (P(\mu)^2)_{g, e}^2 / \sum_h (P(\mu)^2)_{h, e}^2$ with tangent Jacobian spectral radius `< 1` (`stable = num_subgroups` at all `11` groups: `2, 2, 3, 5, 6, 6, 10, 8, 10, 15, 30`), and `0 / 440` trajectories converged to any non-subgroup distribution.

---

## 2. Module V2 (`H4/H5`) — Extended $\mathrm{End}(F_2)$ Word Strata Through Length `4` / $|\det| \le 9$

| Map `(w1, w2)` | Abelian `det` | $(\kappa-2)\mid(\kappa'-2)$ (`deg Q`) | Preserves foliation? | `(0,0,0)` image | Haar `E[kappa^{(8)}]` |
|---|---:|---:|:---:|---|---:|
| `L_inv = (a, ab)` | `1` | `True` (`0`) | `True` | `[0, 0, 0]` | `0.50000` |
| `abel0_abAB_baBA = (abAB, baBA)` | `0` | `True` (`0`) | **`True`** | `[-2, -2, 2]` | **`2.00000`** (1-step collapse!) |
| `sym_21_12 = (aab, abb)` | `3` | `True` (`3`) | `False` | `[0, 0, 0]` | **`-0.33206`** (pulls below `0`!) |
| `det5_aab_abb2 = (aab, abbb)` | `5` | `True` (`5`) | `False` | `[0, 0, 0]` | `0.06241` |
| `mix_aabb_ab = (aabb, ab)` | `0` | `True` (`3`) | `False` | `[2, 0, 0]` | `0.35542` |
| `quad_4_1 = (aaaa, b)` | `4` | `True` (`6`) | `False` | `[2, 0, 0]` | `0.38942` |
| `abel0_abaB_abb = (abAB, abb)` | `0` | `True` (`4`) | `False` | `[-2, 0, 0]` | `0.86496` |
| `sq_2_2 = (aa, bb)` | `4` | `True` (`4`) | `False` | `[-2, -2, 2]` | `1.77525` |
| `det6_aa_abbb = (aa, abbb)` | `6` | `True` (`6`) | `False` | `[-2, 0, 0]` | `1.83196` |

- **Two clear structural laws:**
  1. `(\kappa - 2) | (\kappa' - 2)` holds **universally across all 20 maps** (`det = -2..9`).
  2. Within the same abelian determinant (`det = 3`: `-0.332` vs `+1.647`; `det = 4`: `+0.389` vs `+1.775`; `det = 0`: `+0.355` vs `+2.000`), **word order strictly controls the asymptotic Haar direction** — abelianized `det` alone cannot predict attractor drift or sign!

---

## 3. Module F1 (`H23`) — Exhaustive *Dessins d'Enfants* Census Extended to `d = 1..12`

| `d` | Total (`A005133`) | Genus `{g: count}` | Regular | Chiral | Chiral share | Multi-dessin passports |
|---:|---:|---|---:|---:|---:|---:|
| `1..5` | `1, 1, 2, 2, 1` | all `g = 0` | `1, 1, 1, 0, 0` | `0` | `0.0%` | `0` |
| `6` | `8` | `{0: 7, 1: 1}` | `2` | `0` | `0.0%` | `0` |
| `7` | `6` | `{0: 6}` | `0` | **`4`** | **`66.7%`** | **`2`** |
| `8` | `7` | `{0: 7}` | `0` | `2` | `28.6%` | `1` |
| **`9`** | **`14`** | `{0: 13, 1: 1}` | `0` | **`4`** | `28.6%` | **`3`** |
| **`10`** | **`27`** | `{0: 26, 1: 1}` | `0` | **`16`** | **`59.3%`** | **`5`** |
| **`11`** | **`26`** | `{0: 26}` | `0` | **`20`** | **`76.9%`** | **`6`** |
| **`12`** | **`80`** | `{0: 69, 1: 11}` | **`1` (`A_4`)** | **`34`** | **`42.5%`** | **`18`** |

- Note on the **transitivity bound proved cleanly**: for any $n_3 \ge 1$, the involution $\sigma_1$ can bridge at most $3 n_3$ outside points into $n_3$ three-cycles, forcing **$d \le 6 n_3$** (`n_3 >= ceil(d / 6) = 2` across all `d = 7..12`). Genus `1` jumps sharply at `d = 12` (`1` $\to$ `11` toric dessins), alongside `18` multi-dessin Galois-candidate passports.

---

## 4. Module V6 (`H11`) — Full `1,199`-Manifold Census Survey (`<= 6` Tetrahedra)

- **$H_1$ homology across all `1,199` manifolds:** `702` torsion-free (`701` with $H_1 = \mathbb{Z}$, `1` with $H_1 = \mathbb{Z}^2$ namely `s789`), plus `497` torsion manifolds spanning `34` distinct finite torsion types (led by `[2]: 154`, `[3]: 68`, `[5]: 39`, `[4]: 30`, `[7]: 26`, `[6]: 24`).
- **Complex Thurston gluing volumes (`872 / 1,199` solved cleanly to `< 1e-10` gluing residual):**
  - Found **`92` exact volume-twin clusters**, of which **`68` cross distinct $H_1$ homology groups** — e.g. `2.02988321` (`m003 [Z/5+Z]`, `m004 [Z]`, `s451 [Z]`), `2.56897060` (`m006 [Z/5+Z]`, `m007 [Z/3+Z]`, `s148 [Z/5+Z]`), `2.66674478` (`m009 [Z/2+Z]`, `m010 [Z/6+Z]`), `2.82812209` (`m015 [Z]`, `m016 [Z]`, `m017 [Z/7+Z]`), `3.16396323` (`m032 [Z]`, `m033 [Z/9+Z]`), `3.27587164` (`m045 [Z/2+Z]`, `m046 [Z/10+Z]`, `s674 [Z/16+Z]`).
- **All `701 / 701` $H_1 = \mathbb{Z}$ Alexander polynomials & Mahler measures:**
  - `10 / 701` have $\Delta(t) = 1$ ($M = 1$).
  - Minimum $M > 1$: Lehmer's number `1.176281` at BOTH `m016` (3 tets) and `m119` (4 tets), followed by `s533` (`1.200027`, 6 tets), `m069` (`1.202617`, 4 tets), and `m164` (`1.207950`, 5 tets).
  - Maximum Mahler: `s016` & `s726` (`6.561553`, $-4t^2 + 9t - 4$), `m074` (`5.302776`), `s023` (`5.000000`), `s879` (`4.000000`).

0 of 19.
