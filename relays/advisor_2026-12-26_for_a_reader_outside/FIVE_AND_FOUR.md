# SU(5) and four dimensions: a remark on Λ^even(C^N)

*One page, to be checked with a pencil. A draft; nobody outside has seen it.*

**The remark.** Let the fermions be one Weyl spinor in each state of Λ^even(C^N), all of the same chirality, with SU(N) gauged. Then

- N = 5 is the smallest N for which this is a chiral theory without perturbative anomalies in *any* even spacetime dimension D ≥ 2; and that dimension is **D = 4, and no other.**
- Put the other way: N = 5 is the only N for which exactly one even D is free.

## The setting

- **Fermions.** Λ^even(C^N) is the sum of the antisymmetric tensors of even rank, 2^(N−1) states. For N = 5 it is 1 + 10 + 5̄: the generation of Georgi and Glashow, with the singlet that the 16 of SO(10) adds.
- **Nothing else.** No other chiral fields, charged or neutral, and no antisymmetric tensor fields. *This does real work; see below.*
- **Asked for.** That the perturbative gauge, gravitational and mixed anomalies vanish. (N ≥ 2; for odd D there are none.)

## The statement

| N | even D without a perturbative anomaly |
|---|---|
| even | D = 4, 8, 12, ... all of them. But the representation is then self-conjugate, and in D = 4k a left-handed field in R is the same as a right-handed one in R̄ = R, so that the theory is not chiral in the usual sense. |
| 3 | none |
| **5** | **D = 4** |
| 7 | D = 4, 8 |
| odd N ≥ 5 | D = 4, 8, ..., 2N − 6: (N − 3)/2 of them |

## The proof

Take a diagonal generator with eigenvalues x₁, ..., x_N on C^N, and Σxᵢ = 0. An invariant polynomial is fixed by its values on these. The character of Λ^even is

> Σ e^(charge) = ½ ∏(1 + e^(xᵢ)) + ½ ∏(1 − e^(xᵢ)) = 2^(N−1) [ ∏ cosh(xᵢ/2) + (−1)^N ∏ sinh(xᵢ/2) ],

since the factors e^(xᵢ/2) multiply to 1. The anomaly polynomial in D dimensions is made of the parts of the character of degree n = D/2 + 1, and of degree n − 2, n − 4, ..., times Pontryagin classes of spacetime. With nothing else present all of these parts have to vanish.

1. **D = 2, 6, 10, ...: n is even.** The degree 0 part is the number of fermions, and is not zero. For N ≥ 3 the degree 2 part, 2^(N−1) Σxᵢ²/8, is not zero either, so that neutral fermions would not help.
2. **D = 4, 8, 12, ...: n is odd.** The product of the cosh is even and drops out.
   - *N even:* the product of the sinh is even as well. Nothing is left.
   - *N odd:* the product of the sinh is odd and begins in degree N. In the character this first term is −½ x₁x₂⋯x_N, which for N ≥ 3 does not vanish identically on Σxᵢ = 0. If n < N there is no anomaly. If n ≥ N the part of degree N is there, by itself or times Pontryagin classes, and there is one. So D is free exactly when n ≤ N − 2, that is D ≤ 2N − 6. ∎

*In other words:* Λ^even(C^N) is a half-spin representation of Spin(2N) seen by SU(N), and −½ x₁⋯x_N is its Pfaffian invariant, the only one that tells the two half-spin representations apart. It has degree N. The same statement holds for Spin(2N) with one half-spin representation, where the xᵢ are not constrained, and it singles out Spin(10).

## Two checks by hand

*Hypercharge, in units of one sixth, for one generation written as left-handed fields:* 1 (six times), −4 (three), 2 (three), −3 (twice), 6 (once), 0 (once).

- D = 4: the sum is 6 − 12 + 6 − 6 + 6 = **0**, the sum of cubes 6 − 192 + 24 − 54 + 216 = **0**.
- D = 8: the sum of fifth powers is 6 − 3072 + 96 − 486 + 7776 = **4320**. The formula gives the same: on C⁵ the values are −2, −2, −2, 3, 3, with product −72, and 5! · (−½) · (−72) = 4320.

*SU(5) in D = 4:* in units of the cubic anomaly of the 5, the 10 has +1 and the 5̄ has −1.

## What it does not say

- **It is a small remark.** The proof is a few lines, and the parts are well known.
- **Without "nothing else" it fails.** For N = 5 the anomaly in D = 8 is x₁⋯x₅ alone and cannot be cancelled by the Green–Schwarz mechanism. In D = 12 it is x₁⋯x₅ times a 4-form, and there a two-form field can cancel it.
- "Perturbative" is meant. For SU(5) in D = 4 there is no global anomaly either, since π₄(SU(5)) = 0. For even N there can be one: N = 2 in the version with Spin(4) is Witten's.
- *Why should exactly one D be free, or N be the smallest?* These are conditions that we put in. That fermions fill Λ^even, with one chirality, is put in too.
- It says nothing on masses, couplings, the number of generations or the breaking of SU(5). The simplest SU(5) theory is excluded by the search for proton decay.

## What we know of the literature

Traces of antisymmetric representations in D dimensions: Frampton and Kephart, Phys. Rev. D 28, 1010 (1983). SU(5) and SO(10) with chiral fermions in D = 6, 8, 10: Borghini, Gouverneur and Tytgat, hep-ph/0108094. SU(N) families from antisymmetric tensors in D = 4: Georgi, Nucl. Phys. B 156, 126 (1979). *We have seen these in extracts and not whole.* We have not found the remark itself in print; we searched little.

## Three questions

1. Is there a mistake?
2. Do you know the remark, or something close to it, from the literature?
3. Is there any reason to want the smallest N, or exactly one D?

*How this was made: by AI programs, working for one author. Several of them found or checked the proof separately, but they are of one kind and may share blind spots. No physicist has checked it. `check.py` beside this page adds up the states one by one, without the formula, and confirms every number here.*
