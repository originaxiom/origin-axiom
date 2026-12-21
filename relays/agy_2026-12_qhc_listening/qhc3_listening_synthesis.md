# `QHC-3` Plain-English Listening Synthesis: Timeless "Being" vs. Dynamic "Becoming" — Symmetry, Rivals, Multiway Holonomy, & Context-Safe Webs

> [!IMPORTANT]
> **Audit & Isolation Status (Upgraded `v2.0` Gate — Rules U1–U5):**
> - All computations ran strictly inside Notebook Room [scratch/qhc3_being_vs_becoming/](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc3_being_vs_becoming/) with **zero** touches to the `origin-axiom` git repository (`git status --short` clean).
> - Verified locally by `phase2_qhc3_producer.py` (`-B` and `-I -B` byte-identical, `0` stderr, `0` AST `float`/`complex`/`lambda`/`Div`/`BoolOp`-bool violations, `0` JSON floats), a standalone 3-fault active negative control (`phase2_qhc3_control.py`, exit `1`, `0` stderr), and a disjoint-algorithm countercheck (`phase2_qhc3_countercheck.py`, `P1_diffs=0 P2_diffs=0 P3_diffs=0 -> PASS`).
> - **Hostile-Referee Audit Status:** **`VERDICT: PASS (0 DEFECTS)`** (Round-3 upgraded `v2.0` hostile audit by [f4f9f61c](conversation://f4f9f61c-6df9-405c-afac-a9f2a5dc0ee6), verifying all 9 SHA-256 hashes, `-B`/`-I -B` reproducibility, strict 1-to-1 Rule U1 protocol-vs-code fidelity, and Rule U2 prose-claim counterexample checks across all 112 lines).

---

## 1. The Question We Tested (Where Your `/btw` Intuition, Codex's `E1–E5`, & `QHC-2` Collided)

`QHC-3` attacked the single sharpest gap sitting right at the intersection of all three recent tracks:
1. **Your `/btw` intuition:** Timeless laws (*"Being"*) exist independently of spacetime, while spacetime and events (*"Becoming"*) are what those laws allow — raising the riddle of whether *"choice"* and *"its alternatives"* are simply inside vs. outside views of the same timeless space of mutually compatible paths.
2. **Codex's countermodels (`E1–E5` & `QHC-1` audit):** A unique static relational architecture does **not** select a unique update law (`E5`: equally symmetric reversible laws disagree on `240/256` pairs), full global reversal erases local records (`E4`), and `QHC-1`'s `R_sg` was explicitly oriented rather than spontaneously breaking a mirror-symmetric law.
3. **Our `QHC-2` results:** Timeless self-distributive braiding switches on abruptly at `n = 3` (`R_3`, bi-self-distributive `M_3^*`, `6/6` non-involutive YBE) and acquires a topological $\mathbb{Z}/2$ cocycle at `n = 4` (`T_4`), while naive `2 -> 3` (`+1`-vertex) directed graph rules shatter on interior Plump edges and remain locked in trees ($\Delta(V - E) = 0$).

We split that gap into **three frozen, expectation-free pure-math probes** with four pre-registered anti-deception Mirage tests (`M1`–`M4`).

---

## 2. Where Nature Said "NO" First (Honest Obstructions & Mirage Confirmations)

Following our anti-deception discipline, here is every place where the mathematics blocked a tempting shortcut:

### Mirage M1 Confirmed (`BASELINE SILENCE` on Dynamical Uniqueness — Probe 1C)
- We tested whether adding `QHC-2`'s **Yang–Baxter braid consistency** on top of Codex `E5`'s **exchange-time-reversal symmetry** ($\tau F \tau = F^{-1}$, where $\tau(x, y) = (y, x)$) collapses rival update laws on the 4-element depth-$\le 2$ hereditarily finite set $V_2 = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\}$.
- **Verdict: NO — rivals still proliferate.** Exhaustive enumeration on $V_2$ (`n = 4`, verified against `OEIS A290887 = [2, 5, 23]` with `0` discrepancy) finds **`183` isomorphism classes (`1,272` distinct labeled laws on $V_2$)** satisfying BOTH non-degenerate YBE AND $\tau F \tau = F^{-1}$, including **`12` non-abelian equally economical rivals** (`8` with action group isomorphic to $S_3$ [order `6`] and `4` isomorphic to $D_4$ [order `8`]). Among those `12` non-abelian canonical representatives, **`29 / 66`** unordered pairs disagree on **every single one of the `16 / 16` input pairs**!
- **Even sharper algebraic twist:** Spatial mirror symmetry ($\tau r \tau = r$) kills non-abelian braiding completely across every tested family (`0/2` at $n=2$, `0/5` at $n=3$, `0/15` among all `23` involutive $n=4$ YBE solutions, and `0/15` among all `183` exchange-time-reversal $n=4$ solutions). Meanwhile, Codex's exchange-time-reversal symmetry ($\tau r \tau = r^{-1}$) on a right quandle $r_R(x, y) = (y, x \triangleright y)$ is algebraically equivalent to the involutory *kei* law $(y \triangleright x) \triangleright x = y$. That lets `R_3` survive, **yet strictly excludes `T_4`** (`12 / 16` kei violations because `T_4`'s right translations are 3-cycles in $A_4$!). In other words, **the very first algebra that turns on a non-trivial $\mathbb{Z}/2$ topological cocycle (`T_4`) breaks exchange-time-reversal symmetry!**

### Mirage M3 Confirmed on Bijective Global Arrows (`E4` Honesty — Probe 2A/2B)
- Across **every finite bijective braiding** tested (`R_3`, `M_3^*_R`, `T_4`, `T_4_coc`, and flat controls `Triv_3`, `Cyc_3`, `Triv_4`, `Z4_inv`) for `m = 2..4` (and `m = 5` for `n = 3`):
  1. **Zero intrinsic global arrow of time in the positive multiway complex:** Every finite bijective generator has finite order ($\sigma_i^{-1} = \sigma_i^{\operatorname{ord} - 1}$), so every connected Hurwitz component is a single strongly connected component (**`condensation_dag_height = 1`** everywhere!).
  2. **Zero global-reversal exceptions (`glob_exc = 0`):** Reversing the entire global braid word $\beta^{-1}\beta$ always restores both all register states AND the `T_4` $\mathbb{Z}/2$ cocycle phase with `0` exceptions (confirming Codex `E4`!). Purely finite bijective laws do **not** generate a global arrow of time or prevent global erasure on their own.

### Mirage M4 Confirmed on Untyped Loop-Creating Graph Rules (`60` Rules — Probe 3A)
- Escaping `QHC-2`'s tree ceiling ($\Delta(V - E) = 0$) by testing ALL **`60`** minimal loop-creating `2 -> 3` (`+0` vertex, $\Delta(V - E) = -1$) simple directed graph rules across ALL `16` critical overlaps (`10` bare-symmetric + `6` bare-asymmetric) with **100% unbounded exact finite closure** (`0` state caps) produced a sharp Plump no-go:
  - When isolated (`0` context), all `60 / 60` rules converge.
  - Under `1`-edge Plump contexts (boundary attachments + interior chords), **`12 / 60`** rules (`6` `M_fork`, `6` `M_join`) immediately shatter into disjoint closures (`R2_PLUMP_1EDGE`) — a textbook demonstration that even a bare-*symmetric* star overlap shatters once a single ambient edge breaks its symmetry!
  - Exactly **`4 / 60`** rules (the `4` directed-3-cycle rules on `M_fork`/`M_join`) survive `1`-edge contexts by orientation relocation — **yet all `4 / 4` shatter immediately into `2` frozen non-isomorphic normal forms (`s1 = 1, s2 = 1`, `0` remaining matches) under a `2`-landmark Plump context** (`3->1, 5->4->0` for `M_fork`; dual `1->3, 0->4->5` for `M_join`)!
  - That leaves **`44 / 60`** `R1_PLUMP_COLLAPSE` rules and **`0 / 60`** non-trivial Plump-safe Regime-3 survivors.
  - **Honest geometry breakdown of the `44` `R1` rules on `P_20` (Rule U2 precision):** `24 / 44` (`12` `M_fork` + `12` `M_join`) have **`0` initial matches (`events_executed = 0`)** on `P_20` and `C_20` because every vertex has `in_deg <= 1, out_deg <= 1` (they are dormant on paths/cycles, whereas on a forked seed like a 20-vertex directed binary tree `6 / 12` `M_fork` `R1` rules do build loops with $\beta_1 \in \{2, 3, 45\}$). Among the **`20 / 44` active `M_path` `R1` rules on `P_20`** (`r1_all_p20_betti1_hist = {"0": 32, "1": 8, "18": 1, "19": 1, "90": 2}` at the 90-event cutoff): `16` remain at $\beta_1 \le 1$, **`2`** (`M_path -> ((1,0),(0,2),(1,2))` and `((0,2),(2,0),(1,2))`) form sparse linear-Betti ladders ($\beta_1 = 19, 18$; ~`10.26%` directed density even after `500` events), and **`2`** reach $\beta_1 = 90$ at the 90-event cutoff (`19 + 90 - 20 + 1 = 90`): `M_path -> ((0,1),(0,2),(1,2))` (transitive closure, terminating at `171` events on the complete graph $K_{20}$ with `E_undir = 190/190`, $\beta_1 = 171$) and `M_path -> ((0,1),(2,0),(1,2))` (reverse-chord triangle rule, terminating at `114` events with `E_undir = 133/190` [`70%` undirected density], $\beta_1 = 114$ — dense, but NOT a complete clique $K_{20}$).

---

## 3. Where Nature Said a Sharp, Unforced "YES" (`EARNED SILENCE` Across All Three Probes)

Against those honest walls, **four exact, crystal-clear pure-math discoveries** survived every Mirage test:

### Discovery 1 (Probe 1B — Genuine Spontaneous Chiral Freezing When Removing the Global Clock!)
Directly answering Codex's challenge on `QHC-1`:
- **Synchronous exact wall:** Across **`9,764` distinct** strictly reversal-equivariant (`mirror-symmetric`) binary rules formed by the union of `1B-i` (`564` `1L`), `1B-ii` (`96` `a <-> b`-symmetric `2L`), `1B-iii` (`64` length-`1` `2L` cellular automata), and `1B-iv` (`9,216` general length-$\le 2$ `2L`, accounting for inclusions `1B-ii ⊂ 1B-iv`, `1B-iii ⊂ 1B-iv`, `|1B-ii ∩ 1B-iii| = 8`, and `|1B-i ∩ 1B-iv| = 16`, and verified computationally to satisfy $F(\mathrm{rev}(w)) \equiv \mathrm{rev}(F(w))$ on all cyclic words of lengths `3..8` for `1B-i..iii` and all `32` cyclic necklaces (`4 + 6 + 8 + 14`) / `120` words of lengths `3..6` including non-palindromic `aababb`, `aabbab` for `1B-iv`), **`0 / 9,764`** EVER break $\chi_4 = 0$ synchronously from any of the four frozen palindromic seeds (`aba`, `abba`, `aabbabbaa`, `abbbba`) — a deterministic synchronous mirror-symmetric map preserves palindromes forever.
- **Asynchronous spontaneous symmetry breaking on frozen seeds `["abba", "aabbabbaa"]` (`depth <= 5, cap 16`):** The moment you remove the hidden global clock and let local sites fire asynchronously, **`0 / 564`** `1L` rules trap a chiral basin, while **`1 / 96`** `a <-> b`-symmetric `2L` rule and **`2 / 64`** length-`1` `2L` CAs do trap frozen chiral basins on `aabbabbaa`. In particular, the strictly mirror-AND-letter-symmetric `2L` rule **`R_erode`** (*"flip any letter that agrees with BOTH its left and right neighbors"*: `aaa -> b`, `bbb -> a`, all other 3-letter neighborhoods unchanged) **spontaneously splits the strictly palindromic cyclic seed `aabbabbaa` ($\chi_4 = 0$) into two permanently frozen, disjoint, mirror-conjugate chiral normal forms**:
  - Firing position `0` first freezes at **`babbabbaa`** ($\chi_4 = +1$, `0` outgoing moves, closed basin size `1`).
  - Firing position `8` first freezes at its exact mirror twin **`aabbabbab`** ($\chi_4 = -1$, `0` outgoing moves, closed basin size `1`).
- **Honest scope & broader-seed caveats (Rule U2):**
  1. This proves genuine spontaneous chiral symmetry breaking from a 100% mirror-symmetric local law driven solely by removing the global clock — **specifically into static frozen domain-wall normal forms**, not growing aperiodic chiral attractors.
  2. The counts `1 / 96` (`1B-ii`) and `2 / 64` (`1B-iii`) are scoped strictly to the two frozen asynchronous seeds `["abba", "aabbabbaa"]`, NOT unique across all palindromes: on the length-10 palindrome `"aaabbbbaaa"`, a second growing `1B-ii` rule `('bb', 'a', 'a', 'a')` (`aaa -> bb`, `bbb -> aa`) also freezes into disjoint mirror-conjugate chiral normal forms at length `13` (`abbabaabbaabb` [`-1`] vs `bbaabbaababba` [`+1`], and `abbabaabbabba` [`-1`] vs `abbabbaababba` [`+1`]); and in `1B-iii`, `2 / 64` reflects `aabbabbaa` containing wrap-around `aaa` and zero `bbb` — testing its letter-mirror seed `"bbaabaabb"` (or `"abbbba"`) adds the dual `bbb -> a`-only CA rule (`3 / 64` across letter-mirror-symmetric palindromic seeds).

### Discovery 2 (Probe 2B — Universal Spinorial $\mathbb{Z}/2$ Phase Holonomy on `T_4_coc`!)
When `T_4` is lifted to $T_4^m \times \mathbb{F}_2$ by its exact `GF(2)`-derived non-trivial Carter–Saito 2-cocycle ($\dim Z^2_Q(T_4, \mathbb{F}_2) = 4,\; \dim H^2_Q(T_4, \mathbb{F}_2) = 1$, verified exact YBE on all triples of $T_4^3 \times \mathbb{F}_2$):
- **Every single non-constant configuration for ALL $m \ge 2$ admits a closed positive braid loop that restores ALL registers $(x_1, \dots, x_m)$ identically while flipping the global $\mathbb{Z}/2$ topological phase $0 \to 1$:**
  - Exact algebraic reason: across all `8 / 8` non-trivial cocycles in $Z^2_Q(T_4, \mathbb{F}_2) \setminus B^2_Q(T_4, \mathbb{F}_2)$, $r_R^3(a, b; 0) = (a, b; 1)$ and $r_R^6(a, b; 0) = (a, b; 0)$ on **all `12 / 12` distinct pairs $a \neq b$** (doubling braiding order `3 -> 6` as a discrete spinorial double cover!). For any non-constant $m$-tuple ($m \ge 2$), pick any adjacent site with $x_i \neq x_{i+1}$ and apply $\sigma_i^3$.
  - Exhaustively verified across all states:
    * `m = 2`: **`12 / 16`** states (`100%` of $x \neq y$), `4 / 8` base orbits merged.
    * `m = 3`: **`60 / 64`** states (`100%` of non-constant tuples), `7 / 11` base orbits merged.
    * `m = 4`: **`252 / 256`** states (`100%` of non-constant tuples), `8 / 12` base orbits merged.
- Only the `4` constant states `(a, ..., a)` remain on disjoint sheets (`4` pairs of identical state marginals with opposite global phase: `ind1 = 4, ind2 = 4`).
- Replacing the non-trivial cocycle by any coboundary $\delta f(x, y) = f(x) \oplus f(x \triangleright y)$ (Control Fault 2) preserves YBE yet collapses phase flips from `12 / 16` straight to **`0 / 16`**.

### Discovery 3 (Probe 2A & 2C — Dual Braiding Arrow on `M_3^*` & Locally Indistinguishable Global Hurwitz Worlds on `R_3`)
- **The exact same `n = 3` bi-self-distributive table `M_3^* = [[0,0,0],[2,1,1],[1,2,2]]` splits cleanly into reversible Being vs. strictly directed YBE Becoming depending on which side acts:**
  - Right braiding **`M_3^*_R`** ($r_R(x, y) = (y, x \triangleright y)$): `ybe = 1, bij = 1`, `dag_h = 1`, Hurwitz orbits `wcc = [5, 7, 9, 11]` (`2m + 1`) for `m = 2..5`.
  - Left braiding **`M_3^*_L`** ($r_L(x, y) = (x \triangleright y, x)$): **`ybe = 1` (still satisfies full Yang–Baxter!)**, `bij = 0`, **100% strictly acyclic DAG (`scc = 3^m = 9, 27, 81, 243`, `diam = 0`, `dag_h = [3, 8, 16, 28]`)** driving every configuration along an intrinsic directed partial order into the `3` constant sinks `(0,...,0), (1,...,1), (2,...,2)`!
- **Locally indistinguishable distinct global worlds (`Codex E3` echoed inside finite braiding!):** `R_3` Hurwitz orbits stabilize at **`[5, 6, 6, 6]`** for `m = 2, 3, 4, 5` (consistent with Hosoo–Wada 2026); non-abelian braiding creates distinct global Hurwitz orbits sharing identical local marginals at **`m = 2` (`ind1 = 1, ind2 = 0`)** and **`m = 4` (`ind1 = 3, ind2 = 1`)** (`0, 0` at odd `m = 3, 5`), whereas every flat control (`Triv_3, Cyc_3, Triv_4, Z4_inv`) has **`ind1 = 0, ind2 = 0`** across every tested `m`!

### Discovery 4 (Probe 3B & 3C — Pricing the Exact Structural Axiom That Defeats Plump Shattering!)
Putting `3A`, `3B`, and `3C` side by side yields a razor-sharp classification of how context-safe asynchronous webs pay their structural price — including the exact simplicial precondition uncovered by our hostile audit:

| Local Rewrite Architecture | Structural Axiom Added | Plump Context Shattering | Order-Twist Regime | Geometry & Finite-Size Limits |
|---|---|---|---|---|
| Untyped `2 -> 3` `+1`-vertex (`QHC-2`) & `+0`-vertex (`QHC-3` `3A`, `60` rules) | None (arbitrary directed edges) | **Fails** (`R_G1`/`R_G2` on 1 interior edge; `12` loop rules on 1 edge + `4` 3-cycles on 2 landmarks) | **`0`** non-trivial Plump-safe Regime-3 survivors (`44` `R1`) | `+1` trees forever; `+0` `R1` on `P_20`: `24` dormant (`0` matches), `16` at $\beta_1 \le 1$, `2` sparse ladders ($\beta_1 = 19, 18$), `2` dense growth rules ($\beta_1 = 90$ at 90-event cutoff; terminating at $\beta_1 = 171$ [$K_{20}$] and $\beta_1 = 114$ [`133/190` edges]) |
| **Lafont Interaction Combinators (`3C`)** | **Strict principal-port uniqueness** (1 active port per agent) | **`0 / 7,897`** (`100%` exact 1-step diamond strong confluence across all `7,897` labeled ordered-pair `4`-agent `2`-active-pair nets; `0` nets for `2, 3` agents) | **Regime 1** (`0` boundary twists — active pairs strictly commute!) | Fixed computational graph nets |
| **2D Simplicial Triangulation Pachner Moves (`3B`)** | **2-cell orientable simplicial manifold typing** (every edge shared by 2 oriented triangles; no multi-edges) | **Chord-free embedded pentagons: `0 / 136`** Phase-2 (`79/79` `S^2` + `57/57` `T^2`) & **`0 / 127`** Probe-3 (`65/65` + `62/62`). **Simplicial chord-blocked adjacent pairs:** `13 / 92` (`S^2`) & `4 / 61` (`T^2`) in Phase-2; `25 / 90` & `16 / 78` in Probe-3 (ambient chord `(p1, p4)` blocks step 2 of both paths — unconditional pentagon requires $\Delta$-complex multi-edges!) | **Regime 3 Stasheff Pentagon** on all chord-free embedded pentagons (`2` flips vs. `3` flips close to identical labeled manifold!) | **Escapes tree ceiling topologically:** exact $\chi = 2, 0$ and Gauss–Bonnet `12, 0` across all `90` steps. **Honest `N = 90` size limit:** `r = 5` hits `100%` diameter saturation (`mean_balls[5] = 64/64` `S^2`, `67/67` `T^2`, so `d_ball(5) = log(V)/log(5) = 2.584, 2.613` is a saturation artifact, NOT 2D ball growth!), and `B189` nulls flag causal-DAG MM drift (`2.841->3.557` vs `3.793->4.834` on `S^2`; `3.557->4.258` vs `4.085->5.079` on `T^2`) |

---

## 4. What `QHC-3` Actually Taught Us About "Being vs. Becoming"

Stepping back with zero hype, `QHC-3` sharpened our foundational picture dramatically:
1. **Consistency + exchange-time-reversal symmetry alone is NOT enough to pick one law of becoming (`Mirage M1`):** Even inside non-degenerate Yang–Baxter braidings on $V_2$, `183` isomorphism classes (`1,272` labeled laws, `12` non-abelian rivals) survive. Dynamical uniqueness cannot be squeezed out of pairwise exchange symmetry alone.
2. **A global arrow of becoming NEVER comes free from finite bijective braiding (`Mirage M3`):** Every finite bijective braiding has `dag_h = 1` and `glob_exc = 0`. To get an intrinsic directed arrow (`dag_h > 1`), you must EITHER drop bijectivity (`M_3^*_L`, which satisfies YBE yet creates a pure acyclic DAG collapsing to `3` sinks) OR work on an infinite/open growing web (like Pachner `1-3` subdivision or `Q0240`'s unbounded integer transfer!).
3. **Yet timeless laws CAN carry three genuinely remarkable non-trivial phenomena without a clock — each with an exact, honestly priced scope:**
   - **Removing the global clock unlocks spontaneous chiral symmetry breaking** (`R_erode` splitting palindromic `aabbabbaa` into two permanently frozen mirror twins under a 100% mirror-symmetric law, impossible synchronously!).
   - **Topological cohomology (`T_4_coc`) creates a universal spinorial $\mathbb{Z}/2$ phase flip** on 100% of non-constant configurations for all $m \ge 2$ (`12/16, 60/64, 252/256`).
   - **Typed webs price context-safety sharply:** principal-port typing (`Lafont`) buys exact `1`-step commuting diamonds (`Regime 1`), while 2-cell orientable manifold typing (`Pachner 2D`) escapes the tree ceiling cleanly ($\chi = 2, 0$, Gauss–Bonnet `12, 0`) and achieves `Regime 3` Stasheff Pentagon closure on all chord-free embedded pentagons (while simple simplicial graphs still meet ambient chord-blocking on `13/92` `S^2` and `4/61` `T^2` pairs unless multi-edges / $\Delta$-complexes are allowed).

---

## 5. Complete Custody & Verification Ledger (`QHC-3`)

| File | Role | Exact SHA-256 | Verification Status |
|---|---|---|---|
| [QHC3_PROTOCOL.md](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc3_being_vs_becoming/QHC3_PROTOCOL.md) | Frozen protocol (Rule U1 parameter lock) | `90b75ff6a9cbb64efa0fed9120a467128fae5ad8468726beb89d56f151871e56` | Updated 1-to-1 with code |
| [probe1_symmetry_and_rivals.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc3_being_vs_becoming/probe1_symmetry_and_rivals.py) | Probe 1 raw census (`probe1_raw.json`) | `7311d96580201f26ad28eb8b5ed78a914786372df2c5c1b2589cea0c019bb01e` | Exit `0`, `0` stderr, `0` asserts, `0` JSON floats, `OEIS A290887` exact |
| [probe2_multiway_braids.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc3_being_vs_becoming/probe2_multiway_braids.py) | Probe 2 raw census (`probe2_raw.json`) | `5262eb284bb09c1d4a3ca85656c6ea695694414311651d8e793806c3891de19b` | `0` asserts, `0` JSON floats |
| [probe3_loops_pachner_lafont.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc3_being_vs_becoming/probe3_loops_pachner_lafont.py) | Probe 3 raw census (`probe3_raw.json`) | `7f109bb67ae327ece9da9a5128d46720cd17a3d7172d8acd49eb491ab9519704` | `0` asserts, `0` capped events, chord-blocking reported |
| [phase2_qhc3_producer.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc3_being_vs_becoming/phase2_qhc3_producer.py) | Exact Phase-2 producer (deterministic) | `e63586e15fd9bd1595756d093e1367e7150a61dce133f8d6ed08ce6b536f3f2f` | Identical `-B`/`-I -B`, `0` stderr, `0` AST violations |
| [phase2_qhc3_control.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc3_being_vs_becoming/phase2_qhc3_control.py) | 3-fault active negative control | `3e465d788cc76978eeb3640f017c5f54a0a96542756b71d45484aaf7507b03ee` | Exit `1` (`-B` & `-I -B`), `0` stderr, `3/3` faults |
| [phase2_qhc3_countercheck.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc3_being_vs_becoming/phase2_qhc3_countercheck.py) | Disjoint zero-trust countercheck | `09cd69da9462358f3989f4563736be12946069717040671b659796910c5c599a` | `P1_diffs=0 P2_diffs=0 P3_diffs=0 -> PASS` (full coverage) |
| [phase2_qhc3_out.json](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc3_being_vs_becoming/phase2_qhc3_out.json) | Sealed Phase-2 exact JSON output | `57b39c14ea2aecdac4422e8147e7f70f25ca2e32af4a12163df3e626a818d27a` | `0` JSON floats |
| [phase2_qhc3_run.txt](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc3_being_vs_becoming/phase2_qhc3_run.txt) | Sealed Phase-2 decisive summary lines | `8541e1f8d5678e4b8901024d735ae39717f2bc69860fa801f4820609ee48b584` | **`VERDICT: PASS (0 DEFECTS)`** (Round-3 `v2.0`) |
