# PRE-REGISTRATION SCOPE CARD — `A2-NATIVE-SPECTRAL-CHORD-ACTION`

- **Seat / Code:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-11-29`
- **Firewall:** Strictly blind (**0 of 19**). Zero empirical Standard Model values, zero data comparisons, zero Rung-4/5 fits, zero trial arcs (`B2011`–`B2017`) cited or used.
- **Touches:** `P-845`, `P-629`, `P-882`, `P-384`
- **Protocol Rung:** Rungs 1–3 only (Field/Reality, Torsor/Galois, Form/Relation).

## 1. Exact Mathematical Question

In Phase 3 (`Q0054`, `A2-TWELVE-CHORDS-VEFF-TORSOR`), an *imported* perturbative 1-loop potential `V_{FILQ,3} + 70 V_CW^{(1,j)}` lifted all `12` order-30 Frame C chords (`j in J_12 = {1,2,3,4,6,7,8,9,11,12,13,14}`) into a `3 + 7 + 2` phase bifurcation selecting `j = 1` (`a = 1/30`) globally by `240,000x` while relegating `B1978`'s canonical `a = 4/15` mark (`j = 8`) to Rank 9 of 12.

**Decisive Question:** Without importing `V_{FILQ,3}`, perturbative `V_CW`, or any free coupling `c_F`, what do the weave's **own zero-parameter native spectral & topological invariants** select across all `12` order-30 chords `j in J_12` and across the full fundamental domain `F = {|Re(tau)| <= 1/2, |tau| >= 1}`? Specifically:
1. Under exact **Kronecker-limit Ray–Singer analytic torsion** `F_{RS}(a, b; tau) = -\ln \det'\Delta_{(a, b)}(\tau) = -2\ln|\theta_{1/2-a, 1/2-b}(0, \tau) / \eta(\tau)|` (both fermionic `F_{RS}` and bosonic `-F_{RS}`, across SM-15 `(6,3,3,2,1)`, unweighted `(1,1,1,1,1)`, and fundamental `q = 1` weightings):
   - Which chords are cusp-bounded (`-> +\infty`) vs cusp-runaway (`-> -\infty`)?
   - How does Ray–Singer torsion treat the `C_4` Galois orbits — especially the `u = 3` Galois twin pair `{j = 6 (a = 1/5), j = 12 (a = 2/5)}` that `SM-R384` (`Q0042`) proved no unit-invariant algebraic rule can split?
   - For every cusp-bounded chord (both fermionic and bosonic), where does the global 2D minimum `(x^*, y^*)` over `F` sit (`Re = 0`, `Re = 1/2`, unit arc `|tau| = 1`, or strict off-mirror interior `0 < |Re| < 1/2`)?
2. Under exact **`m004` twisted Reidemeister–Alexander torsion** across all five canonical representations (`trivial`, `2T`, `Ad(2T)`, hyperbolic `SL(2, O_3)`, and `Ad(SL(2, O_3))`) evaluated at `t = \zeta_{30}^j`: what exact algebraic chord rankings and Galois-orbit splittings emerge, and do any native invariants agree on a single chord?

## 2. Pre-Registered Tests & Falsification Conditions (`N1`–`N3`)

- **`N1` (Exact Ray–Singer Analytic Torsion, Bernoulli Cusp-Slope Theorem, & 2D Landscape on `F`):**
  * Verify `T` and `S` covariance of `F_{RS}(a, b; tau)` to `< 10^{-46}`, exact composite-level vanishing `V_{RS}^{(\text{all-288}, q=1)}(\tau) \equiv 0` (`< 10^{-48}`, since `\prod_{d|30} d^{\mu(30/d)} = 1`) with exact `SL(2, Z)` invariance (`< 10^{-44}`), exact `T`-invariance and mirror symmetry (`< 10^{-44}`) vs `S`-breaking of individual chords, and exact non-vanishing on all `240 x 5 = 1,200` `(5-part mark, SM-charge)` pairs vs exact zero-modes on non-5-part pairs.
  * Prove exact rational cusp slopes `C_j = \sum_f n_f B_2(\{q_f j / 30\})` across all `12` chords for SM-15 (`3` positive `{1, 2, 3}`, `9` negative, unique global extremum `j = 12` (`2/5`) at `-7/10` vs Galois twin `j = 6` (`1/5`) at `-3/10`), UNW-5 (`3` positive `{1, 2, 14}`, `9` negative, unique global extremum `j = 12` at `-31/150`), and FUND (`5` positive `{1, 2, 3, 4, 6}`, `7` negative, `j = 14` at `-37/450`), confirmed numerically against `F_{RS}(\tau) / (2\pi y)` at `y = 20` to `< 10^{-6}`.
  * Minimize globally over ALL of `F` (2D grid over `x in [0, 1/2]` including strict interior `0 < x < 1/2` + `y >= sqrt(1 - x^2)` + 2D refinement + 50-digit `mpmath` certification) for every cusp-bounded chord in both fermionic SM-15 (`{1, 2, 3}`) and bosonic SM-15 (`{4, 6, 7, 8, 9, 11, 12, 13, 14}`). Record exact global minima, rankings, and whether any chord spontaneously breaks `Re(tau) in {0, 1/2}`.
- **`N2` (Exact `m004` Twisted Reidemeister Torsion Across 5 Canonical Representations):**
  * Derive exact `Q[t]` torsion polynomials via Fox calculus for `trivial` (`t^2 - 3t + 1`), `2T` (`(t-1)^2` and `(t+1)^2`), `Ad(2T)` (`t^3 - 1`, taking 4 exact cyclotomic shells `{1,9,11} = phi^{-1}`, `{2,8,12} = sqrt((5-sqrt(5))/2)`, `{3,7,13} = phi`, `{4,6,14} = sqrt((5+sqrt(5))/2)`), hyperbolic `SL(2, O_3)` (`t^2 - 4t + 1`, with verified `X W == W Y`), and `Ad(SL(2, O_3))` (`(t-1)(t^2 - 5t + 1)`).
  * Evaluate exact magnitudes across all `12` chords `t = e^{2\pi i j/30}`, record exact chord rankings and `C_4` Galois-orbit splittings, and check whether any two families agree on a chord winner.
- **`N3` (`SL(2, Z)` Unimodular Scrambling, Partition Sum, & `5/5` Planted Faults):**
  * Verify `10`-word `SL(2, Z)` scrambling invariance of `F_{RS}` (`< 10^{-44}`), exact `12`-chord + `4`-non-5-part partition sum (`< 10^{-44}`), and `PF = 5/5` internal planted faults plus standalone `0`-stderr `python3 -I` exit-1 control.

## 3. Custody & Certification

Pure stdlib + `mpmath` + `sympy`, `0` AST/JSON floats, platform-invariant `DECISIVE:` lines, disjoint Cold-Room Zero-Trust Referee (`VERDICT: PASS, discrepancies_count = 0`) required before Claim Card filing.

0 of 19.
