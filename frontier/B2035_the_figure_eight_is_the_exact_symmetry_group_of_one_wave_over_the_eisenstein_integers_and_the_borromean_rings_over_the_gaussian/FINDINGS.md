# B2035 — The figure-eight is the exact symmetry group of one wave over the Eisenstein integers, and the Borromean rings of the same wave over the Gaussian integers

**Verdict: PROVED for its checks** (the groups exact, in integers; the count of zero modes numerical, by a solver that uses no theta series; data-free). Main,
2026-12-23. The wave's formula is the agy lane's (its G2-1 of 2026-12-22). What is found here is where it lives and what keeps it. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /harmonic spinor|zero mode.*(m004|figure-eight)|Dirac kernel/: 0 of 1774 arcs on main match (none); 1 register rows match (DONE 1)`.
- **What the record already holds:**
  - **B940:** the Dirac operator on the figure-eight complement; its open item O2, a kernel candidate of dimension 2, left unsealed.
  - **B794, B734:** the figure-eight's group is a congruence group of level 4, of index 12 in PSL(2, Z[w]); modulo 2 its image is D_5.
  - **B731, B732:** its sister m003 has the same volume, level 2, and an image of order 5.
  - **B1955:** the knot's dihedral cover at 5, from which the record takes its five.
- **The literature, by searches of 2026-12-23:**
  - Theta functions on hyperbolic 3-space over Z[i], and automorphic functions for the Whitehead link and the Borromean rings: Matsumoto, Nishi and Yoshida (2006). Read here: Yoshida's
    note (Geom. Topol. Monogr. 13, 2008), which names the figure-eight only as one of the simplest cases, and Matsumoto's slides of 2005, whose generators are used below.
  - Not read: Matsumoto and Yoshida, "Invariants for some real hyperbolic groups" (Internat. J. Math. 13, 2002). It may bear on this.
  - The representation behind the wave is the odd half of the Weil representation of SL(2, C); standard (Kubota, Gelbart; cited, not read for this page).
  - Nothing found by these searches states either identification below.

## The wave

For a function phi on O/4 (O the ring of integers) with phi(-x) = -phi(x),

  Psi(z, t) = t · sum over x in O of phi(x) (x, x̄) exp(-pi |x|² t / (2 sqrt|D|)) e(Tr(x² z / (8 sqrt D)))

is a spinor on hyperbolic 3-space. Each term solves the massless Dirac equation. There are sixteen such functions up to scale, the theta characteristics at the prime 2: six odd (spinors) and ten even
(massless scalars). SL(2, O) permutes them up to eighth roots of unity. No parameter enters.

## The result

**1. Over the Eisenstein integers the odd wave is kept by the figure-eight's group and by nothing more** (`verification/waves.py`, exact).
- The two generators keep one odd wave, exactly, with its sign and phase. They keep no even one.
- That wave has 24 images under SL(2, Z[w]). The figure-eight's group has index 24 there. So it is the whole group that keeps the wave.
- The sister m003, of the same volume, does not keep it: elements of its group turn the wave by a quarter (`spaces.py`).

**2. Changing the ring changes the space** (`spaces.py`; the five rings with a Euclidean algorithm):

| ring, D | index in PSL | volume of the quotient | first homology | cusps | which space |
|---|---|---|---|---|---|
| -3, Eisenstein | 12 | 2.029883 | Z | 1 | **the figure-eight** |
| -4, Gauss | 24 | 7.327725 | Z³ | 3 | **the Borromean rings** |
| -7 | 12 | 10.666979 | Z² | 2 | not identified |
| -8 | 24 | 24.092184 | Z⁶ | 4 | not identified |
| -11 | 12 | 16.591300 | Z³ | 3 | not identified |

- For -4: the three generators Matsumoto prints for the Borromean rings, moved by diag(i, 1), keep an image of the wave exactly, and the volumes are equal. So the groups are the same.
- No element of finite order was found in any of the five (words to length 5).
- The groups that keep an even wave are larger in index (40 at -3) and are not the figure-eight's.

**3. On the figure-eight there are exactly two zero modes, one for each hand, and only in one of its two spin structures** (`dirac.py`, a solver with no theta series in it). The two smallest singular values fall to 1e-10;
the next is 0.9. In the other spin structure the smallest is 0.85. The formula's transformation law holds component by component to 6e-16, on all five rings. This settles B940's O2: the kernel is real, and it is this wave
and its mirror image.

## Before a selection is claimed (WORKING_RULES, 2026-11-12)

- **What is declared:** the ring, the form x², and odd against even. Given those, the space is FORCED: it is a stabiliser, found by a finite test that could have failed. The sister fails it.
- **What moves when a declaration is changed:** the ring moves the space. So this does not select the figure-eight from nothing. It turns "why this knot" (S02, S03) into "why this ring", CHOSEN. The Eisenstein ring is
  the one whose wave has the smallest quotient among the five; an extremum is not a selection by itself (B1905).
- **No hand is derived.** The two hands each have their wave, and the mirror exchanges them.

## Not claimed

- That the wave is matter, or that its space is physical space.
- Completeness of the kernel beyond the numerical count.
- The names of the spaces at -7, -8 and -11. The homology at every ring uses the published presentations of the Bianchi groups, whose relators were checked on matrices and whose completeness was not.
- Novelty: a specialist's search is owed.

## What it leaves

1. An independent computation (the web seat, M125).
2. The three unnamed spaces, and the rings without a Euclidean algorithm: is there a law?
3. What the wave does: B2036, B2037, B2038.
