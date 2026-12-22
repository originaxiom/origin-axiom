# `QHC-8` Plain-English Listening Synthesis: Complex State-Sum Interference (`Chasm A`) & Finite-Temperature 3D Metropolis–Hastings Annealing (`Chasm B`)

> [!IMPORTANT]
> **Audit & Isolation Status (Upgraded `v2.0` Gate — Rules U1–U5):**
> - All computations ran strictly inside Notebook Room [scratch/qhc8_complex_interference_and_3d_annealing/](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc8_complex_interference_and_3d_annealing/) with **zero** touches to `/Users/dri/.gemini/antigravity/scratch/origin-axiom-agy-cusp-2026-11-20` and complete quarantine from `m004` / Standard Model scaffolding (`0 of 19`).
> - Verified locally by `phase2_qhc8_producer.py` (`-B` and `-I -B` byte-identical, `0` stderr, `0` AST `float`/`complex`/`lambda`/`Div`/`BoolOp`-bool violations, `0` JSON floats, `0` unused arguments strictly including `self` across all `5` scripts), a 3-fault active negative control (`phase2_qhc8_control.py`, exit `1` under `-B` & `-I -B`, `0` stderr), and a genuinely disjoint-algorithm countercheck (`phase2_qhc8_countercheck.py`, **`T1_diffs=0(365 leaves) T2_diffs=0(359 leaves) top_diff=0 -> PASS`**, verifying **100% (`724 / 724`)** of every key and leaf in `phase2_qhc8_out.json` with coprime-permuted branching + $S^2$-link verification, slant-product 3-cocycle derivation of twisted doubles, and forward-factorial exact-integer Hastings acceptance!).
> - **Hostile-Referee Audit Status:** **`VERDICT: PASS (0 DEFECTS)`** (Round 2 by upgraded `v2.0` `hostile-referee-v2` [77ace24c](conversation://77ace24c-bd28-456b-a936-e1b380041db3), verifying `8/8` SHA-256 hashes, `-B`/`-I -B` reproducibility, `164,543` instrumented detailed-balance MH evaluations with `0` ratio/`dE`/100-digit-`Decimal` flips, `724/724` [`100%`] truly disjoint countercheck + `12/12` mutation kills, `3/3` operator-computed control faults, `0` AST/JSON-float/Guardrail-9/unused-arg violations, Rule U1 1-to-1 protocol-vs-code fidelity, and Rule U2 prose/table counterexamples; `origin-axiom` git repo untouched).

---

## 1. What We Tested & Parameter Pricing

`QHC-8` tested two bounded, falsifiable walls from our Evidence-Gate Ledger:
1. **`Probe 1` (`Chasm A`, zero parameters):** Coherent complex state sums over ALL flat $G$-connections across all `14` non-trivial groups (`2 <= |G| <= 8` + `A_4`) on 2D `T^2` and 3D `T^3`, `RP^3`, and `L(3, 1)` within $H^k(G, \mathbb{F}_2)$ and $H^3(G, \mathbb{F}_3)$ (computed as exact global minima over the entire reduced cohomology evaluation subspace and cross-checked directly on triangulated `RP^3` and `L(3, 1)`), plus exact cyclotomic unitary modular $(S, T)$ matrices and Verlinde fusion integers across `7` modular tensor categories.
2. **`Probe 2` (`Chasm B`, explicitly priced `+1` continuous control parameter $\beta$ + optional volume band `|T - T_0| <= 200`):** Exact detailed-balance Metropolis–Hastings 3D Pachner annealing (`2-3`, `3-2`, `4-4`, `20,000` proposals per run including exact Hastings proposal ratios $F/E_3'$, $E_3/(F-2)$, $E_4/E_4'$ and exact 60-term rational Taylor thresholds) across the frozen whole-family ladder $\beta \in \{0.0, 0.2, 0.5, 1.0, 2.0, \infty\}$ plus a 5-stage simulated-annealing quench (`0.2 -> 0.5 -> 1.0 -> 2.0 -> inf`, volume-banded through all 5 stages) starting from `QHC-7`'s frustrated `S^3` and `T^3` minima (`16` runs total).

---

## 2. Where Mathematics Said "NO" First (Honest Obstructions & Mirage Kills)

### Obstruction 1 — Even Under Exact Detailed-Balance Metropolis–Hastings, `0 / 16` Runs Cross `d_s = 2.8` (`Mirage M2`)
- Under true detailed-balance Metropolis–Hastings (including the exact `~46:1` Hastings ratio $F / E_3'$ caught by our Round-1 hostile audit!), hot unconstrained runs **expand volume** (`T: 2,616 -> 4,778` at $\beta = 0.0$, `3,599` at $\beta = 0.2$, `2,777` at $\beta = 0.5$) rather than collapsing, and **`3 / 16` runs DO cross `d_s = 2.6`** (`S3_Unconst_b0.2: 2.6915`, `S3_Unconst_b0.5: 2.6282`, and `T3_SimAnneal_Quench: 2.6062`)!
- Meanwhile, cold annealing ($\beta = 1.0, 2.0$) genuinely unjams `QHC-7`'s greedy minimum and **lowers curvature energy below greedy** (`E5: 2,505 -> 2,330` [`0.743/e`] at `S3_Unconst_b1.0`, `2,400` at `S3_Unconst_b2.0`, `2,415` at `S3_Band200_b1.0`, and `2,344` [`0.750/e`] at `S3_Band200_b2.0`), while staying strictly below `2.6` (`d_s = 2.4445–2.5279`).
- **The honest remaining wall (`Mirage M2`):** Across ALL `16` runs — every $\beta \in \{0.0, 0.2, 0.5, 1.0, 2.0, \infty\}$, both volume modes, and both topologies (`S^3` and `T^3`) — **`0 / 16` runs cross `d_s = 2.8`** (peaking at `2.6915`, still well short of `Flat_T3_Control`'s `3.0377`)! Paying `+1` continuous temperature parameter improves `d_s` by `~+0.17–0.22` over greedy `QHC-7` (`2.47 -> 2.69` hot unconstrained; `2.52 -> 2.61` `T^3` quench) yet still does not produce a flat 3D `d_s = 3.0` phase at fixed `V = 505/527`.

### Obstruction 2 — Complex Interference & Unitary $(S, T)$ Matrices Remain Strictly Topological (`Mirage M1`)
- Probe 1 produces genuine destructive phase cancellation, negative and strictly non-real complex 3D state-sum amplitudes, and exact unitary modular $(S, T)$ matrices with integer Verlinde fusion — **yet these live strictly inside topological quantum field theory (TQFT, $H = 0$, finite-dimensional ground-state spaces, no propagating local continuum dynamics, and no derivation of the Born rule)**.

---

## 3. Where Mathematics Said a Sharp, Unforced "YES" (`EARNED SILENCE`)

### Discovery 1 (Probe 1A — Exact Destructive Interference, Negative Real Amplitudes, & Strictly Non-Real Complex 3D State Sums)

| Group | `|G|` | 2D `T^2 (F_2)` `Z^0 -> min Z^w` | 3D `T^3 (F_2)` `Z^0 -> min Z^w` | 3D `RP^3 (F_2)` `|G|Z^0 -> min |G|Z^w` | 3D `L(3,1) (F_3)` `|G|Z^0 -> min |G|Z^w` (`Z[\zeta_3]`) | `| |G|Z |^2` |
|---|---:|---|---|---|---|---:|
| `Z_2` | `2` | `2 -> 2` | `4 -> 4` | `2 -> 0` (**total cancel**) | `[1, 0] -> [1, 0]` | `1` |
| `Z_3` | `3` | `3 -> 3` | `9 -> 9` | `1 -> 1` | `[3, 0] -> [1, 2]` (**$= i\sqrt{3}$**) | `3` |
| `V_4` | `4` | `4 -> 1` | `16 -> 16` | `4 -> -2` (**negative!**) | `[1, 0] -> [1, 0]` | `1` |
| `Z_6` | `6` | `6 -> 6` | `36 -> 36` | `2 -> 0` (**total cancel**) | `[3, 0] -> [-1, -2]` (**$= -i\sqrt{3}$**) | `3` |
| `S_3` | `6` | `3 -> 3` | `8 -> 8` | `4 -> -2` (**negative!**) | `[3, 0] -> [1, 2]` (**$= i\sqrt{3}$**) | `3` |
| `C4xC2` | `8` | `8 -> 2` | `64 -> 64` | `4 -> 0` (**total cancel**) | `[1, 0] -> [1, 0]` | `1` |
| `C2^3` | `8` | `8 -> 2` | **`64 -> 22`** | **`8 -> -6`** (**negative!**) | `[1, 0] -> [1, 0]` | `1` |
| `D_4` | `8` | `5 -> 2` | `22 -> 22` | **`6 -> -2`** (**negative!**) | `[1, 0] -> [1, 0]` | `1` |
| `Q_8` | `8` | `5 -> 5` | `22 -> 22` | `2 -> 2` | `[1, 0] -> [1, 0]` | `1` |
| `A_4` | `12` | **`4 -> 3`** | `14 -> 14` | **`4 -> -2`** (**negative!**) | **`[9, 0] -> [1, 8]` ($= -3 + 4i\sqrt{3}$)** | **`57`** |

*(Trivial-phase rows omitted for brevity: `Z_4, Z_5, Z_7, Z_8` have no destructive cancellation on any of the four manifolds **within $H^k(G, \mathbb{F}_2)$ and $H^3(G, \mathbb{F}_3)$**; in full $H^3(G, U(1))$, `Z_4` and `Z_8` do achieve total cancellation on `RP^3` via higher-order cocycles outside $\mathbb{F}_2$.)*

- **Direct Triangulated 3D Cross-Checks:** Summing EVERY flat connection directly via the tetrahedron 3-cocycle sum on explicit closed orientable triangulations (verified with $S^2$ vertex links and invariant under coprime vertex-relabeling branching structures!) matches the algebraic state sum **`7 / 7`** on `RP^3` (`V = 40, T = 192`) and **`4 / 4`** on `L(3, 1)` (`V = 56, T = 288`).
- **Full-Cohomology Discovery (Caught by Disjoint Countercheck!):** Evaluating all $2^{\text{rank}}$ combinations in $H^3(G, \mathbb{F}_2)$ reveals **5 groups** with strictly negative `RP^3` state sums (`V_4, S_3, D_4, A_4: -2`, `C2^3: -6`, impossible in any classical positive probability sum) and **3 groups** with total `100%` cancellation (`Z_2, Z_6, C4xC2: 0`), while all **`4`** order-3-bearing groups (`Z_3, Z_6, S_3, A_4`) yield **strictly non-real complex amplitudes** on `L(3, 1)`.

### Discovery 2 (Probe 1B — Exact Cyclotomic Unitary Modular $(S, T)$ Matrices, Verlinde Fusion, & $\mathcal{D}^{\omega_3}(\mathbb{Z}_2^3)$ vs. $\mathcal{D}(D_4)$)

| Modular Tensor Category | Exact Ring | Sectors `N` | Non-Abelian Sectors (`d_a > 1`) | Exact Errors `(T, S, (ST)^3=S^2, S^4=I, Verlinde)` | Non-Zero `N_{ab}^c` | Notable Exact Feature |
|---|---|---:|---:|---|---:|---|
| `D(Z_2)` untwisted | $\mathbb{Z}[i]$ | `4` | `0` | **`(0, 0, 0, 0, 0)`** | `16` | `T = diag(1, 1, 1, -1)` |
| `D^w(Z_2)` Double Semion | $\mathbb{Z}[i]$ | `4` | `0` | **`(0, 0, 0, 0, 0)`** | `16` | `2` strictly complex spins (`+i, -i`) |
| `D(Z_3)` untwisted | $\mathbb{Z}[\zeta_9]$ | `9` | `0` | **`(0, 0, 0, 0, 0)`** | `81` | `0` order-9 spins |
| `D^w(Z_3)` (`H^3(Z_3, F_3)`) | $\mathbb{Z}[\zeta_9]$ | `9` | `0` | **`(0, 0, 0, 0, 0)`** | `81` | `6` genuine 9th-root spins |
| `D(S_3)` untwisted | $\mathbb{Z}[\zeta_3]$ | `8` | **`6`** | **`(0, 0, 0, 0, 0)`** | `116` | Non-abelian `d_a in {1, 2, 3}` |
| **`D^{w3}(C2^3)` (Type-III)** | $\mathbb{Z}[i]$ | **`22`** | **`14`** | **`(0, 0, 0, 0, 0)`** | **`736`** | `T: {+1:14, -1:6, +i:1, -i:1}` |
| **`D(D_4)` untwisted** | $\mathbb{Z}[i]$ | **`22`** | **`14`** | **`(0, 0, 0, 0, 0)`** | **`736`** | Exact match to `D^{w3}(C2^3)`! |

### Full Exact Detailed-Balance Phase Diagram (Probe 2 — Finite-Temperature 3D Metropolis–Hastings, `16` Runs)

| 3D Metropolis–Hastings Run (`chi = 0, bad = 0` all `16`) | $\beta$ | `V` | `T` | `edeg` | `E_curv(5)` (`E5/E`) | Uphill Acc | `d_s(4->8, 8->16, 16->32)` | Phase-2 Exact Int Gate |
|---|---|---:|---:|---|---:|---:|---|---|
| `Init_S3_Greedy` (`QHC-7`) | `inf` | `505` | `2,616` | `[3, 8]` | `2,505` (`0.803`) | `0` | `(2.3097, 2.5381, 2.4690)` | `ds <= 2.6` |
| `Init_T3_Greedy` (`QHC-7`) | `inf` | `527` | `2,870` | `[3, 8]` | `3,043` (`0.896`) | `0` | `(2.2768, 2.5196, 2.5234)` | `ds <= 2.6` |
| `S3_Unconst_b0.0` | `0.0` | `505` | **`4,778`** | `[3, 19]` | `31,381` (`5.940`) | `4,077` | `(2.0833, 2.3165, 2.5507)` | `ds <= 2.6` |
| **`S3_Unconst_b0.2`** | `0.2` | `505` | **`3,599`** | `[3, 11]` | `8,946` (`2.180`) | `4,021` | **`(2.2143, 2.5248, 2.6915)`** | **`ds in (2.6, 2.8]`** |
| **`S3_Unconst_b0.5`** | `0.5` | `505` | `2,777` | `[3, 9]` | `3,220` (`0.981`) | `1,644` | **`(2.2955, 2.5849, 2.6282)`** | **`ds in (2.6, 2.8]`** |
| `S3_Unconst_b1.0` | `1.0` | `505` | `2,629` | `[3, 8]` | **`2,330` (`0.743`)** | `351` | `(2.3349, 2.6004, 2.5279)` | `ds <= 2.6` |
| `S3_Unconst_b2.0` | `2.0` | `505` | `2,621` | `[3, 8]` | **`2,400` (`0.768`)** | `89` | `(2.2925, 2.5278, 2.4768)` | `ds <= 2.6` |
| `S3_Unconst_binf` | `inf` | `505` | `2,616` | `[3, 8]` | `2,505` (`0.803`) | `0` | `(2.3097, 2.5381, 2.4690)` | `ds <= 2.6` |
| `S3_Band200_b0.0` | `0.0` | `505` | `2,816` | `[3, 16]` | `12,481` (`3.758`) | `2,919` | `(1.9746, 2.0951, 2.2717)` | `ds <= 2.6` |
| `S3_Band200_b0.2` | `0.2` | `505` | `2,815` | `[3, 12]` | `5,288` (`1.593`) | `2,510` | `(2.2397, 2.4852, 2.5249)` | `ds <= 2.6` |
| `S3_Band200_b0.5` | `0.5` | `505` | `2,772` | `[3, 8]` | `3,193` (`0.974`) | `1,660` | `(2.2914, 2.5733, 2.5773)` | `ds <= 2.6` |
| `S3_Band200_b1.0` | `1.0` | `505` | `2,628` | `[3, 8]` | `2,415` (`0.771`) | `327` | `(2.2775, 2.4968, 2.4567)` | `ds <= 2.6` |
| `S3_Band200_b2.0` | `2.0` | `505` | `2,619` | `[3, 8]` | **`2,344` (`0.750`)** | `89` | `(2.3024, 2.5256, 2.4445)` | `ds <= 2.6` |
| `S3_Band200_binf` | `inf` | `505` | `2,616` | `[3, 8]` | `2,505` (`0.803`) | `0` | `(2.3097, 2.5381, 2.4690)` | `ds <= 2.6` |
| `S3_SimAnneal_Quench` | `anneal` | `505` | `2,651` | `[3, 8]` | `2,548` (`0.807`) | `1,357` | `(2.3084, 2.5425, 2.5068)` | `ds <= 2.6` |
| **`T3_SimAnneal_Quench`** | `anneal` | `527` | `2,949` | `[3, 8]` | `3,068` (`0.883`) | `1,389` | **`(2.3003, 2.5834, 2.6062)`** | **`ds in (2.6, 2.8]`** |

---

## 4. Complete Custody & Verification Ledger (`QHC-8`)

| File | Role | Exact SHA-256 | Verification Status |
|---|---|---|---|
| [QHC8_PROTOCOL.md](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc8_complex_interference_and_3d_annealing/QHC8_PROTOCOL.md) | Frozen protocol (Rule U1 parameter lock) | `b03a6fd268d56fdfc25f85404dfe418d76c4d7f91593dd668cdd81f82e0d8605` | Locked 1-to-1 with code |
| [probe1_dw_state_sum_interference.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc8_complex_interference_and_3d_annealing/probe1_dw_state_sum_interference.py) | Probe 1 raw census (`probe1_raw.json`) | `97b7b6c9c4b5f509c64859533797773b0aad1d0a8691ba7ad6beedb0755edaf9` | `0` asserts, `0` JSON floats, `0` unused args |
| [probe2_3d_metropolis_annealing.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc8_complex_interference_and_3d_annealing/probe2_3d_metropolis_annealing.py) | Probe 2 raw census (`probe2_raw.json`) | `cd58ee4d140777ba78f78a5d30b747e76a531005c2b7689d7b5a0b619fbf20b8` | `0` asserts, `16` exact MH runs, `0` thresh bit err |
| [phase2_qhc8_producer.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc8_complex_interference_and_3d_annealing/phase2_qhc8_producer.py) | Exact Phase-2 producer (deterministic) | `179ebef355738079918f487d8c4dd7f96b1e83539da7a84546a1d152e4d67099` | Identical `-B`/`-I -B`, `0` stderr, `0` AST violations |
| [phase2_qhc8_control.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc8_complex_interference_and_3d_annealing/phase2_qhc8_control.py) | 3-fault active negative control | `a61b2ce59f40fedb0af2a8b52b22570a9587a7c11a75a35280bbe0eb07a95bb0` | Exit `1` (`-B` & `-I -B`), `0` stderr, `3/3` faults (`E5=2400`) |
| [phase2_qhc8_countercheck.py](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc8_complex_interference_and_3d_annealing/phase2_qhc8_countercheck.py) | Disjoint zero-trust countercheck (`100%` leaf audit) | `6d8e19064fa5f85940f2e8f1aa7174523399bfaf789d418b42b0b3df2df9be69` | `T1=0(365) T2=0(359) top=0 -> PASS` (`724/724`) |
| [phase2_qhc8_out.json](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc8_complex_interference_and_3d_annealing/phase2_qhc8_out.json) | Sealed Phase-2 exact JSON output | `91a8fe2274f6922cc6b11d4f06b2ae3b7a649533ace572ae26cb0329e16a66c8` | `0` JSON floats (`724` leaves verified) |
| [phase2_qhc8_run.txt](file:///Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc8_complex_interference_and_3d_annealing/phase2_qhc8_run.txt) | Sealed Phase-2 decisive summary lines | `bc2e7f972117d9d018e9b00392726951f850172b62e1f140d2717eb5b627481d` | **`VERDICT: PASS (0 DEFECTS)`** ([77ace24c](conversation://77ace24c-bd28-456b-a936-e1b380041db3)) |
