# `QHC-5` Frozen Pure-Listening Protocol (Notebook Room — Guardrails 1–11 & Upgraded Rules U1–U5)

- **Location:** `/Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc5_geometry_and_coupled_holonomy/`
- **Two-Room Isolation & Quarantine:** Zero files in `/Users/dri/.gemini/antigravity/scratch/origin-axiom-agy-cusp-2026-11-20` are modified. Zero contact with `m004` / Standard Model scaffolding / Codex `.py` code.
- **Vocabulary Firewall (Guardrail 9):** Zero physics or expectation-proxy nouns in any probe script, Phase-2 script, or raw/Phase-2 JSON output.
- **Upgraded `v2.0` Discipline (Rule U1):** Every index set, seed, step count, radius, diffusion window, group list, and Mirage kill-criterion frozen below MUST match the executed scripts 1-to-1 and be audited by `hostile-referee-v2`.

---

## Frozen Zero-Parameter Definitions & Anti-Deception Criteria

### Probe 1 — Six Zero-Parameter 2D $\Delta$-Complex Regimes (`probe1_geometry_wall_2d_regimes.py`)
- **Common Data Structure:** Half-edge dart map `(alpha, phi, dart_tail_v)` with persistent vertex IDs (`chi = V - E + F`, Gauss–Bonnet `sum(6 - deg(v)) = 6 chi`, exact integer curvature energy `E_curv = sum_v (deg(v) - 6)^2`). Deterministic integer LCG: `state = (1103515245 * state + 12345) & 0x7fffffff`.
- **Six Regimes Tested Side-by-Side (`V >= 1,000`):**
  1. **`Flat_T2`:** Regular `32 x 32` triangular torus lattice (`V = 1,024, E = 3,072, F = 2,048, chi = 0, E_curv = 0`).
  2. **`A_Unconstrained` (`S^2` & `T^2`):** `QHC-4` canonical `1,500`-step schedule (`1,000` `1-3` + `500` `2-2` flips; `V = 1,004` `S^2`, `V = 1,007` `T^2`).
  3. **`B_Apollonian_13` (`S^2` & `T^2`):** `1,000` pure `1-3` subdivisions (`0` `2-2` flips; face chosen deterministically `(step * 2654435761) % len(faces)`; `V = 1,004` `S^2`, `V = 1,007` `T^2`).
  4. **`C_Uniform_DT` (`S^2` & `T^2`):** Starting from `B_Apollonian_13`, `30,000` deterministic LCG-seeded (`seed = 424242` for `S^2`, `seed = 424243` for `T^2`) uniform `2-2` Pachner flip attempts (applying flip whenever `face(d) != face(alpha(d))`; `V = 1,004` `S^2`, `V = 1,007` `T^2`).
  5. **`D_CurvSmooth` (`S^2` & `T^2`):** Local strictly curvature-decreasing `2-2` flip rule (`Delta E_curv < 0`, computed directly from exact vertex-degree deltas of the 4 incident endpoint vertices):
     - **`D1_Interleaved_Growth` (`S^2` & `T^2`):** `1,000` `1-3` subdivisions (same face selection as `B_Apollonian_13`), relaxing strictly curvature-decreasing edges to **exact global quiescence** (`0` decreasing flippable edges left, ascending edge-index scan) after EVERY subdivision (`V = 1,004` `S^2`, `V = 1,007` `T^2`).
     - **`D2_Pure_Relaxation` (`S^2` & `T^2`):** Starting from `C_Uniform_DT`, relax strictly curvature-decreasing edges to **exact quiescence** (`0` decreasing edges left), comparing **3 asynchronous schedules** (`ascending`, `descending`, `steepest`) on final `E_curv`, `max_deg`, and flip count (`D3_Coherence_Price` confluence / jamming check!).
     - **`D3_Pentagon_Monotonicity`:** On `D1` at steps `10, 30, 100` (and `C_Uniform_DT`), inspect all 3-distinct-face pentagons and count how many have (a) exact topological `2`-flip vs `3`-flip closure (`0` blocked), and (b) BOTH the `2`-flip branch AND the `3`-flip branch strictly curvature-decreasing!
  6. **`E_CDT_2D` (`T^2`, `Ambjørn–Loll 1998` Benchmark):** `T = 32` foliated spatial rings initialized at `L_t = 32` (`V = 1,024, F = 2,048, chi = 0`), evolved by `20,000` deterministic LCG (`seed = 515151`) foliation-preserving causal moves: `50%` causal `(2, 1) <-> (1, 2)` strip swaps + `50%` area-preserving vertex transfers (deleting 1 vertex from a slice $t_1$ with $L_{t_1} > 4$ and inserting 1 vertex into slice $t_2$, preserving `V = 1,024`, `chi = 0`, and `T = 32` foliation with `0` baby universes), then converted directly to `(alpha, phi, dart_tail_v)`.
- **Exact Zero-Noise Geometric Observables:**
  - `V, E, F, chi, gauss_bonnet, min_deg, max_deg, E_curv`,
  - Exact BFS ball volume sums `sum_balls[r]` (`r = 1..12`), `mean_balls[r]`, saturation `sat[r] = mean_balls[r] / V`, cumulative `d_ball(r) = log(mean_balls[r]) / log(r)`, and exact largest unsaturated radius `r_u` with `sat[r_u] < 0.30`,
  - **Exact Dual-Graph Lazy Random Walk (`T_lazy = (3 I + A_{T*}) / 6` on strictly 3-regular dual triangles):** Over `64` deterministic evenly-spaced dual triangles (`idx = (i * F) // 64` for `i = 0..63`), compute **EXACT INTEGER** scaled return sums `R_int(sigma) = sum_{i=0}^{63} (6^sigma * p_sigma(f_i, f_i))` for `sigma = 1..32`, and exact doubling spectral dimension $d_s(\sigma \to 2\sigma) = -2 \log_2(P(2\sigma)/P(\sigma))$ at `(4->8, 8->16, 16->32)` — verified in Phase 2 by exact integer power inequalities with ZERO floats!

---

### Probe 2 — Discrete $G$-Connections, `GF(2)` Dijkgraaf–Witten 2-Cocycles, & Pachner-Induced Defect Braiding (`probe2_group_connections_dw_pachner.py`)
- **Literature Benchmarks (Guardrail 4):**
  - `OEIS A000001 = [1, 1, 1, 2, 1, 2, 1, 5, 2, 2, 1, 5]` (`23` non-trivial groups for `2 <= |G| <= 12`: `16` abelian + `7` non-abelian: `S_3, D_4, Q_8, D_5, A_4, D_6, Dic_3`), plus explicit higher-order centerless witness **`S_4` (`|G| = 24`)** (Rule U2 anti-overclaim check!).
  - Exact Gustafson commuting pairs $|\{(a, b): ab = ba\}| = |G| \cdot k(G)$ with $P(G) = k(G)/|G| \le 5/8$ for every non-abelian group.
- **Part 2A — Exhaustive `23`-Group Census (`2 <= |G| <= 12`) + `S_4` (`|G| = 24`):**
  - Construct every group explicitly as a multiplication table `mul[x][y]`; verify associativity, identity, unique inverses, AND pairwise non-isomorphism among same-order groups by exact canonical / backtracking isomorphism check!
  - Compute for each group: `|G|`, `abelian`, `|Z(G)|`, `centerless`, `k(G)`, exact commuting pairs `|G| * k(G)`, exact gauge-inequivalent flat $T^2$ bundles `|Hom(Z^2, G)/G|`, exact `GF(2)` normalized 2-cochain cohomology `dim Z^2, dim B^2, dim H^2(G, F_2)`, exact **torus-detectable Dijkgraaf–Witten rank** `dim_DW_T2(G, F_2)` (rank of $\omega \mapsto (\omega(a, b) + \omega(b, a))_{ab=ba}$ over $\mathbb{F}_2$), and exact number of flat $T^2$ bundles carrying non-trivial DW phase for a canonical basis cocycle!
- **Part 2B — Coupled Flat $G$-Connections on Growing 2D $\Delta$-Complexes (`T^2`, `V = 1,007`) for `Z_3, V_4, S_3, D_4, Q_8, A_4`:**
  - Initialize a non-trivial commuting pair $(a, b)$ on the `7`-vertex torus `T^2` (choosing a DW-active commuting pair with $\Phi_\omega(a, b) = 1$ whenever `dim_DW_T2 > 0`: `V_4, D_4, A_4`; and a non-trivial commuting pair on `Z_3, S_3, Q_8`!).
  - Evolve `T^2` through **`1,500` Pachner moves (`A_Unconstrained`)** AND **`1,000` `1-3` subdivisions + local curvature-smoothing quiescence (`D1_CurvSmooth`)** (both reaching `V = 1,007`), injecting a deterministic non-trivial random vertex gauge $h \in G$ at every new `1-3` vertex!
  - Verify directly:
    1. **Exact Flatness** (`0` non-flat triangles across checked checkpoints `0, 10, 50, 100, 300, 600, 1000, final`),
    2. **Exact Stasheff Pentagon Invariance of $G$-Connections** across all 3-distinct-face pentagons at steps `10, 30, 100` (`0` holonomy mismatches between `2`-flip and `3`-flip branches!),
    3. **Exact Topological Invariance of $\pi_1(T^2)$ Holonomy Conjugacy Class & DW Phase $\Phi_\omega(T^2, g) \pmod 2$** across all checkpoints (computed BOTH via spanning-tree cycle holonomy AND via direct vertex-ordered triangle sum $\sum_{f} \omega(g_{v_0 \to v_1}, g_{v_1 \to v_2}) \pmod 2$ on every simplicial/self-loop-free checkpoint!),
    4. **Constructive Local Horizon Invisibility:** At the final checkpoint (`V = 1,007`), find the largest contractible ball $B_r(v_0)$ (`r <= 3`, verifying contractibility `V_sub - E_sub + F_sub == 1`; defaulting to `r = 0` on `{0}` if no `r >= 1` ball is contractible), apply the exact local vertex gauge transformation strictly inside the disk, and verify `100%` of darts strictly inside the disk become `1_G` while global $\pi_1(T^2)$ holonomy & DW phase remain `100%` unchanged!
- **Part 2C — Deriving Quandle Braiding Strictly from Pure `2-2` Pachner Flips on a 2D $\Delta$-Complex:**
  - On a triangulated disk carrying two curvature defects $h(f_1) = c_1, h(f_2) = c_2$ (all other triangles flat, boundary edges fixed), execute the explicit sequence of pure `2-2` Pachner flips that exchanges the positions of the two defect triangles while holding all boundary edges fixed (no external braiding rule imported!).
  - Verify across ALL pairs $(c_1, c_2) \in G^2$ for `Z_3, V_4, S_3, D_4, Q_8, A_4` that pure `2-2` Pachner exchange yields the **EXACT conjugation quandle law** $(c_1, c_2) \mapsto (c_2, c_2^{-1} c_1 c_2)$ (`0` mismatches out of $|G|^2$, reproducing `R_3` on $S_3$ transpositions and `T_4` on $A_4$ 3-cycles, and trivial `r^2 = id` on `Z_3, V_4`)!

---

### Probe 3 — Flat-Swap-Immune Irreversible Local Record Trapping (`probe3_horizon_record_trapping.py`)
- **Part 3A — Flux Metamorphosis (Cheshire Charge) via Pure `2-2` Pachner Loops Across Boundary $A \mid B$ & `23`-Group Structural Razor:**
  - Across ALL `23` non-trivial groups (`2 <= |G| <= 12`) + `S_4` (`24`):
    * Exact non-trivial commutator defect count `#{(c, d) in G^2 : c d c^-1 d^-1 != 1} = |G|^2 - |G| * k(G)` (and non-identity pairs `(G \ {1})^2`), verifying exact Gustafson gap: `0` for all `16` abelian groups vs `>= 3/8` for all `7` non-abelian groups!
    * Complete `23`-group razor table: `F_braid` (`non-abelian flux metamorphosis`), `F_obj_law` (`centerless |Z(G)| == 1`), `F_dw_T2` (`dim_DW_T2 > 0`), and every intersection (`F_braid & F_obj_law`, `F_braid & F_dw_T2`, `F_braid & F_obj_law & F_dw_T2`), plus `S_4` (`24`) verification confirming higher-$|G|$ proliferation (Rule U2!).
  - **Direct `2-2` Pachner Boundary Loop Simulation (`Z_3, V_4, S_3, D_4, Q_8, A_4`):**
    * On a triangulated surface partitioned into disk $A$ and exterior $B$: create a neutral pair $(c, c^{-1})$ inside $A$ (verify boundary holonomy of $A$ = `1_G`), transport $c^{-1}$ across the boundary into $B$ via `2-2` flips, braid $c^{-1}$ around a hidden defect $d \in B$ via `2-2` flips, bring it back into $A$ and fuse with $c$ via `2-2` flips!
    * Verify directly across all `(c, d)` in `G^2` for `Z_3, V_4, S_3, D_4, Q_8, A_4`: (i) local conjugacy classes of both defects never change; (ii) residual fused defect inside $A$ equals exact commutator `[c, d]`; (iii) for EVERY non-trivial residual defect `[c, d] != 1`, verify directly across `100` combined random local interior `2-2` flip + vertex gauge trials strictly inside $A$ that the conjugacy class of $A$'s boundary holonomy NEVER changes away from `[c, d]` (locally unerasable without re-contacting $B$!).
- **Part 3B — Flat-Swap-Immune Multiset-Preserving Internal Twist Across All `10` `QHC-4` Algebras:**
  - Ensemble: `R_3, M_3^*_R, M_3^*_L, M_3^*_U, Triv_3, Cyc_3, T_4, T_4_coc, Triv_4, Z4_inv` at `m = 3, 4` (plus `n = 3` at `m = 5`).
  - For subsystem $A$ (`k = 2`, registers `(0, 1)`), test TWO flat-swap-immune boundary actions:
    1. **Single boundary step $\sigma_1$ filtered to `sorted(a') == sorted(a)`**,
    2. **Round-trip boundary interaction $\sigma_1^2$ filtered to `sorted(a') == sorted(a)`** (and also `a' != a` with `a not in Reach_{sigma_0}(a')`, where for `T_4_coc` we check BOTH base-register multiset preservation AND full `(base, phase)` internal unerasability under $\sigma_0$!).
  - Verify **`0`** on ALL `4` flat controls (`Triv_3, Cyc_3, Triv_4, Z4_inv`), and tabulate the exact raw counts across all `10` algebras!
