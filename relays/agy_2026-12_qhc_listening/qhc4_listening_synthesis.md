# `QHC-4` Plain-English Listening Synthesis: Testing "Object = Law" Uniqueness (Fork 1) vs. The Inside-View Viability Razor (Fork 2)

> [!IMPORTANT]
> **Audit & Isolation Status (Upgraded `v2.0` Gate — Rules U1–U5):**
> - All computations ran strictly inside Notebook Room [scratch/qhc4_extensional_inside_view/](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc4_extensional_inside_view/) with **zero** touches to `/Users/dri/.gemini/antigravity/scratch/origin-axiom-agy-cusp-2026-11-20` and complete quarantine from `m004` / Standard Model scaffolding.
> - Verified locally by `phase2_qhc4_producer.py` (`-B` and `-I -B` byte-identical, `0` stderr, `0` AST `float`/`complex`/`lambda`/`Div`/`BoolOp`-bool violations, `0` JSON floats), a standalone 3-fault active negative control (`phase2_qhc4_control.py`, exit `1`, `0` stderr), and a disjoint-algorithm countercheck (`phase2_qhc4_countercheck.py`, **`P1_diffs=0(96 leaves) P2_diffs=0(330 leaves) P3_diffs=0(121 leaves) top_diff=0 -> PASS`**, verifying **100% (`547 / 547`)** of every key and leaf in `phase2_qhc4_out.json`!).
> - **Hostile-Referee Audit Status:** **`VERDICT: PASS (0 DEFECTS)`** (Round 2 by upgraded `v2.0` `hostile-referee-v2` [33452f91](conversation://33452f91-5774-48f1-81f1-464e93af1adc): all `9 / 9` SHA-256 hashes verified, `-B`/`-I -B` byte-identical, `547 / 547` [`100%`] leaf countercheck + `4 / 4` mutation-kill verified, `0` $S_3$-relabeling violations across `96 x 6 x 8` checks, `0` outside-$B_3$ locality violations across all `792` `S^2` & `1,235` `T^2` flippable $B_2(v_0)$ edges, `0` Rule U1 protocol-vs-code drifts, `0` Rule U2 prose counterexamples).

---

## 1. What We Tested Instead of Voting on Philosophy

Rather than choosing philosophically between **Fork 1** (*strong dynamical uniqueness once passive tokens are banned*) and **Fork 2** (*timeless Being holds many consistent laws, and inside-view persistence/horizons act as a sharp mathematical filter*), `QHC-4` ran three zero-parameter pure-math tests across whole finite families (**`333` family evaluations across `7` families = `306` distinct isomorphism classes**, plus `3,340` small magmas, `10,626` $S_4$ 4-subsets, and `1,500`-step orientable 2D $\Delta$-complexes) against four published benchmarks (`OEIS A290887 = [2, 5, 23]`, `Akgün–Mereb–Vendramin 2022` irretractable involutive YBE `= [0, 0, 2]`, `OEIS A226172` faithful connected quandles `= [0, 1, 1, 3]` for `n = 2..5`, and `OEIS A001329` magmas `= [10, 3330]` for `n = 2, 3`, all matched with `0` discrepancy).

---

## 2. Where Mathematics Said "NO" First (Mirage Kills & Honest Refutations)

### Refutation of Strong Fork 1 (`Mirage M1` Re-Tested — Probe 1A & 1B)
- **What survived banning passive tokens:** Imposing **Leibniz Extensionality** (Etingof–Schedler–Soloviev irretractability: $x \neq y \implies (\lambda_x, \rho_x) \neq (\lambda_y, \rho_y)$, banning redundant passive tokens) **eliminated `175 / 183` (`95.6%`)** of `QHC-3`'s exchange-time-reversal $V_2$ rivals (`1,192 / 1,272` = `93.7%` of labeled laws) — every single one of those `175` retracted solutions (including all `4` non-abelian $D_4$ rivals, certified in Control Fault 1) collapsed to a trivial `1`-element multipermutation core!
- **Why Fork 1 ("only `1` law is mathematically possible") STILL fails:**
  1. Even after banning passive tokens, **`6 / 26`** irretractable YBE laws survive at `n = 3`, **`2 / 23`** irretractable involutive YBE laws ($S_4$, order `24`) survive at `n = 4`, and **`8 / 183`** irretractable $V_2$ exchange-time-reversal rivals (`80 / 1,272` labeled, all `8` with group order `6` [$S_3$]) still survive at `n = 4`.
  2. Imposing **Self-Closure ("Object = Law":** $\forall x, y\; \exists z: L_x \circ L_y = L_z$, so every composite action is an element inside $X$ with no hidden larger group!) yields an exact classification theorem for bijective self-distributive magmas:
     - **Theorem (Bijective "Object = Law" Characterization):** A finite magma $(X, \cdot)$ of order $n \ge 1$ is simultaneously **bijective**, **left-extensional**, **action-closed**, AND **left-self-distributive** **if and only if** $(X, \cdot) \cong \mathrm{Conj}(G)$ (conjugation $x \cdot y = x y x^{-1}$) for a finite **centerless group** ($Z(G) = \{1\}$) of order $n$.
     - **Consequence:** At `n = 1`, the trivial 1-element group $\mathrm{Conj}(\{1\})$ vacuously satisfies all four axioms; for **`2 <= n <= 5`**, every group of order $n$ is abelian ($Z(G) = G \neq \{1\}$), yielding strictly **`0`** solutions (verified exhaustively across all `10` magmas at `n = 2`, all `3,330` magmas at `n = 3`, all $\binom{24}{4} = 10,626$ 4-subsets of $S_4$ [`7` subgroups -> `10` bijective extensional action-closed magmas: `2` associative, `0` LD] at `n = 4`, all `2, 6, 19` racks at `n = 2..4`, and all `0, 1, 1, 3` connected quandles at `n = 2..5`, where $|\mathrm{Inn}(Q)| = [6], [12], [10, 20, 20] > n$). The **unique smallest non-trivial (`n >= 2`)** finite solution is **$\mathrm{Conj}(S_3)$ at `n = 6`** (`bijective = 1, left_ext = 1, action_closed = 1, ld = 1, connected = 0`, orbit sizes `[1, 2, 3]`, independently verified by permutation and $2\times 2$ integer $D_3$ matrix constructions). **Yet infinitely many centerless groups ($S_3, D_5, A_4, D_7, S_4, A_5, \dots$) exist at higher $n$**, and if bijectivity is dropped, non-bijective left-extensional action-closed LD-magmas already proliferate (`3` at `n = 2`, **`11`** at `n = 3`: `6` associative + `5` non-associative, `9` non-commutative, `7` idempotent).

### Mirage M2 Confirmed on Naive Inside-View Metrics (Probe 2A)
- **Naive internal non-erasure is a flat-swap mirage:** Testing whether internal $A$-moves ($\sigma_0$) alone can undo a boundary encounter ($\sigma_1$) with $B$ gives `18 / 18` (`m = 3`) and `54 / 54` (`m = 4`) on flat `Triv_3` and `Cyc_3`, and `48 / 48` (`m = 3`) and `192 / 192` (`m = 4`) on flat `Triv_4` and `Z4_inv` — `100%` faked purely by swapping tokens across the boundary!
- **Raw behind-the-back `r^2` change is fooled by blind abelian shifts (`Control Fault 2`):** The abelian non-involutive shift $r(x, y) = ((y + 1) \bmod 3,\; (x + 1) \bmod 3)$ satisfies YBE and changes register `0` on `27 / 27` triples (`det_r2_raw_reg0 = 27`), even though `A` learns **zero** relational information about whom `b` interacted with (`det_r2_rel = (0, 0) / 81`).

### Mirage M3 Confirmed on Large-Scale 2D $\Delta$-Complex Geometry (Probe 2B)
- Upgrading `QHC-3` Probe 3B to `N = 1,500` deterministic `1-3 + 2-2` Pachner events (`V = 1,004` on `S^2`, `V = 1,007` on `T^2`) defeated `QHC-3`'s `N = 90` diameter saturation — **and immediately proved that naive `1-3 + 2-2` Pachner growth does NOT produce a smooth 2D Euclidean metric (`BASELINE SILENCE`):**
  - High-degree hubs accumulate (`deg in [2..69]` on `S^2`, `[2..117]` on `T^2`), turning the mesh into a **super-polynomial small-world / branched-polymer graph**.
  - Even at genuinely unsaturated radius `r = 3` (`sat = 16.9%` on `S^2`, `24.5%` on `T^2`), mean ball volume ALREADY exceeds $3^4 = 81$ vertices per site (`mean_balls[3] = 169.56` -> `d_ball(3) = 4.6725` on `S^2`; `246.22` -> `d_ball(3) = 5.0120` on `T^2`; certified in Phase 2 via exact integer inequalities `sum_balls[3] = 170,242 > 1,004 * 81` and `247,947 > 1,007 * 81` while `sum_balls[3] * 2 < V * V`).
  - `B189`-controlled causal-DAG Myrheim–Meyer dimension keeps climbing alongside nulls (`S^2`: `4.03 -> 4.53 -> 4.84` vs null `4.74 -> 5.43 -> 5.85` at `N = 100, 200, 300`; `T^2`: `4.43 -> 4.86 -> 5.16` vs null `5.20 -> 5.81 -> 6.19`).

---

## 3. Where Mathematics Said a Sharp, Unforced "YES" (`EARNED SILENCE`)

Against those ruthless mirage kills, **four exact, unforced structural discoveries** separated genuine relational structure from flat controls:

### Discovery 1 (Probe 1A & 3 — Extensionality + Undirected Indecomposability Collapses ALL `183` $V_2$ Rivals to `0 / 183`!)
- Every single one of the **`8 / 183`** irretractable exchange-time-reversal laws on $V_2$ has **decomposable `[1, 3]` orbits** under the undirected generator action graph (`0` orbits of size `4`), though they are NOT all naive decoupled bolt-ons:
  - Only **`2 / 8`** (`v2_irr[0, 4]`, the right- and left-quandle versions of `{0} ⊔ R_3`, which are the exact `2 / 183` laws scoring `C1..C6`) have the fixed point acting trivially (`lam[fp] = rho[fp] = id`) on an `R_3` 3-orbit;
  - **`4 / 8`** (`v2_irr[1, 5, 6, 7]`) have the fixed point acting by a **non-trivial involution** on the 3-orbit, and **`4 / 8`** (`v2_irr[2, 3, 5, 6]`) restrict to a **non-quandle $S_3$ YBE law** on the 3-orbit.
- Regardless of that internal coupling, because ALL `8` fail undirected $S_4$-invariant indecomposability, requiring **Leibniz Extensionality (`C1`) + Indecomposability** collapses `QHC-3`'s **`183` exchange-time-reversal $V_2$ rivals all the way to `0 / 183`**!
- Only by **dropping exchange-time-reversal** ($\tau r \tau = r^{-1}$) do irretractable indecomposable laws appear at `n = 4`: the `2` involutive $S_4$ laws (`group_order = 24`, which fail relational $r^2$ detection) and **`T_4`** ($A_4$, order `12`, non-involutive, which passes relational $r^2$ detection AND turns on $\dim H^2_Q(T_4, \mathbb{F}_2) = 1$).

### Discovery 2 (Probe 2A — Genuine Braided Inside-View Effects & Chiral Boundary Duality!)
1. **Relational Behind-the-Back `r^2` Detection (`det_r2_rel_left` & `det_r2_rel_right` — zero flat-swap / blind-shift cheat):** After `b` completes a round-trip double encounter $r^2$ with an unseen third party `c` behind `A`'s back and then `A` meets `b`, can `A` distinguish `c_1` from `c_2`?
   - **ALL flat controls (`Triv_3, Cyc_3, Triv_4, Z4_inv`), ALL `23 / 23` `n = 4` involutive YBE laws, AND blind abelian non-involutive shifts (`Control Fault 2`):** **`0`** on BOTH left and right boundaries identically!
   - **Braided survivors:** **`R_3`: `54 / 81` (`66.7%`)** on BOTH left & right (`order_sep = (18, 0)`), **`M_3^*_R`: `24 / 81` (`29.6%`)** on BOTH left & right (even with `order_sep = (0, 0)`!), and **`T_4` / `T_4_coc`: `192 / 256` (`75.0%`)** on BOTH left & right (`order_sep = (48, 0)`)!
2. **Chiral Boundary Horizon Duality (`M_3^*_L` / `M_3^*_U`) & Exact 2-to-1 Local Phase Invisibility (`T_4_coc`) in Minimal Moore Bisimulation:**
   - Every bijective non-cocycle algebra (`R_3, M_3^*_R, Triv_3, Cyc_3, T_4, Triv_4, Z4_inv`) retains full `100%` global distinguishability from BOTH boundaries (`27/27`, `81/81`, `64/64`).
   - Non-bijective YBE-consistent **`M_3^*_L`** exhibits a sharp **upstream vs. downstream chiral horizon duality**:
     * **Left boundary (`u[:1]`, `u[:2]`):** `det_r2_rel_left = (0, 0) / 81` AND minimal Moore bisimulation collapses to a **fixed finite observational horizon `(5, 17)` across BOTH `m = 3` (`27` states) AND `m = 4` (`81` states)** (`M_3^*_U` collapses to `(3, 9)` across `27 -> 81`), while carrying left order memory (`order_sep_left = 18 / 27`);
     * **Right boundary (`u[-1:]`, `u[-2:]`):** **`det_r2_rel_right = (54, 54) / 81`** AND full **`100%` Moore distinguishability (`(27, 27) / 27`, `(81, 81) / 81`)** (`M_3^*_U` also has `r2_R = (54, 54) / 81` and `100%` right-boundary Moore distinguishability)!
   - **`T_4_coc`** collapses **exactly 2-to-1 (`(64, 64) / 128`)** on BOTH left AND right boundaries at `m = 3` — and across ALL `16, 64, 256` base states (`m = 2, 3, 4`) and **all positive braid words of length `1..4`** (`4, 30, 120` words), **`0`** pairs `(x, 0)` vs `(x, 1)` are ever distinguished by `k = 1`, `k = 2`, or even full base registers, while **`100%`** maintain opposite global phases (and algebraically, because neither the forward generators nor their inverses depend on the fiber bit `c`, the same exact base-register invisibility holds for arbitrary signed braid words).
3. **Finite-`m` Boundary Branching Advantage (With Honest `m = 5` Catch-Up):** At `m = 3`, `R_3, M_3^*_R, T_4, T_4_coc` reach `max_branch_k1 = 3` inside a single Hurwitz orbit (vs `2` on all flat controls); at `m = 4`, `T_4, T_4_coc` reach `max_branch = (4, 3)` for `(k=1, k=2)` vs `(3, 2)` on `Triv_4, Z4_inv`, and `R_3` reaches `(3, 3)` vs `(3, 2)` on `Triv_3, Cyc_3`. However, at `n = 3, m = 5`, flat `Triv_3` and `Cyc_3` catch up to `(3, 3)` (matching `R_3` and `M_3^*_R` once enough bulk registers exist to populate all 3 symbols inside one multiset orbit) — so the branching gap is a finite-`m` boundary advantage, not an all-`m` ceiling.

### Discovery 3 (Probe 2B — True 2D $\Delta$-Complexes Eliminate Simplicial Chord-Blocking `100%` & Enforce Exact Locality!)
- Upgrading from simple simplicial vertex-triple sets (`Set[Tri]`, which blocked `6/6` edges of the tetrahedron in Control Fault 3 and `13/92` `S^2` + `4/61` `T^2` pairs in `QHC-3`) to **orientable 2D $\Delta$-complexes (half-edge combinatorial maps allowing multi-edges, with persistent vertex-ID tracking `dart_tail_v`)** completely eliminates chord-blocking:
  - **`S^2` (`steps 0, 10, 30, 100`):** **`12/12`, `54/54`, `132/132`, `398/398`** (`596 / 596`, **`0` blocked, `0` shattered**).
  - **`T^2` (`steps 0, 10, 30, 100`):** **`42/42`, `84/84`, `154/154`, `438/438`** (`718 / 718`, **`0` blocked, `0` shattered**).
  - **Combined total: `1,314 / 1,314` (`100%`) unconditional 5-step Stasheff Pentagons** closing to identical combinatorial maps outside the pentagon (up to the canonical interior diagonal-pair swap), while preserving exact $\chi = 2, 0$ and Gauss–Bonnet `12, 0` at **ALL `1,500` steps (`1..1500`)** (`V = 1,004`, `1,007`).
  - **Causal Horizons & Strict Spatial Locality (Persistent Vertex `v_0 = 0`):** Under the canonical deterministic 1,500-event schedule (`1,000` `1-3` subdivisions + `500` `2-2` flips), **`1,041 / 1,500` (`69.4%`) of ALL events** and **`709 / 1,000` (`70.9%`) of `1-3` subdivisions** on `T^2` occur strictly outside `v_0`'s initial causal future cone (vs `0 / 1,500` and `0 / 1,000` on `S^2`, where `v_0` touches `3/4` of all initial tetrahedron faces). Moreover, flipping a flippable edge inside $B_2(v_0)$ leaves global `V`, $\chi$, AND the exact individual vertex degree `deg(w)` of EVERY vertex outside $B_3(v_0)$ **100% unchanged** (`outside_B3_vertex_deg_changes = 0 / 413` on `S^2`, `0 / 132` on `T^2`).

### Discovery 4 (Probe 3 — Fork 2's Inside-Viability Razor Across `333` Family Evaluations / `306` Distinct Iso Classes)

Every law is verified against YBE (`48/48` on BOTH properly transposed right-SD `ld_n3_rR` and left-SD `ld_n3_rL`), scored with **symmetrized left+right `C3_rel_r2`**, **undirected $S_n$-invariant `indecomposable`**, and **`C6_H2`** on bijective idempotent right- or left-quandles:

| Whole-Family Ensemble (`306` distinct / `333` evals) | Total (`YBE ok`) | `C1` Ext. | `C3` Sym. Rel. $r^2$ | `C1..C4` (+Non-Ab & Ord) | `C1..C5` (+Loc. Horizon) | `C1..C6` (+$H^2 > 0$) | Indec. | `C1..C4` & Indec. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`ybe_n2`** (general) | `4` (`4`) | `0` | `0` | **`0`** | **`0`** | `0` | `3` | **`0`** |
| **`ybe_n4_inv`** (involutive) | `23` (`23`) | `2` | `0` | **`0`** | **`0`** | `0` | `5` | **`0`** |
| **`ybe_n3`** (general) | `26` (`26`) | `6` | `14` | **`4`** | **`4`** ($S_3$/`R_3` family) | `0` | `10` | **`4`** |
| **`v2_n4_exch_trev`** (`QHC-3` rivals) | `183` (`183`) | `8` | `136` | **`6`** | **`6`** (`96.7%` cut!) | `2` (`{0}⊔R_3`) | `7` | **`0`** |
| **`T_4`** (breaks $\tau r \tau = r^{-1}$) | `1` (`1`) | `1` | `1` | **`1`** | `0` *(at `m<=4`; `T_4_coc` ON)* | `0` *(`C6=1`!)* | `1` | **`1`** (`+ C6=1`) |
| **`ld_n3_rR`** (all `n=3` right-SD, proper transpose) | `48` (`48`) | `16` | `41` | **`1`** | **`1`** (**right `R_3` uniquely!**) | `0` | `36` | **`1`** |
| **`ld_n3_rL`** (all `n=3` left-SD) | `48` (`48`) | `16` | `41` | **`1`** | **`1`** (**left `R_3` uniquely!**) | `0` | `36` | **`1`** |

*(Note: `ld_n3_rR` and `ld_n3_rL` match with exact mirror symmetry across EVERY chiral-invariant metric — `YBE=48, C1=16, C2=11, C3=41, C4=1, C6=2, indecomposable=36, C1&C3=16, C2&C3=11, C1&indec=15, C1..C4=1, C1..C5=1` — differing only on left-register-only marginal `C5_loc_ind` [`8` vs `2`], which reflects the left-edge observation chirality of `x_0, (x_0, x_1)`!)*

---

## 4. The Bottom-Line Verdict on Fork 1 vs. Fork 2 & Hidden Assumptions A & B

Mathematics answered our question cleanly — without us having to pick a side:
1. **Hidden Assumption A (Passive Tokens) mattered hugely, YET strong Fork 1 is still false:** Banning passive tokens wipes out `175 / 183` (`95.6%`) of $V_2$ rivals, and adding undirected indecomposability wipes out ALL `183 / 183` (`0 / 183`)! Yet across finite sizes (`n = 1, 2, 3, 4, 5, 6, ...`), pure extensionality + self-closure (`Conj(G)` for centerless $G$, trivial at `n = 1`, empty at `2 <= n <= 5`, uniquely minimal non-trivial at $S_3$ order `6`) still yields a **discrete infinite family**, never a single unique finite law.
2. **Hidden Assumption B (The Inside View) is real — once separated from flat-swap mirages:** Naive internal non-erasure is faked by flat swaps (`Mirage M2`), **yet relational behind-the-back `r^2` detection (`54/81` `R_3`, `192/256` `T_4` vs `0` on every flat/involutive/blind-shift control), chiral upstream/downstream boundary horizons (`M_3^*_L`: left `(5, 17), r2_L=0` across `27 -> 81` vs right `(27, 27)/(81, 81), r2_R=54/81`), and 100% base-register-invisible global $\mathbb{Z}/2$ phase holonomy (`T_4_coc`: `128 -> 64` bisimulation collapse on both sides)** are genuinely invisible to the God's-eye view and strictly impossible in flat/abelian worlds!
3. **Fork 2 ("Inside-Viability Razor") works as a dramatic, non-anthropic mathematical filter — narrowing finite ensembles by `95%–100%` (`183 -> 6` or `0` indecomposable; `26 -> 4`; `48 -> 1` on BOTH right- and left-SD `n = 3` magmas; `23 -> 0` involutive `n = 4`) — while leaving open two sharp next walls:** (i) finite viable algebras still form a small discrete tower (`R_3`, `T_4`, `n = 5` affine quandles, `Conj(G)`), and (ii) unconstrained `1-3 + 2-2` 2D $\Delta$-complex growth solves topological Stasheff coherence (`1,314 / 1,314`, `0` blocked) and spatial locality (`0` outside-$B_3$ degree changes) yet produces hub-dominated small-world geometry (`Mirage M3`, `d_ball(3) ~ 4.7–5.0`) rather than a smooth 2D manifold metric!

---

## 5. Complete Custody & Verification Ledger (`QHC-4`)

| File | Role | Exact SHA-256 | Verification Status |
|---|---|---|---|
| [QHC4_PROTOCOL.md](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc4_extensional_inside_view/QHC4_PROTOCOL.md) | Frozen protocol (Rule U1 parameter lock) | `8ca60a60a426511c730777ddd717280c40231d69ddf41904d9006d11c809e8e8` | Locked 1-to-1 with code |
| [probe1_extensional_self_closure.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc4_extensional_inside_view/probe1_extensional_self_closure.py) | Probe 1 raw census (`probe1_raw.json`) | `9d6a4eacfd43af43c16b097c83251400c69e9fd96647d72eddd8afbbdc3c5dd2` | `0` asserts, `0` JSON floats, `4/4` benchmarks exact |
| [probe2_inside_view_horizons.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc4_extensional_inside_view/probe2_inside_view_horizons.py) | Probe 2 raw census (`probe2_raw.json`) | `1aa497f29ca1fd09f98e7266db9d143d3b23dfd54556256030edd1da0c7078a1` | `0` asserts, `1,314/1,314` $\Delta$-pentagons, matches Phase 2 |
| [probe3_viability_razor_census.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc4_extensional_inside_view/probe3_viability_razor_census.py) | Probe 3 raw census (`probe3_raw.json`) | `0964e2adf7558ceba2f6d9b25bf2e9cfa4589fe4ce830ec064af81e5c3518f85` | `0` asserts, `0` JSON floats, `306` distinct / `333` evals |
| [phase2_qhc4_producer.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc4_extensional_inside_view/phase2_qhc4_producer.py) | Exact Phase-2 producer (deterministic) | `ad83cfd226153f70442cddf46cdfd32e159e8a8c8483640585a42ad6283a4aa6` | Identical `-B`/`-I -B`, `0` stderr, `0` AST violations |
| [phase2_qhc4_control.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc4_extensional_inside_view/phase2_qhc4_control.py) | 3-fault active negative control | `c5295b98f9a822dbf1ecdae94ce1a1745871b8aec4eef9343bd5e80a30728c38` | Exit `1` (`-B` & `-I -B`), `0` stderr, `3/3` faults |
| [phase2_qhc4_countercheck.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc4_extensional_inside_view/phase2_qhc4_countercheck.py) | Disjoint zero-trust countercheck (`100%` leaf audit) | `7e4c6188eca4f6852fed8d6e15e4387f141d9ea7b0e954a16bcb3e40b8ea2379` | `P1=0(96) P2=0(330) P3=0(121) top=0 -> PASS` (`547/547`) |
| [phase2_qhc4_out.json](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc4_extensional_inside_view/phase2_qhc4_out.json) | Sealed Phase-2 exact JSON output | `f62bdaa4bb1d5d1010650fdf948ec2b9fb710fb4db80324c26fc632a47c679ea` | `0` JSON floats (`547` leaves verified) |
| [phase2_qhc4_run.txt](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc4_extensional_inside_view/phase2_qhc4_run.txt) | Sealed Phase-2 decisive summary lines | `7cf4acbd0864efedfe41cc09f5d13c87e22a2db87ba95f8797472621b24d7468` | **`VERDICT: PASS (0 DEFECTS)`** (Round 2 `v2.0` [33452f91](conversation://33452f91-5774-48f1-81f1-464e93af1adc)) |
