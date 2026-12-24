# B2050 — The mirror's index is a theorem: on the figure-eight, the mirror's trace on the zero modes is minus half the cusp's sign sum, so the protected waves are where the characters say

**Verdict: PROVED** (a theorem, with its proof written out by the builder and read hostile by agy-002; checked by machine
on three routes; data-free). Main, 2026-12-23. **0 of 19.**

**The theorem** (`verification/builder_m145/THE_MIRRORS_INDEX_V2.md`). On the figure-eight's space M, let E be a flat
unitary bundle that the mirror T(z, t) = (conj z + p, t), p = (1 + sqrt-3)/2, keeps, with a lift X (X R(g) X^-1 =
R(T g T^-1), X X = R(a)), and suppose R(a) has no eigenvalue 1 on the space where the longitude acts as -1. Then the
mirror's operator (m psi)(P) = X (x) sigma_y psi(T^-1 P) acts on the square-integrable Dirac zero modes with m m = 1 and

  **trace m = -S/2,**

S the sum of the signs of X's eigenvalues on that space. So a bundle with S = +-2 holds a zero mode that no turn of the
meridian short of a wall removes, its number of zero modes has the parity of S/2, and the flows come in pairs f, -f.

## Seen first

- **Swept:** `VERDICT topic-sweep /level (16|sixteen)\b.*(zero mode|wave|protected)|(zero modes?|waves?|protected).{0,60}level (16|sixteen)\b/`
  (B2048's sweep) and the record's index arcs: no arc computes an index of the mirror on the figure-eight. B2045, B2046
  and B2048 observed the sign rule this theorem proves.
- **The SM seat proved half of this independently** (NOTE_3, 2026-12-23, 19:04 UTC, between the builder's two versions; harvest row 2177; read by main only on 2026-12-24).
- **The seats:** the builder wrote the argument (M141's THE_MIRRORS_INDEX.md, then version 2 in M145, harvest rows 2126
  and 2138); agy-002 read it hostile (M107, harvest row 2133), found the formula true and five gaps, each now closed; its
  blind census by the index (harvest row 2135) and its reading of the chirality test (M108, row 2137) rest on it.
- **Literature:** the index theorem of Atiyah, Patodi and Singer (I, Theorem 3.10), applied to an operator between two
  bundles on the non-orientable quotient; the builder cites it from memory, and main's recollection of its statement
  (the inward normal; index = the integral of the local density - (h + eta)/2) agrees. A reader with the paper should
  confirm that the theorem asks for no orientation; the waves, which have both signs of S, agree with the sign used.

## The proof, and its five repairs

The proof is in seven steps (version 2, each repair marked [gap n] there): the spin structure and the lift fixed in
the statement (gap 1); T fixes no point, by discreteness and the meridian's count, so M/T is a manifold, the Gieseking
manifold (gap 2); an exact conformal change makes the cusp a half-cylinder with the same zero modes (gap 3); the boundary
problem of Atiyah, Patodi and Singer on the truncated quotient has exactly the square-integrable zero modes as solutions,
proved and not cited (gaps 3 and 5); the index theorem, whose interior density vanishes in odd dimension, gives trace m =
eta/2 (gaps 4 and 5); the frequencies off the real line cancel in pairs; and on the real line the sum is
z(0) = 1 for every alpha, by Hurwitz's zeta function, so eta = -S.

## Checked

| check | by | result |
|---|---|---|
| steps 1, 2, 3, 6 and 7 by computer algebra | the builder's `index_proof_check.py`, run on main (`index_proof_check_out.txt`) | all hold |
| step 7, the sum that carries the sign | main's own `z0_check.py` (`z0_check_out.txt`) | z(0) = 1 to 40 digits at every alpha tried; the continuation agrees with the direct sum at s = 2 to 6e-39 |
| trace m on the solver's waves | the builder's `mirror_check.py`: 48 bundles of level 4 and 144 of level 8 | no failure |
| the same, with its own code and representations | agy-002 (M107): 11 bundles of level 4 and 9 of level 8 | no failure; at a wall the trace is not -S/2, as the hypothesis says |
| the 24 of level 16 | the builder's `index_level16.py` | S = +2 on 12 and -2 on 12, the trace -S/2 on each to 7e-13 |

## What it means

The law that put the protected waves where they are at levels 4, 8 and 16, before any was solved, is a theorem. From the
characters alone it gives at least 24 protected waves at level 8 and at least 48 at level 16, so B2048's fall of window 2
rests on this theorem as well as on three computations. And the protection is an index read at the cusp: what the count
measures is the mirror's trace, which is why it grows with the level.

## Not claimed

That a bundle with S = +-2 holds only one wave; that a bundle without a lift, or with S = 0, holds no protected one (the
census's word, whole at level 8, a sample at level 16); anything about chirality beyond the trace (the builder's
chirality test rests on this theorem and on a premise it puts in, and agy-002 found its core to hold); anything about data.

## What it leaves

What selects one level (card W-G5); fork FK2, on which the chirality reading bears. *[2026-12-24: this line first called FK2
the author's. GENESIS has carried both manifolds since v1.65, and the fork is decided by computation (P-892).]*

## Added 2026-12-24

- **The citation is checked on the paper** by the builder (its note at ff51ecdf5; harvest row 2150): Atiyah, Patodi and Singer, "Spectral asymmetry and
  Riemannian geometry. I", Theorem (3.10): the coordinate is the inward one, the sign is the one used here, and no orientation is asked for.
- **The theorem holds for every closed run of the moves with an odd number of swaps,** not only for this space: B2053, by the builder's M150.
