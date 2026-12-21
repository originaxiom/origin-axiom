# `QHC-3` Frozen Pure-Listening Protocol (Notebook Room — Guardrails 1–11 & Upgraded Rules U1–U5)

- **Location:** `/Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc3_being_vs_becoming/`
- **Two-Room Isolation:** Zero files in `/Users/dri/.gemini/antigravity/scratch/origin-axiom-agy-cusp-2026-11-20` are modified during `QHC-3` (`git status --short` must remain clean).
- **Vocabulary Firewall (Guardrail 9):** Zero physics or expectation-proxy nouns in any probe script, Phase-2 script, or raw/Phase-2 JSON output.
- **Upgraded `v2.0` Discipline (Mandatory Exact Parameter Fidelity — Rule U1):**
  Every index set, seed, horizon, register count, and threshold frozen below MUST be matched 1-to-1 by the probe scripts and audited by `hostile-referee-v2` (both protocol-vs-code parameter diff AND hostile prose-claim counterexample hunt).

---

## Frozen Zero-Parameter Definitions & Anti-Deception Mirage Kill-Criteria

### Probe 1 — Strict Symmetry, Spontaneous Branching, & Equally Economical Rivals (`probe1_symmetry_and_rivals.py`)
- **Literature Benchmark Gate (Guardrail 4):**
  - Exact isomorphism-class enumeration of non-degenerate set-theoretic Yang–Baxter solutions at:
    * `n = 2`: `4` total (`2` involutive + `2` non-involutive),
    * `n = 3`: `26` total (`5` involutive + `21` non-involutive),
    * `n = 4` involutive: `23` total (`OEIS A290887 = 2, 5, 23`, Akgün–Mereb–Vendramin 2022).
- **Part 1A — Exact Symmetry Partition of YBE & LD-Magmas:**
  - Define swap $\tau(x, y) = (y, x)$. For EVERY non-degenerate YBE solution at `n = 2` (`4`), `n = 3` (`26`), every involutive YBE solution at `n = 4` (`23`), and EVERY LD-magma at `n = 2` (`6`) and `n = 3` (`48`) (under both $r_R(x, y) = (y, x \triangleright y)$ and $r_L(x, y) = (x \triangleright y, x)$, recording YBE status alongside full symmetry & non-abelian counts across all `6` and `48` tables):
    * Classify exact spatial mirror symmetry ($\tau \circ r \circ \tau = r$), exact exchange-time-reversal symmetry ($\tau \circ r \circ \tau = r^{-1}$, for bijective $r$), simultaneous both ($\tau r \tau = r = r^{-1}$), non-abelian group action $\langle \lambda_x, \rho_y \rangle$, and $\operatorname{ord}(r)$.
- **Part 1B — Strictly Reversal-Equivariant (`Mirror-Symmetric`) `1L` & `2L` Rewriting (Rule U5):**
  - **Index Set 1B-i (Reversal-equivariant `1L`):** Filter all `1,296` `1L` rules for exact $F(\mathrm{rev}(w)) \equiv \mathrm{rev}(F(w))$ on ALL cyclic binary words of length `3..8`.
  - **Index Set 1B-ii (Reversal-equivariant `a <-> b`-symmetric `2L`):** All `4 * 4 * 6 = 96` rules on `(S,S), (D,D) -> {a, b, aa, bb}` and `(S,D) -> {a, b, aa, ab, ba, bb}` with `r(D,S) = rev(r(S,D))`, verified computationally to satisfy $F(\mathrm{rev}(w)) \equiv \mathrm{rev}(F(w))$ on ALL cyclic words of length `3..8`.
  - **Index Set 1B-iii (Reversal-equivariant general `2L` length-`1` cellular automata):** All `2^6 = 64` maps on `(left, self, right)` with `r(x, s, y) = r(y, s, x)`, verified on ALL cyclic words of length `3..8`.
  - **Index Set 1B-iv (Reversal-equivariant general `2L` length-`1..2` rules):** All `4^4 * 6^2 = 9,216` maps with `r(x, s, y) = rev(r(y, s, x))` (`(a,a,a),(b,a,b),(a,b,a),(b,b,b) -> {a,b,aa,bb}`; `(a,a,b),(a,b,b) -> {a,b,aa,ab,ba,bb}` paired with mirrors), verified on test cyclic words of length `3..6`.
  - **Frozen seeds & horizons (Rule U1):**
    * Synchronous evolution: cyclic palindromic seeds `["aba", "abba", "aabbabbaa", "abbbba"]`, up to `20` steps or length cap `1,024`, measuring exact $\chi_4(w)$ at every step.
    * Asynchronous multiway BFS (replacing one symbol at a time using its current local neighborhood on the cyclic word): seeds `["abba", "aabbabbaa"]`, up to depth `5` and length cap `16`, on Index Sets `1B-i`, `1B-ii`, `1B-iii`, and all growing rules of `1B-iv` (exact count recorded; or all `9,216` if `< 20s` — we run ALL `1B-i`, `1B-ii`, `1B-iii`, AND all `9,216` of `1B-iv` synchronously + depth `4` / cap `12` asynchronously, or check exact feasibility: wait — let's freeze **exact** multiway scope: ALL `1B-i`, ALL `96` of `1B-ii`, ALL `64` of `1B-iii` at depth `5` / cap `16`, and ALL `9,216` of `1B-iv` synchronously at `20` steps / cap `1,024` plus depth `3` / cap `12` asynchronously on `abba`!).
- **Part 1C — Equally Economical Rival Laws on `V_2` (`n = 4` Finite Records, Rule U3):**
  - On `V_2 = {0, 1, 2, 3}` (the 4 depth-$\le 2$ hereditarily finite sets `∅, {∅}, {{∅}}, {∅,{∅}}`):
    * Exhaustively enumerate ALL non-degenerate bijective pair maps $F: V_2 \times V_2 \to V_2 \times V_2$ satisfying BOTH exchange-time-reversal symmetry ($\tau F \tau = F^{-1}$) AND the Yang–Baxter braid equation (BOTH involutive AND non-involutive, up to isomorphism AND as labeled maps on `V_2`!).
    * Measure exact isomorphism class counts, non-abelian counts, and pairwise disagreement counts (out of `16` input pairs) between non-isomorphic equally economical rivals.
- **Mirage Kill-Criteria:**
  - `M1`: If equally economical YBE + $\tau F \tau = F^{-1}$ rivals proliferate on `V_2` with broad pairwise disagreement, report `BASELINE SILENCE` on dynamical uniqueness.
  - `M2`: If strictly reversal-equivariant `1L`/`2L` rules preserve $\chi_4 \equiv 0$ synchronously and yield no stable mirror-paired chiral attractors asynchronously, report `BASELINE SILENCE` on spontaneous symmetry breaking.

---

### Probe 2 — Timeless Multiway Braid & Cocycle Space (`probe2_multiway_braids.py`)
- **Exact Index Set (Whole-Family Survivors + Flat Controls):**
  - `R_3` (`n = 3` dihedral quandle, $r_R(x, y) = (y,\; (2x - y) \bmod 3)$),
  - `M_3^*_R` (`n = 3` bi-self-distributive `[[0,0,0],[2,1,1],[1,2,2]]` under bijective right braiding $r_R(x, y) = (y,\; x \triangleright y)$ of order `4`),
  - `M_3^*_L` (`n = 3` exact same table under non-bijective left braiding $r_L(x, y) = (x \triangleright y,\; x)$),
  - `M_3^*_U` (`n = 3` exact same table under single-sided asymmetric update $u(x, y) = (x,\; x \triangleright y)$),
  - `T_4` (`n = 4` tetrahedral quandle under $r_R(x, y) = (y,\; x \triangleright y)$),
  - `T_4_coc` (`n = 4` tetrahedral quandle lifted to $T_4^m \times \mathbb{F}_2$ by an exact non-trivial Carter–Saito 2-cocycle $\theta \in Z^2_Q(T_4, \mathbb{F}_2) \setminus B^2_Q(T_4, \mathbb{F}_2)$ computed from scratch by `GF(2)` linear algebra, NOT hardcoded!),
  - Flat abelian / involutive controls: `Triv_3` ($r(x,y) = (y, x)$ pure swap), `Cyc_3` ($r(x,y) = ((y+1)\bmod 3,\; (x-1)\bmod 3)$), `Triv_4` ($r(x,y) = (y, x)$ pure swap on `n = 4`), `Z4_inv` ($r(x,y) = ((y+1)\bmod 4,\; (x-1)\bmod 4)$).
- **Frozen Register Counts:**
  - `m = 2, 3, 4` exhaustively for ALL 10 algebras above (for `T_4_coc`: `m = 2` [`32` states], `m = 3` [`128` states], `m = 4` [`512` states]), AND `m = 5` (`243` states) for all `n = 3` algebras!
- **Raw Maps Tabulated:**
  - **2A (Multiway Hurwitz Complex & Directed Arrow-of-Becoming):** Exact counts of weakly connected components, strongly connected components (SCCs), condensation DAG height (`1` = fully reversible / no intrinsic arrow; `> 1` = strict directed condensation), orbit size histograms, and max directed diameters under positive adjacent moves $\sigma_i$ ($1 \le i \le m-1$).
  - **2B (Subsystem Restoration & Cocycle Phase Holonomy — `E4` Honesty Test):**
    * For every algebra on `m = 3, 4`: exact count of states and orbits admitting a positive braid loop restoring subsystem $A = (x_1)$ (and $A = (x_1, x_2)$ on `m = 4`) while strictly twisting complement $B$ ($B' \neq B$).
    * For `T_4_coc` on `m = 2, 3, 4`: exact split between orbits where `(x, 0)` and `(x, 1)` lie in the **SAME** Hurwitz component (pure topological phase holonomy: a closed braid restores ALL registers `x' == x` while flipping `c: 0 -> 1`!) vs. disjoint 2-sheet orbits.
    * Mandatory `E4` global-reversal control: verify explicitly that for EVERY bijective law (`R_3`, `M_3^*_R`, `T_4`, `T_4_coc`, and controls), applying $\beta^{-1} \beta$ restores BOTH state and cocycle phase on `100%` of sampled/all paths (`0` global-reversal exceptions).
  - **2C (Local vs. Global Indistinguishability — `E3` Warning Test):** Count exact pairs of distinct global Hurwitz orbits (and `T_4_coc` sheets) that have identical single-register marginal distributions (`x_1` frequencies) or identical ordered-pair marginal distributions (`(x_1, x_2)` frequencies).
- **Mirage Kill-Criterion (`M3`):** Never claim irreversibility from pure reversibility; report exact global-reversal erasure alongside subsystem/cocycle holonomy.

---

### Probe 3 — Breaking the `QHC-2` Probe 2 Walls (`probe3_loops_pachner_lafont.py`)
- **Part 3A — Exhaustive Loop-Creating `2 -> 3` Directed Graph Rewrites (`+0` New Vertices, $\Delta(V - E) = -1$):**
  - **Exact index set:** All `3` motifs (`M_path = [(0,1),(1,2)]`, `M_fork = [(0,1),(0,2)]`, `M_join = [(1,0),(2,0)]`, matching `QHC-2` verbatim) $\times$ all $\binom{6}{3} = 20$ 3-edge simple directed graphs on `{0, 1, 2}` = **`60` rules** (100% exhaustive).
  - **Exact unbounded closure:** Since $|V|$ never grows, compute exact unbounded finite closure (`0` caps) on ALL `16` ordered-match critical overlaps (`10` bare-symmetric + `6` bare-asymmetric, `n_v in {3, 4}`, matching `QHC-2`), ALL `1`-edge Plump context extensions on each overlap (`2 * n_v` boundary attachments to vertex `n_v` PLUS all missing interior chords on `{0..n_v-1}`), AND a `2`-landmark Plump context test (`3->1, 5->4->0` for `M_fork`; dual `1->3, 0->4->5` for `M_join`) on any `1`-edge relocation survivors.
  - On any Plump-confluent loop-creating rule (if any), evolve on `P_20` (directed 20-vertex path) and `C_20` (directed 20-vertex cycle) for `90` events measuring Betti $\beta_1 = E - V + c$, edge density $E / (V(V-1))$, Forman–Ricci curvature, `d_ball(r=2..5)` (with explicit `mean_balls(r=1..5)` saturation reporting), and `B189`-controlled Myrheim–Meyer dimension.
- **Part 3B — 2D Triangulation Pachner Moves (`2-2` Flip + `1-3` Subdivision):**
  - Combinatorial orientable 2D simplicial triangulations initialized from:
    * `S^2` (tetrahedron: `V = 4, E = 6, F = 4, chi = 2`),
    * `T^2` (minimal Möbius/Császár 7-vertex torus: `V = 7, E = 21, F = 14, chi = 0`).
  - Exhaustively inspect EVERY pair of adjacent individually `2-2` flippable interior edges sharing a triangle across `S^2` and `T^2` (`step = 0, 10, 30` in raw probe; `step = 10, 20, 30` in Phase 2): partition cleanly into (i) **chord-free embedded pentagons** (third chord `(p1, p4)` absent -> verify exact 5-step Stasheff Pentagon `2`-flip vs `3`-flip labeled closure and `0` Plump shattering) and (ii) **simplicial chord-blocked pairs** (where an ambient edge `(p1, p4)` already present in the simplicial complex blocks step 2 of both Stasheff paths!), while preserving exact $\chi = V - E + F$ and Gauss–Bonnet `sum(6 - deg(v)) = 6 chi`.
  - Evolve asynchronously (`1-3` subdivision + `2-2` flip schedules) to `N = 30, 60, 90` events (`S^2` and `T^2`) measuring exact $\chi$, combinatorial curvature `6 - deg(v)`, Forman–Ricci curvature, `mean_balls(r=1..5)` & `d_ball(r=2..5)` (checking diameter saturation explicitly), and `B189`-controlled Myrheim–Meyer causal dimension.
- **Part 3C — Lafont Interaction Combinators (`\gamma, \delta, \varepsilon`):**
  - Exact 3-symbol, 6-rule Lafont interaction net evaluator (`\gamma-\gamma`, `\delta-\delta` annihilation; `\gamma-\delta` commutation; `\varepsilon` erasure).
  - Note structurally that `2` and `3` agents admit `0` nets with `>= 2` simultaneous active pairs (principal-port uniqueness requires `>= 4` agents). Exhaustively enumerate ALL `7,897` labeled ordered-pair `4`-agent interaction nets containing `2` simultaneous active pairs across all `36` ordered pair combinations `{g-g, d-d, g-d, e-e, e-g, e-d}^2` and all boundary/internal auxiliary-port wirings, fire both orderings of the two active pairs, and verify exact **1-step diamond strong confluence (`0` Plump critical failures, `0` boundary interface twists)**.
- **Mirage Kill-Criterion (`M4`):** Explicitly compare loop-creating `60`-rule graph survival vs. Pachner 2-complex typing vs. Lafont principal-port typing, pricing the exact structural axiom that defeats Plump shattering.
