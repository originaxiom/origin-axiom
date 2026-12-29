# Unfrozen joint-constraint audit of the thirteen lines (P-977; B2128–B2130 seams)

*agy, 2026-12-29. Of its own, on P-977 and the coupled seams of B2128, B2129, and B2130 (`origin/main 9e8a0d849`). Not a claim card. Data-free. 0 of 19.*

> **Summary in one paragraph.** Sweeping the full unfrozen space `(N = 1..9, even D = 2..16, k = 0..N, even_half vs. self_opposite, algebras su(N) / u(N)_0 / u(N)_sym / so(2N), signatures Cl(t, D - t + 3) for t = 0..3)` exposes four exact seams of the same kind as the `D = 4` / line 12 slip (`S313a`) and the `P-981` false negative (`row 2568`). **(1) Line 11 vs. M84 split:** `even_half` and `all_products_self_opposite` agree at `(5, 4)` only while `(N, D)` is held fixed; once `(N, D)` is unfrozen, `even_half` puts `(5, 4)` first while `self_opposite` puts `(4, 2)` first and lets `N = 4` (`c > 9/8`) and `N = 6` (`13/32 < c < 11/16`) beat `N = 5` in `P-981`'s head-cost comparison — whereas `even_half` keeps `N = 5` uniquely cheapest for every `c > 1/2` (tied with `N = 7` at `f_{1/2}(5) = f_{1/2}(7) = -16`) even when **both** `D` and `k` are unfrozen. **(2) Unfreezing `k` under `self_opposite`:** across all `432` cases (`264` action-incompatible, `8` compatible at `N = 1`, `160` compatible at `N >= 2` with `0` rule mismatches), compatible `N >= 2` cases have vanishing power sums iff `k > D/2 + 1` (and sound worlds satisfy `k > D/2 + 1` across all `432` cases since `N = 1` has `0` charged states), admitting `(N = 5, D = 2, k = 4)` (breaking `D = 4` uniqueness without line 12 just as for `even_half`) and new `D = 4` even-`N` solutions `(N = 8, D = 4, k in {5, 7})` (`127` net charged states). For `even_half` with unfrozen `k`, exactly one even-`N` case up to `N = 8` survives once `D = 2 mod 4` conjugate pairing `{q, -q}` is accounted for: `(N = 8, D = 2, k = 4)` (`126` net charged states). **(3) Unfreezing signature `t`:** algebraic bilinear signs `(y_D, t_bilin)` are `t`-invariant, but the actual antilinear reality operator `B` (`eps_B = B B^*`, `B T^* B^{-1} = t_real T`) depends strictly on `(D + 3 - 2t) mod 8`, flipping `t_real` at `D = 4` from `-1` (`t = 1`) to `+1` (`t = 0, 2`) and making the `t = 0, 1, 2` real-field tables pairwise unequal. **(4) Rule 5 threshold sensitivity:** evaluated on a canonical `17`-clause predicate table, Level 0 (paired opposite-hand worlds count as non-empty) gives `16` vs. `10`, Level 1 (`B2128` pairwise cancellation) gives `13` vs. `10`, Level 2 (Level 1 plus orientation sensitivity excluding multiplicity `1` and `2`) keeps `13` vs. `10` while trimming line 10's option domain to `>= 3`, and Level 1 + `B2130` gives `11` vs. plain theory refused.

---

## 0. Pre-registration and evidence tags

- **Expectations committed first:** `relays/agy_2026-12-29_joint_audit_13/EXPECTATIONS_JOINT_13.md` (SHA-256 `6011c555857da797b906a4ec308264e42fd723581e534eed63269d0aa73dab2e`), committed together with the companion M84 expectations file in commit `ff4ad542c` before any program existed.
- **Programs and outputs:** `joint_unfrozen_grid.py` -> `joint_unfrozen_grid.json` (`computed once`; `reproduced`, byte-identical across consecutive runs, `0` bytes stderr); `joint_unfrozen_countercheck.py` -> `joint_unfrozen_countercheck.json` (`recomputed independently` via exact rational Taylor-series generating functions, an alternate dense Kronecker-product Clifford basis for `D <= 10` with independent Mezzadri Haar basis-scrambling `<= 7.47e-15`, pure algebraic mod-8 periodicity, direct root-product Weyl sums for `N = 3, 5`, and programmatic Schur dual-irrep exterior pairing for `N = 7`; zero shared imports, `0` discrepancies, `0` bytes stderr; `tested against planted errors, with the count`: `66` of `66` — `63` JSON mutations and `3` injected pipeline faults).
- **One rough hand guess in `J7` corrected:** `EXPECTATIONS_JOINT_13.md` row `J7` wrote `[1, 1, 5, 11]` as a rough hand guess alongside *"or exact machine count"* for `su(5)` zero-weight singlets (`r = 1..4`); the exact machine count is **`[1, 1, 4, 21]`**, matching `B2129/each_line.py` verbatim. Every structural expectation `J1`–`J8` holds with `0` exceptions.

---

## 1. Grid 1 — Unfreezing `(N, D, k, matter rule, algebra)` (`J1`–`J5`, `J8`)

### 1.1 Two-tier census of `even_half` vs. `all_products_self_opposite` under `su(N)` (`N = 1..9`, even `D = 2..16`, `k = 0..N`)

Total algebraic cases scanned for each reading: `sum_{N=1}^9 (N + 1) * 8 = 432`.

| reading (`su(N)`) | sound `(N, D, k)` cases | failed cases by exact reason | line-12 (`k in {0, N}`) `(N, D)` pairs | first by `N` / by `D` | `N = 5` unfrozen `(D, k)` |
|---|---|---|---|---|---|
| **`even_half`** (line 11a) | `41` (`40` odd `N`, `1` even `N`) | `bad_sums: 267`, `no_charged_remainder: 108`, `empty_and_bad_sums: 16` | `(5,4), (7,4), (7,8), (9,4), (9,8), (9,12)` | **`(5, 4)` / `(5, 4)`** | `(2, 1), (2, 4), (4, 0), (4, 5)` |
| **`self_opposite`** (line 11b / M84) | `28` | `no_compatible_action: 264`, `bad_sums: 132`, `no_charged_remainder: 4`, `empty_and_bad_sums: 4` | `(4,2), (5,4), (6,6), (7,4), (7,8), (8,2), (8,10), (9,4), (9,8), (9,12)` | **`(4, 2)` / `(4, 2)`** | **`(2, 4)`**, `(4, 5)` |

Three exact findings from Grid 1:

1. **Exact unfrozen rule for `self_opposite` (`432` cases scanned: `264` incompatible, `8` compatible at `N = 1`, `160` compatible at `N >= 2` with `0` mismatches).** Because `|S intersect K| + |S^c intersect K| = k` for every subset `S`, the turn multiplies the complement pairing by `(-1)^k`. Hence a compatible self-opposite action exists iff `t_D (-1)^k = +1` (and `-y_D middle(N) = +1` for even `N`), and its generating function `prod_{i<k}(e^{-x_i} - e^{x_i}) prod_{i>=k}(e^{-x_i} + e^{x_i})` begins at homogeneous degree `k`. For **`N >= 2`** (where `su(N)` is non-trivial; at `N = 1`, `D in {4, 8, 12, 16}`, `k = 1`, `su(1)` is trivial and has `0` charged states), all required power sums vanish iff **`k > D/2 + 1`** (`k >= D/2 + 3`), and sound worlds (`charged > 0` and sums vanish) obey `k > D/2 + 1` across all `432` cases. Consequences:
   - At `N = 5`, dropping line 12 admits **`(5, 2, k = 4)`** (`15` net charged states) alongside `(5, 4, k = 5)`: line 12 is needed to pin `D = 4` from `N = 5` under **both** readings of line 11.
   - At `N = 8`, dropping line 12 opens new `D = 4` solutions **`(8, 4, k = 5)`** and **`(8, 4, k = 7)`** (`127` net charged states each), which `B2116` could not see while `k` was frozen at `{0, 8}` (`k` even).
2. **Even `N` under `even_half` with unfrozen `k`.** The web seat's rule for odd `N in {3, 5, 7, 9}` holds with `0` mismatches across all `224` cases (`B2128`, `two_dimensions.py`). Extending to **even** `N in {2, 4, 6, 8}` exposes the exact `D = 2 mod 4` cancellation rule: because conjugation preserves hand in `D = 2 mod 4` (`(q, +) <-> (-q, +)`), states `(q, +)` and `(-q, -)` cancel pairwise. For even `N` and **odd** `k`, every subset `S` and its complement `S^c` have even cardinality and opposite hand (`h(S^c) = -h(S)`), so `N = 4` (`k = 1, 3`), `N = 6` (`k = 1, 3, 5`), and `N = 8` (`k = 1, 3, 5, 7`) all leave **`0`** net charged remainder (`no_charged_remainder: 108`). For even `N` and **even** `k`, `S` and `S^c` share the same hand: in `4 | D`, odd power sums vanish identically even at `k = 0` while every pair `(q, -q)` of the same hand cancels (`0` net charged remainder); in **`D = 2 mod 4`**, opposite charges of the same hand do not cancel, and the even power sums vanish iff both `k > D/2 + 1` and `N - k > D/2 + 1` — giving **exactly one** even-`N` survivor up to `N = 8`: **`(N = 8, D = 2, k = 4)`** (`126` net charged states).
3. **Unfreezing the algebra (`su(N)`, `u(N)_0`, `u(N)_sym`, `so(2N)`).**
   - In `D = 4` with `even_half` and `k in {0, N}`, `su(N)`, `u(N)_sym`, and `so(2N)` all give the exact same sound set `N in {5, 7, 9}` (up to `N = 9`), while `u(N)_0` (`q_0(S) = |S|`, empty product neutral) gives **`[]`** (`p = 1` sum `40` and `p = 3` sum `400` at `N = 5`).
   - At `N = 5` with unfrozen `(D, k)` (`D = 2..10`, `k = 0..5`), `u(5)_0` still has **`[]`** (zero survivors even at `D = 2`, because multiplying by `e^{sum x/2}` mixes the odd degree-1 term into a non-zero degree-2 sum), whereas `su(5)`, `u(5)_sym`, and `so(10)` all survive at `(2, 1), (2, 4), (4, 0), (4, 5)` (`15` charged states for `su(5)`, `16` for `u(5)_sym` and `so(10)`).
   - Allowing independent multiplet signs `[1, s_2, s_4]` on `even_half` at `N = 5` under `su(5)` yields `2` solutions at `D = 2` (`(k=1, [1,1,1])`, `(k=4, [1,1,1])`), `4` solutions at `D = 4` (`k in {0, 5}`, `[1, 1, 1]` and `[1, -1, -1]`, confirming `sm3` row `2566` that the empty product's sign is unconstrained by the sums), and `0` solutions at `D = 6`.

---

## 2. Grid 2 — Unfreezing the signature `Cl(t, D - t + 3)` (`J6`)

Explicit Clifford matrices for `Cl(t, D - t + 3)` (`t` negative squares, `D - t + 3` positive squares, `D = 2..16` even, `t = 0..min(3, D)`; `31` cases, `0` discrepancies against both algebraic mod-8 periodicity and an alternate dense Kronecker basis for `D <= 10`, with Mezzadri Haar basis-scrambling error `<= 7.40e-15` in the producer and `<= 7.47e-15` in the countercheck across `9` checks) prove a sharp split between complexified bilinear pairings and genuine real structures:

- **Complex bilinear signs (`C Gamma_a` symmetry `y_D` and `T`-action `t_bilin`) are strictly invariant under `t`** (`y_D_invariant_across_t = true`, `t_bilin_invariant_across_t = true`), which is why Euclidean `which_numbers.py` (`B2116`) was blind to signature.
- **Antilinear reality signs (`B B^* = eps_B I` and `B T^* B^{-1} = t_real T`) depend strictly on `delta = (D + 3 - 2t) mod 8`:** `eps_B = +1` iff `delta in {1, 7}` and `t_real = -1` iff `delta in {1, 5}` (`0` mismatches across all `31` rows). The history's own spin `Cl(0, 3)` has `eps_own = -1`.

At `D = 4` (seven total directions, `y_4 = -1`, `t_bilin = -1`):

| negative squares `t` | `(s - t) mod 8` | `eps_B` | `eps_B * eps_own` | `t_real` (`B T^* B^{-1}`) | unified spin real `N` (`D+3+2N`) | unified + own spin real `N` | separate even `N` with `R^2 = +1` |
|---|---|---|---|---|---|---|---|
| `0` (Euclidean) | `7` | `+1` | `-1` | **`+1`** | `1, 4, 5, 8, 9` | `2, 3, 6, 7` | `2, 6` |
| **`1` (held fixed)** | **`5`** | **`-1`** | **`+1`** | **`-1`** | **`1, 2, 5, 6, 9`** | **`3, 4, 7, 8`** | **`4, 8`** |
| `2` (two times) | `3` | `-1` | `+1` | **`+1`** | `2, 3, 6, 7` | `1, 4, 5, 8, 9` | `4, 8` |
| `3` (three times) | `1` | `+1` | `-1` | `-1` | `3, 4, 7, 8` | `1, 2, 5, 6, 9` | `2, 6` |

Across `D = 2..16`, the real-field survival tables for `t = 0`, `t = 1`, and `t = 2` are **pairwise unequal** (`t0 != t1`, `t1 != t2`, `t0 != t2`). In particular, at `D = 4`, shifting from `t = 1` to `t = 0` or `t = 2` flips `t_real` from `-1` to `+1`, changing whether the spatial turn `T` commutes or anticommutes with the reality operator `B o K`. Holding `t = 1` fixed inside line 1 is therefore load-bearing for every real-spin argument (`B2097`).

---

## 3. Grid 3 — Singlets, unfrozen `P-981` head-cost, and Rule 5 sensitivity (`J7`, `J8`)

### 3.1 Exact `r`-state zero-weight singlets (`even_half`, `r = 1..4`)

| `N` | `su(N)` (`r = 1..4`) | `u(N)_sym` (`r = 1..4`) | `so(2N)` (`r = 1..4`) |
|---|---|---|---|
| `3` | `[1, 1, 2, 5]` | `[0, 0, 0, 4]` | `[0, 0, 0, 1]` |
| **`5`** | **`[1, 1, 4, 21]`** | **`[0, 0, 0, 20]`** | **`[0, 0, 0, 2]`** |
| `7` (`r = 1, 2`) | `[1, 1]` | `[0, 0]` | `[0, 0]` |

Under `su(5)`, the neutral empty product creates 1-, 2-, and 3-state singlets (`1, 1, 4`); under `u(5)_sym`, charging the empty product `-5` kills `r = 1, 2, 3` (`0, 0, 0`) while leaving `20` four-state singlets, of which `2` are `so(10)`-invariant (matching `B2129`, section 2).

### 3.2 Unfrozen `P-981` head-cost comparison `f_c(N) = c * 2^{N-1} - (N^2 - 1)` (`N = 2..9`)

Exact pairwise crossovers stored in `joint_unfrozen_grid.json`: `N = 6` vs. `N = 7` at **`13/32`**; `N = 5` vs. `N = 7` at **`1/2`** (exact tie `f_{1/2}(5) = f_{1/2}(7) = -16`, broken to smaller `N` in the table below); `N = 5` vs. `N = 6` at **`11/16`**; `N = 4` vs. `N = 5` at **`9/8`**.

| head weight `c` | all `N in {2..9}` | `even_half`, `D = 4` (`{5, 7, 9}`) | **`even_half`, unfrozen `D, k` (`{5, 7, 8, 9}`)** | **`self_opposite`, any `D` (`{4, 5, 6, 7, 8, 9}`)** |
|---|---|---|---|---|
| `1/4` | `7` | `7` | `7` | `7` |
| `1/2` | `6` | `5` *(tie with `7` at `-16`)* | `5` *(tie with `7` at `-16`)* | `6` |
| `51/100` | `6` | **`5`** | **`5`** | `6` |
| `7/8` | `5` | **`5`** | **`5`** | **`5`** |
| `1` | `5` | **`5`** | **`5`** | **`5`** |
| `3/2` | `4` | **`5`** | **`5`** | **`4`** |
| `3` | `2` | **`5`** | **`5`** | **`4`** |
| `5` | `2` | **`5`** | **`5`** | **`4`** |

**Sharp contrast:** Under `even_half`, `N = 5` stays strictly cheapest for every **`c > 1/2`** (and ties `N = 7` at `c = 1/2`) **even when both `D` and `k` are unfrozen** (because `N = 4` and `N = 6` never survive `even_half` at any `D, k`, and `N = 8` only enters at `(8, 2, 4)` above `5`). Under `self_opposite`, by contrast, `(4, 2)` and `(6, 6)` are sound worlds, so `N = 5` is strictly cheapest only on **`11/16 < c < 9/8`**, losing to `N = 4` for `c > 9/8` and to `N = 6` on the entire interval **`13/32 < c < 11/16`**.

### 3.3 Rule 5 threshold sensitivity on the canonical 17-clause ledger (`B2128`, section 3)

Computed directly from per-clause boolean predicates (`in_ours`, `in_plain`, `collapses_under_pairwise_L1`, `absorbed_by_B2130_alike`, `reduced_domain_under_L2_orient`):

| formal meaning of "not nothing" in Rule 5 | history count | plain-theory count | what shifts |
|---|---|---|---|
| **Level 0** (power sums vanish; paired opposite-hand worlds count as non-empty) | **`16`** | `10` | lines 6, 8a, 9, and the hand of line 4 do **not** collapse into "not nothing" (`0` collapsed) |
| **Level 1** (`B2128`: net charged remainder after pairwise cancellation) | **`13`** | `10` | lines 6, 8a, 9, and the hand of line 4 collapse (`4 -> 1`, subject to 4-state singlets, § 3.1) |
| **Level 2** (Level 1 + orientation sensitivity / non-real phase invariant needing multiplicity `>= 3`) | **`13`** | `10` | same line count, but multiplicity `1` and `2` are excluded from line 10's option list (`>= 3` forced; `3` vs. `4` remains a choice) |
| **Level 1 + `B2130`** (`alike` absorbs lines 3, 8b, and 12 into `1` sentence) | **`11`** | *refused* (`3` plain copies with one force + line 5) | conditional on `B2130`'s open questions (`q_0` vs `q_sym`, why history 3 != further `D`, why `su` vs `so`) |

---

## 4. What stands against this note

1. Grid 1 sweeps `N <= 9` and `D <= 16`; the analytic rules (`k > D/2 + 1` for compatible `N >= 2` `self_opposite`, and `u > D/2 + 1` / `D = 2 mod 4` `{q, -q}` pairing for `even_half`) extend by proof from the generating functions to all `N, D`, while multiplet signs were enumerated exhaustively at `N = 5`.
2. In Grid 3, the Rule 5 table tabulates conditional counts under explicitly stated predicates; it does not decide which threshold (Level 0, 1, or 2) or which principle (`B2130`) is right, nor does it evaluate dynamics for `4`-state singlets (`P-983`, with `agy-exp`).
3. No claim is made about nature or any of the 19 numbers.
