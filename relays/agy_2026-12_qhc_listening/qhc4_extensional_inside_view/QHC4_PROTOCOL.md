# `QHC-4` Frozen Pure-Listening Protocol (Notebook Room — Guardrails 1–11 & Upgraded Rules U1–U5)

- **Location:** `/Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc4_extensional_inside_view/`
- **Two-Room Isolation & Quarantine:** Zero files in `/Users/dri/.gemini/antigravity/scratch/origin-axiom-agy-cusp-2026-11-20` are modified during `QHC-4` (`git status --short` must remain clean). Zero contact with `m004` / banking branches / Codex `.py` code.
- **Vocabulary Firewall (Guardrail 9):** Zero physics or expectation-proxy nouns in any probe script, Phase-2 script, or raw/Phase-2 JSON output.
- **Upgraded `v2.0` Discipline (Rule U1):** Every index set, definition, horizon, size cutoff, and Mirage kill-criterion frozen below MUST be matched 1-to-1 by the scripts and audited by `hostile-referee-v2` (both protocol-vs-code parameter diff AND hostile prose-claim counterexample hunt under Rule U2).

---

## Frozen Zero-Parameter Definitions & Anti-Deception Mirage Kill-Criteria

### Probe 1 — Extensionality ("No Passive Tokens") & Self-Closure (`probe1_extensional_self_closure.py`)
- **Literature Benchmark Gate (Guardrail 4):**
  - Exact involutive non-degenerate YBE isomorphism classes: `OEIS A290887 = [2, 5, 23]` for `n = 2, 3, 4`, and exact **irretractable (Leibniz-extensional)** involutive YBE counts **`[0, 0, 2]`** for `n = 2, 3, 4` (Akgün–Mereb–Vendramin, *Math. Comp.* 91, 2022).
  - Exact faithful connected quandles: **`OEIS A226172 = [0, 1, 1, 3]`** for `n = 2, 3, 4, 5` (and total connected quandles `OEIS A181771 = [0, 1, 1, 3]` for `n = 2, 3, 4, 5`).
  - Exact total magmas up to isomorphism: **`OEIS A001329 = [10, 3330]`** for `n = 2, 3`.
- **Part 1A — Exact Etingof–Schedler–Soloviev Retraction & Leibniz Extensionality Across YBE, `V_2` Rivals, & LD-Magmas:**
  - For a pair map $r(x, y) = (\lambda_x(y), \rho_y(x))$ on $X = \{0, \dots, n-1\}$, define the exact retraction equivalence:
    $$x \sim y \iff \lambda_x = \lambda_y \text{ and } \rho_x = \rho_y.$$
  - A map $r$ is **Leibniz-extensional (irretractable)** iff $|X / {\sim}| = n$. Define the **retraction quotient** $\mathrm{Ret}(X, r)$ on the equivalence classes $X / {\sim}$ whenever $\sim$ is a congruence for $r$, and compute the exact **iterated retraction depth** (`0` if irretractable; finite `mpl` if iterated retraction reaches a `1`-element trivial core; or `(depth, core_size > 1)` if it halts at a non-trivial irretractable core of size `>= 2`).
  - Exhaustively classify:
    1. All `4` non-degenerate YBE solutions at `n = 2`,
    2. All `26` non-degenerate YBE solutions at `n = 3`,
    3. All `23` involutive YBE solutions at `n = 4`,
    4. **All `183` exchange-time-reversal ($\tau r \tau = r^{-1}$) non-degenerate YBE solutions on $V_2$ (`n = 4`, `1,272` labeled)** — counting exact irretractable iso classes, exact irretractable labeled laws, exact non-abelian irretractable rivals, and their retraction core histogram,
    5. All `6` (`n = 2`) and `48` (`n = 3`) LD-magmas (left-extensional `L_x != L_y`, right-extensional `R_x != R_y`, two-sided extensional `(L_x, R_x) != (L_y, R_y)`), plus all racks at `n = 2, 3, 4` (`2, 6, 19`) and all connected quandles at `n = 2, 3, 4, 5` (`0, 1, 1, 3`).
- **Part 1B — Self-Closed Extensional Applicative Magmas ("Object = Law"):**
  - A magma $(X, \cdot)$ with left-translation maps $L_x(y) = x \cdot y$ is:
    * **Left-extensional:** $|\{L_x : x \in X\}| = n$,
    * **Action-closed:** $\forall x, y \in X\; \exists z \in X:\; L_x \circ L_y = L_z$ (every composite action is represented inside $X$; **strictly associative** when $L_x \circ L_y = L_{x \cdot y}$),
    * **Left-self-distributive (LD):** $\forall x, y, z:\; L_x(y \cdot z) = L_x(y) \cdot L_x(z)$,
    * **Bijective (left-cancellative):** every $L_x \in S_n$.
  - Exhaustive isomorphism-class census:
    1. **`n = 2` (all `16` labeled magmas)** and **`n = 3` (all `19,683` labeled magmas)**: exact counts of all iso classes, left-extensional, action-closed, associative, LD, bijective, non-commutative, idempotent, and EVERY intersection (especially `Left-Extensional ∩ Action-Closed ∩ LD`!).
    2. **`n = 4` bijective action-closed left-extensional magmas**: exhaustively inspect all $\binom{24}{4} = 10,626$ size-`4` subsets of $S_4$ (counted dynamically) for composition closure (exact subgroups of $S_4$ of order `4`), and for every labeling bijection $X \to H$ check associativity, commutativity, and left-self-distributivity. Also inspect all `19` racks of order `4`, all connected quandles of orders `2..5` for faithfulness and action-closure (`|Inn(Q)| == n` vs `> n`), and directly verify the exact minimal non-trivial ($n \ge 2$) centerless-group conjugation witness $\mathrm{Conj}(S_3)$ at `n = 6` (`bijective = 1, left_ext = 1, action_closed = 1, ld = 1, connected = 0`, orbits `[1, 2, 3]`).
- **Mirage Kill-Criterion (`M1`):**
  - Fork 1 is supported only if extensionality + self-closure isolates a unique (`1`) or rigid canonical non-trivial survivor. If either `0` non-trivial ($n \ge 2$) self-distributive extensional laws are action-closed at `n <= 5` OR multiple incompatible extensional self-closed laws proliferate, report the exact obstruction/proliferation honestly.

---

### Probe 2 — Inside-View Subsystem Projection & True 2D $\Delta$-Complex Horizons (`probe2_inside_view_horizons.py`)
- **Part 2A — Exact Inside-View Subsystem Projection on Braided Multiway Spaces:**
  - Exact algebra ensemble (`10` algebras from `QHC-3` Probe 2): `R_3`, `M_3^*_R`, `M_3^*_L`, `M_3^*_U`, `T_4`, `T_4_coc` (exact `GF(2)` non-trivial Carter–Saito cocycle computed from scratch), plus flat controls `Triv_3`, `Cyc_3`, `Triv_4`, `Z4_inv`.
  - Frozen register counts: `m = 3, 4` for all `10` algebras (plus `m = 5` for all `n = 3` algebras).
  - Exact zero-parameter inside-view measurements for subsystem $A$ (left boundary `0..k-1`, `k = 1` and `k = 2`, PLUS right-boundary chiral countercheck `m-k..m-1` on `M_3^*_L` and all `10` algebras!):
    1. **Perceived Local Branching (`k = 1` and `k = 2`):** Under boundary generator $\sigma_{k-1}$ connecting $A$ to $B$, for each Hurwitz WCC and each observed $A$-state $a$ appearing in that WCC, count distinct next $A$-states $a'$ across hidden $B$-states in that WCC (`max_branch` for BOTH `k = 1` and `k = 2`, plus ambiguous `(wcc, a)` counts).
    2. **Internal Non-Erasure Despite Global Reversibility (`k = 2`, internal move $\sigma_0$ vs boundary move $\sigma_1$):** Count exact transitions $(a, b) \xrightarrow{\sigma_1} (a', b')$ across all states $U$ where $a' \neq a$ AND $a \notin \mathrm{Reach}_{\sigma_0}(a')$, reported alongside flat swap (`Triv`) and abelian (`Cyc`, `Z4_inv`) controls at `m = 3, 4`.
    3. **Relational Behind-the-Back `r^2` Detection (BOTH Left-Boundary AND Right-Boundary — Zero Flat-Swap / Blind-Shift Cheat):**
       - **Left-boundary (`A` at reg `0`, unseen `(b, c)` at regs `1, 2`):**
         * `det_r2_raw_reg0`: count of $(a, b, c) \in X^3$ with $\sigma_0(\sigma_1^2(a, b, c))[0] \neq \sigma_0(a, b, c)[0]$ (and `det_r2_raw_A2` on `[:2]`).
         * `det_r2_rel_left_reg0` & `det_r2_rel_left_A2`: count of $(a, b, c_1, c_2) \in X^4$ where $\sigma_0(\sigma_1^2(a, b, c_1))$ differs from $\sigma_0(\sigma_1^2(a, b, c_2))$ on register `0` (or `[:2]`).
       - **Right-boundary (`A` at reg `2`, unseen `(c, b)` at regs `0, 1`):**
         * `det_r2_rel_right_reg2` & `det_r2_rel_right_A2`: count of $(a, b, c_1, c_2) \in X^4$ where $\sigma_1(\sigma_0^2(c_1, b, a))$ differs from $\sigma_1(\sigma_0^2(c_2, b, a))$ on register `2` (or `[1:]`).
       - **3-Party Order Separation (`order_sep_3_right` & `order_sep_3_left`):** exact counts of $(a, b, c) \in X^3$ where $\sigma_1(\sigma_0(a, b, c))[2] \neq \sigma_1(\sigma_0(a, c, b))[2]$ and $\sigma_0(\sigma_1(b, c, a))[0] \neq \sigma_0(\sigma_1(c, b, a))[0]$.
    4. **Exact Local Invisibility of `T_4_coc` Phase & Left/Right Paige–Tarjan Observational Bisimulation Quotient:**
       - For `T_4_coc` (`m = 2, 3, 4`): test all **positive braid words of length `1..4`** (`4, 30, 120` words) verifying `0` pairs `(x, 0)` vs `(x, 1)` are ever distinguished on `k = 1`, `k = 2`, or full base registers `tup`, while `100%` maintain opposite phases (noting algebraically that base transitions and their inverses are independent of fiber bit `c`, so the same holds for arbitrary signed words).
       - For all `10` algebras at `m = 3` (and `m = 4` for all `n = 3` algebras): compute exact **minimal deterministic Moore bisimulation quotients** for BOTH left-boundary observation (`u[:1]`, `u[:2]`) AND right-boundary observation (`u[-1:]`, `u[-2:]`).
- **Part 2B — True 2D $\Delta$-Complexes (Combinatorial Maps / Half-Edge Dart Triangulations, `S^2` & `T^2`):**
  - Represent an orientable closed 2D $\Delta$-complex explicitly as a half-edge dart map `(alpha, phi)` (`alpha`: fixed-point-free edge involution; `phi`: length-3 face permutation; vertices = cycles of `sigma = phi o alpha`) with an explicit **persistent vertex-ID array `dart_tail_v[d]`** updated on every `2-2` flip and `1-3` subdivision so initial vertex `v_0 = 0` is tracked invariantly even if dart `0` is flipped. Multi-edges and self-loops are permitted; an edge `{d, alpha(d)}` is `2-2` flippable iff `face(d) != face(alpha(d))`.
  - Initialize `S^2` (`tetrahedron: V=4, E=6, F=4, chi=2`) and `T^2` (`7-vertex torus: V=7, E=21, F=14, chi=0`).
  - **Pentagon Completeness Check (Steps `0, 10, 30, 100`):** Inspect ALL pairs of distinct adjacent edges `{e1, e2}` sharing a triangle `t_mid` whose three incident faces `t_mid, t1, t2` are pairwise distinct (`3-distinct-face pentagons`). Verify `chord_blocked_pairs`, exact `2`-flip vs `3`-flip closure holding all external darts fixed (up to swapping the two internal diagonal edge-pairs), and `shattered`.
  - **Large-Scale Unsaturated Geometry & Inside Horizons (`N = 300, 900, 1500` deterministic `1-3` + `2-2` Pachner events on `S^2` and `T^2`, `V > 1,000`):**
    * Verify exact $\chi = V - E + F$ and Gauss–Bonnet `sum(6 - deg(v)) = 6 chi` at **EVERY step `1..1500`**!
    * At `N = 300, 900, 1500`: compute exact `mean_balls(r=1..8)` (and exact integer sums `sum_balls_r1_to_8`), saturation fraction `mean_balls[r] / V`, `d_ball(r=2..8) = log(mean_balls[r]) / log(r)`, degree distribution (`min, max`), and `B189`-controlled Myrheim–Meyer causal dimension at `N = 100, 200, 300`.
    * **Inside Causal Horizon & Locality Measurement:** Using persistent `v_0 = 0` at `N = 300, 900, 1500`, compute exact `v0_balls` & `v0_outside_horizon_frac` (`r = 2, 4, 6, 8`), BOTH `all_events_outside_v0_future_cone` AND `subdiv_13_events_outside_v0_future_cone`, AND verify directly that flipping a flippable edge inside $B_2(v_0)$ leaves global `V`, `chi`, AND the exact individual vertex degree `deg(w)` of EVERY vertex at graph distance `> 3` from `v_0` **100% unchanged** (`outside_B3_vertex_deg_changes == 0`)!
- **Mirage Kill-Criteria (`M2` & `M3`):**
  - `M2`: If flat/abelian controls achieve nonzero relational `r^2` detection or match non-abelian braiding on order-memory / bisimulation, report `BASELINE SILENCE`.
  - `M3`: If `V > 1,000` unsaturated 2D $\Delta$-complexes still show no `d_ball ~ 2` plateau (`sum_balls[3] > V * 81` -> `d_ball(3) > 4`) or still track `B189` nulls, report `BASELINE SILENCE` honestly.

---

### Probe 3 — Testing Fork 2 Across the ENTIRE Ensemble: The Inside-Viability Razor (`probe3_viability_razor_census.py`)
- **Whole-Family Index Set (Zero Cherry-Picking, Guardrail 10 — `333` family evaluations / exact distinct union computed directly!):**
  - All `4` (`n = 2`) non-degenerate YBE,
  - All `26` (`n = 3`) non-degenerate YBE,
  - All `23` (`n = 4`) involutive YBE,
  - **All `183` (`n = 4`) $V_2$ exchange-time-reversal YBE rivals**,
  - Plus **`T_4`** (explicit comparison breaking $\tau r \tau = r^{-1}$),
  - Plus all `48` (`n = 3`) **right-self-distributive** magmas (`ld_n3_rR`, constructed via exact opposite transpose $x \star y = y \cdot x$ so `48 / 48` satisfy YBE!) and all `48` (`n = 3`) **left-self-distributive** magmas (`ld_n3_rL`, `48 / 48` satisfy YBE!).
- **Exact Zero-Parameter Unweighted Viability Funnel (Every Law Scored Identically & Relabeling-Invariantly!):**
  For every law in the ensemble, compute exact integer indicators:
  1. `C1_ext`: `1` iff irretractable (`|X / ~| = n`),
  2. `C2_non_ab`: `1` iff transformation semigroup/group $\langle \lambda_x, \rho_y \rangle$ is non-commutative,
  3. `C3_rel_r2`: `1` iff **symmetrized** relational behind-the-back $r^2$ detection is strictly positive (`det_r2_rel_left_reg0 > 0 or det_r2_rel_left_A2 > 0 or det_r2_rel_right_reg2 > 0 or det_r2_rel_right_A2 > 0`) — zero chiral bias between mirror-image families `ld_n3_rR` and `ld_n3_rL`! (Also record `det_r2_rel_left` and `det_r2_rel_right` separately!),
  4. `C4_ord_sep`: `1` iff `ord(r) > 2` AND (`order_sep_3_right > 0` or `order_sep_3_left > 0`),
  5. `C5_loc_ind`: `1` iff distinct global Hurwitz WCCs share identical `x_0` or `(x_0, x_1)` marginal distributions (`ind1 > 0` or `ind2 > 0`) at ANY `m in {2, 3, 4}` (100% exhaustive!),
  6. `C6_H2`: for every bijective idempotent right- or left-quandle in the ensemble, compute exact $\dim H^2_Q(Q, \mathbb{F}_2)$ via `GF(2)` linear algebra (`1` iff `dim H^2 > 0`),
  7. `indecomposable`: `1` iff the **undirected** generator action graph (`u <-> g[u]` for all $g \in \{\lambda_x, \rho_y\}$) on $X$ is connected (`1` single component — 100% $S_n$-relabeling-invariant per Guardrail 3!).
- **Pre-Registered Decision Gate (`Mirage M4` — Fork 1 vs. Fork 2 vs. Neither):**
  - Print the complete exact funnel counts across every family (`C1`, `C2`, `C3`, `C4`, `C5`, `C6`, `indecomposable`, `C1 & C3`, `C2 & C3`, `C1 & indecomposable`, `C1..C4`, `C1..C4 & indecomposable`, `C1..C5`, `C1..C5 & indecomposable`, `C1..C6`), plus the exact count of distinct isomorphism classes across the union of all `7` families (`306`), verifying `48/48` YBE on both `ld_n3_rR` and `ld_n3_rL`.
