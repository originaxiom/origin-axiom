# Findings, part 5 (the last rule): OA's own lepton couplings are excluded; the step stops here (Claude Duet relay, 2026-12-20)

Pre-registration: PREREGISTRATION_5.md (commit 0ea78166, pushed before any part-5 code). Script and output:
verification/m5_fit.py, m5_fit_out.json.

## Bottom line
The rule taken from the record (neutrinos on B1636's golden coupling, charged leptons diagonal by B1641's parity rule)
is excluded. Over all six ways of assigning e, μ, τ to the parity components, the best χ² is **1838 (inverted)** and
**2.8 × 10⁵ (normal)**, for 2 degrees of freedom, against the fail line of 9. Nothing is sealed. As pre-registered,
this was the last rule: **the step stops.**

## Checks
The script reproduces the record's banked facts: the golden spectrum (1, 1/φ, 1/φ²) at τ = i to 6 × 10⁻¹⁷, the sum rule
m_heavy = m_a + m_b to 10⁻¹⁵, and a real mixing matrix (Jarlskog 2 × 10⁻¹⁷).

## Why it fails (structural, and known)
- **Inverted ordering:** the two heavy states form a near-degenerate pair of opposite sign, so sin²θ₁₂ ≈ 0.496 (data 0.308,
  +268 to χ²), and the light state's direction keeps θ₁₃ near zero (+1549). This is the Zee–Wolfenstein failure the
  pre-registration said to expect.
- **Normal ordering:** a small splitting ratio needs the spectrum near (1, ½, ½), which only happens near τ = ω, where the
  heaviest state is (1, 1, 1)/√3, so sin²θ₁₃ ≈ ⅓ for every assignment.
- Even where it fits the splittings, the model would give δ = 0 or π and Σm ≈ 0.10–0.12 eV.

## What the two attempts together say
- Part 4: OA's level (4) with the standard lowest-weight rule gives a published model that data exclude (χ² 293).
- Part 5: OA's own derived couplings give a known texture that data exclude (χ² 1838).
- Both fail on solar mixing, for the same reason: the neutrino matrix forms a near-degenerate pair of opposite CP
  parity, which pushes θ₁₂ to 45°.
- The working S₄ models need inputs the data pick (a higher weight, right-handed neutrinos, extra couplings). Nothing on
  OA's record supplies those today. So OA does not yet make a prediction for JUNO or DUNE, and step 1 ends here with a
  clean negative. A further attempt would need a new input derived in OA (for example a Higgs direction, B1646's open
  freedom), not a new rule picked by me.
