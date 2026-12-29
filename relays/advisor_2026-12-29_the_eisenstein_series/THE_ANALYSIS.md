# Steps 7 and 8 written out: the series at every s, its value at s = 0, and why that value is dφ (L200, B1295)

*From the advisor seat, 2026-12-29, for main's M214. This page writes out what THE_EISENSTEIN_SERIES.md only sketched in its steps 7 and 8: where the series converges, its expansion at general s, its continuation to s = 0, its value there, and why that value is the derivative of B1295's harmonic generator. `eisenstein_s.py` checks every formula below that is new against a computation that shares none of it (about 40 seconds); `eisenstein_check.py` keeps the checks at s = 0. **What is still owed is listed at the end; the main one is a written proof of the local factors at the odd primes, which the machine checks and the page does not prove.** The factor at 2 is proved by hand (Lemma 3), and its first statement on this page was wrong: see there. Nothing here is a claim about physics.*

## 1. The setting

- H³ is the set of points P = (z, t), z complex and t > 0, with the metric (|dz|² + dt²)/t².
- Γ = π₁(m004) = ⟨A, B⟩ ⊂ PSL₂(O), O = Z[ω], with A = [[1, 1], [0, 1]] and B = [[1, 0], [−ω, 1]].
- Γ has no torsion, so its stabiliser Γ∞ of ∞ is a group of translations, by the lattice Λ = Z + 2√−3 Z (covolume 2√3).
- The dual lattice is Λ* = {μ : ⟨μ, λ⟩ ∈ Z for every λ ∈ Λ}, where ⟨μ, w⟩ = Re(μ̄w); write e(x) = exp(2πix).
- φ is B1295's harmonic generator: harmonic on H³, with φ(γP) = φ(P) + χ(γ) for a homomorphism χ : Γ → R with χ(A) = 1, and φ − x bounded in the cusp. In the cusp φ = x + ψ, with ψ = Σ c_μ t K₁(2π|μ|t) e(⟨μ, z⟩).
- For s complex write σ = Re s, and η_s = t^s dx. The series is

> **E(P, s) = Σ over the cosets Γ∞γ of γ*η_s.**

It is well defined because η_s is invariant under the translations Λ.

## 2. Where it converges

**Lemma 1.** For a > 2 the sum Σ_{Γ∞\Γ} t(γP)^a converges, uniformly for P in a compact set.

*Proof.* A coset is its bottom row ±(c, d).
- The coset with c = 0 is that of the identity: a γ with c = 0 is ±[[u, b], [0, u⁻¹]], and it has finite order unless u = ±1.
- For c ≠ 0, t(γP) = t/(N(c) ρ), with ρ = |z + d/c|² + t². For fixed c, the sum over d ∈ O of (|cz + d|² + N(c)t²)^(−a) is at most a constant times (N(c)t²)^(1−a) once N(c)t² ≥ 1 (compare with the integral of (|u|² + N(c)t²)^(−a) over the plane).
- The number of c with N(c) ≤ Y grows like (2π/√3)Y. So the sum over c converges when a − 1 > 1. ∎

**Lemma 2.** The norm of η_s, and of each of its covariant derivatives, is a constant times t^(σ+1).

*Proof.* The dilation (z, t) ↦ (λz, λt) is an isometry and pulls η_s back to λ^(s+1) η_s; the translations fix η_s. ∎

So for σ > 1:
- E(·, s) converges absolutely with all its covariant derivatives, uniformly on compact sets of H³ × {σ > 1}, because isometries keep these norms and Lemma 1 applies with a = σ + 1.
- E is a smooth 1-form, invariant under Γ, and holomorphic in s.
- E is coclosed. In this metric d*(f dx) = −t² ∂f/∂x, so d*η_s = 0, and d* commutes with isometries.

## 3. Its expansion for σ > 1

**One term.** For a coset with bottom row (c, d), c ≠ 0, write w = z + d/c and ρ = |w|² + t². Then:
- γP = (a/c − w̄/(c²ρ), t/(N(c)ρ));
- d(w̄/ρ) = [t² dw̄ − w̄² dw − 2t w̄ dt]/ρ²;
- so the term is −N(c)^(−s) t^s Re(c⁻² Ψ_s(w, t)), with Ψ_s = [t² dw̄ − w̄² dw − 2t w̄ dt] ρ^(−2−s).

The term depends on the coset only through (c, d). Translating γ on the right by λ ∈ Λ changes d by cλ and keeps the coset's row a row of Γ. So for each c, d runs over the classes of O/cΛ that are rows of Γ, and in each class over a translate of Λ.

**Theorem 1.** For σ > 1,

> E(P, s) = t^s dx − (π t^(−s) / (4√3 (1 + s))) [A_s(0) dz̄ + B_s(0) dz] + Σ_{μ ∈ Λ*, μ ≠ 0} E_μ(t, s) e(⟨μ, z⟩),
>
> E_μ(t, s) = −(t^s / 4√3) [A_s(μ) Ψ̂_s(μ, t) + B_s(μ) Ψ̂*_s(μ, t)].

The parts of the formula are these. The transform Ψ̂_s, with b = 2π|μ|t:

> Ψ̂_s(μ, t) = (2π^(2+s) t^(1−s) / Γ(2+s)) [ |μ|^(1+s) K_(1+s)(b) dz̄ + μ̄² |μ|^(s−1) K_(s−1)(b) dz + 2i μ̄ |μ|^s K_s(b) dt ].

Its partner Ψ̂*_s is the same with |μ|^(1+s)K_(1+s)(b) on dz, μ²|μ|^(s−1)K_(s−1)(b) on dz̄, and 2iμ|μ|^sK_s(b) on dt. For real s it is the transform of the conjugate form.

The two sums over the rows:

> A_s(μ) = Σ_(±c ≠ 0) c⁻² N(c)^(−s) Σ_d e(⟨μ, d/c⟩),   B_s(μ) = Σ_(±c ≠ 0) c̄⁻² N(c)^(−s) Σ_d e(⟨μ, d/c⟩),

with d over the classes of O/cΛ that are rows of Γ.

*Proof.*
1. **Summation.** The real part brings ½, and Poisson summation over Λ brings 1/covol(Λ) = 1/(2√3). Together they give 1/(4√3).
2. **The transform.** For a = 2 + s, the transform of ρ^(−a) is (2π^a/Γ(a)) (|μ|/t)^(a−1) K_(a−1)(2π|μ|t). The factors w̄ and w̄² are (i/π)∂_μ and (i/π)²∂_μ² of e(−⟨μ, w⟩). With (r^ν K_ν(βr))' = −β r^ν K_(ν−1)(βr), they give the three coefficients.
3. **The constant term.** At μ = 0 only the dw̄ part survives, and the integral of t² ρ^(−2−s) is π t^(−2s)/(1 + s).
4. **The order of summation.** Exchanging sums and integrals is allowed because, for σ > 1, the sum of the integrals of the absolute values converges: by Lemma 1, and since |Ψ_s| is integrable in w for σ > 0. ∎

*Checked:* (a) the three coefficients against quadrature, at s = 0.7, 1.5 and 0.6 + 0.8i; (d) the whole of Theorem 1 at s = 3, at one point, against the series summed over the cosets, in all three components to 10⁻⁸.

## 4. The sums over c in closed form

Write G(c, μ) for c⁻²T(c), the twisted sum of THE_EISENSTEIN_SERIES.md, step 3; it depends only on the ideal (c). Define:
- the factor at 2: W₂(μ, s) = Σ_(k ≥ 0) G(2^k, μ) 4^(−ks), which has at most two terms that are not 0 (Lemma 3);
- for n ≠ 0, D_s(n) = Σ over the odd ideals e dividing n of χ(e) N(e)^(−s);
- L(χ, s) = Σ over the odd ideals 𝔞 of χ(𝔞) N(𝔞)^(−s). This is L(f, s + 1) for f = η(2τ)³η(6τ)³, by step 6.

For a mode μ, ν̄ is as in THE_EISENSTEIN_SERIES.md.

**Theorem 2.**
- For μ ≠ 0 and σ > 0, the series A_s(μ) converges absolutely and A_s(μ) = W₂(μ, s) D_s(ν̄) / L(χ, 1 + s).
- For σ > 1, A_s(0) = W₂(0, s) L(χ, s) / L(χ, 1 + s).
- In each case B_s(μ) is the same expression for −μ with its coefficients conjugated.

*Proof, from four facts:*
1. A_s(μ) = Σ over the ideals 𝔠 of N(𝔠)^(−s) G(𝔠, μ). This is the twist of step 3, which holds term by term in N(c), since N(c) does not change under units.
2. G is multiplicative: G(𝔞𝔟) G(1) = G(𝔞) G(𝔟) for coprime 𝔞 and 𝔟.
3. At an odd prime p, with a = v_p(ν̄), the local factor is Σ_k G(p^k) T^k / G(1) = (1 − χ(p) N(p)⁻¹ T) Σ_(j ≤ a) (χ(p)T)^j, with T = N(p)^(−s). At μ = 0 it is (1 − χ(p)N(p)⁻¹T)/(1 − χ(p)T), the Ramanujan sums at 0 being Euler's function.
4. At 2, G(2^k, μ) is 0 for every k ≥ 1 but one (Lemma 3 below).

Fact 3 multiplies out to the theorem.
- For μ ≠ 0 the Euler product converges absolutely for σ > 0: all but finitely many factors are 1 + O(N(p)^(−1−σ)).
- At μ = 0 it needs σ > 1, as Lemma 1 does. ∎

**Status of the four facts.**
- Fact 1 is checked by machine (eisenstein_check.py, check 2).
- Facts 2 and 3 are the Chinese remainder theorem on O/cΛ and Ramanujan's sums. They are checked by machine: fact 2 in check 3, and fact 3 in eisenstein_s.py (b), for every odd prime of norm at most 13, to the power a + 2, on five modes (and at μ = 0 through the constant term in (c)). *They are not yet written out by hand.*
- Fact 4 is Lemma 3, proved here by hand and checked on eleven modes in eisenstein_s.py (b).

**Lemma 3 (the factor at 2).** Let O* = (2/√−3) O be the dual of O under ⟨ , ⟩. For k ≥ 1, G(2^k, μ) ≠ 0 exactly when μ ∈ 2^(k−1) O* and μ ∉ 2^k O*, and then |G(2^k, μ)| = 2. So for μ ≠ 0 in O* the only such k is k(μ) = 1 + the largest j with μ ∈ 2^j O*, for μ outside O* there is none, and for μ = 0 there is none. Hence

> W₂(μ, s) = G(1, μ) + G(2^(k(μ)), μ) 4^(−k(μ)s),  and W₂(0, s) = G(1, 0) = −2 for every s.

*Proof.* For c = 2^k with k ≥ 1, c ≡ 0 mod 2. A coprime d is odd, and the scaling of the row (0, d) mod 2 is d mod 2 over a fixed representative. So the twist is ψ(d mod 2), where ψ is a character of order 3 of (O/2)^× = F₄^×, and

T(2^k, μ) = Σ over the odd d in O/2^kΛ of ψ(d) e(⟨μ, d/2^k⟩).

Since 2^kΛ ⊂ 2O, write d = r + x, with r over the three odd classes of O/2O and x over 2O/2^kΛ.
- The sum over x is the sum of the character x ↦ e(⟨μ/2^k, x⟩) of the finite group 2O/2^kΛ. It is the group's order when μ/2^k lies in (2O)* = ½O*, that is when μ ∈ 2^(k−1)O*, and 0 otherwise.
- In the first case, r ↦ e(⟨μ/2^k, r⟩) is an additive character λ of O/2O = F₄. The sum over r is the Gauss sum Σ ψ(r)λ(r) over F₄^×.
- That sum is 0 when λ is trivial, that is when μ ∈ 2^kO*, because ψ is not trivial. It has absolute value √4 = 2 otherwise.
- Times c⁻² and the order 4^k of 2O/2^kΛ, this gives |G| = 2. ∎

*Corrected on 2026-12-29, the day it was written.* This page said first that G(2^k, μ) = 0 for k ≥ 3, from five modes checked by machine. That is false for μ ∈ 4O* (for example the modes (0, 16) and (8, 0), whose factor at 2 sits at 2³). The five modes happened to lie outside 4O*. The theorems stand, with W₂ as above: the sum at 2 is still finite for each μ, and § 5's bound takes the growth of k(μ) into account.

*Checked:* (c) the closed form against the direct sum over the cosets, for six modes at s = 2.5 and the constant term at s = 3.5, both to 10⁻⁶.

## 5. The continuation to s = 0

L(χ, 1 + s) has no zero where σ > 0, since its Euler product converges absolutely there. At s = 0 its value is L(f, 2) = 0.7372930 (= π/4.2609826), which is not 0 (this is also Hecke's theorem on the line σ = 0). So there is an ε > 0 with L(χ, 1 + s) ≠ 0 for |s| < ε.

Let **D = {σ > 0} ∪ {|s| < ε}.** It is open, connected, and contains both s = 0 and the half-plane σ > 1.

**Theorem 3.** With A and B taken from Theorem 2, the right side of Theorem 1 converges absolutely, with all its derivatives in z and t, uniformly on compact subsets of H³ × D. It defines a smooth 1-form Ẽ(P, s), holomorphic in s on D, equal to E(P, s) for σ > 1.

*Proof.* Fix a compact K ⊂ D and t ≥ t₀ > 0. Then:
- **W₂.** By Lemma 3, |W₂(μ, s)| ≤ |G(1, μ)| + 2 · 4^(k(μ)|σ|). Here |G(1, μ)| ≤ 4, since G(1, μ) is a sum of four terms of modulus 1, and 4^(k(μ)) ≤ 3|μ|², since a μ ≠ 0 in 2^(k(μ)−1) O* has |μ| ≥ 2^(k(μ)−1) · 2/√3. So W₂ grows at most polynomially in |μ|, uniformly on K.
- **D_s.** |D_s(ν̄)| is at most the number of divisors of ν̄ times N(ν̄)^(|σ|), so it grows at most polynomially in |μ|.
- **1/L.** 1/L(χ, 1 + s) is bounded on K, and 1/Γ(2 + s) is entire.
- **Bessel functions.** |K_ν(y)| ≤ K_(Re ν)(y), from K_ν(y) = ∫₀^∞ e^(−y cosh u) cosh(νu) du. For y ≥ y₀ this is at most C e^(−y/2), uniformly in ν on compact sets.
- **The modes.** Every μ ≠ 0 in Λ* has |μ| ≥ 1/(2√3), so the μ-th mode is at most C_K |μ|^m e^(−π|μ|t). That is summable uniformly for t ≥ t₀.
- **Derivatives.** Derivatives in z bring powers of |μ|. Derivatives in t bring K_(ν±1), by K_ν′ = −(K_(ν−1) + K_(ν+1))/2. The same bounds hold.
- **The constant term.** L(χ, s) = L(f, s + 1) is entire because f is a cusp form, W₂(0, s) is a polynomial in 4^(−s), and 1/(1 + s) is holomorphic on D.
- **Holomorphy.** A uniform limit of holomorphic functions is holomorphic. ∎

**Corollary.** For every γ ∈ Γ, γ*Ẽ(s) = Ẽ(s), and d*Ẽ(s) = 0, for every s in D.

*Proof.* At a fixed P, each side is holomorphic in s on the connected set D, and they agree for σ > 1 (§ 2). ∎

## 6. Its value at s = 0

**Theorem 4.** Ẽ(·, 0) = 2 dx + 2 dψ, where ψ = Σ_(μ ≠ 0) c_μ t K₁(2π|μ|t) e(⟨μ, z⟩) and

> c_μ = (iπ / 4√3) [ (μ̄/|μ|) A₀(μ) + (μ/|μ|) B₀(μ) ],  A₀(μ) = W₂(μ, 0) D₀(ν̄) / L(f, 2).

This is THE_EISENSTEIN_SERIES.md's formula, with Z(μ) = A₀(μ). Each mode of ψ is harmonic.

*Proof.*
- **The constant term.**
  - A₀(0) = W₂(0, 0) L(χ, 0)/L(χ, 1), with W₂(0, 0) = −2 (Lemma 3, and eisenstein_check.py, check 4).
  - L(χ, 0)/L(χ, 1) = L(f, 1)/L(f, 2) = √3/π. Indeed, with Λ(f, s) = (√12/2π)^s Γ(s) L(f, s) = Λ(f, 3 − s), Λ(f, 1) = Λ(f, 2) gives L(f, 1) = (√12/2π) L(f, 2).
  - So the c ≠ 0 part of the constant term is −(π/4√3)(−2√3/π)(dz̄ + dz) = dx, and with t⁰ dx the constant term is 2 dx.
  - It has no dy part, because A₀(0) is real.
- **The modes.** At s = 0, Ψ̂₀(μ, t) e(⟨μ, z⟩) is d of h_μ e(⟨μ, z⟩) with h_μ = −2πi μ̄ t K₁(2π|μ|t)/|μ|. Ψ̂*₀ is d of the same with h*_μ = −2πi μ t K₁(2π|μ|t)/|μ|.
  - This follows from ∂_z e(⟨μ, z⟩) = πiμ̄ e(⟨μ, z⟩), ∂_z̄ e(⟨μ, z⟩) = πiμ e(⟨μ, z⟩), and (tK₁(βt))′ = −βtK₀(βt).
  - So E_μ(t, 0) e(⟨μ, z⟩) = d[2 c_μ t K₁(2π|μ|t) e(⟨μ, z⟩)], with c_μ as stated.
- **Harmonic.** t K₁(2π|μ|t) e(⟨μ, z⟩) is harmonic: t²(∂_x² + ∂_y² + ∂_t²)u − t ∂_t u = 0. ∎

*Checked:* (e) every component, dz, dz̄ and dt, of ½E_μ(t, 0) against d(c_μ t K₁ e) with eisenstein_check.py's own c_μ; the constant term 2 dx; and the Laplacian, symbolically.

## 7. Why it is dφ (step 8)

**Theorem 5.** dφ = ½ Ẽ(·, 0). So φ's coefficients are the c_μ of Theorem 4, and c₀ = −iπ/L(f, 2).

*Proof.*
1. **F is harmonic, and Γ shifts it by a homomorphism.** Let F = x + ψ. The series converges on all of H³ (Theorem 3), and dF = ½Ẽ(·, 0) by Theorem 4.
   - dF is Γ-invariant by the Corollary, so F∘γ − F has derivative 0. It is therefore a constant χ′(γ), and χ′ is a homomorphism Γ → R.
   - F is harmonic, since d*dF = ½ d*Ẽ(·, 0) = 0.
2. **H = F − φ is Γ-invariant.** H is harmonic, and H∘γ − H = λ(γ) with λ = χ′ − χ a homomorphism.
   - λ(A) = 0: translation by 1 adds 1 to x, and ψ and φ − x are unchanged.
   - B = gAg⁻¹ with g = A B⁻¹ A⁻¹ B (eisenstein_s.py (f)), so λ(B) = λ(A) = 0.
   - Γ = ⟨A, B⟩, so λ = 0, and H is Γ-invariant. It is a harmonic function on M = Γ\H³.
3. **H is constant.** H is bounded on M: in the cusp, F − x and φ − x are bounded, and the rest of M is compact.
   - The average of H over a horosphere is harmonic in t alone, so it is a + bt², and boundedness gives b = 0.
   - The rest of H decays like e^(−2π t/(2√3)).
   - Let M_T be M cut at height T. Then ∫_(M_T) |dH|² = ∫_(∂M_T) H ∗dH, and on the horosphere at height T this is at most sup|H| · sup|∂_t H| · 2√3/T, which tends to 0.
   - So dH = 0, and H is constant. ∎

*Two remarks.*
- Translation by 2√−3, the longitude, adds nothing to F, as χ of the longitude is 0.
- The series made from t^s dy has constant term 0 at s = 0: the series cannot make a form with a period along the longitude. This is b₁ = 1 seen from inside the proof.

## 8. What is still not written

- **The local factors at the odd primes by hand:** facts 2 and 3 of § 4, multiplicativity and the Ramanujan sums. The machine checks them; the hand argument is the one of Lemma 3, with a Ramanujan sum in place of the Gauss sum, and is not yet written. *This is the gap that is left.*
- **That the formula is B1295's S(ν) for every ν,** and not only the 572 modes up to norm 400. Both sides are multiplicative in the odd part of ν.
- **Whether it is known.** The record has not looked. Eisenstein cohomology of Bianchi groups is classical (Harder), and the shape of these coefficients is what it gives. If it is in a book, what is this record's is the identification for this one manifold: the character of order 3 at 2, and the number.

*0 of 19. No identification moves, and none is made.*
