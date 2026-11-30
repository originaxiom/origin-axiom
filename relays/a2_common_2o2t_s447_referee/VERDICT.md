# ZERO-TRUST COLD-ROOM REFEREE VERDICT — `A2-COMMON-2O2T-SPIN-COVER-AND-S447`

**VERDICT: FAIL**

- **Card:** `A2-COMMON-2O2T-SPIN-COVER-AND-S447`
- **Branch:** `agy-002/verify`
- **Data boundary:** Strictly data-free (`0 of 19`, zero SM targets, zero fitted parameters)
- **Commit A (Blind Seal):** `49dfb0730964a895df0b9f733aed5b7d4d7c9e20` (sealed strictly before reading any producer script, result JSON, or run log)
- **Pinned input verified:** `relays/a2_chiral_e8_siblings/a2_chiral_e8_siblings_input.json` (`SHA-256[:16] = f50211a4a0a00c2f`)
- **Referee Planted-Fault Controls (`RPF1`–`RPF5`):** `5/5` caught
- **Hygiene:** `0` AST float/complex literals across referee, cross-diff, and producer scripts; `0` JSON float literals across blind, cross-diff, and producer JSON outputs

---

## Summary of Blind Cross-Diff (`referee_blind_results.json` vs `a2_common_2o2t_s447_results.json`)

| Section | Matched / Total | Discrepancies | Disjoint Referee Realization |
| :--- | :---: | :---: | :--- |
| `META` | `4 / 4` | `0` | Independent AST & JSON float audit |
| `C1` | `15 / 15` | `0` | `2O` in `SU(2, Z[zeta_8]/2)`, `2T` as doubled Hurwitz unit quaternions, exact `int32` Schreier `K_5`, explicit `R^108` & `K_p^3` `mod 243` lifts |
| `C2` | `18 / 18` | `0` | Third split prime `GF(1069)` explicit linear intertwiner nullspaces (`72D`/`144D`) + exact `Z[omega]` `3,456`-element character inner products + all `5,832` orbit sites verified |
| `C3` | `100 / 100` | `0` | Exhaustive `#2T`/`#2O` census on all `14` manifolds + full `L3`, `L4`, joint `hat_G_3`, and `L5` Schreier subgroup lifting on `s447` and `s560` |
| `C4` | `24 / 48` | **`24`** | 120-dps (55+ accurate digits) 1D completing-the-square branch-corrected `mp.jtheta` + direct `mp.expm` + 12-trial Mezzadri Householder-QR Haar `U(3)` |
| **Total** | **`161 / 185`** | **`24`** | **`VERDICT: FAIL` (`discrepancies_count = 24 > 0`)** |

---

## Root Cause of the `24` Blind Discrepancies (All in `C4` Chiral Jarlskog Values)

Every single algebraic, topological, census, lifting, fundamental-domain, mirror-oddness, `m004`-vanishing, and Haar-`U(3)` claim in `C1`, `C2`, `C3`, and `C4` matched `100%` blindly. All `24` discrepancies occur in the signed numerical `J_K` and `J_U` entries of the `6` chiral `H_1 = Z` manifolds (`m266, s136, s447, s560, s754, s850`) under `kappa_bos = +1/3` and `kappa_spin = -3/19`, tracing to **two unpinned conventions in `relays/SCOPE_A2_COMMON_2O2T_SPIN_COVER_AND_S447.md`**:

1. **`12` `J_U` discrepancies (exact magnitude match `< 4.5e-11`, pure global sign flip):**
   - Blind referee computed standard CKM sign `J = +Im(det([H_u, H_d])) / (2 \Delta_u \Delta_d) = +Im(V_{01} V_{12} V_{02}^* V_{11}^*)`.
   - Producer (`a2_common_2o2t_s447_decisive.py:1069`) computed `J = -Im(det([H_u, H_d])) / (2 \Delta_u \Delta_d) = det(-i [H_u, H_d]) / (2 \Delta_u \Delta_d)`.
   - All `12` magnitudes `|J_U|` match the producer's 8-sig-fig strings to `<= 4.5e-11` (`<< 1e-7`).

2. **`12` `J_K` discrepancies (magnitude + sign mismatch of `2.6x`–`5.2x`):**
   - Scope Card `C4` (line 43) stated only *"via the canonical Hermitian (`I + kappa D_ch`) and unitary (`exp(i kappa D_ch)`) Heisenberg bridges on the discriminant `-15` pair `(H(L_15), H(L'_15))`"*, without specifying whether `K = I + kappa D_ch` acts symmetrically as a Kähler metric or one-sidedly on one lattice.
   - Blind referee implemented the symmetric Kähler canonicalization `(K^{-1/2} H(L_15) K^{-1/2}, K^{-1/2} H(L'_15) K^{-1/2})` (symmetric on the unordered pair `(H(L_15), H(L'_15))`).
   - Producer (`a2_common_2o2t_s447_decisive.py:1103-1105`) applied `K` **asymmetrically/one-sidedly to `H(L_15)` only**: `(K H(L_15) K, H(L'_15))` (note that even the opposite one-sided choice `(H(L_15), K H(L'_15) K)` differs by `~3.2x`).

### Complete List of All `24` Discrepancies

| # | Field | Blind Referee | Producer | `|ref - prod|` | `||ref| - |prod||` | Classification |
|---:|:---|---:|---:|---:|---:|:---|
| 1 | `C4.per_manifold.m266.J_K_bos_8` | `0.00271850234648` | `-0.0086900072` | `0.01140851` | `0.0059715049` | `K`-bridge def + sign |
| 2 | `C4.per_manifold.m266.J_K_spin_8` | `0.00104017332547` | `-0.0052627098` | `0.0063028831` | `0.0042225365` | `K`-bridge def + sign |
| 3 | `C4.per_manifold.m266.J_U_bos_8` | `0.00308001422882` | `-0.0030800142` | `0.0061600284` | `2.8820395e-11` | Global sign flip only |
| 4 | `C4.per_manifold.m266.J_U_spin_8` | `0.000743387251444` | `-0.00074338725` | `0.0014867745` | `1.4438361e-12` | Global sign flip only |
| 5 | `C4.per_manifold.s136.J_K_bos_8` | `-0.00287666301227` | `0.010793324` | `0.013669987` | `0.007916661` | `K`-bridge def + sign |
| 6 | `C4.per_manifold.s136.J_K_spin_8` | `-0.00129411265686` | `0.0066721897` | `0.0079663024` | `0.005378077` | `K`-bridge def + sign |
| 7 | `C4.per_manifold.s136.J_U_bos_8` | `-0.00367050957859` | `0.0036705096` | `0.0073410192` | `2.1414214e-11` | Global sign flip only |
| 8 | `C4.per_manifold.s136.J_U_spin_8` | `-0.000885908253764` | `0.00088590825` | `0.0017718165` | `3.7641986e-12` | Global sign flip only |
| 9 | `C4.per_manifold.s447.J_K_bos_8` | `-0.0004588442537` | `0.0017356974` | `0.0021945417` | `0.0012768531` | `K`-bridge def + sign |
| 10 | `C4.per_manifold.s447.J_K_spin_8` | `-0.000206529056925` | `0.0010645614` | `0.0012710905` | `0.00085803234` | `K`-bridge def + sign |
| 11 | `C4.per_manifold.s447.J_U_bos_8` | `-0.00059275431883` | `0.00059275432` | `0.0011855086` | `1.1699671e-12` | Global sign flip only |
| 12 | `C4.per_manifold.s447.J_U_spin_8` | `-0.000143066223439` | `0.00014306622` | `0.00028613244` | `3.4392609e-12` | Global sign flip only |
| 13 | `C4.per_manifold.s560.J_K_bos_8` | `-0.00714457612594` | `0.023795269` | `0.030939845` | `0.016650693` | `K`-bridge def + sign |
| 14 | `C4.per_manifold.s560.J_K_spin_8` | `-0.00294149865889` | `0.014977219` | `0.017918718` | `0.01203572` | `K`-bridge def + sign |
| 15 | `C4.per_manifold.s560.J_U_bos_8` | `-0.00836833236009` | `0.0083683324` | `0.016736665` | `3.9913727e-11` | Global sign flip only |
| 16 | `C4.per_manifold.s560.J_U_spin_8` | `-0.0020197671602` | `0.0020197672` | `0.0040395344` | `3.9795817e-11` | Global sign flip only |
| 17 | `C4.per_manifold.s754.J_K_bos_8` | `0.00796329574437` | `-0.024163534` | `0.03212683` | `0.016200238` | `K`-bridge def + sign |
| 18 | `C4.per_manifold.s754.J_K_spin_8` | `0.00241158732673` | `-0.012589923` | `0.01500151` | `0.010178336` | `K`-bridge def + sign |
| 19 | `C4.per_manifold.s754.J_U_bos_8` | `0.00721861964468` | `-0.0072186196` | `0.014437239` | `4.4680086e-11` | Global sign flip only |
| 20 | `C4.per_manifold.s754.J_U_spin_8` | `0.00174227435921` | `-0.0017422744` | `0.0034845488` | `4.0789521e-11` | Global sign flip only |
| 21 | `C4.per_manifold.s850.J_K_bos_8` | `-0.00531529537348` | `0.016657001` | `0.021972296` | `0.011341706` | `K`-bridge def + sign |
| 22 | `C4.per_manifold.s850.J_K_spin_8` | `-0.0019863779588` | `0.010087402` | `0.01207378` | `0.008101024` | `K`-bridge def + sign |
| 23 | `C4.per_manifold.s850.J_U_bos_8` | `-0.00593128140444` | `0.0059312814` | `0.011862563` | `4.4447947e-12` | Global sign flip only |
| 24 | `C4.per_manifold.s850.J_U_spin_8` | `-0.00143156448419` | `0.0014315645` | `0.002863129` | `1.5806421e-11` | Global sign flip only |

---

## Post-Unblinding Diagnostic & Audit Notes (Separate from Blind Verdict)

1. **Producer arithmetic is bug-free once conventions are specified:** Re-evaluating `C4` with our disjoint 120-dps 1D `mp.jtheta` + direct `mp.expm` engine under the producer's explicit `(K H(L_15) K, H(L'_15))` and `-Im(det([H_u, H_d])) / (2 \Delta_u \Delta_d)` definitions reproduces **all `28/28` producer Jarlskog values to `max_abs_diff = 4.8614693e-10`** (`<< 1e-7`).
2. **Producer formatting audit note:** `a2_common_2o2t_s447_decisive.py:1191-1194` uses `"0" if nm == "m004" else mp.nstr(...)` when formatting `m004`'s per-manifold JSON strings. Although `m004_max` was genuinely computed (`0.0` at 45-digit working precision, where SnapPy's 60-digit `Re(tau) = 4.27e-65` underflows relative to `1`), at 120-digit precision the unrounded values are `1.265e-68` (`J_K_bos`) and `4.799e-69` (`J_U_bos`). The literal `"0" if nm == "m004"` branch should be removed in favor of formatting the computed value directly.
3. **Recommended remediation to achieve a clean `PASS`:** Pin both conventions explicitly in `SCOPE_A2_COMMON_2O2T_SPIN_COVER_AND_S447.md` (`C4`) — namely `(K H(L_15) K, H(L'_15))` vs symmetric Kähler `(K^{-1/2} H(L_15) K^{-1/2}, K^{-1/2} H(L'_15) K^{-1/2})` and the global sign `-Im(det([H_u, H_d])) / (2 \Delta_u \Delta_d)` vs `+Im(det([H_u, H_d])) / (2 \Delta_u \Delta_d)` — and remove the `m004` literal `"0"` string override in `a2_common_2o2t_s447_decisive.py:1191-1194`.

---

## SHA-256 Seals

### Scripts (`SCRIPT_SHA256.txt`)
- `referee_a2_common_2o2t_s447.py`: `e14ea24a5e034d514e33b46f500f8e58ce1025f0c85776757563dfa40b82f73b`
- `cross_diff_a2_common_2o2t_s447.py`: `a480db7d6845f69966c0a588fe9afde45087133798357a20c0fa06e231813f43`

### Outputs (`OUTPUT_SHA256.txt`)
- `referee_blind_results.json`: `af97530750f5d6bcee1a2fbd4eaad49c56e17fa87874296e397f1842982c6ccb`
- `referee_cross_diff.json`: `f4f5a2046cd45b003977eecd6ad9fbe2b4c392d29f0eb1a40747a648e455b9c7`
