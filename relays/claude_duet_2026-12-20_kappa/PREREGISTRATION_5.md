# Pre-registration, part 5 — the last attempt: lepton masses from OA's own couplings (Claude Duet relay, 2026-12-20)

Committed before any part-5 code was written or any fit was run. The owner's word (relayed 2026-12-20): "keep gping",
answering the report that part 4 failed and the proposal of one more attempt with a rule OA itself supplies, then a stop.
**This is the last rule. If it fails, the step stops; no third rule will be tried.**

## The rule, taken from the record (nothing chosen by me except where marked)
- **Matter.** L is OA's matter triplet T = (θ₂², θ₃², θ₄²) with the record's hand (B1634: the multiplier of
  η²¹·T; B1640: the hand that allows the symmetric weight-1 coupling).
- **Neutrinos (R1).** The Weinberg operator is symmetric in L L, so it takes the weave's lowest symmetric coupling on T,
  derived in B1636: M_ν ∝ [[0, θ₄², θ₃²], [θ₄², 0, θ₂²], [θ₃², θ₂², 0]] (each pair of generations coupled by the theta
  constant of the third parity). No coefficient is free; only τ and the overall scale.
- **Charged leptons (R2).** B1641's parity selection rule (GENESIS v1.43, scoped by B1655 to the support): a
  parity-blind Higgs allows only diagonal couplings. H_d is taken parity-blind, so M_e is diagonal in the parity basis,
  with three free entries (the three charged masses, fitted exactly, so they cost no degree of freedom).
- **Which Higgs carries parity.** The swap (charged leptons golden, neutrinos diagonal) is dead on its face: the golden
  coupling's masses obey m_heavy = m_a + m_b (B1636 G2), and m_τ ≠ m_μ + m_e. So the assignment above is forced, not chosen.
- **Chosen (counted):** which parity component (θ₂², θ₃² or θ₄² line) is e, μ, τ: 6 assignments, all fitted, all reported,
  the best one counts, and the look-elsewhere factor (6) is stated.

## What is known before the run (disclosed, so the test is not dressed up)
1. **The texture is a known one.** A symmetric Majorana matrix with zero diagonal and diagonal charged leptons is the
   Zee–Wolfenstein texture. The literature says it is excluded because it forces sin²2θ₁₂ ≈ 1 (e.g. X.-G. He,
   hep-ph/0307172). I recognised this while writing this file, before any code. The run checks it on OA's exact form
   and today's data; I expect it to fail.
2. **Consequences read off the record without a fit.** After rephasing M_ν is real (B1636 M2), and the charged-lepton
   phases are free, so the mixing matrix is real: δ is 0 or π and the Majorana phases are 0 or π. The masses obey
   m_heavy = m_a + m_b; with today's mass splittings that gives Σm ≈ 0.115 eV (normal) or ≈ 0.10 eV (inverted), which I
   worked out by hand before committing. Cosmology is not used in the fit (as in part 4), but this tension will be stated.

## Data and fit (as part 4)
NuFIT 6.0 IC19 without SK-atm, each ordering separately, symmetric errors: sin²θ₁₂, sin²θ₂₃, sin²θ₁₃ and
r = Δm²₂₁/|Δm²₃ℓ|. Charged-lepton masses fit exactly (diagonal entries). Not used: δ, the ordering preference, Σm, 0νββ.
Parameters: Re τ, Im τ (fundamental domain, Im τ ≤ 4) and the discrete assignment. 4 observables, 2 parameters: 2 dof.

## Pass, fail and seal
- **Fail (stop):** best χ² > 9 in both orderings, over all 6 assignments. Then nothing is sealed, the step stops, and the
  report says so.
- **Pass:** predictions_sealed.json (ordering, δ ∈ {0, π}, the Majorana phases, masses, Σm, |m_ββ|, with Δχ² ≤ 1 and ≤ 4
  ranges) committed and pushed with its SHA-256 in the commit message before any comparison with newer data.
Step B and its held-out data are not touched.
