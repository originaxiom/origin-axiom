# `QHC-6` Frozen Pure-Listening Protocol (Notebook Room — Guardrails 1–11 & Upgraded Rules U1–U5)

- **Location:** `/Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc6_3d_geometry_backreaction_and_dw3/`
- **Two-Room Isolation & Quarantine:** Zero files in `/Users/dri/.gemini/antigravity/scratch/origin-axiom-agy-cusp-2026-11-20` are modified. Zero contact with `m004` / Standard Model scaffolding / Codex `.py` code.
- **Vocabulary Firewall (Guardrail 9):** Zero physics or expectation-proxy nouns in any probe script, Phase-2 script, or raw/Phase-2 JSON output.
- **Upgraded `v2.0` Discipline (Rule U1):** Every index set, seed, step count, target edge degree, radius, diffusion window, and group list frozen below MUST match the executed scripts 1-to-1 and be audited by `hostile-referee-v2`.

---

## Frozen Zero-Parameter Definitions

### Probe 1 — Lifting the Geometry Wall to 3D Orientable Simplicial Complexes (`probe1_3d_geometry_wall.py`)
- **Common Data Structure:** Closed orientable 3D simplicial triangulation stored as positively oriented tetrahedra `tets = [(v0, v1, v2, v3), ...]` (all 4 vertices distinct, opposite orientations on every shared face, exact Euler characteristic `chi = V - E + F - T == 0` on `S^3` and `T^3`). Discrete 3D edge-degree curvature energy: $E_{\text{curv}}^{(3D)}(d_*) = \sum_{e \in E} (\deg(e) - d_*)^2$, where $\deg(e)$ is the number of tetrahedra incident to edge $e$.
- **Five Regimes Tested Side-by-Side (`T >= 1,000` tetrahedra):**
  1. **`Flat_T3_Control`:** Periodic `6 x 6 x 6` Kuhn triangulation of `T^3` (`V = 216, E = 1,512, F = 2,592, T = 1,296, chi = 0`), calibrated 3D flat benchmark.
  2. **`3A_Unconstrained_S3`:** Starting from $\partial\Delta^4$ (`V = 5, E = 10, F = 10, T = 5, chi = 0`), `750` deterministic steps: `step % 3 != 0` applies a `1-4` subdivision (`500` total, tet index `(step * 2654435761) % len(tets)`); `step % 3 == 0` attempts `1` unconstrained valid `2-3` move (scanning shared faces from `(step * 2654435761) % len(faces)`).
  3. **`3B_Apollonian_14_S3`:** Pure `500` `1-4` subdivisions on `S^3` (`0` `2-3`/`3-2` moves; `V = 505, T = 1,505, chi = 0`).
  4. **`3C_CurvSmooth_d5_S3` (`d_* = 5`):** `500` `1-4` subdivisions on `S^3`; after each `1-4`, relax strictly curvature-decreasing valid `2-3` and `3-2` moves ($\Delta E_{\text{curv}}^{(3D)}(5) < 0$) to **exact global quiescence** (`0` decreasing `2-3` or `3-2` moves remaining).
  5. **`3C_CurvSmooth_d6_S3` (`d_* = 6`):** Identical zero-parameter protocol with target edge degree `d_* = 6` (tested side-by-side with `d_* = 5`, zero knob-tweaking!).
- **Exact Zero-Noise 3D Geometric Observables:**
  - `V, E, F, T, chi, min_edge_deg, max_edge_deg, E_curv_d5, E_curv_d6`,
  - Exact BFS vertex-graph ball sums `sum_balls[r]` (`r = 1..8`), saturation `sat[r] = mean_balls[r] / V`, cumulative `d_ball(r)` and local `step_d(r)` at max unsaturated radius `r_u` (`sat < 0.30`),
  - **Exact 4-Regular Dual-Graph Lazy Random Walk (`T_lazy = (4 I + A_{T*}) / 8` on dual tetrahedra):** Over `64` evenly-spaced dual tetrahedra (`idx = (i * T) // 64` for `i = 0..63`), compute **EXACT INTEGER** scaled return sums `R_int_sum(sigma) = sum_{i=0}^{63} (8^sigma * p_sigma(t_i, t_i))` for `sigma = 1..32`, and exact doubling spectral dimension $d_s(\sigma \to 2\sigma) = -2 \log_2(P(2\sigma)/P(\sigma))$ at `(4->8, 8->16, 16->32)`!

---

### Probe 2 — Dynamic Defect–Geometry Back-Reaction in 2D (`probe2_defect_geometry_backreaction.py`)
- **Setup:** Growing `T^2` 2D $\Delta$-complex (`V = 7 -> 1,007`, `1,000` `1-3` subdivisions + `D1_CurvSmooth` local `Delta E_curv < 0` relaxation) carrying a discrete $G$-connection (`Z_3, S_3, A_4`).
- **Zero-Parameter Topological Pinning Rule:** An edge is flippable under `D1_CurvSmooth` iff BOTH adjacent triangles are flat (`h(f1) == 1_G and h(f2) == 1_G`). Edges adjacent to a non-flat defect triangle (`h(f) != 1_G`) are topologically pinned. When a `1-3` subdivision hits a defect triangle, the defect holonomy stays on child `f0` (conserving boundary holonomy) while children `f1, f2` are flat.
- **Five Scenarios Compared Side-by-Side (`V = 1,007`):**
  1. **`Flat_Baseline`:** `0` defects (`h(f) == 1_G` everywhere).
  2. **`Abelian_Z3_Recombined`:** Vacuum-neutral `Z_3` pair `(1, 2)` after behind-the-back `2-2` Pachner braiding with `d = 2` -> annihilates to `1_G` (`0` pinned defects!).
  3. **`NonAbelian_S3_Cheshire`:** Vacuum-neutral `S_3` transposition pair after behind-the-back `2-2` Pachner braiding with non-commuting transposition -> permanent commutator defect (`1` pinned 3-cycle defect!).
  4. **`NonAbelian_A4_Cheshire`:** Vacuum-neutral `A_4` pair using the first non-commuting pair in canonical order (`3-cycle (1 2 3)` with `double transposition (0 1)(2 3)`) after behind-the-back `2-2` Pachner braiding -> permanent commutator defect `(0 3)(1 2)` in `V_4` (`1` pinned defect!).
  5. **`Static_Z3_Pinned_Control`:** Single manually placed `Z_3` defect (`1` pinned defect, separating generic pinning halo from non-abelian annihilation asymmetry per Mirage `M2`!), PLUS multi-defect density scaling **`Multi_A4_4defects`** (`4` pinned `A_4` defects) and **`Multi_A4_8defects`** (`8` pinned `A_4` defects).
- **Exact Observables:** Global `E_curv`, `max_deg`, radial excess curvature sums `sum(deg(v) - 6)` and `sum((deg(v) - 6)^2)` on BFS rings `d = 0, 1, 2, 3` around defect vertices vs bulk (`d > 3`), and exact integer dual-graph return sums at defect triangle(s) `R_int_defect(sigma)` vs bulk `R_int_bulk(sigma)` (`sigma = 4, 8, 16, 32`).

---

### Probe 3 — 3D `GF(2)` Dijkgraaf–Witten `H^3(G, F_2)` Census & Direct 3D Pachner Invariance (`probe3_3d_h3_dw_census.py`)
- **Literature Benchmarks (Guardrail 4):** `OEIS A000001 (1..8) = [1, 1, 1, 2, 1, 2, 1, 5]` (`13` non-trivial groups `2 <= |G| <= 8`: `Z_2, Z_3, Z_4, V_4, Z_5, Z_6, S_3, Z_7, Z_8, C4xC2, C2^3, D_4, Q_8`); known `dim H^3(G, F_2)` (`Z_2: 1, Z_3: 0, S_3: 1, Q_8: 1, Z_5: 0, Z_7: 0`).
- **Part 3A — Exhaustive `13`-Group `H^3(G, F_2)` & `T^3` Commuting-Triple DW3 Census:**
  - Exact `GF(2)` normalized 3-cochain cohomology `dim Z^3, dim B^3, dim H^3(G, F_2)`.
  - Exact commuting triples `|{(a, b, c) in G^3 : ab=ba, bc=cb, ac=ca}|`, exact flat `T^3` bundles `|Hom(Z^3, G)/G|`, and exact **3-torus-detectable DW3 rank** `dim_DW_T3(G, F_2)` via the alternating 6-term 3-torus evaluation $\Phi_{\omega_3}(a, b, c) = \sum_{\pi \in S_3} \omega_3(g_{\pi(0)}, g_{\pi(1)}, g_{\pi(2)}) \pmod 2$.
- **Part 3B — Direct `2-3`, `3-2`, & `1-4` Pachner Invariance of the Exact Vertex-Ordered Tetrahedron 3-Cocycle Sum:**
  - On periodic `3 x 3 x 3` Kuhn `T^3` (`V = 27, T = 162`) and `S^3` (`V = 5, T = 5`), place explicit flat $G$-connections for `Z_2, V_4, S_3, D_4, Q_8, C2^3` (using a `DW_T3`-active commuting triple whenever `dim_DW_T3 > 0`, and a non-trivial commuting triple otherwise).
  - Apply `150` deterministic `1-4`, `2-3`, and `3-2` Pachner moves (`50` `1-4` + `50` `2-3` + `50` `3-2` attempts, injecting random vertex gauges `h in G` at every new `1-4` vertex), verifying **`0` non-flat triangles** AND **`0` mismatches** of the direct vertex-ordered tetrahedron 3-cocycle sum $\sum_{\Delta=(v_0<v_1<v_2<v_3)} \omega_3(g_{v_0\to v_1}, g_{v_1\to v_2}, g_{v_2\to v_3}) \pmod 2$ against $\Phi_{\omega_3}(a, b, c)$!
