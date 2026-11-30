# PRE-REGISTRATION SCOPE CARD — A2-COMMON-2O2T-SPIN-COVER-AND-S447

- **Card label:** `A2-COMMON-2O2T-SPIN-COVER-AND-S447`
- **Seat code:** `fam3-v1-high-03`
- **Branch:** `agy-002/verify`
- **Date:** `2026-11-29`
- **Data boundary:** Strictly data-free (`0 of 19`, Rungs 1–3 only). Zero Standard Model targets, zero fitted parameters, zero external phases.
- **Premises:**
  - `B1221`, `B1641` on `main` (root manifold `m004`, finite-group monodromy and cusp foundations);
  - `Q0026` (`A2-WHOLE-CENSUS-E8-TWO-REGISTER-LOCK`: exhaustive `1,199`-manifold `<= 6`-tetrahedron census yielding `10` 2-gen `lock_248 + 2T` manifolds);
  - `Q0047` (`A2-CHIRAL-E8-SIBLINGS`: exhaustive `18` 3-gen `BD5+C4` closure yielding `4` 3-gen geometric-`lock_248 + 2T` manifolds and the `7` `H_1 = Z + lock_248 + 2T` survivors `m004, m266, s136, s447, s560, s850, s754`, pinned input `relays/a2_chiral_e8_siblings/a2_chiral_e8_siblings_input.json`, SHA-256 `f50211a4a0a00c2f`);
  - `Q0111` (`A2-CHIRAL-MARKER-WEIL-COUPLING`, bosonic `mod 243` curvature marker `kappa_bos = +1/3` and canonical Heisenberg bridge `D_ch = (i / sqrt(3)) (T_3 - T_3^{-1})`);
  - `Q0116` (`A2-METAPLECTIC-SPIN-TOWER-SINGLE-TICK`, spin double cover `tilde_G_k` over `2O` and spinorial `mod 243` curvature marker `kappa_spin = -3/19`).

## Pre-Registered Claims (`C1`–`C4`)

We pre-register the exact algebraic and topological statements to be computed and verified from scratch by `relays/a2_common_2o2t_s447/a2_common_2o2t_s447_decisive.py` (pre-sealed before its decisive run):

1. **`C1` — Minimal Common `2O x 2T` Spin-Flavor Cover `hat_G_k` & Central-Sign Decoupling:**
   - The diagonal image `Im(SL(2, Z) -> 2O x 2T)` has exact order **`1,152 = 48 x 24`** (the full direct product `2O x 2T`, NOT the central product of order `576`), explicitly witnessed by `R^{12} = (S C)^{12} -> (-1, +I) in 2O x 2T` (`ord_{2O}(R) = 8`, `ord_{2T}(R) = 6`), which decouples the two spin centers `z_{2O}` and `z_{2T}`.
   - Along the Markoff `3`-adic spin tower (`N = 27, 81, 243`), the diagonal image `hat_G_k = Im(SL(2, Z) -> tilde_G_k x 2T)` equals the fibered product `tilde_G_k x_{Z_3} 2T` locked on the shared `Z_3` abelianization (`C -> omega`), with exact orders `(|hat_G_3|, |hat_G_4|, |hat_G_5|) = (3456, 31104, 839808) = 8 * (|tilde_G_3|, |tilde_G_4|, |tilde_G_5|)`.
   - The kernel `ker(hat_G_k -> tilde_G_k) ~= Q_8` (order `8`) sits entirely inside the basepoint stabilizer `hat_H_k = Stab_{hat_G_k}((3,3,3))` of exact orders `(48, 48, 144)`, with exact structure `hat_H_3 ~= 2T x Z_2` (`|[hat_H_3, hat_H_3]| = 8 = |Q_8|`, `|hat_H_3^{ab}| = 6`, `|Z(hat_H_3)| = 4`, `14` conjugacy classes, `z_{2T} in [hat_H_3, hat_H_3]`, `z_{2O} not in [hat_H_3, hat_H_3]`).

2. **`C2` — Scalar No-Go, Rank-2 Quaternionic Unlock, & Coprime `gcd(3, 4) = 1` Unbroken Curvature Isolation:**
   - **Scalar No-Go:** Because `z_{2T} = (1, -I) in [hat_H_k, hat_H_k] = Q_8`, every 1D character `chi` of `hat_H_k` satisfies `chi(z_{2T}) = +1`, forcing `dim Hom_{SL(2,Z)}(H_3^+, Ind_{hat_H_k}^{hat_G_k}(chi)) = 0` for all `6` 1D characters at `mod 27` (checked directly over dual split primes `GF(1009)` and `GF(1033)`) and for all `k >= 3`.
   - **Rank-2 Quaternionic Unlock (Flat `m = 0`):** Inducing from the unique 2D quaternionic irrep `rho_{Q_8}` (`z_{2T} = -I_2`) gives `Ind(psi_{j,m}^{(s)} x Res(H_3^+(L_{15}))) ~= B_{j,m}^{(s)} x H_3^+(L_{15})`. Directly over `GF(1009)` and `GF(1033)` at `mod 27`:
     - Spinorial-Markoff branch `s = 1` (`S^2_diag = +I`): `Hom = [0, 0, 0]` into both `H_3^+(L_{15})` and `H_3^+(L'_{15})`.
     - Bosonic-Markoff x Spinorial-Weil branch `s = 0` (`S^2_diag = -I`): `Hom(H_3^+(L_{15}), B_{j,0} x H_3^+(L_{15})) = [1, 0, 0]` and `Hom(H_3^+(L'_{15}), B_{j,0} x H_3^+(L_{15})) = [0, 1, 0]`.
   - **Coprime Unbroken Curvature Isolation (`m = 1, 2` at `mod 243`):** The explicit `mod 243` holonomy loop `K_p = R^{27} L^2 R^3 L^2 R^4` has exact order `3` in `tilde_G_5`, `K_p = +1` in `2O`, and exact order `4` in `2T` (`K_p -> (1, 1, 1, 2) in Q_8 <= 2T`), hence exact order `12` in `hat_G_5`. Because `gcd(3, 4) = 1`, `K_p^4` equals `K_p` in `tilde_G_5` (`4 == 1 mod 3`) while `K_p^4 = +I` in BOTH `2O` and `2T`, placing the entire `27`-element normal `3`-group `N = <<K_p^4>> = ker(hat_G_5 -> hat_G_4)` inside `ker(hat_G_5 -> 2O x 2T)`. On every site `x = g . (3,3,3)` of the `5,832`-site `mod 243` orbit, `g K_p^4 g^{-1} in N` fixes `x` and multiplies the fiber of `B_{j,m}^{(s)}` by `omega^m != 1` (`m = 1, 2`), forcing `(B_{j,m}^{(s)})^N = {0}` and therefore `dim Hom_{SL(2,Z)}(H_3^+, B_{j,m}^{(s)} x H_3^+) = 0` for all `j in {0, 1, 2}`, `s in {0, 1}`, and `m in {1, 2}` even on the full common spin cover `hat_G_5` (`839,808`).

3. **`C3` — Unique Census Selection of Chiral `s447` & Unobstructed Tower Surjection onto `hat_G_5` (`839,808`):**
   - Exhaustive `2T` and `2O` surjection census across all `14` `lock_248 + 2T` manifolds in the `1,199`-manifold census (`<= 6` tet) from `Q0026`/`Q0047` (`10` 2-gen + `4` 3-gen geometric-`lock_248`):
     - `12/14` manifolds — including `m004`, all `4` torsion 2-gen (`m247, s070, s099, s820`), `3` other `H_1 = Z` chiral siblings (`m266, s136, s850`), and all `4` 3-gen geometric-`lock_248 + 2T` manifolds (`m207, s556, s754, s882`) — have `#2O = 0`.
     - Only `s447` (`#2O = 144`, `6` conj classes, geometric `SL(2, F_25)` lock) and `s560` (`#2O = 48`, `2` conj classes, non-geometric `SL(2, F_25)` lock) survive, making **`s447` unique among all `1,199` census manifolds (`<= 6` tet)** satisfying geometric `lock_248 + 2T + 2O`.
   - Exact unobstructed tower lifting for every `2O` class of `s447` (`6/6`) and `s560` (`2/2`):
     - `2O (48) -> tilde_G_3 (432)`: `27/81` valid lifts, `18/81` surjective per `2O` class (`2,592` surjections for `s447`; `864` for `s560`).
     - `tilde_G_3 (432) -> tilde_G_4 (3,888)`: `27/81` valid lifts, `27/27` (`100%`) surjective per `L3` surjection.
     - `tilde_G_4 (3,888) -> tilde_G_5 (104,976)`: `243/729` valid lifts per `L4` surjection, with explicit surjective witnesses verified via Schreier subgroup generation `|H cap K_5| = 27` (`|H| = 3888 * 27 = 104,976`).
   - Cyclic homology locking (`H_1 = Z`): for both `s447` and `s560`, pairing a surjective `tilde_G_3` lift with all `4` `2T` conjugacy classes yields exact image order `3,456` on all `4` classes (`2` classes equal exact `hat_G_3`, `2` classes equal its conjugate fibered product), and by `Q_8` kernel containment extends to exact surjections onto `hat_G_4` (`31,104`) and `hat_G_5` (`839,808`).

4. **`C4` — Zero-Free-Parameter Mostow-Rigid Cusp Jarlskog `J(tau_FD(M))` on All `7` `H_1 = Z` Survivors:**
   - All `7` `H_1 = Z + lock_248 + 2T` manifolds already have canonical SnapPy cusp shapes `tau_cusp(M)` inside the `SL(2, Z)` fundamental domain (`tau_FD(M) = tau_cusp(M)`).
   - **Exact `C4` formulas (pinned pre-v3 per Cold-Room Referee `v1` `232ebe093` audit of `Q0111`/`Q0116` conventions):**
     - `D_ch = (i / sqrt(3)) (T_3 - T_3^{-1})` where `T_3 |a> = |a + 1 mod 3>` is the `3 x 3` cyclic shift `[[0, 0, 1], [1, 0, 0], [0, 1, 0]]`;
     - Rank-2 discriminant `-15` Weil-theta Gram matrices `H(L_15)` (`x^2 + xy + 4y^2`) and `H(L'_15)` (`2x^2 + xy + 2y^2`) formed via CRT `M_{3x5}[a_3, a_5] = Theta_{(10 a_3 + 6 a_5) mod 15}(tau)` and `H = M_{3x5} M_{3x5}^H`;
     - **Hermitian bridge (`J_K`):** `H_u = K H(L_15) K`, `H_d = H(L'_15)` with `K = I_3 + kappa D_ch` (one-sided action on `H(L_15)` matching `Q0111`);
     - **Unitary bridge (`J_U`):** `H_u = U H(L_15) U^H`, `H_d = H(L'_15)` with `U = exp(i kappa D_ch)` (matching `Q0111`);
     - **Jarlskog invariant sign convention:** `J(H_u, H_d) = -Im(det([H_u, H_d])) / (2 Delta_u Delta_d)`, where `Delta_f = (e_{f,2} - e_{f,1})(e_{f,2} - e_{f,0})(e_{f,1} - e_{f,0})` for sorted real eigenvalues `e_{f,0} <= e_{f,1} <= e_{f,2}` of `H_f` (equivalently `det(-i [H_u, H_d]) / (2 Delta_u Delta_d)`).
   - At `45`-digit `mpmath` precision under both exact `mod 243` rational curvature markers (`kappa_bos = +1/3` from `Q0111` and `kappa_spin = -3/19` from `Q0116`):
     - Amphicheiral `m004` gives `|J_K|, |J_U| < 10^{-40}` (uniformly formatted without manifold-name branching).
     - Every chiral sibling (`m266, s136, s447, s560, s850, s754`) yields strictly nonzero `J_K, J_U` under both `kappa_bos` and `kappa_spin`, with exact mirror oddness `J(-conj(tau_FD)) = -J(tau_FD)` (`< 1e-44`) and exact `10`-trial deterministic Haar `U(3)` basis-scrambling invariance (`< 1e-38`).

## Falsification Criteria

The computation FAILS if any of the following occur:
- `|Im(SL(2,Z) -> 2O x 2T)| != 1152`, or `R^{12} != (-1, +I)`, or `|hat_G_k| != 8 * |tilde_G_k|`, or `hat_H_3` invariants disagree with `2T x Z_2`.
- Any of the `6` 1D characters of `hat_H_3` has nonzero `GF(1009)` or `GF(1033)` intertwiner with `H_3^+`, or the `s=0` rank-2 quaternionic unlock disagrees with `[1,0,0]` / `[0,1,0]`, or `ord_{2T}(K_p) != 4`, or `K_p^4` fails to lie in `ker(hat_G_5 -> hat_G_4) cap ker(hat_G_5 -> 2O x 2T)`, or `|N| != 27`.
- Any of the `12` excluded `lock_248 + 2T` manifolds admits a `2O` surjection, or `s447`/`s560` fails to lift surjectively to `tilde_G_3 (432)`, `tilde_G_4 (3,888)`, `tilde_G_5 (104,976)`, and `hat_G_3 (3,456)`.
- `|J(m004)| >= 1e-40`, any chiral sibling gives `J == 0`, mirror oddness error `>= 1e-42`, or any of `10` Haar `U(3)` basis scramblings shifts `J` by `>= 1e-38`.
- Any AST float/complex literal exists in the producer or control script, any JSON float literal exists in the results file, or any planted-fault control fails to exit `1` with zero stderr.
