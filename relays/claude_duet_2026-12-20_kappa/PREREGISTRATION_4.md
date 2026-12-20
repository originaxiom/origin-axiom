# Pre-registration, part 4 — a level-4 (S₄) lepton model on theta constants, and sealed predictions (Claude Duet relay, 2026-12-20)

Committed before any model code was written or any fit was run. The owner's word (relayed 2026-12-20): "Start step 1",
answering a proposal to build an explicit S₄ modular-flavour model on theta constants, fix the weights by one stated rule,
fit only the modulus and the minimal scales, and seal predictions for what JUNO and DUNE measure next.

## Literature check, done before this file (disclosed)
**This model class already exists.** S₄ ≅ Γ₄ modular lepton models: Penedo & Petcov, arXiv:1806.11040 (lowest-weight
forms, two minimal models); Novichkov, Penedo, Petcov & Titov, arXiv:1811.04933 (type-I seesaw, many cases); the same
authors' generalised-CP paper, arXiv:1905.11970, whose S₄ example has charged-lepton weights (2, 4, 4) on Y⁽²⁾₃′, Y⁽⁴⁾₃,
Y⁽⁴⁾₃′, seven parameters, and predicts normal ordering, δ/π = ±1.641, Σm = 0.0783 eV, |m_ββ| = 0.0120 eV (2019 data,
seesaw). Half-integral weight at level 4: Liu, Yao, Qu & Ding, arXiv:2007.13706. What can be new here is only (i) the level
coming from OA's matter multiplier rather than by hand, (ii) the forms written in θ₂², θ₃², θ₄² (the same space as the
η-quotient forms those papers use), (iii) a fresh fit to NuFIT 6.0 with predictions sealed before JUNO's and DUNE's next
results. I expect the model the rule picks to be close to a published one; that will be stated, not hidden.

## The model (fixed now)
- **Level and group:** N = 4, finite group S₄ (part 3). Forms of weight k: the polynomials of degree k/2 in
  θ₂², θ₃², θ₄² modulo Jacobi's θ₃⁴ = θ₂⁴ + θ₄⁴ (dimension 5 at k = 2, 9 at k = 4, 13 at k = 6; checked numerically).
- **Representations:** read off numerically from the action of S and T on those spaces (no hand-copied Clebsch–Gordan
  tables). Invariant couplings are solved as null spaces of (ρ(g)ᵀ ⊗ … − 1) at g = S, T.
- **Fields:** lepton doublets L in a triplet; charged-lepton singlets E^c_r in one-dimensional representations; Higgs
  fields trivial with weight 0; neutrino masses from the Weinberg operator (no right-handed neutrinos: fewer fields).
  Minimal Kähler potential (a counted assumption).
- **The weight rule (fixed now): the lowest weights that give nonzero couplings.** k_L is the least weight for which the
  Weinberg operator (L L H H Y⁽²ᵏᴸ⁾) has a nonzero invariant. The E^c weights are the least total for which the
  charged-lepton matrix has rank 3 at generic τ. If the rule leaves a tie, every tied assignment is reported.
- **CP (a counted choice):** primary = generalised CP imposed (all couplings real; CP broken only by τ). Secondary,
  reported but not sealed as primary = complex coupling ratio. OA's record says CP is the record swap and is "allowed,
  not forced" on the observed branch (B1611, GENESIS v1.65), so this is a choice, not a derivation.

## Data used in the fit (and only these)
NuFIT 6.0, IC19 without SK-atm (arXiv:2410.05380 Table 1), each ordering fitted separately:
sin²θ₁₂, sin²θ₁₃, sin²θ₂₃, Δm²₂₁, Δm²₃ℓ (as the ratio r = Δm²₂₁/|Δm²₃ℓ| plus the overall scale), symmetric errors (the mean
of the two quoted sides). Charged leptons: m_e/m_μ = 0.0048363 and m_μ/m_τ = 0.059465 (pole ratios), each with a 3% error
to cover running (stated as an assumption). **Not used:** δ_CP, any mass-ordering preference, cosmology's Σm, 0νββ.

## Parameters and predictions (counted now)
Primary (gCP): Re τ, Im τ (|Re τ| ≤ ½, |τ| ≥ 1, Im τ ≤ 4), two charged ratios β/α, γ/α, one real Weinberg ratio g₂/g₁, and
two overall scales (charged α v_d and neutrino v²g₁/Λ, each fixed analytically by one mass). Fitted shapes: 5 parameters
against 6 dimensionless observables (3 angles, r, 2 charged ratios): one degree of freedom.
**Predictions to seal:** which ordering fits; δ_CP (up to sign — under gCP, τ → −τ̄ flips δ, so the sign is one bit the model
does not fix); the Majorana phases; the lightest mass; Σm; |m_ββ|. Bands: the range over points with Δχ² ≤ 1 and ≤ 4 above
the minimum.
**Fail now (pre-stated):** if the best χ² in both orderings exceeds 9 for 1 dof, the model is reported as excluded by current
data and nothing is sealed as a prediction.

## The seal
predictions_sealed.json, committed and pushed with its SHA-256 in the commit message, before anyone compares it with data
newer than NuFIT 6.0. Step B and its held-out data not touched.
