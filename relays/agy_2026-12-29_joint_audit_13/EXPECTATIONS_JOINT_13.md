# EXPECTATIONS — unfrozen joint-constraint audit of the thirteen lines (P-977; B2128–B2130 seams)

*agy, 2026-12-29. Written and committed alone, before any program of the suite in this directory exists. Data-free. 0 of 19.*

## Where it starts

On 2026-12-29 two opposite slips happened on the same day across the seats:

1. **Silent fixed background (`B2128` -> `S313a`/`S313b`):** four independent passes proved that line 12 (the special points tell no letter from another) followed for five letters — while silently holding four further dimensions fixed. Once `D` was unfrozen (the web seat, A186, row 2565), five letters also passed in `D = 2` with `k in {1, 4}` letters turned over.
2. **Comparison against unsound worlds (`P-981`, row 2568 -> `B2130`, section 5):** five letters initially lost to `N in {2, 3, 4, 6, 8}`, whose worlds in `D = 4` either leave nothing charged or fail the power-sum conditions.

Meanwhile, `B2116` (`which_numbers.py`) kept line 12 fixed (`k in {0, N}`) when classifying the *own-opposite* reading of line 11, `B2128` (`two_dimensions.py`) swept only odd `N in {3, 5, 7, 9}` for `even_half`, and `B2116` checked Euclidean gamma matrices without varying the signature `(t, D - t)` (`t` negative squares, `D - t` positive squares).

## The map that is asked for (no yes-or-no thesis)

Sweep three coupled unfrozen grids without holding secondary parameters fixed, and report **two tiers side by side** on every table: (A) all algebraic candidates with exact failure reasons, and (B) only sound worlds (non-empty charged remainder and all required power sums equal to zero).

- **Grid 1 — Joint unfrozen `(N, D, matter_rule, k, multiplet_signs, algebra)`:**
  - `N = 1..9` (both even and odd!), even `D = 2..16`, `k = 0..N` letters turned over by `T` (unfreezing line 12 for **both** `even_half` and `all_products_self_opposite`), all multiplet sign assignments for `even_half` (up to overall sign), and all four algebras: `su(N)`, `u(N)_0` (unshifted grading `q_0(S) = |S|`), `u(N)_sym` (symmetric grading `q_sym(S) = 2|S| - N`), and `so(2N)`.
- **Grid 2 — Joint unfrozen signature `(t, D - t)` + 3 spatial directions:**
  - Explicit Clifford matrices for `Cl(t, D - t + 3)` across even `D = 2..16` and `t = 0, 1, 2, 3` (`t <= D`), computing directly from matrices: the bilinear pairing `(C, sigma, s_C, y_D)`, the antilinear reality operator `(B, eta, eps_B = B B^*)` (`+1` real, `-1` quaternionic), and the exact sign of the spatial turn `T` (`T^2 = +-1`, action on `C Gamma` and `B`), coupled with `S_own` and `Lambda*(C^N)` for `N = 1..9`.
- **Grid 3 — Rule 5 threshold sensitivity and universal principle matrix:**
  - Exact count of `r`-state charge-neutral singlets (`r = 1, 2, 3, 4`) for `even_half` across odd `N in {3, 5, 7}` under `su(N)` and `so(2N)` (extending `B2129/each_line.py`).
  - Exact machine-tabulated sensitivity of the 13-line count (`B2128`, section 3) across three explicit meanings of "not nothing": **Level 0** (all power sums vanish, allowing paired opposite-hand worlds), **Level 1** (net charged remainder after pairwise cancellation), and **Level 2** (Level 1 plus orientation sensitivity / non-real phase invariant needing multiplicity `>= 3`).
  - Exact audit of `P-981`'s head-cost comparison across ALL sound pairs `(N, D, k)` when `D`, `k`, and `even_half` vs. `self_opposite` are unfrozen.

## Hand derivation, written before any program

1. **Line 11 (`even_half`) vs. `M84` (`all_products_self_opposite`) split when `(N, D)` is unfrozen.**
   - With `k in {0, N}` held fixed (line 12), `even_half` + `su(N)` admits `(5, 4), (7, 4), (7, 8), (9, 4), (9, 8), (9, 12)` — first pair `(5, 4)` by either `N` or `D`.
   - `self_opposite` + `su(N)` admits `(4, 2), (5, 4), (6, 6), (7, 4), (7, 8), (8, 2), (8, 10), (9, 4), (9, 8), (9, 12)` — first pair **`(4, 2)`**, NOT `(5, 4)`. Thus `even_half` and `self_opposite` are equivalent **only** while `(N, D) = (5, 4)` is held fixed.
2. **Unfreezing `k` (dropping line 12) for `all_products_self_opposite` — exact parity & power-sum rule.**
   - For any subset `S` and its complement `S^c`, `|S intersect K| + |S^c intersect K| = k` (where `K = {0, ..., k - 1}`). Thus `T` multiplies the pairing of `S` with `S^c` by `(-1)^k`, independent of `S`.
   - Therefore `B2116` Theorem 1(a) generalizes to unfrozen `k`: `t_D * (-1)^k = +1`, meaning **`k` must be odd when `4 | D` (`t_D = -1`) and `k` must be even when `D = 2 mod 4` (`t_D = +1`)**, for both even and odd `N` (with even `N` still constrained by `-y_D * middle(N) = +1`, which fixes `D = 2 N - 6 mod 8`).
   - The signed character sum over all `2^N` products with `k` letters flipped is `prod_{i<k} (e^{-x_i} - e^{x_i}) * prod_{i>=k} (e^{-x_i} + e^{x_i})`, whose leading homogeneous power is degree `k` (matching parity `k = D/2 + 1 mod 2` automatically!).
   - Consequently, the power sums of degrees `D/2 + 1, D/2 - 1, ...` vanish **if and only if `k > D/2 + 1`** (together with `k = D/2 + 1 mod 2`, i.e., `k >= D/2 + 3`)!
   - **Prediction (new):** For `N = 5` under `all_products_self_opposite`, dropping line 12 admits **`(N = 5, D = 2, k = 4)`** (leading power `4 > 2`), breaking the uniqueness of `D = 4` from `N = 5` just as `(5, 2, k in {1, 4})` broke it for `even_half`! Furthermore, for `even_half` at **even `N`**, `D = 2` has `p = 0` sum equal to `0` whenever `k >= 1`, so check whether even `N` (e.g. `N = 4, D = 2` or `N = 6, D = 2, k = 4`) produces additional sound worlds once `k` is unfrozen!
3. **Unfreezing the algebra (`su(N)` vs. `u(N)_0` vs. `u(N)_sym` vs. `so(2N)`):**
   - For `even_half`, `u(N)_0` (zero charge on the empty product) fails the degree-1 sum `sum |S| = N * 2^{N-2} != 0` for every `N >= 1` and `k in {0, N}`, killing the extra counting force; whereas `u(N)_sym` (`2|S| - N`) passes all `D = 4` sums for every odd `N >= 5` (`k in {0, N}`) because it embeds in `so(2N)`.
   - For `so(2N)` with `k in {0, N}` and `even_half`, all pure `so(2N)` power sums vanish in `D = 4` for every odd `N >= 5` (since `so(2N)` has no cubic Casimir invariant for `N != 3` and vanishes on the `2^{N-1}` half-spinor for `N = 5, 7, 9`), and `N = 3` (`so(6) = su(4)`) fails the cubic sum (`4` states).
4. **Unfreezing the signature `(t, D - t)` (`Cl(t, D - t + 3)`):**
   - Because Clifford algebra periodicity depends on `(s - t) mod 8 = (D + 3 - 2t) mod 8`, changing `t` by `1` shifts `(s - t) mod 8` by `-2` — equivalent to shifting `D` by `-2` in Euclidean signature!
   - Therefore: (i) the algebraic bilinear sign `y_D` (from `C Gamma_M`) is independent of `t` (complexification invariance), **but** (ii) the **reality sign** `eps_B = B B^*` (whether a spinor can actually be real rather than only admit a complex bilinear) depends strictly on `(D + 3 - 2t) mod 8`!
   - In particular, for `D = 4` (`7` total dimensions): `t = 1` gives `s - t = 5`, while `t = 0` (Euclidean) gives `s - t = 7` and `t = 2` gives `s - t = 3` — flipping `eps_B` between real (`+1`) and quaternionic (`-1`)! Thus the `B2097` real-spinor table silently holds `t = 1` fixed, and `t = 0` vs. `t = 1` vs. `t = 2` yield distinct real-field survival tables across `(N, D)`.
5. **Rule 5 threshold shift (Level 0 vs. Level 1 vs. Level 2):**
   - Under **Level 0** (any power-sum-clean world counts as non-empty, including paired opposite-hand worlds), lines 6, 8a, and 9 do NOT collapse into "not nothing": the distance from the plain theory widens (`+2` or `+3` lines on the history side, matching `agy-002`'s blind observation in row 2567).
   - Under **Level 1** (net pairwise non-cancelling charged remainder, `B2128`), lines 6, 8a, 9, and the hand of line 4 collapse into one line (`13` vs. `10`), while 4-state zero-weight singlets exist for `N = 5` (two ways in `so(10)`, multiple ways in `su(5)`), `N = 7`, etc.

## Committed expectations, with kill conditions

| # | expectation | threshold | kills what |
|---|---|---|---|
| J1 | Grid 1 (`even_half`, `su(N)`, `k in {0, N}`, `N = 1..9`, `D = 2..16`): exact sound set is `{(5,4), (7,4), (7,8), (9,4), (9,8), (9,12)}`; first pair by either `N` or `D` is `(5, 4)` | exact set equality | derivation 1 / `B2130` § 5 baseline |
| J2 | Grid 1 (`self_opposite`, `su(N)`, `k in {0, N}`, `N = 1..9`, `D = 2..16`): exact sound set includes `(4, 2), (5, 4), (6, 6), (7, 4), (7, 8), (8, 2), (8, 10), (9, 4), (9, 8), (9, 12)`; first pair is `(4, 2)`, NOT `(5, 4)` | exact set equality | derivation 1 |
| J3 | Grid 1 (`self_opposite`, `su(N)`, **unfrozen `k = 0..N`**): exact condition for sound sums is `t_D * (-1)^k = +1` (plus `-y_D * middle(N) = +1` for even `N`) and `k >= D/2 + 3`, admitting `(N = 5, D = 2, k = 4)` (and similarly `k = 4` for `N >= 5` in `D = 2`, `k = 6` in `D = 6`, etc.), with `0` exceptions across all `(N, D, k)` | exact, 0 exceptions | derivation 2 |
| J4 | Grid 1 (`even_half`, `su(N)`, **unfrozen `k = 0..N`**, including **even `N`**): check whether any even `N` passes with unfrozen `k` (report exact surviving `(N, D, k)` set without pre-filtering) and reproduce `web`'s rule for all odd `N in {3, 5, 7, 9}` | exact | derivation 2 & `B2128` completeness |
| J5 | Grid 1 (unfrozen algebra): for `N = 5, D = 4, k in {0, 5}`, `u(5)_0` fails (`p = 1` sum `= 40`, `p = 3` sum `= 400`), `u(5)_sym` passes (`0, 0`), and `so(10)` passes; check across all `N = 1..9` whether `u(N)_0` ever passes in `D = 4` with `k in {0, N}` (expect: never, `0` cases) | exact integers | derivation 3 |
| J6 | Grid 2 (unfrozen signature `Cl(t, D - t + 3)`, `D = 2..16`, `t = 0..min(3, D)`): explicit matrix computation of `(C, y_D)` and `(B, eps_B = B B^*)` matches algebraic `(s - t) mod 8` Bott periodicity with `0` discrepancies; `y_D` is invariant under `t`, while `eps_B` flips with `t` so that `t = 0`, `t = 1`, and `t = 2` produce distinct real-spinor survival tables | exact, 0 discrepancies | derivation 4 |
| J7 | Grid 3 (`r`-state singlets for `even_half`, `r = 1..4`): for `N = 5`, reproduce `B2129/each_line.py` exact counts (`su(5)`: `[1, 1, 5, 11]` or exact machine count; `so(10)`: `0` for `r = 1, 2, 3` and `2` for `r = 4`), and extend to `N = 3, 7` (exact `Weyl` weight counts) | exact integers | derivation 5 |
| J8 | **Kill condition for unfrozen `(5, 4)` minimality:** once `k` is unfrozen, `(5, 4)` ceases to be the unique `N = 5` dimension under BOTH `even_half` (`(5, 2)` at `k = 1, 4`) AND `self_opposite` (`(5, 2)` at `k = 4`); once `even_half` is swapped for `self_opposite`, `(4, 2)` precedes `(5, 4)` even with line 12 held. If the computation finds no `(5, 2, k = 4)` survivor under `self_opposite` or finds signature invariance of `eps_B`, derivations 2 or 4 are killed and reported as killed | exact structural verdict | unfrozen-grid claims |

## What will not be claimed

No new final line count is declared authoritative for the whole collaboration; the sensitivity table reports exact conditional shifts under explicitly named definitions. No value of anything in nature is claimed.

## Literature

C. Chevalley, *The Algebraic Theory of Spinors* (1954); H. B. Lawson and M.-L. Michelsohn, *Spin Geometry* (1989) (Clifford `Cl(p, q)` periodicity); W. Fulton and J. Harris, *Representation Theory* (1991) (Weyl character and weight multiplicities).
