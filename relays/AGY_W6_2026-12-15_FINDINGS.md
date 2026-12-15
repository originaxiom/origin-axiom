# AGY-W6 Findings — Roadmap Step 6 Closure: Unified Floor of Irreducible Discrete Switches via Countermodels (`0 of 19`, No Claim Card)

- **Seat / branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Scope:** Voluntary Roadmap Step 6 closure (`docs/THE_ROADMAP_2026-12-01.md` §4 Step 6) unifying all `8` discrete switches tracked across `main`, `agy`, `agy-002`, `chat1`, and `physical` (`Q0059`, `Q0076`, `Q0078`, `Q0092`, `Q0202`, `Q0225`, `Q0231`, `AGY-W4`) inside one finite algebraic registered carrier (`1,152` raw states), with **no claim card**, **zero Standard-Model labels (`0 of 19`)**, and exact finite-group countermodel proofs.
- **Check methods (protocol section twelve):**
  - `expectations committed first`: [EXPECTATIONS_AGY_W6.md](agy_2026-12-15_w6/EXPECTATIONS_AGY_W6.md) committed at `bf378eaeb` prior to authoring or running any script (`0` edits thereafter).
  - `tested against planted errors, with the count`: `3` independent planted errors in [w6_control.py](agy_2026-12-15_w6/w6_control.py) (`Fault 1`: treating `(b_weil, b_gal)` as independent fails against `g_Gal`; `Fault 2`: dropping `g_P` inflates Regime I orbits from `24` to `48`; `Fault 3`: claiming `Aut_joint` acts transitively fails against invariant `b_par`), all `3` detected, exiting with status `1` and `0` bytes on stderr under both `python3 -B` and `python3 -I -B`.
  - `recomputed independently`: [w6_countercheck.py](agy_2026-12-15_w6/w6_countercheck.py) shares zero modules or algorithms with [w6_irreducible_bits_producer.py](agy_2026-12-15_w6/w6_irreducible_bits_producer.py), reconstructing the `6`-element direction action directly on `P^1(F_5)` instead of Sylow-`5` subgroups, certifying `24` and `192` (`96` of size `2` + `96` of size `10`) via closed-form quotient invariants instead of BFS, and verifying all `12` countermodel pairs (`PASS`, `0` discrepancies).
  - **Plate data (`M45`):** `1` validated `plate-data/1` JSON file ([w6_irreducible_bit_lattice.plate_data.json](agy_2026-12-15_w6/w6_irreducible_bit_lattice.plate_data.json), `0` problems under `plate.py:seat_data_problems`) generated directly from `w6_out.json` via [make_w6_plate_data.py](agy_2026-12-15_w6/make_w6_plate_data.py).
  - **Hygiene:** Pure Python stdlib only; zero AST float/complex literals or casts, zero `BoolOp` bool constants, zero `lambda`, zero JSON floats, zero prose decimals, `0` `NINETEEN` hits, `0` `FIREWALL` hits (`0 of 19`).

---

## 1. Exact Symmetry Reduction Ladder (`1,152 -> 192 -> 24`)

On the explicit joint carrier `Omega_joint` of `8`-tuples `(b_hand, b_tick, b_weil, b_gal, b_par, b_kramers, b_dir, b_sec)` (`2^6 * 6 * 3 = 1,152` raw states), generating the native joint automorphisms explicitly by finite-group closure and cross-checking every orbit count against Burnside's lemma yields:

| Stage | Generators Included | `|Aut|` | Surviving Orbits `|Omega / Aut|` | Exact Structural Reduction |
|---|---|---:|---:|---|
| `0_raw_unquotiented` | `{id}` | `1` | `1,152` | Raw unquotiented switches (`2^6 x 6 x 3`) |
| `1_galois_merge` | `<g_Gal>` | `2` | `576` | Merges `(b_weil, b_gal)` into `I_wg = b_weil XOR b_gal` |
| `2_plus_kramers_J` | `<g_Gal, g_J>` | `4` | `288` | Collapses `b_kramers` (`T_3 = +-1`) on `J`-invariant pairs |
| `3_plus_L_anchored_rel` (**Regime II**) | `<g_Gal, g_L>` | `10` | **`192`** | Anchored relative comparison (`L` fixed, pure state fixed): `96` orbits of size `2` + `96` of size `10` (`7` independent axes) |
| `4_plus_SL2_F5_inner` | `<g_Gal, g_J, g_L, g_R>` | `240` | `48` | Inner `PSL(2, F_5) = A_5` acts transitively on the `6` Sylow-`5` directions |
| `5_full_Aut_joint_Regime_I` (**Regime I**) | `<g_P, g_Gal, g_J, g_L, g_R>` | **`480`** | **`24`** | Full unanchored native automorphism group (`PSL(2, F_5) x (Z/2Z)^3 = A_5 x (Z/2Z)^3`): pairs `(b_hand, b_tick, b_sec)` under `g_P` (`12 -> 6`) |

---

## 2. Certified Merges vs. Certified Irreducible Countermodels

### Exact Merges Proved by Explicit Witnesses in `Aut_joint`
1. **`b_weil` merges with `b_gal` on trace-spectrum observables:** `g_Gal` maps `(b_weil=0, b_gal=0) -> (1, 1)`, leaving exactly one diagonal invariant `I_wg = b_weil XOR b_gal`.
2. **`b_kramers` collapses on `J`-invariant pairs:** `g_J` maps `(b_kramers=0) -> (1)` without disturbing any other switch (matching `Q0202` and `AGY-W4`).
3. **`b_dir` collapses when unanchored:** Inner `SL(2, F_5)` acts transitively on all `6` Sylow-`5` subgroups (`6 -> 1` in Regime I), whereas anchoring one shear `L` leaves `2` distinct orbits (`{fixed direction}`, `{remaining 5 directions}` in Regime II, matching `Q0231`).
4. **`g_P` couples `(b_hand, b_tick, b_sec)`:** Because `P C P^-1 = C^-1` on `Q_216` (`AGY-W4`) and orientation reversal negates `b_sec -> -b_sec mod 3` (`Q0225`), `g_P` reduces the `12` triples `(b_hand, b_tick, b_sec)` to `6` orbits (`2` at `b_sec = 0` indexed by `b_hand XOR b_tick`, plus `4` at `b_sec != 0` where nonzero section shift anchors `b_hand`).

### Exhaustively Certified Countermodels (`0` Joining Elements Across All `|Aut|`)
- **Regime I (`|Aut_joint| = 480`, `24` orbits — `5` independent countermodel axes, irreducible floor `log_2(24) > 4` bits):**
  1. `I_wg = b_weil XOR b_gal`: `(0,0,0,0,0,0,5,0)` vs `(0,0,1,0,0,0,5,0)`
  2. `I_par = b_par` (`16` vs `24` on `O_5`): `(0,0,0,0,0,0,5,0)` vs `(0,0,0,0,1,0,5,0)`
  3. `I_ht = b_hand XOR b_tick`: `(0,0,0,0,0,0,5,0)` vs `(1,0,0,0,0,0,5,0)`
  4. `I_sec_nonzero` (`b_sec == 0` vs `b_sec != 0`): `(0,0,0,0,0,0,5,0)` vs `(0,0,0,0,0,0,5,1)`
  5. `I_sec_hand_align_at_nz` (orientation relative to nonzero section): `(0,0,0,0,0,0,5,1)` vs `(1,1,0,0,0,0,5,1)`
- **Regime II (`|Aut_rel| = 10`, `192` orbits — `7` independent countermodel axes, irreducible floor `log_2(192) > 7` bits):**
  `b_hand`, `b_tick`, `I_wg`, `b_par`, `b_kramers`, `I_dir_fixed_vs_nonfixed`, and `b_sec` (all `7` pairwise separated across all `10` elements of `Aut_rel`).

### Structural Verdict (Roadmap Step 6)
All pre-registered orbit and countermodel expectations (`B1`, `B2` orbit counts `24` / `192` and group orders `480`
/ `10`, and `B3`) held identically, with one exact algebraic refinement to `EXPECTATIONS_AGY_W6.md`'s group-label
phrasing: because `-1 == 2^2 (mod 5)`, the mirror conjugation `pP` on the `6` Sylow-`5` subgroups is already inner
(`pP == pL^2 pR^2 pL^2 in PSL(2, F_5)`), making `g_P * (g_L^2 g_R^2 g_L^2)^-1` a central involution (`|Z(<g_P, g_L,
g_R>)| = 2`, order distribution `{1: 1, 2: 31, 3: 20, 5: 24, 6: 20, 10: 24}`), so **`Aut_joint = PSL(2, F_5) x
(Z/2Z)^3 = A_5 x (Z/2Z)^3`** rather than `PGL(2, F_5) x Z/2 x Z/2`. Even after quotienting by the **entire**
`480`-element native group `Aut_joint`, the registered system retains **`24` provably inequivalent equivalence
classes** (`5` certified countermodel axes), and any relative comparison that anchors one shear `L` and a pure
doublet state retains **`192` equivalence classes** (`7` certified countermodel axes). These discrete choices are
provably irreducible `CHOSEN` torsors over the stated class of native symmetries (independent of any further
root-selection price across `{m004, s447, s560, m207}`).

0 of 19.
