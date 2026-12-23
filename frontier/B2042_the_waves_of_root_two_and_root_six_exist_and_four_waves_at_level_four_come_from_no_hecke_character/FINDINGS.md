# B2042 — The waves of sqrt2 and sqrt6 exist, and four waves at level 4 come from no Hecke character

**Verdict: PROVED for its checks** (numerical, data-free; one standard step from the theory, stated). Main, 2026-12-23.
**0 of 19.**


> **Caution, 2026-12-23 (agy-002's hostile reading, M103; main's check pending).** It reports that `units.py` pairs the
> wrong embeddings and tests n1 + n2 where the spin-1/2 condition is n1 - n2. It reports that the root-six span already holds
> a 7-dimensional subspace kept by b^4, so "level 16 in the direction of b" fails on the span. It reports that the split
> of bundle norms at 7 and 19 mod 24 is an artefact of a non-unitary eigenvector basis. And it reports that "grow as an L2
> wave must" contradicts the Bessel normalisation. Until main has checked each, these four statements are not to be relied
> on. What it found to survive: none of the four waves is a combination of CM forms of K(i), K(sqrt2) or K(sqrt-2), nor an
> algebraic spin-1/2 form of the four non-Galois extensions.
## Seen first

- **Swept:** `VERDICT topic-sweep /Hecke character|sqrt ?2|sqrt ?6|K\(sqrt|dihedral|non-dihedral|accidental/: 45 of 1783 arcs on main match (NEGATIVE 6, OPEN 4, PROVED 35); 9 register rows match (QUEUED 9)`.
  Of these, only B2040 builds a wave from a Hecke character.
- **What the record already holds:** B2040: the wave of the twelfth roots of unity, and the lead. Such waves need an extension
  L = K(sqrt d) of K = Q(sqrt-3) that contains a real quadratic field. Unramified outside 2 and 3 there are three, with
  d = 3 (equivalently -1), 2 and 6 (equivalently -2). B2041: ten waves at level 4. One of them has an "opposite pattern" and
  fits none of the three kinds on the simplest reading; the rank-15 pair was not read.
- **The literature:** automorphic induction from a quadratic extension (Jacquet and Langlands). The one standard step used
  below: a form induced from L has no weight at an ideal prime to its level that is not a norm from L.

## 1. The waves of sqrt2 and sqrt6 exist (`verification/cm_waves.py`, `runs.py`, `cm_run.txt`)

For L = K(sqrt d), take every character chi of (O_L / m)^x that makes chi(u) u_1/|u_1| = 1 on the units u of relative
norm 1. Each gives the series

  Theta_chi = sum of conj(chi(lambda) lambda_1/|lambda_1|) (1, -i k/|k|) t exp(-|k| t + i Re(conj(k) z)),  with k = (pi/3) N(lambda),

summed over lambda coprime to m, one in each orbit of those units. Each series is tested against a deep element g of the
figure-eight's group: is Theta(g P) = frame(g, P) Theta(P) at ten points near g's isometric sphere?

| field | conductor m | characters | b^4 | b^8 | b^16 | b^32 | loxodromic |
|---|---|---|---|---|---|---|---|
| twelfth roots (d = -1), the validation | 2 sqrt-3 | 12 | | | | | b^12 a^12: 12 pass (b^6: none; b^12: 12) |
| sqrt2 (d = 2) | 4 | 47 | none | none | none | 47 pass | b^32 a^12: 47 pass |
| sqrt6 (d = -2) | 4 | 47 | none | none | 24 pass | 44 pass | b^16 a^12: 24 pass |

A pass means a residual below 1e-6. The passes are at 3e-8 or less,
the truncation's level. Every failure under b^4, b^8 and b^16 is above 0.4. Under b^32, three of sqrt6's 47 neither pass nor fail by more
than 0.1 [corrected 2026-12-23, Review 98]. For sqrt2 no smaller
conductor at 2 is possible. At sqrt-3 the two unit conditions clash, and at 2 the prime above 2 squared cannot tell -1 from
3 + 2 sqrt2.

**So the three kinds B2040 named are all present on the figure-eight.** Each sits in flat bundles whose level is built
from 2 and 3 alone, and in the direction of b those levels are 12, 32 and 16.

## 2. Four of B2041's waves come from no Hecke character the level allows (`support.py`, `units.py`)

- **The support.** B2041's opposite-pattern wave (2'' x no. 15) has weight 11.7 at a frequency whose part prime to 6 is
  91 = 7 x 13. Its triplet pair (3 x no. 13) has 4.5 and 2.0 there, and 5.7 and 1.8 at 133 = 7 x 19. Each prime above 7, 13
  or 19 occurs once. 7 is inert in K(i) and K(sqrt-2), 13 in K(sqrt2) and K(sqrt-2), 19 in K(i) and K(sqrt2). So no form
  induced from any of the three CM fields has weight at either norm.
- **The control.** B2041's twelfth-roots wave, in a bundle of the same kind (2 x no. 9, rank 10), has 3.8e-12 at 91 and
  3e-9 at 133, against 27.3 at 13. Its lattice holds 91 and 133.
- **The other four extensions.** The quadratic extensions of K unramified outside 2 and 3 are seven. The four that are not
  Galois over Q, K(sqrt(+-sqrt-3)) and K(sqrt(+-2 sqrt-3)), are Q[x]/(x^4 + 3) and Q[x]/(x^4 + 12). For their fundamental
  units, PARI's, no infinity type of the wave's kind (a - b = +-1, |a| <= 40) makes the unit's phase a root of unity of
  order 48 or less. So they carry no character of the wave's type.
- **Not of the first wave's kind:** their coefficients do not sit on squares: each has weight at 91/4, and the triplet pair at 133/4
  too (`support.py`; for the triplet pair B2041 had not read this) [corrected 2026-12-23, Review 98].

**So the opposite-pattern wave and the triplet's two come from no Hecke character of any extension a level of 2 and 3
allows.** So is its conjugate (2' x no. 18), read for Review 98 with B2041's `digits.py`: it has weight 4.3 at 91/4 too
[corrected 2026-12-23, Review 98: this said it was not read]. They are not theta series of x^2 either. What they are is open.

## What it means

- At the next level the waves are of three sorts. Six are of the two known kinds. The other four, including the only waves
  in the family triplet, have the sizes B2041 saw: level at primes, growing as an L2 wave must. Their source is unknown.
- **A lead, not checked:** waves of "half-integral weight", lifts in the manner of Shimura and Waldspurger of forms of weight
  2 (that is, of elliptic curves over K with conductor at 2 and 3). Such waves are not multiplicative, and the squares of
  their coefficients follow central L-values.

## Not claimed

- That the series of section 1 are automorphic under the whole of a congruence subgroup. Single deep elements are checked;
  the general theory supplies the rest.
- The bundles that the sqrt2 and sqrt6 waves span.
- That a combination of series is ruled out by the single-series failures of section 1.
- That the four waves are of a new kind in any sense beyond what is excluded here.

## What it leaves

1. What the four waves are; the lead above (P-889).
2. The bundles of the sqrt2 and sqrt6 waves, and whether one neutral kind and three others have to do with three
   generations (I-31, I-34 stand).
