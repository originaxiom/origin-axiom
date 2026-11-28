# PRE-REGISTRATION SCOPE CARD — `Card A2-TWELVE-CHORDS-VEFF-TORSOR` (Phase 3 of Listening Masterplan)

**Date:** 2026-11-28  
**Seat:** `agy-002` (`P-885` seat code: `fam3-v1-high-03`, branch `agy-002/verify`)  
**Status:** PRE-REGISTERED BEFORE RUNNING ANY PHASE-3 COMPUTATION  
**Methodology:** `docs/LISTENING_PROTOCOL.md` (Rungs 1–3 ONLY: Fields/Reality, Galois Torsors, Forced Form/Relations), **Strictly Blind (`0 of 19`)**, zero trial arcs, explicit literature import for `V_{FILQ, n}` (`Font-Ibanez-Lust-Quevedo 1990`) only.

---

## 1. Scientific Question (Dynamical Structure of Choice Across the 12 Chords of `SM-C24`)

In `SM-C24` (verified independently in `A2-PEER-SM-FC2`), all `240` primitive order-30 pairs with `5 | den(a)` partition into exactly **`12` asymptotic classes ("chords")** of sizes `[30, 30, 30, 30, 20, 20, 15, 15, 15, 15, 10, 10]`, while `A2-P629-VEFF-MODULUS` mapped the `SL(2, Z)`-invariant effective potential summed democratically over all `288` primitive order-30 pairs (`V_CW^(all-288)`, `V_CW^(tr)`, and `V_tot(tau; c_F) = V_{FILQ, 3}(tau) + c_F V_CW^(all-288)(1; tau)`).

This card asks the exact, unsculpted Rung 1–3 dynamical question across the `12` chords (`V1`–`V3`), with zero empirical values (`0 of 19`):
1. **`V1` — Exact Arithmetic & Cyclotomic Galois Partition of the `12` Chords (Rung 2):**
   - Prove directly across all `288` primitive order-30 pairs `+-v = +-(a, b) in (Z/30Z)^2 / {+-1}` that the `240` 5-part pairs partition identically by their exact `|a|`-fiber `a = j/30` (`j in J_12 = {1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14}`, i.e. `5 nmid j`) into `12` `T`-invariant chords of exact sizes `[30, 30, 30, 30, 20, 20, 15, 15, 15, 15, 10, 10]` (plus `4` non-5-part `|a|`-fibers `j in {0, 5, 10, 15}` of sizes `[4, 24, 12, 8] = 48`), and verify directly at `y = 28 -> 36` (`x = 13/100`, `dps = 96`, hitting all `48` act-line pairs and all `16` `T`-orbits) that these `12` `|a|`-fibers coincide 1-to-1 with `SM-C24`'s `12` 1/60-grid asymptotic chords (zero splitting within any `|a|`-fiber and 12 distinct 9-tuples!).
   - Certify the exact action of the cyclotomic Galois group `Gal(Q(zeta_30)^+ / Q) = (Z/30Z)^x / {+-1} = V_4` (`u in {1, 7, 11, 13} mod 30`) on `J_12`: exactly **`4` Galois orbits** (`{1, 7, 11, 13}` size 30; `{2, 4, 8, 14}` size 15; `{3, 9}` size 20; `{6, 12}` size 10), and prove exact `T`-invariance (`tau -> tau + 1`) of every individual chord potential `V_CW^{(1, j)}(tau)` alongside exact `S`-mixing (`tau -> -1/tau`) across chords.
2. **`V2` — Exact 1-Loop Coleman–Weinberg Spectrum Across All `12` Chords & Galois-Splitting / Degeneracy Test (Rungs 2–3):**
   - Compute the exact canonical `A2-P629-VEFF-MODULUS` weight-0 Frame C 1-loop fermion Coleman–Weinberg potentials (with exact color multiplicities `N_c = (3, 3, 1)` on `(up, down, lep)` and 1-loop prefactor `1 / (64 pi^2)`):
     `V_CW^{(1, j)}(tau) = -(288 / |C_j|) * (1 / (64 pi^2)) sum_{w in C_j} sum_f N_{c,f} Tr[(Y_f^dag Y_f)^2 (ln(Y_f^dag Y_f) - 3/2)]`
     and trace-renormalized `V_CW^{(tr, j)}(tau)` (normalizing eigenvalues by the equal-DOF trace `Tr2_j = (288 / |C_j|) sum_{w in C_j} sum_f N_{c,f} Tr(Y_f^dag Y_f)`) across ALL `12` chords (and `4` non-5-part fibers) at the four canonical `A2-P629` moduli:
     * `V1_om`: `tau = omega_+ = 1/2 + i sqrt(3)/2`,
     * `V2_i`: `tau = i`,
     * `V3_filq1`: `tau = i * y_{FILQ, 1}^*` (`~ 1.23458 i`),
     * `V4_tot70`: `tau = 1/2 + i * y_{tot}^*(70)` (`~ 1/2 + 3.38045 i`).
   - Enforce mandatory **10-trial Haar `U(3)^5` basis-scrambling (`Guardrail 3`)** on `Tr(Y_f^dag Y_f)` and `V_CW^{(1, j)}`.
   - Measure cleanly: (i) intra-chord `b`-spread (`max - min` of color-weighted `Tr(Y^dag Y)` within each `C_j`) at `y ~ 1` vs `y ~ 3.38`; (ii) exact energetic tiering and remaining degeneracies (if any!) across all `12` chords and within each of the `4` Galois orbits — pricing any remaining discrete degeneracy bits explicitly (`log_2(deg)`).
3. **`V3` — Dynamical Coupling Between Interior Modulus `tau*` and Chord Selection (`V_tot^{(j)}(tau; 70)`):**
   - For EVERY ONE of the `12` chords `j in J_12`, minimize the exact globally-bounded equal-DOF coupled potential `V_tot^{(j)}(tau; 70) = V_{FILQ, 3}(tau) + 70 V_CW^{(1, j)}(tau)` along both canonical fundamental-domain verticals `Re(tau) = 0` (`y in [1.0, 5.4]`) and `Re(tau) = 1/2` (`y in [0.9, 5.4]`) (verified with exact `V_xx`, `V_yy` 2D curvature signs and full 2-stage Richardson polish on global winner, runner-up, and `j = 8`!).
   - Determine strictly blindly:
     * Which chord(s) achieve the global energetic minimum across `F`, and whether a unique chord or a degenerate subset wins;
     * How `y*(j)` and preferred column `Re(tau*) in {0, 1/2}` vary across the `12` chords (comparing with the all-288 vacuum `1/2 + 3.38045 i` and noting cleanly where the canonical `B1978` mark's chord `j = 8` ranks without sculpting!).

---

## 2. Neutral Expectations & Falsifiers (`PF1`–`PF5`)

- **Neutrality:** We do not predict in advance which chord minimizes `V_CW^{(j)}` or `V_tot^{(j)}(tau; 70)`, nor whether `j = 8` (`a = 4/15`) is preferred or disfavored, nor whether all `12` chords split into `12` distinct energy levels or retain exact degeneracies (e.g., from `a <-> 1/2 - a` or Galois pairs). Every tier, minimum `tau*(j)`, and degeneracy count is reported strictly as computed.
- **Five Planted Fault Controls (`PF1`–`PF5`):**
  1. `PF1`: Summing `(|C_j| / 288) V_CW^{(j)}(tau)` over all `12` 5-part chords plus all `4` non-5-part fibers reproduces `V_CW^(all-288)(tau)` to `< 1e-28`, whereas dropping any single chord breaks the sum decisively.
  2. `PF2`: Evaluating a single chord `C_j` under `T: tau -> tau + 1` leaves `V_CW^{(j)}` invariant (`< 1e-25`), whereas `S: tau -> -1/tau` breaks single-chord invariance (`O(1)`) while preserving the full `288`-pair sum (`< 1e-25`).
  3. `PF3`: Dropping the non-holomorphic `3/(pi y)` term in `E2_hat` breaks `V_{FILQ, 3}` `S`-invariance decisively.
  4. `PF4`: Applying a wrong non-unitary scaling `2 * Y_f` instead of Haar `U(3)` shifts `m_w^2` by `4x` and `V_CW` by `> 10x`.
  5. `PF5`: Grouping the `240` 5-part pairs by `b`-coordinate instead of `a`-coordinate breaks exact `T`-invariance of the partition.
- **Cold-Room Referee Gate:** Disjoint zero-shared-code `self` subagent referee certifying `VERDICT: PASS` and `discrepancies_count = 0`.

0 of 19.
