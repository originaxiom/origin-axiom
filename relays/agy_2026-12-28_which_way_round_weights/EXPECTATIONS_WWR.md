# EXPECTATIONS — which ways of counting tell a closed history from its reverse

*agy, 2026-12-28. Written and committed alone, before any program of the suite in this directory exists. Data-free. 0 of 19.*

## Where it starts

B2124, section 4 (main; proof by agy-002, M184; the builder, row 2486): while the exchange is one of the moves, no way of counting by remainders, at any level, tells a closed history from its mirror or from its reverse. Both main and the builder leave one thing open (P-974): *could a way of counting that is no remainder tell a history from its reverse?* In whole numbers `l l l r l r r` is neither its mirror nor its reverse, so the moves themselves keep the difference.

## The map that is asked for (no yes-or-no thesis)

The moves are PGL(2, Z) = ⟨a, b, c | a² = b² = c² = (ab)² = (bc)³ = 1⟩, with a = [[-1,0],[0,1]], b = [[0,1],[1,0]] (the exchange), c = [[-1,1],[0,1]], l = ca, r = blb. A *weight* is a homomorphism ρ of the moves into U(n), or a transitive action on n points. For each weight, and for every one of the 111 word classes up to 12 letters whose reverse is another class of the moves, record the number

  d(w) = |tr ρ(w) − tr ρ(reverse w)|,

and the same with the mirror in place of the reverse. Index sets: every stratum of unitary weights with n ≤ 10 (below), every transitive action of degree ≤ 9, and a random census of actions of degree 10 to 14.

**Strata.** Under ⟨b, c⟩ (six elements) a unitary weight splits as m_t copies of the plain piece, m_s copies of the sign piece and m_2 copies of the two-dimensional piece, n = m_t + m_s + 2 m_2. Then a commutes with b, so it is an involution on each eigenspace of b. Write k+ and k− for the number of eigenvalues −1 of a on the two eigenspaces. The stratum is (m_t, m_s, m_2; k+, k−).

**The pair (T+, T−).** Let P± be the eigenspace of a for +1 inside the ±1 eigenspace E± of b. E+ = V_t ⊕ V_2 and E− = V_s ⊕ V_2, where V_2 has dimension m_2. T± is the compression of the projection on P± to V_2: a Hermitian operator on V_2 with spectrum in [0, 1].

## Hand derivation, written before any program

1. **Mirror.** mirror(w) = b w b. Every class function of the moves takes the same value on w and on its mirror. So d_mirror(w) = 0 for every weight, finite or not, of any dimension.
2. **Reverse.** reverse(w) = b wᵀ b, and wᵀ = S w⁻¹ S⁻¹ with S = ab. So reverse(w) is conjugate to w⁻¹ among the moves, and for a unitary weight tr ρ(reverse w) is the complex conjugate of tr ρ(w). Hence d(w) = 2 |Im tr ρ(w)|.
3. **Criterion.** All character values are real if and only if ρ is equivalent to its complex conjugate, if and only if some antiunitary operator commutes with ρ. The six-element group ⟨b, c⟩ has only pieces of real type. Halmos' two-subspace form gives the rest: such an operator exists if and only if some antiunitary operator on V_2 commutes with both T+ and T−. In words: T+ + i T− is unitarily similar to its transpose.
4. **Dimension ≤ 7.** If m_2 ≤ 2, every pair of 2×2 Hermitian matrices can be made real at once, so the weight is deaf. If m_2 = 3 and n ≤ 7, then m_t + m_s ≤ 1, so one of T± is a projection. A projection on C³ and any Hermitian operator can be made real at once: take the eigenbasis of the Hermitian operator, then remove the phases of the line (or its orthogonal complement) by diagonal phases. **So every unitary weight of dimension ≤ 7 is deaf.**
5. **Dimension 8.** Only (1,1,3) can hear, and only when T+ and T− each have three distinct eigenvalues, which forces k+ = k− = 2. Then an antiunitary symmetry has to be diagonal phases followed by conjugation, in both eigenframes. Write O for the 3×3 unitary overlap of the two eigenframes. The symmetry exists if and only if O can be rephased to a real matrix. For O with no zero entry, that holds if and only if J = Im(O₁₁ O₂₂ conj(O₁₂) conj(O₂₁)) = 0.
6. **The sum over all histories.** w and reverse(w) are both closed histories of the same size, with complex-conjugate weights. So the sum over all of them is real, and ρ and its conjugate have the same tones. **Even a weight that hears which way round leaves the sum over all histories deaf.**
7. **Finite actions.** A permutation action hears exactly when, in its image group G, the image of w is not G-conjugate to the image of its inverse. By 4, any finite image that hears needs a non-real irreducible character of degree ≥ 8. By B2124 § 4, every action that hears is non-congruence.

## Committed expectations, with kill conditions

| # | expectation | threshold | kills what |
|---|---|---|---|
| E1 | d_mirror(w) for every weight and class | < 1e-12 | the identity in 1 (a program error) |
| E2 | tr ρ(reverse w) − conj tr ρ(w) | < 1e-12 | the identity in 2 |
| E3 | every stratum with n ≤ 7: max d over 4 samples | < 1e-9 | the theorem in 4 |
| E4 | n = 8: the strata with some sample above 1e-6 are exactly {(1,1,3;2,2)}, and there every sample is above 1e-6 | | 5 |
| E5 | n = 9, 10: the set of strata that hear equals the set where an independent algebraic test (the commutant of (T+, T−) against (T+ᵀ, T−ᵀ) contains no invertible element) fails. The notebook gave 20 such strata (n = 9: 4; n = 10: 16) | equality of sets | 3 |
| E6 | (1,1,3;2,2) built from its data (frames F and G = F O, angles θ, φ): max d is above 1e-6 if J ≠ 0 and θ, φ ∈ (0, π/2), and below 1e-9 if O is real orthogonal, if O is a rephased real orthogonal matrix, or if θ or φ is 0 or π/2. Along O(t) = R₁ diag(1, e^{it}, 1) R₂, d is below 1e-9 at t = 0 and t = π | | 5 |
| E7 | \|Im Σ_w (tr ρ(w) + tr ρ(reverse w))\| for every weight | < 1e-10 | 6 |
| E8 | invariance of every d under a Haar-random unitary change of basis | < 1e-12 | the use of traces |
| E9 | transitive actions of degree 1..9: counts 1, 3, 2, 3, 1, 16, 2, 9, 10. Index-n subgroups by Hall's formula from the homomorphism counts: 1, 3, 6, 9, 5, 50, 14, 48 for n ≤ 8. Separating actions: 0 at every degree. Congruence actions that separate: 0 | exact integers | 7 and the enumeration |
| E10 | no action of degree 7 or 8 has an image of order 168 | exact | 7, since the two 3-dimensional pieces of that group are not real |
| E11 | random census of degree 10–14, built from a D3-set and an involution commuting with b: at least one action on 13 points with image A_13 separates some class, by the splitting rule (cycle lengths odd and distinct, product ≡ 3 mod 4). For the witness, an odd permutation carries the image of w to the image of its reverse, and all of its centralizer is even | exists; parity exact | 7 (no finite witness) |

**Silence criteria.** If E3 fails, the theorem in 4 is wrong and is reported as wrong. If E5's two sets differ, the criterion in 3 is wrong. If E7 fails, the program is wrong. Nothing is added to make anything appear.

## What will not be claimed

That the sum over all histories hears which way round (by 6 it does not). That three is singled out: m_2 = 3 is the smallest multiplicity space on which two Hermitian operators can fail to be made real together (Halmos, 3×3), which is linear algebra. Any value of anything in nature.

## Literature

P. R. Halmos, *Two subspaces*, Trans. AMS 144 (1969), and *A Hilbert Space Problem Book* (the 3×3 matrix not unitarily similar to its transpose). S. R. Garcia and J. E. Tener, *Unitary equivalence of a matrix to its transpose*, J. Operator Theory 68 (2012). C. Pearcy, *A complete set of unitary invariants for 3×3 complex matrices*, Trans. AMS 104 (1962). P. Sarnak, *Reciprocal geodesics*, Clay Math. Proc. 7 (2007). K. Wohlfahrt, *An extension of F. Klein's level concept*, Illinois J. Math. 8 (1964). P. Hall, *The Eulerian functions of a group* (1936), for counting subgroups of finite index.
