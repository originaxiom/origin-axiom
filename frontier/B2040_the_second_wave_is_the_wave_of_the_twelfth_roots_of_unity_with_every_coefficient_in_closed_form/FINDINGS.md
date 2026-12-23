# B2040 — The second wave is the wave of the twelfth roots of unity, with every coefficient in closed form

**Verdict: PROVED for its checks** (the closed form against 76 coefficients of an independent solver, phases included, and by itself against the group's law; data-free). Main, 2026-12-23. It answers the question B2038 left. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /twelfth root|zeta_?12|Hecke character|dihedral form|automorphic induction/: 28 of 1781 arcs on main match (NEGATIVE 1, OPEN 11, PROVED 16); 1 register rows match (QUEUED 1)`, none on a zero mode.
- **What the record already holds:** B2038, the second wave: one zero mode of the Dirac operator on the figure-eight complement with values in the doublet of 2T with the meridian's sign; its first coefficients in size, not explained. B2035, the first wave.
- **The literature:** forms attached to a Hecke character of a quadratic extension (Hecke, Maass; Jacquet and Langlands for the general statement); standard. That such a form has eigenvalue zero needs a character whose infinite part has weight (1, 0), and
  that needs the units of the extension to be real up to roots of unity: the extension then contains a real quadratic field. The searches of 2026-12-23 found no use of it on this space.

## The result (`verification/twelfth.py`)

Let K = Q(sqrt-3), the field of the figure-eight, and L = K(i) = Q(zeta_12). The wave's frequencies in the cusp are k = (pi/3) kappa, with kappa in Z[sqrt-3] and kappa = -1 or +1 modulo 2 sqrt-3, one class for each of the bundle's two components. The coefficient at kappa is

  c(kappa) = |kappa|^(1/2) · sum of the conjugate of chi(lam) lam / |lam|, over lam = a + b i with a, b in Z[w] and a² + b² = kappa,

one lam for each class modulo the units of relative norm 1, which i and 2 + sqrt3 generate. The character chi has two parts: one of order 8 on the nonzero residues of Z[zeta_12] modulo sqrt-3, a field of nine elements, and a sign modulo 2.

- **Against B2038's solver:** 76 coefficients, 32 of them not zero, agree with their phases to 2e-8, the solver's own accuracy there.
- **By itself:** the series, 244 terms, transforms under the figure-eight's second generator as a section of the bundle to 9e-12. No solver enters.
- **In plain numbers:** at a frequency whose norm is a prime p = 1 mod 12, the squared size over the first is 2 sqrt(p) + 2a, where a² + b² = p, 3 divides b, and a = 1 mod 3. At 13 it is 2 sqrt13 - 4; at 37, 2 sqrt37 + 2; at 5 (norm 25), 18. At primes of norm 7 mod 12 it is zero.
  The a + b i are Gaussian integers.

## What it means

- **Both waves of the figure-eight's small bundles are now exact,** and each belongs to a quadratic form over the Eisenstein integers: x² for the first, x² + y² for the second.
- **The field of the second is the one that holds both the Eisenstein and the Gaussian integers,** the rings of the figure-eight and of the Borromean rings (B2035).
- **Which extensions can carry such a wave:** the biquadratic ones, K(sqrt d) with d positive. Unramified outside 2 and 3, the primes of the figure-eight's two smallest reductions, there are exactly three, with d = 2, 3 and 6. The second wave is d = 3. So there is one neutral kind (the form x²) and three others, and
  the four are the classes 1, -1, 2, -2 of the numbers K sees at 2, a group of the same shape as the fibre's four spin structures. **Status: a lead, noticed after the result.** The waves for d = 2 and d = 6 have not been computed, nor the bundles they sit in. That three kinds have to do with three generations is a question.

## Not claimed

- A written proof of automorphy. The general theorem supplies one once the character's conductor is matched to the bundle; here the match is by computation.
- That every zero mode of the figure-eight is of one of these kinds.
- Any coupling, or any size.

## What it leaves

1. The waves for d = 2 and d = 6, and their bundles, at the next level of the prime 2 (P-889; the agy lane hears that level independently, M48).
2. The integrals that join the waves, which unfold to L-values now that both waves are in closed form (P-888).
