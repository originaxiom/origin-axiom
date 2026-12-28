# Findings, part 4: the S₄ lepton model that OA's level picks is excluded, so nothing is sealed (Claude Duet relay, 2026-12-20)

Pre-registration: PREREGISTRATION_4.md (commit 39d2dbe4, pushed before any model code). Scripts and outputs: verification/m4_*.

## Bottom line
The lowest-weight rule, applied to the level-4 (S₄) forms built from θ₂², θ₃², θ₄², picks one model. It is Penedo and
Petcov's "Model I" (arXiv:1806.11040): lepton doublets of weight 1, the Weinberg operator, and charged-lepton singlets
of weights 1, 3, 3. In that model the neutrino mass matrix is fixed by τ alone. Fitted to NuFIT 6.0, its best χ² is
**293 for inverted ordering and 392 for normal ordering**, with 2 degrees of freedom. The pre-stated fail rule
(χ² above 9 in both orderings) applies. **The model is excluded by current data and no prediction is sealed.**
The failure is solar mixing: the model puts sin²θ₁₂ near 0.49 to 0.50 (the two heavier, or two lighter, neutrinos form a
near-degenerate pair with opposite CP parity), where the data say 0.307 ± 0.012. Penedo and Petcov reported in 2018 that
the same model "does not allow to reproduce known data"; this confirms it with today's data and a full search.

## What was built (all numerical, no hand-copied tables)
- Forms of weight k as polynomials of degree k in θ₂², θ₃², θ₄² modulo θ₃⁴ = θ₂⁴ + θ₄⁴. S and T fitted on 40 points
  (residual ≤ 4×10⁻¹⁵); dimensions 5, 9, 13 at k = 2, 4, 6; image group of order 24 at each weight.
- Decomposition (commutant eigenspaces): weight 2 = 2 ⊕ 3′, weight 4 = 1 ⊕ 2 ⊕ 3 ⊕ 3′, weight 6 = 1 ⊕ 1′ ⊕ 2 ⊕ 3 ⊕ 3 ⊕ 3′.
  This matches the published S₄ form spaces.
- Each multiplet put in the CP basis (T diagonal, S real symmetric, real q-expansion coefficients); all invariant
  tensors come out real, so generalised CP is automatic and τ is the only source of CP violation.
- Self-tests (m4_fit_out.json): observables at τ, τ + 1 and −1/τ agree to 10⁻¹⁴; angle and phase extraction recovers
  a constructed mixing matrix to 4×10⁻¹⁶; τ → −τ̄ flips δ exactly; the charged-lepton matrix has rank 3.

## The weight rule, applied
- **Neutrinos.** For L a triplet (3 and 3′ give the same model: swapping both L and every E^c by 1′ leaves every
  coupling unchanged), the symmetric part of L⊗L couples to the weight-2 doublet only; the weight-2 triplet couples to
  the antisymmetric part, which the Weinberg operator kills. So at k_L = 1 there is exactly one coupling, and
  M_ν = g·(Y⁽²⁾₂ L L)₁ has no shape parameter besides τ.
- **Charged leptons.** Available rows: Y⁽²⁾₃′, Y⁽⁴⁾₃, Y⁽⁴⁾₃′ (and weight-6 ones). Two rows on the same multiplet are
  proportional, so rank 3 needs three different triplets; the least total form weight is 2 + 4 + 4 = 10, unique up to
  order. E^c reps (1′, 1, 1′), field weights (1, 3, 3). No tie.

## Where this departs from the pre-registration (all disclosed, none changes the verdict)
1. **A slip in the file:** it says "degree k/2". θᵢ² has weight 1, so weight k is degree k. The dimensions the file
   states (5, 9, 13) are those of degree k, and those are what the code checks. Only even weights are used, as the
   committed group S₄ (not its double cover) requires.
2. **k_L = 0.** Read literally, the rule first allows k_L = 0, where the Weinberg coupling is a constant (the weight-0
   form). That gives three equal neutrino masses, so Δm² = 0: excluded with no fit at all. The next weight, k_L = 1,
   is the model above. Moving past a branch that is structurally dead is a reading I made after seeing it, so it is
   stated here; both branches are excluded, so it does not matter for the verdict.
3. **One fewer parameter than counted.** The file counted a real ratio g₂/g₁; the rule gives a single Weinberg coupling,
   so there are 4 shape parameters (Re τ, Im τ, β/α, γ/α) for 6 observables: 2 degrees of freedom, not 1. The fail
   threshold was kept at χ² > 9 as written. The secondary "complex ratio" variant does not exist.
4. **Kähler factors.** The canonical normalisation (2 Im τ)^(k/2) was added so that the S-invariance test passes exactly.
   It only rescales what β and γ mean, so the fit is the same with or without it (checked: identical χ²).

## The fit
Data as pre-registered: NuFIT 6.0, IC19 without SK-atm (Table 1, both orderings, re-read from the paper), symmetric
errors; m_e/m_μ and m_μ/m_τ with 3%. δ, the ordering preference, Σm and 0νββ not used.
Search: (a) a 21 × 34 grid of τ over the fundamental domain with Re τ ≥ 0 (the mirror only flips δ), charged ratios from
16 starts at each point, then 4-parameter Nelder–Mead from the 40 best; (b) separately, 60 random starts over the whole
domain, both signs of Re τ. Both find the same minima:

| Ordering | χ²_min | τ | sin²θ₁₂ | sin²θ₂₃ | sin²θ₁₃ | r = Δm²₂₁/\|Δm²₃ℓ\| |
|---|---|---|---|---|---|---|
| inverted | 293.2 | ±0.104 + 1.005i | 0.497 | 0.496 | 0.0222 | 0.0299 |
| normal | 392.3 | 0.488 + 1.206i | 0.490 | 0.403 | 0.0228 | 0.0299 |

θ₁₂ alone contributes 269 (IO) and 254 (NO). The charged-lepton ratios and r fit exactly, as they can; θ₁₂ cannot.

## Parameters against predictions
4 fitted shape parameters, 6 observables, 2 dof: on paper a model that predicts δ, both Majorana phases and the absolute
masses from τ alone. It fails the two dof it has, by a wide margin. No uncertainty bands were computed because the
pre-stated rule says to seal nothing.

## What this means for OA
- The chain "OA's matter multiplier → level 4 → lowest-weight S₄ lepton model" ends in a model data exclude. It does not
  give a prediction for JUNO or DUNE.
- Working S₄ lepton models exist, but they get there by choices the data make: Penedo–Petcov's Model II raises the
  doublet weight to 2 and adds two coupling ratios; Novichkov–Penedo–Petcov–Titov add right-handed neutrinos (7
  parameters). Picking either of those now would be choosing the model by its fit, which is exactly what step 1 was set
  up to avoid. A new attempt would need a new rule, fixed and committed before fitting, that OA itself supplies.
- Level 4 itself (part 3) is not refuted by this: the result is about the lowest-weight rule on top of it.
