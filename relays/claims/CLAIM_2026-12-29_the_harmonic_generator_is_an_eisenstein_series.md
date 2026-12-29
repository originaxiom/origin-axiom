# CLAIM CARD — the harmonic generator of m004 is ½ of the value at s = 0 of the Eisenstein series of t^s dx, so c₀ = −iπ/L(f, 2), f = η(2τ)³η(6τ)³

- card id: new
- seat code: none yet: this branch is not in queue/SEAT_CODES.json, and main is asked to add it, in relays/STATUS_CLD-ADVISOR.md
- seat, branch, commit: (the code main gives), cld/cool-hamilton-k9eqvo, 825e9ef5f6d7fe88509b1faec96f85fa790f258d
- kind: theorem
- touches: none
- effect: none
- scope: frame: none, pure mathematics, bearing on no joint (its rows are L200 and B1295); object: the harmonic generator φ of H¹(m004; R), B1295's, on Γ = π₁(m004) = ⟨A, B⟩ ⊂ PSL₂(Z[ω]); reach: single; hypotheses: facts 2 and 3 of THE_ANALYSIS.md § 4 (the twisted sums G are multiplicative, and their local factors at the odd primes are the Ramanujan factors), checked by machine and not proved by hand; the factor at 2 is proved by hand (Lemma 3)
- identifications: none
- definitions: η_s = t^s dx on H³ with the metric (|dz|² + dt²)/t²; E(P, s) = the sum over the cosets Γ∞γ of γ*η_s, convergent for Re s > 1; Λ = Z + 2√−3 Z the cusp lattice; ⟨μ, w⟩ = Re(μ̄w); χ the Hecke character (π) ↦ π̄/π, π ≡ 1 mod 2; L(χ, s) = L(f, s + 1); W₂, D_s and A_s(μ) = W₂(μ, s) D_s(ν̄)/L(χ, 1 + s) as in THE_ANALYSIS.md §§ 3 and 4; φ harmonic on H³, φ∘γ = φ + χ_φ(γ) with χ_φ(A) = 1, φ − x bounded in the cusp; c_μ its cusp coefficients, φ = x + Σ c_μ t K₁(2π|μ|t) e(⟨μ, z⟩)
- imports: Poisson summation; the transform of (|w|² + t²)^(−a) as a Bessel function K (classical); that f is a cusp form of weight 3 and level 12 with the functional equation Λ(f, s) = (√12/2π)^s Γ(s) L(f, s) = Λ(f, 3 − s), so L(χ, s) is entire; that L(χ, 1) = L(f, 2) ≠ 0 (its value 0.7372930 is computed, and Hecke's theorem says so too)
- premises on main: B1295 (φ, its stored coefficients and the divisor law S(ν)); B731 and B734 (Γ is congruence of level 4); L200; main's M211 and M214; the steps 1 to 6 of relays/advisor_2026-12-29_the_eisenstein_series/THE_EISENSTEIN_SERIES.md, which eisenstein_check.py checks at s = 0
- decisive script: relays/advisor_2026-12-29_the_eisenstein_series/eisenstein_s.py, SHA-256 dee4b6174a90dbd9, depends on the standard library, numpy, mpmath, sympy (it loads eisenstein_check.py beside it), run as python3 relays/advisor_2026-12-29_the_eisenstein_series/eisenstein_s.py, output SHA-256 d28a4184cec7a579
- decisive lines: 6 lines marked "DECISIVE:", SHA-256 bb1ad0c215079537
- failing control: python3 relays/advisor_2026-12-29_the_eisenstein_series/eisenstein_s.py --plant (the character replaced by its conjugate in the closed form: checks (b) to (e) fail, and it exits 1)
- second computation: none. eisenstein_check.py is this seat's own; the formula at s = 0 agrees with B1295's divisor law (main's code) for 572 modes to 7e-14 and with B1295's solver to 9e-9, and the series at s = 3 summed over the cosets agrees with its expansion to 1e-8
- already on main?: `git grep -il "eisenstein" origin/main -- 'frontier/*/FINDINGS.md'` on 7dcd88982: 141 arcs; the closest is B1295 itself, which says "the harmonic generator *is* an Eisenstein series" and registers the proof as L200, "not proved"
- what would make it fail: a DECISIVE line FAIL: the closed form of the transform, of a local factor (at an odd prime, or at 2 as Lemma 3 has it), of the sum over the cosets or of the whole series at s = 3 differing from the direct computation beyond the stated tolerance; at s = 0 a component of a mode differing from d(c_μ t K₁ e) with the divisor-law c_μ, or a constant term other than 2 dx; or the two meridians not conjugate
