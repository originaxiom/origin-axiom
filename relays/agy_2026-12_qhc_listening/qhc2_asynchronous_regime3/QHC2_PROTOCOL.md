# `QHC-2` Frozen Pure-Listening Protocol (Notebook Room)

**Date:** `2026-12-16`
**Workspace Isolation:** `/Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc2_asynchronous_regime3/`
**Git Repository Isolation:** Zero writes to `/Users/dri/.gemini/antigravity/scratch/origin-axiom-agy-cusp-2026-11-20`.
**Guardrails Enforced:** Guardrails 1–11 (strictly zero Standard-Model or expectation-proxy vocabulary; whole-family zero-knob baselines; zero `assert` on experimental outcomes in raw probes; published benchmark gates; explicit Mirage 1/2/3 kill-criteria).

---

## 1. Anti-Amnesia Ratchet (Frozen Admission Gate)

1. **Closed Rail Assumptions Structurally Broken:**
   - Removes the synchronous global update clock (`0L` and `1L` lockstep rewriting).
   - Removes the pre-built 1D wire in Probe 2 (unlabeled directed relational graphs) and Probe 3 (structureless finite binary comparison sets).
   - Removes single-rule selection by running exhaustive canonical finite families side-by-side.
   - Removes the invertible-only group restriction (directed, length-changing, relinking, and non-invertible left self-distributive magmas included alongside invertible racks, quandles, and set-theoretic Yang–Baxter maps).
2. **Pure-Listening Question ("What is the map?"):**
   - Across each canonical finite family, tabulate the exact 3-regime partition:
     - **Regime 1 (Collapse):** Overlapping local steps commute or converge identically with trivial internal holonomy/twist (`id` on tracked distinctions, `r^2 = id` or abelian/trivial `Inn`).
     - **Regime 2 (Chaos / Divergence):** Overlapping local steps diverge incoherently (non-confluent within horizon or broken by Plump context embeddings).
     - **Regime 3 (Coherent Twist):** Overlapping local steps reconcile onto the exact same shared outer structure (isomorphic graph / equal normal form / self-distributive coherence), while carrying a **non-trivial internal order-twist** (non-trivial node-tracking permutation, non-trivial Squier 2-cell / token-lineage permutation, chiral/cyclic shift, non-abelian `Inn`, or double-crossing braiding `r^2 != id`).
3. **Kill-Criteria (`BASELINE SILENCE` vs `EARNED SILENCE`):**
   - **Mirage 1 (Empty):** `0` Regime-3 survivors -> record `BASELINE SILENCE`, prove the exact obstruction theorem, stop with zero knob-tweaking.
   - **Mirage 2 (Unselective):** `> 50%` of rules survive in Regime 3 with generic featureless structure -> record `BASELINE SILENCE`, stop.
   - **Mirage 3 / Plump / `B189`:** Any graph rule passing isolated overlap confluence must also pass Plump context-embedding checks; any emergent dimension estimate on a growing causal graph must be tested across multiple cutoffs against a `20`-seed layer-profile-matched random graded-DAG null baseline.

---

## 2. Frozen Probe Specifications

### Probe 1 (`probe1_async_binary.py` -> `probe1_raw.json`)
- **1A (Asynchronous `1L` Census, `1,296` rules):** All `f: {a, b}^2 -> {a, b, aa, ab, ba, bb}` executed asynchronously one active site at a time (`x_i x_{i+1} -> f(x_i, x_{i+1}) x_{i+1}` for sites where `f(x_i, x_{i+1}) != x_i`). Critical peaks: all `8` overlapping triples `xyz in {a, b}^3` (site `0` vs site `1`) plus `6` primitive cyclic necklaces of length `<= 4` (`ab, aab, abb, aabb, aaab, abbb`). Bounded multiway BFS: `max_depth = 4`, `max_len = 16`, `max_states = 400`. Explicit tracking of `QHC-1` anchors `R_sg = (b, a, ab, ab)`, `R_2x = (aa, bb, ab, ba)`, `R_lin = (ab, b, a, b)`, `R_sym = (a, ba, ab, b)`, all `258` synchronous chiral rules, and the `36` `0L` rules.
- **1B-i (Exact Finite Length-Preserving `2 -> 2` Pair Systems, `256` rules):** All `g: {aa, ab, ba, bb} -> {aa, ab, ba, bb}` firing asynchronously on adjacent pairs of linear words and cyclic rings of lengths `n = 3, 4, 5, 6`. Exact full finite transition digraphs, Tarjan strongly connected components, exact global confluence (`1` terminal SCC per initial state), exact lineage/token-tracking permutations around minimal confluence diamonds (tracking token identities when pairs map without deletion), exact Squier 2-cell step-asymmetry (`|path1| != |path2|`), and exact cyclic chiral charge `chi_4` on attractors.
- **1B-ii (Length-Changing `2 -> {1, 2}` Semi-Thue Pair Systems):** All `20` single-pair non-trivial rules (`p -> w`), all `150` two-pair non-trivial rules, and all `625` full 4-pair non-trivial rules (`p -> w in {a, b, aa, ab, ba, bb} \ {p}`), classifying strict length-reducing Newman confluence vs growing/mixed multiway confluence (`max_depth = 4`, `max_len = 14`, `max_states = 300`), tracking strict equality, modulo-cyclic-rotation equality, and Squier step-asymmetry.

### Probe 2 (`probe2_spacefree_graphs.py` -> `probe2_raw.json`)
- **Motifs:** All `3` non-isomorphic connected 2-edge directed simple motifs on `{0, 1, 2}`:
  - `M_path = ((0, 1), (1, 2))`
  - `M_fork = ((0, 1), (0, 2))`
  - `M_join = ((1, 0), (2, 0))`
- **Vertex-Preserving Directed Simple-Graph Rewriting:** Replacing matched 2 edges (removing matched edges, adding RHS edges; simple directed graphs without self-loops or parallel edges) so all boundary vertices survive with zero dangling-edge ambiguity.
  - **Tier 2A (Pure Relinking on `{0, 1, 2}`, exhaustive `102` rules):** All `2`-edge (`14` non-identity) and `3`-edge (`20`) non-loop directed subgraphs on `{0, 1, 2}` for each of the `3` motifs. Exact finite multiway state space on minimal overlapping 3-edge supergraphs (`|V| = 3, 4`) + Plump context-embedded graphs (`|V| = 4, 5`).
  - **Tier 2B (Growing `+1` Fresh Vertex `3`, `2 -> 3` edges on `{0, 1, 2, 3}`, exhaustive canonical census):** All weakly connected `3`-edge simple directed graphs on `{0, 1, 2, 3}` with `deg(3) >= 2` (reduced modulo motif automorphisms for `M_fork` and `M_join`). Bounded multiway confluence (`depth <= 3`, `max_states = 120`) on all minimal overlapping 3-edge supergraphs + Plump context-embedded graphs.
- **Exact Diamond Node-Tracking Holonomy:** On every converging overlapping pair `(G_0 ->_X G_1 ->* H, G_0 ->_Y G_2 ->* H')` with `H ≅ H'`, enumerate all graph isomorphisms `Iso(H, H')` and compute the set of restricted injective maps `phi|_{V_0}: V_0 -> V(H')` on surviving tracked vertices `V_0 = V(G_0)`:
  - **Regime 1:** `id_{V_0}` is realized by some `phi in Iso(H, H')` at some converging pair `(H, H')`.
  - **Regime 3:** `Iso(H, H')` is non-empty, yet `id_{V_0}` is realized by **NO** `phi in Iso(H, H')` across all converging pairs (every reconciling isomorphism forces a non-trivial vertex relocation `phi|_{V_0} != id_{V_0}` — a non-trivial permutation on `V_0` for fixed-vertex rules, or an injective relocation out of `V_0` for growing rules). Audited strictly on non-`Aut(G_0)`-conjugate peaks, both unanchored and under endpoint + interior Plump context embeddings.
- **Null-Calibrated Emergent Geometry (for growing causally-invariant / Regime-3 survivors):** Multi-schedule evolution up to `|V| <= 160` vertices; ball-growth effective dimension `d_ball(r)`, causal Myrheim–Meyer `d_MM` (exact ordering-fraction formula `r = comp_pairs / C(N, 2) = Gamma(d+1) Gamma(d/2) / (2 Gamma(3d/2))`) at `3` cutoffs compared against `20`-seed layer-profile-matched random graded-DAG nulls, and Forman–Ricci edge curvature `F(e) = 4 - deg(u) - deg(v) + 3 * tri(e)`.

### Probe 3 (`probe3_comparison_algebras.py` -> `probe3_raw.json`)
- **Published Literature Benchmark Gate:**
  - All left self-distributive (LD) magmas `x * (y * z) = (x * y) * (x * z)` for `n = 2, 3, 4`: exact counts `(9, 224, 14067)` total and `(6, 48, 720)` isomorphism classes.
  - All racks (`n = 2, 3, 4, 5`): exact OEIS `A181770` counts `(2, 6, 19, 74)`.
  - All quandles (`n = 2, 3, 4, 5`): exact OEIS `A181769` counts `(1, 3, 7, 22)`.
  - All non-degenerate set-theoretic Yang–Baxter solutions `r: X^2 -> X^2` (`n = 2, 3`): exact OEIS `A290887` involutive counts `(2, 5)` plus exact non-involutive (`r^2 != id`) isomorphism counts.
- **Regime-3 Classification:** Across ALL classes in LD-magmas (`n = 2, 3, 4`), racks (`n = 2..5`), quandles (`n = 2..5`), and YBE (`n = 2, 3`), tabulate commutativity defect, inner action semigroup/group `Inn(X)` (order, abelian vs non-abelian, transitivity/connectedness), double-crossing operator `r(x, y) = (y, x * y)` order `ord(r)` (`r^2 = id` vs `r^2 != id`), exact `H^2_R(X, F_p)` and `H^2_Q(X, F_p)` (`p in {2, 3, 5}`) for connected Regime-3 survivors, and invertible vs non-invertible `n = 2 -> 3` threshold comparison.
