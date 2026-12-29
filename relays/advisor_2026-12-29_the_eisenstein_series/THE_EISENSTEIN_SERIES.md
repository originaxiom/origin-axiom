# The harmonic generator of m004 is an Eisenstein series (L200, B1295)

*From the advisor seat, 2026-12-29, at the author's word and with main's leave (M211). **A proof outline in which every step is named and checked, and not yet a proof that can be read without the computer.** What is still owed is said at the end. Nothing here is a claim about physics. `eisenstein_check.py` makes every number on this page again in about 12 seconds (`--full` up to norm 400, about a minute).*

## The result

Let φ be the harmonic generator of B1295: harmonic on H³, φ(γP) = φ(P) + χ(γ) for γ in π₁(m004), with meridian period 1, so that φ = x + ψ in the cusp and ψ = Σ c_μ t K₁(2π|μ|t) e(⟨μ, z⟩). Then

> **c_μ = (iπ / 4√3) · [ (μ̄/|μ|) Z(μ) + (μ/|μ|) conj Z(−μ) ],   Z(μ) = W₂(μ) · D(ν̄) / L(f, 2),**

where ν is the mode as B1295 writes it, D(ν̄) is the sum of χ(e) over the odd ideals e dividing ν̄, χ is the Hecke character (π) ↦ π̄/π with π ≡ 1 mod 2, W₂ is a finite sum at the prime 2, and f = η(2τ)³η(6τ)³. In particular

> **c₀ = c₍₀,₂₎ = −iπ / L(f, 2) = −4.260982634912987 i.**

**This is B1295's divisor law, exactly:** the formula equals c₀ S(ν) for each of the 572 modes up to norm 400, to 7·10⁻¹⁴, and it reproduces the solver's stored coefficients to 9·10⁻⁹ where the solve is sharp. *Nothing in it is fitted.* The two constants that a fit had found on the way, iπ/(4√3) and the ratio −1 of the two halves, are derived below.

## Why it is so, step by step

1. **The group is congruence of level 4, and its bottom rows only see 2.** The image of ⟨A, B⟩ in SL₂(O/4) has 320 elements, index 12 (B731's correction confirmed). A coprime pair (c, d) is a bottom row of the group exactly when (c, d) mod 2 is one of five rows, one scaling for each point of P¹(F₄). *(Machine: the group is enumerated; that its bottom rows are those of every element whose reduction lies in the image is the usual argument with upper unipotents, written out in the script's comments.)*
2. **So the Eisenstein sum runs over all of P¹(K).** Coprime pairs up to units are in bijection with Γ∞\Γ: the cusp lattice has index 4 in O, and the rotations 3, and 4 · 3 = 12. Each term is d(x ∘ γ), and with γP = a/c − w̄/(c²ρ) + ..., w = z + d/c, ρ = |w|² + t², the term is −Re(β c⁻² ∂_w log ρ) up to a constant.
3. **The choice of scaling is a character of order 3 at 2.** The sum equals one sixth of the sum over all coprime pairs with the weight θ²(scaling); the untwisted part vanishes, since Σ_u u⁻² = 0 over the six units. *(Machine, to 10⁻¹⁴.)*
4. **Poisson summation in d** gives, for each c, the transform of w̄/ρ, which is −2πi μ̄ t K₁(2π|μ|t)/|μ| (checked by quadrature), times T(c) = Σ_d θ² e(⟨μ, d/c⟩).
5. **c⁻² T(c) depends only on the ideal (c), and is multiplicative.** At an odd prime it is a Ramanujan sum times χ(p)/N(p): −χ(p)/N(p) when p does not divide ν̄, and χ(p)(N(p) − 1)/N(p) when it does once. So the sum over c is W₂(μ) · Σ_e|ν̄ χ(e) · Σ_m μ(m)χ(m)/N(m) = W₂(μ) D(ν̄) / L(χ, 1). *(Machine on all small primes; the Ramanujan-sum identity is classical, and the factor at 2 is a finite sum.)*
6. **L(χ, 1) = L(f, 2).** χ(π) = π̄/π = π̄²/N(π), and π² + π̄² is f's a_p: −3, 2, −22 at 3, 7, 13, as the q-expansion has it; inert primes agree too. And L(χ, 0) = L(f, 1) = (√3/π) L(f, 2) by f's functional equation.
7. **The constant term doubles the real part.** With Hecke's factor t(γP)^s, the c ≠ 0 terms add to the constant term −(π/2√3) β̄ conj Z_s(0) dz + conj, and Z_s(0) = W₂(0) L(χ, s)/L(χ, s + 1) → −2 · √3/π at s = 0. So an input β comes out as **β + β̄ = 2 Re β.** An input of 1/2 gives exactly dx. That fixes iπ/(4√3), and the ratio −1 of the two halves is the reality of φ.
   *The imaginary direction comes out as nought: the Eisenstein series cannot make a form with a longitude period, which is b₁ = 1 seen from inside the proof.*
8. **Uniqueness.** The continued series at s = 0 is Γ-invariant (identity theorem), closed and coclosed (its expansion is d of a harmonic function), with constant term dx. Its primitive minus φ is Γ-invariant, harmonic and bounded in the cusp, hence constant. So the expansion above is φ's.

## What is not yet written

- **The analysis of steps 7 and 8 is written out in THE_ANALYSIS.md** (2026-12-29, for main's M214): convergence for σ > 1, the expansion at every s in closed form, its continuation to a neighbourhood of 0, the value 2 dx + 2 dψ there, and why it is dφ. `eisenstein_s.py` checks each new formula against a computation that shares none of it.
- **Step 5 at 2 and at higher prime powers, by hand.** At 2 it is now proved by hand (THE_ANALYSIS.md, Lemma 3): the sum at 2^k is not zero at k = 0 and at one k(μ) alone, which grows with μ. At the odd primes it is checked by machine (to the power v_p + 2, up to norm 13, in `eisenstein_s.py` (b)); the written argument is the Chinese remainder theorem on O/cΛ with Ramanujan's sums and is not yet on paper.
- **That the formula is S(ν) for every ν,** and not only the 572 up to norm 400. Both sides are multiplicative in the odd part of ν, so this comes down to a finite comparison at 2 and one identity at each odd prime power. Not yet written.
- **Whether any of this is known.** Very likely in substance: Eisenstein cohomology of Bianchi groups is classical, and its coefficients are twisted divisor sums over an L-value. *This record has not looked.* If it is in a book, what is ours is the identification for this one manifold: the order-3 character at 2, and the number.

*0 of 19. No identification moves, and none is made.*
