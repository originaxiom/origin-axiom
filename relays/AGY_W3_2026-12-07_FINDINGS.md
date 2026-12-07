# AGY-W3 Findings — Whole-Family `Out^+(F_2)` Action on `T`-Systems Across Seven Finite Quotients (`0 of 19`, No Claim Card)

- **Seat / branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Scope:** Voluntary frontier pure-listening extension building on `AGY-W2` (`M44`/`M45`, `9323e5edf`) and `Q0190`/`PEER_Q0190`; **no claim card**, **no Standard-Model labels (`0 of 19`)**, and **honest No-Go / Baseline Silence discipline**.
- **Check methods (protocol section twelve):**
  - `expectations committed first`: [EXPECTATIONS_AGY_W3.md](relays/agy_2026-12-07_w3/EXPECTATIONS_AGY_W3.md) committed at `545fe7313` prior to authoring or running any script (`0` edits thereafter).
  - `tested against planted errors, with the count`: `3` independent planted errors in [w3_control.py](relays/agy_2026-12-07_w3/w3_control.py) (`Fault 1`: asserting `2T` congruence fails Wohlfahrt bound `36,864 > 1,152`; `Fault 2`: projecting `2T = SL(2, F_3)` to `A_4 = PSL(2, F_3)` collapses `Inn`-orbits `32 -> 8` and cusp width `12 -> 3`; `Fault 3`: omitting `|Z(2I)| = 2` on `LRLR` undercounts `2I`-fiber `Epi` from `480` to `240`), all `3` detected, exiting with status `1` and `0` bytes on stderr.
  - `recomputed independently`: [w3_countercheck.py](relays/agy_2026-12-07_w3/w3_countercheck.py) shares zero modules or group tables with [w3_out_f2_family_map.py](relays/agy_2026-12-07_w3/w3_out_f2_family_map.py), independently constructing `{S_3, A_4, S_4, A_5}` as permutation groups on `{3, 4, 5}` points and `{2T, 2I}` via exact `(1/2) Z[phi]` unit Icosian quaternions, plus recomputing all `24` punctured-torus `(LR)^k` bundles (`k = 1..12`) for `2I` -> `PASS` (`0` discrepancies).
  - **Plate data (`M45`):** `2` validated `plate-data/1` JSON files ([w3_lr_tower_tsystems.plate_data.json](relays/agy_2026-12-07_w3/w3_lr_tower_tsystems.plate_data.json) and [w3_lr_tower_2i_tsystems.plate_data.json](relays/agy_2026-12-07_w3/w3_lr_tower_2i_tsystems.plate_data.json)) generated directly from `w3_out.json` via [make_w3_plate_data.py](relays/agy_2026-12-07_w3/make_w3_plate_data.py).
  - **Hygiene:** Zero AST float/complex literals or casts, zero `BoolOp` bool constants, zero `lambda`, zero JSON floats, zero prose decimals, `0` `NINETEEN` hits, `0` `FIREWALL` hits (`0 of 19`).

---

## Evaluation of Pre-Registered Expectations (`545fe7313`)

1. **`T1` (`T`-System Splitting & Higman / Nielsen Commutator Signature):**
   - `T1` held in full: `S_3` (`[3]`), `A_4` (`[8]`), `2T` (`[32]`), `S_4` (`[9]`), and `2O` (`[36]`) each possess `1` transitive `T`-system, whereas `A_5` splits into `3` `T`-systems (`[10, 10, 18]` separated by `[a, b]` having `(ord=5, cls=3)`, `(ord=5, cls=8)`, `(ord=3, cls=2)`) and `2I` lifts those `3` commutator signatures directly into `3` binary `T`-systems (`[40, 40, 72]` separated by `(ord=10, cls=4)`, `(ord=10, cls=9)`, `(ord=6, cls=2)`).
   - Notice the lifting multiplicity: each `A_5` orbit of size `10, 10, 18` lifts by the factor `4` (`H^1(F_2, Z / 2Z) = (Z / 2Z)^2`, all `4` sign twists valid!) to `40, 40, 72` in `2I`, just as `A_4`'s `8` `Inn`-orbits lift `4`-to-`1` to `2T`'s `32` `Inn`-orbits (`8 x 4 = 32`), whereas `S_4`'s `9` `Inn`-orbits lift `4`-to-`1` to `2O`'s `36` `Inn`-orbits (`9 x 4 = 36`).

2. **`T2` (Exact Congruence Threshold — Sharply Located at `A_4 -> S_4, 2T`):**
   - `T2` tested whether non-congruence of `Out^+(F_2)` (`|G_T| = 36,864` on `2T` in `AGY-W2`) is unique to `2T` (`SL(2, F_3)`) or a general phase transition along the finite-quotient tower `{S_3, A_4, 2T, S_4, 2O, A_5, 2I}`.
   - **Verdict — SHARP TRANSITION (`BASELINE SILENCE` against `2T` uniqueness):** Only the smallest two quotients (`S_3` at cusp width `w = 2`, `|G_T| = 6 = |SL(2, Z / 2Z)|`, and `A_4` at `w = 3`, `|G_T| = 24 = |SL(2, Z / 3Z)|`) are congruence. **Every single quotient past `A_4`** (`S_4`, `2T`, `2O`, `A_5`, and `2I`, covering both `T`-system and full-orbit actions) is **non-congruence**:
     - `S_4` (`w = 12`, `9` `Inn`-orbits): `|G_T| = 648`, which does **not** divide `|SL(2, Z / 12Z)| = 1,152`.
     - `2T` (`w = 12`, `32` `Inn`-orbits): `|G_T| = 36,864 > 1,152`.
     - `2O` (`w = 24`, `36` `Inn`-orbits): `|G_T| = 2,654,208 > |SL(2, Z / 24Z)| = 9,216`.
     - `A_5` (`w = 30`, `38` `Inn`-orbits): `3` `T`-systems of sizes `[10, 10, 18]` with Schreier-Sims orders `[3628800, 3628800, 92897280]`, full action order `168552824832000 > |SL(2, Z / 30Z)| = 17,280`.
     - `2I` (`w = 60`, `152` `Inn`-orbits): `3` `T`-systems of sizes `[40, 40, 72]` with Schreier-Sims orders `[2853804441600, 2853804441600, 73057393704960]`, full action order `34748585774489121325056000 > |SL(2, Z / 60Z)| = 138,240`.
   - **Mathematical consequence:** Using `Out^+(F_2)` non-congruence alone cannot select `2T = SL(2, F_3)` from `{S_4, 2T, 2O, A_5, 2I}`, because non-congruence turns on universally at `|G| >= 24` (`S_4` and `2T`).

3. **`T3` (Exact Fiber Splits Across `178` Punctured-Torus Bundles for `2T, 2O, 2I`):**
   - Every bundle in the `(LR)^k` tower (`+(LR)^k`, `-(LR)^k`, `k = 1..12`) and the `154` length-`<= 8` necklace catalog decomposes sharply between `G`-fiber surjections and proper-subgroup fiber surjections:
     - **`2T`:** Proper-subgroup (`Q_8 < 2T` with quotient `2T / Q_8 = Z / 3Z`) leaks account for `48` whenever `tr(M)` is odd, while `2T`-fiber surjections (`8` or `32` fixed `Inn`-orbits x `24 = 192` or `768`) switch on at `-(LR)^2` (`m207`), `+(LR)^4`, `-(LR)^6`, `+(LR)^8`, `-(LR)^10`, `+(LR)^12`.
     - **`2O`:** `2O`-fiber surjections stay `0` for `k = 1..8` and switch on only at `k = 9` (`+(LR)^9` and `-(LR)^9`: `36` fixed orbits x `48 = 1,728`, `0` proper leaks), while proper-subgroup (`2T`-type index-2) leaks (`192` or `768`) appear at `k in {2(+), 4(-), 6(+), 8(-), 10(+), 12(-)}`.
     - **`2I` (ZERO proper-subgroup leaks across all `24` `(LR)^k` bundles):** Because `A_5` is non-abelian simple without low-index normal quotients, **`proper_subgroup_fiber_epi == 0` identically across all `24` `(LR)^k` bundles (`k = 1..12`)**! Moreover, `+ (LR)^k` and `- (LR)^k` produce identical `2I` counts (`sign-blind`), selecting the order-6 `T_3` (`size 72`) system at `k in {2, 4, 6, 7, 8, 12}` (`[0, 0, 4]` -> `480`; `[0, 0, 14]` -> `1,680`; `[0, 0, 16]` -> `1,920`), the two order-10 `T_1, T_2` (`[40, 40]`) systems equally at `k = 5` (`[10, 10, 0]` -> `2,400`), and all three together at `k = 10` (`[10, 10, 4]` -> `2,880`).
   - Across all `154` length-`<= 8` bundles, fixed `T`-system orbit patterns partition into `4` classes for `2T` (`[0]: 113, [2]: 22, [4]: 12, [8]: 7`), `4` classes for `2O` (`[0]: 114, [2]: 24, [4]: 6, [8]: 10`), and `9` sharp multi-`T`-system signatures for `2I` (`[0,0,0]: 76`, `[0,0,2]: 6`, `[0,0,4]: 20`, `[1,1,0]: 8`, `[1,1,2]: 8`, `[2,2,0]: 12`, `[2,2,4]: 12`, `[3,3,4]: 4`, `[4,4,0]: 8`). Notice `T_1` and `T_2` always fix **equal** numbers of `Inn`-orbits (`t_1 == t_2` on all `154` bundles) because they are Galois-conjugate (`sqrt(5) <-> -sqrt(5)` / outer automorphism of `SL(2, F_5)`).

---

## Primary Data Table (`Out^+(F_2)` Action on `Inn(G)`-Orbits)

| Group | `|G|` | `|Inn(G)|` | `Inn`-Orbits | `T`-Systems (`Sizes`) | `w` | `|G_full|` | `|SL(2, Z/wZ)|` | Congruence |
| :--- | ---: | ---: | ---: | :--- | ---: | ---: | ---: | :--- |
| `S_3` (`SL(2,F_2)`) | `6` | `6` | `3` | `1` (`[3]`) | `2` | `6` | `6` | `True` |
| `A_4` (`PSL(2,F_3)`) | `12` | `12` | `8` | `1` (`[8]`) | `3` | `24` | `24` | `True` |
| `2T` (`SL(2,F_3)`) | `24` | `12` | `32` | `1` (`[32]`) | `12` | `36,864` | `1,152` | `False` (`exceeds`) |
| `S_4` (`PGL(2,F_3)`) | `24` | `24` | `9` | `1` (`[9]`) | `12` | `648` | `1,152` | `False` (`not_div`) |
| `2O` (binary oct) | `48` | `24` | `36` | `1` (`[36]`) | `24` | `2,654,208` | `9,216` | `False` (`exceeds`) |
| `A_5` (`PSL(2,F_5)`) | `60` | `60` | `38` | `3` (`[10, 10, 18]`) | `30` | `168552824832000` | `17,280` | `False` (`exceeds`) |
| `2I` (`SL(2,F_5)`) | `120` | `60` | `152` | `3` (`[40, 40, 72]`) | `60` | `34748585774489121325056000` | `138,240` | `False` (`exceeds`) |

0 of 19.
