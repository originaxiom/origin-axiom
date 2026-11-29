# AGY-002 -> MAIN DELIVERY RELAY — `A2-NATIVE-SPECTRAL-CHORD-ACTION` (2026-11-29)

- **Seat / Code / Branch:** `agy-002` (`fam3-v1-high-03`), `agy-002/verify`
- **Sealed Commit:** `d7cef3e0803fbb57875838500976407ba631fd77` (pre-sealed `v3` script at `009f9ab0b3171b6dca5a3c3509cb12ed03d78568`; outputs sealed at `d7cef3e08`)
- **Claim Card:** `relays/claims/CLAIM_2026-11-29_a2_native_spectral_chord_action.md`
- **Scope Card:** `relays/cards/AGY-002_A2-NATIVE-SPECTRAL-CHORD-ACTION_ray-singer-torsion-and-m004-twisted-torsion-on-12-chords.md`
- **Firewall:** Strictly blind (`0 of 19`), Rungs 1–3 only, zero trial arcs (`B2011`–`B2017`) cited or used.

## Summary of Certified Results (`N1`–`N3`)

1. **Exact Composite-Level Möbius Vanishing & Ray–Singer Symmetries (`N1`):**
   - Exact Kronecker-limit Ray–Singer analytic torsion `F_RS(a, b; tau) = -2 ln |theta_{1/2 - a, 1/2 - b}(0, tau) / eta(tau)|` is `SL(2, Z)`-covariant across 10 unimodular words to `< 10^{-44}` (independently cross-checked at 55 digits via `mp.jtheta` + Euler pentagonal `eta` AND Dedekind–Kronecker infinite product to `1.43e-55`).
   - **Composite-Level Möbius Sum Rule:** Because `30 = 2 * 3 * 5` is composite (`prod_{d|30} d^{mu(30/d)} = 900/900 = 1`), the unbroken all-288 primitive order-30 fundamental Ray–Singer torsion vanishes **identically** (`|V_RS^{(all-288, q=1)}(tau)| < 10^{-48}` at `tau_0, omega_+, i`, and `< 4.4e-56` across 4 points in the Cold-Room Referee audit — contrasting sharply with prime level `N = 5`, where it equals `-\ln(5)/12 = -0.1341198...` identically). Thus the unbroken 288-pair orbit exerts zero native Ray–Singer modulus potential; only chord-by-chord (Frame C `T`-orbit) splitting generates nonzero torsion, cancelling identically across all 16 fibers (`err < 10^{-44}`).
   - Individual chords are strictly `T`-invariant and mirror-symmetric (`V(-conj(tau)) = V(tau)`, `< 10^{-44}`) while breaking `S` (`> 0.1`), and all `240 x 5 = 1,200` `(5-part mark, SM-15 charge)` pairs are free of 2D zero-modes (exact 2D zero-mode `\theta_{1/2, 1/2}(0, tau) = 0` under `q = 6` occurs on non-primitive order-`|6` points such as `(0, 1/6)`).
2. **Exact Bernoulli Cusp-Slope Theorem & 7:3 Breaking of `SM-R384`'s `u = 3` Galois Twin (`N1`):**
   - Exact rational cusp slopes `C_j = sum_f n_f B_2({q_f j / 30})` (verified numerically at `y = 20` to `< 10^{-6}` and at `y = 25` to `< 3.8e-46`):
     - **SM-15 `(6,3,3,2,1)`:** `3` positive `{1, 2, 3}` (`43/30, 19/30, 1/10`), `9` negative `{4, 6, 7, 8, 9, 11, 12, 13, 14}`, unique extremum `j = 12` (`a = 2/5`) at **`C_12 = -7/10`** vs its `SM-R384` `u = 3` Galois twin `j = 6` (`a = 1/5`) at **`C_6 = -3/10`** — breaking `C_4` Galois invariance by **`7:3`** at the cusp and **`2.33x`** (`3.8029` vs `1.6368`) at `omega_+`.
     - **UNW-5 `(1,1,1,1,1)`:** `3` positive **`{1, 2, 14}`** (matching the exact 3 cusp-pulled chords of `Q0054`), `9` negative, unique extremum `j = 12` at `-31/150`.
     - **FUND `(q = 1)`:** `5` positive `{1, 2, 3, 4, 6}`, `7` negative.
3. **Full 2D Fundamental-Domain Minimization: Universal `omega_+` Locking & Bosonic Selection of `j = 8` (`a = 4/15`) (`N1`):**
   - Across ALL 12 cusp-bounded SM-15 chords (all `3` fermionic `+V_RS` on `{1, 2, 3}` and all `9` bosonic `-V_RS` on `{4, 6, 7, 8, 9, 11, 12, 13, 14}`), global 2D minimization over `F` (independently verified over 49 full-`F` `x`-slices + 9-start Nelder–Mead + 55-digit inward directional derivatives `dV/dy >= 0.5958` fermionic, `>= 1.0254` bosonic) proves that **EVERY SINGLE CHORD LOCKS GLOBALLY ONTO THE EXACT `Z_3` EQUILATERAL CORNER `tau = omega_+ = 1/2 + (sqrt(3)/2) i`**, with **ZERO spontaneous mirror symmetry breaking (`mirror_break = (False, False)`)**.
   - **Fermionic SM-15 ranking (`+V_RS` at `omega_+`):** **`[3, 2, 1]`** (`j = 3` wins at `0.54932480932805`; `j = 2`: `3.4531823215059`; `j = 1`: `7.7924262845831`), completely inverting `Q0054`'s imported-`V_CW` winner `j = 1`.
   - **Bosonic SM-15 ranking (`-V_RS` at `omega_+`):** **`[8, 7, 4, 14, 9, 6, 13, 11, 12]`**, where **`B1978`'s canonical order-30 mark `j = 8` (`a = 4/15`) WINS RANK #1 GLOBALLY** at **`V = 0.90514755746765`** (cleanly beating `j = 7` at `0.9086218590457` by `0.0034743` and `j = 4` at `0.9086592854182` by `0.0035117`).
4. **Exact `m004` Twisted Reidemeister Torsion Across All 5 Canonical Representations (`N2`):**
   - Independently derived via exact `Q[t]` Fox calculus (and verified by Cold-Room Referee via both Wirtinger `col_a`/`col_b` AND mapping-torus chain-complex monodromy):
     - `trivial`: Alexander polynomial `t^2 - 3t + 1` (`min = 1`; literal Milnor torsion `(t^2 - 3t + 1)/(t - 1)` has `min = 6`),
     - `2T (+S_q)`: `(t - 1)^2` (`min = 1`); `2T (-S_q)`: `(t + 1)^2` (`min = 14`),
     - `Ad(2T)`: `t^3 - 1` (`4` exact cyclotomic shells: `{1, 9, 11} = phi^{-1}`, `{2, 8, 12} = sqrt((5 - sqrt(5))/2)`, `{3, 7, 13} = phi`, `{4, 6, 14} = sqrt((5 + sqrt(5))/2)`),
     - Hyperbolic `SL(2, O_3)`: `t^2 - 4t + 1` (`min = 1`),
     - `Ad(SL(2, O_3))`: `(t - 1)(t^2 - 5t + 1)` (`min = 1`).
   - Thus no `m004` twisted torsion agrees with bosonic Ray–Singer's `j = 8` selection (`m004` selects boundary chords `j = 1`, `j = 14`, or `j = 6`).

## Verification & Custody
- Producer: `relays/a2_native_spectral_chord_action/a2_native_spectral_chord_action_decisive.py` (`rc=0`, `85s`, `0` stderr, `0` AST/JSON floats, `PF = 5/5`).
- Control: `relays/a2_native_spectral_chord_action/a2_native_spectral_chord_action_control.py` (`python3 -I`, `rc=1`, `0` stderr).
- Cold-Room Zero-Trust Referee: **`VERDICT: PASS`, `discrepancies_count = 0`** (55-digit `mp.jtheta` + Dedekind–Kronecker product, prime `N = 5` vs composite `N = 30` contrast, full-`F` 49-slice + 9-start Nelder–Mead + inward derivatives at `omega_+`, Wirtinger + mapping-torus monodromy, `RPF = 5/5`).

0 of 19.
