# `QHC-7` Frozen Pure-Listening Protocol (Notebook Room — Guardrails 1–11 & Upgraded Rules U1–U5)

- **Location:** `/Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc7_3d_relaxation_causal_defects_and_h3_u1/`
- **Two-Room Isolation & Quarantine:** Zero files in `/Users/dri/.gemini/antigravity/scratch/origin-axiom-agy-cusp-2026-11-20` are modified. Zero contact with `m004` / Standard Model scaffolding / Codex `.py` code.
- **Vocabulary Firewall (Guardrail 9):** Zero physics or expectation-proxy nouns in any probe script, Phase-2 script, or raw/Phase-2 JSON output.
- **Upgraded `v2.0` Discipline (Rule U1):** Every index set, seed, step count, move set, energy formula, lattice size, and group list frozen below MUST match the executed scripts 1-to-1 and be audited by `hostile-referee-v2`.

---

## Frozen Zero-Parameter Definitions

### Probe 1 — Attacking the 3D Frustration Wall (`probe1_3d_frustration_escape.py`)
- **Common Data Structure:** Closed orientable 3D simplicial triangulation `tets = [(v0, v1, v2, v3), ...]` (all 4 vertices distinct, opposite orientations on every shared face, exact Euler characteristic `chi = V - E + F - T == 0`).
- **Two Exact Integer 3D Curvature Energies:**
  1. $E_{\text{curv}}^{(3D)}(5) = \sum_{e \in E} (\deg(e) - 5)^2$.
  2. Exact integer-scaled Regge dihedral-deficit energy: $E_{\text{Regge}}^{(10)} = \sum_{e \in E} (10 \deg(e) - 51)^2$ (exact integer `5.1` approximation to $2\pi / \arccos(1/3) \approx 5.1043$, zero continuous parameters).
- **Local Bistellar Moves:**
  - `1-4` subdivision on tet `(step * 2654435761) % len(tets)` (`step = 1..500`).
  - `2-3` move on a shared face `(a, b, c)` between `(a, b, c, d)` and `(a, c, b, e)` when `d != e` and edge `(d, e)` does not exist.
  - `3-2` move on a degree-3 edge `(d, e)` whose 3 incident tets form a cyclic ring around `(d, e)` when the opposite face `(a, b, c)` does not exist.
  - **`4-4` bistellar edge-swap** on a degree-4 edge `(u, v)` whose 4 incident tets form a cyclic 4-ring `(u, v, x0, x1), (u, v, x1, x2), (u, v, x2, x3), (u, v, x3, x0)`: replaces `(u, v)` with diagonal `(x0, x2)` (if edge `(x0, x2)` does not exist) or `(x1, x3)` (if edge `(x1, x3)` does not exist), strictly preserving `V, E, F, T` and orientability while changing the 4 polar edge degrees by `-1` and 4 equator edge degrees by `+1`.
- **Five 3D Regimes Tested Side-by-Side (`T >= 1,000`):**
  1. **`Flat_T3_Control`:** Periodic `6 x 6 x 6` Kuhn triangulation of `T^3` (`V = 216, E = 1,512, F = 2,592, T = 1,296, chi = 0`).
  2. **`3C_d5_no44_S3`:** Starting from $\partial\Delta^4$ (`V = 5, T = 5`), `500` `1-4` subdivisions + `2-3`/`3-2` strictly $E_{\text{curv}}^{(3D)}(5)$-decreasing relaxation to exact global quiescence (`V = 505`).
  3. **`3D_d5_plus44_S3`:** Same `500` `1-4` subdivisions on `S^3`, relaxing strictly $E_{\text{curv}}^{(3D)}(5)$-decreasing `2-3`, `3-2`, AND `4-4` moves to exact global quiescence (`V = 505`).
  4. **`3D_Regge51_plus44_S3`:** Same `500` `1-4` subdivisions on `S^3`, relaxing strictly $E_{\text{Regge}}^{(10)}$-decreasing `2-3`, `3-2`, AND `4-4` moves to exact global quiescence (`V = 505`).
  5. **`3D_Regge51_plus44_T3`:** Starting from periodic `3 x 3 x 3` Kuhn `T^3` (`V = 27, T = 162, chi = 0`), `500` `1-4` subdivisions + strictly $E_{\text{Regge}}^{(10)}$-decreasing `2-3`, `3-2`, AND `4-4` moves to exact global quiescence (`V = 527`).
- **Exact Zero-Noise Observables:** `V, E, F, T, chi, min_edge_deg, max_edge_deg, E_curv_d5, E_Regge10, m23, m32, m44`, and exact integer 4-regular dual-graph lazy-walk return sums `R_int_sum(sigma)` (`sigma = 1..32`, `64` evenly-spaced dual tetrahedra `idx = (i * T) // 64`) giving `d_s(4->8, 8->16, 16->32)`.

---

### Probe 2 — Directed Foliated `(1+1)D` Triangulation & Defect-Collision Wakes (`probe2_causal_defect_lightcones.py`)
- **Part 2A — Strict Directed-Cone No-Signaling & Counter-Moving Defect Collisions (`Z_3, S_3, A_4`):**
  - Foliated `(1+1)D` cylinder triangulation (`S^1 x [0, 16]`, `L = 32` ring vertices per slice, `T = 16` layers -> `V = 544`, `F = 1,024` triangles): each layer `[t, t+1]` has upward triangles `(x_t, (x+1)_t, x_{t+1})` and downward triangles `(x_{t+1}, (x+1)_{t+1}, (x+1)_t)` with directed edges `t -> t+1` (`(x, t) -> (x, t+1)` and `(x+1, t) -> (x, t+1)`).
  - Exact future cone $J^+(x_0, t_0)$: directed BFS along forward edges from `(x_0, t_0)`.
  - **No-Signaling Check:** For `Z_3, S_3, A_4`, apply local defect injection / local gauge shifts strictly at `(x_0 = 16, t_0 = 4)` and verify **`0`** changes in any triangle holonomy strictly outside $J^+(16, 4)$.
  - **Exhaustive Counter-Moving Collision Commutator Census:** Across all `(G.n - 1)^2` non-trivial defect pairs `(c_L, c_R)` (`c_L != 1, c_R != 1`) in `Z_3` (`4` pairs), `S_3` (`25` pairs), and `A_4` (`121` pairs), compute the exact algebraic behind-the-back braided commutator wake `[c_L, c_R] = c_L^{-1} c_R^{-1} c_L c_R` (count of non-trivial wakes `[c_L, c_R] != 1` and distinct non-trivial wake charges).
- **Part 2B — Dynamic Foliated Back-Reaction Wake (`5` Scenarios Side-by-Side):**
  - Grow `T = 24` layers (`t = 0..24`) starting from an `L_0 = 16` spatial ring (`L_t = 16 + t`, `L_24 = 40`): at each layer `t -> t+1`, initialize `d_counts = [1] * L_t`, add `+1` at blind deterministic growth index `pos_t = (t * 7 + 3) % L_t`, and apply a blind deterministic local curvature bump moving `1` unit from `(pos2 + 1) % L_t` to `pos2 = (t * 5 + 2) % L_t` (independent of any defect). Then run **`1` non-overlapping speed-`1` local causal chord-flip pass (`UD <-> DU`, `Delta E_curv < 0`)** around the slice (each vertex moves at most `1` spatial unit per layer, preserving strict lightcone speed `c = 1`), **pinned** at the active defect worldline vertex whenever a surviving defect is present for `t >= 6`!
  - Five scenarios compared side-by-side (`t_coll = 6`, collision vertex `x_coll = 8`):
    1. **`Flat_Foliated`:** `0` defects (`pinned_from_t = -1`).
    2. **`Abelian_Z3_Collision`:** Vacuum-neutral `Z_3` pair collides at `t = 6` -> annihilates (`[c_L, c_R] = 0` for all pairs, `pinned_from_t = -1`).
    3. **`NonAbelian_S3_Collision`:** First non-commuting `S_3` pair in canonical order collides at `t = 6` -> permanent commutator wake `[c_L, c_R] != 0` stays pinned along its leftmost forward worldline for `t = 6..23` (`pinned_from_t = 6`).
    4. **`NonAbelian_A4_Collision`:** First non-commuting `A_4` pair in canonical order collides at `t = 6` -> permanent commutator wake `[c_L, c_R] != 0` stays pinned along its leftmost forward worldline for `t = 6..23` (`pinned_from_t = 6`).
    5. **`Static_Z3_Worldline_Control`:** Single manually pinned `Z_3` defect worldline for `t = 6..23` (`Mirage Kill M2` separating generic worldline pinning from non-abelian collision survival!).
  - **Exact Observables:** Global `E_curv = sum (deg(v) - 6)^2` on interior vertices (`1 <= t <= 23`), exact squared curvature per vertex **strictly inside the future cone $J^+(8, 6)$ vs. strictly outside $J^+(8, 6)$**, and exact `0` degree difference strictly outside $J^+(8, 6)$ vs. `Flat_Foliated`!

---

### Probe 3 — 3D `H^3(G, F_2 & F_3)` `T^3` vs. Lens-Space (`RP^3`, `L(3, 1)`) DW3 Census & Direct 3D Pachner Invariance (`probe3_3d_h3_f2_f3_lens_census.py`)
- **Group Ensemble (`14` Non-Trivial Groups):** All `13` non-trivial groups `2 <= |G| <= 8` (`Z_2, Z_3, Z_4, V_4, Z_5, Z_6, S_3, Z_7, Z_8, C4xC2, C2^3, D_4, Q_8`; `OEIS A000001 = [1, 1, 1, 2, 1, 2, 1, 5]`) PLUS **`A_4` (`|G| = 12`)**.
- **Part 3A — Exact `F_2` & `F_3` 3-Cocycle Cohomology + `T^3` vs. `RP^3` & `L(3, 1)` Evaluation:**
  - Exact normalized 3-cocycle cohomology over `F_2` (`p = 2`) and `F_3` (`p = 3`): `dim H^3(G, F_2)` and `dim H^3(G, F_3)`.
  - Exact signed alternating 3-torus rank `dim_DW_T3(G, F_p)` via $\Phi_{\omega_3}(a, b, c) = \sum_{\pi \in S_3} \operatorname{sgn}(\pi)\,\omega_3(g_{\pi(0)}, g_{\pi(1)}, g_{\pi(2)}) \pmod p$ over commuting triples.
  - Exact cyclic lens-space ranks:
    - `dim_DW_RP3(G, F_2)` via $\Psi_{\omega_3}^{(2)}(g) = \omega_3(g, g, g) \pmod 2$ over involutions ($g^2 = 1, g \neq 1$).
    - `dim_DW_L31(G, F_3)` via $\Psi_{\omega_3}^{(3)}(g) = \omega_3(g, g, g) + \omega_3(g, g^2, g) \pmod 3$ over order-3 elements ($g^3 = 1, g \neq 1$).
- **Part 3B — Direct `1-4`, `2-3`, & `3-2` 3D Pachner Invariance on Closed Orientable `RP^3` & `L(3, 1)` Triangulations:**
  - Explicit `RP^3 = sd^1(16\text{-cell}) / \mathbb{Z}_2` (`V = 40, E = 232, F = 384, T = 192, chi = 0`) and `L(3, 1) = sd^1(C_6 * C_6) / \mathbb{Z}_3` (`V = 56, E = 344, F = 576, T = 288, chi = 0`).
  - Place explicit lifted flat $G$-connections for:
    - **`RP^3` (`F_2`):** `Z_2, V_4, S_3, D_4, Q_8, C2^3, A_4` (using an involution `g` activating `DW_RP3` whenever `dim_DW_RP3 > 0`, or any involution otherwise).
    - **`L(3, 1)` (`F_3`):** `Z_3, Z_6, S_3, A_4` (all 4 groups of `|G| <= 12` in our ensemble with order-3 elements!).
  - Apply `150` deterministic `1-4`, `2-3`, and `3-2` 3D Pachner moves (`50` `1-4` + `50` `2-3` + `50` `3-2` attempts, injecting random vertex gauges `h in G` at every new `1-4` vertex), verifying **`0` non-flat triangles** AND **`0` mismatches** of the signed vertex-ordered tetrahedron 3-cocycle sum $\sum_{\Delta=(v_0<v_1<v_2<v_3)} \operatorname{sgn}(\Delta)\,\omega_3(g_{v_0\to v_1}, g_{v_1\to v_2}, g_{v_2\to v_3}) \pmod p$!
