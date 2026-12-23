# B2041 — At the next level of the prime 2, eight of 140 small bundles carry waves, ten in all

**Verdict: PROVED for its checks** (numerical: a census with a gap, every wave confirmed at a second setting, controls on
both sides; data-free). Main, 2026-12-23. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /Dirac[^.]{0,80}(mod 4|level 4|level-4)|(mod 4|level 4|level-4)[^.]{0,80}Dirac/: 0 of 1782 arcs on main match (none); 0 register rows match (none)`.
- **What the record already holds:** B2038, the level below. Over the 28 irreducible flat bundles through D_5 x 2T, zero modes
  sit in two: the trivial bundle (B2035's pair, one for each hand) and the doublet of 2T with the meridian's sign (B2040's
  wave). B2040's lead: such waves need an extension of Q(sqrt-3) containing a real quadratic field. Unramified outside 2 and 3
  there are three, by sqrt3, sqrt2 and sqrt6.
- **The literature:** as B2040's.

## The result (`verification/level4.py`, `confirm.py`, `digits.py`)

The figure-eight's group maps onto a group of order 320 in SL(2, Z[w]/4), 160 modulo -1. Its kernel to level 2 is 2^4, so
the image is 2^4 : D_5. It has 20 irreducible representations: four of dimension 1, four of dimension 2 and twelve of
dimension 5. With 2T's seven, through Z[w]/sqrt-3, they give 140 irreducible flat bundles, of rank 1 to 15. The group fixed
the list before any run. Each bundle was heard with B2035's solver at eigenvalue zero.

| bundle (2T x level 4) | rank | waves | first setting | second setting | the next value | kind |
|---|---|---|---|---|---|---|
| 1 x trivial | 1 | 2 | 4.8e-7 | 4.9e-8 | 0.92 | B2035's pair, one for each hand |
| 2 x the meridian's sign | 2 | 1 | 1.3e-6 | 3.0e-7 | 0.78 | B2040's wave |
| 2'' x a character of order 4 | 2 | 1 | 3.3e-6 | 2.2e-7 | 0.79 | the first wave's kind (below) |
| 2' x its conjugate | 2 | 1 | 3.3e-6 | 2.2e-7 | 0.79 | the conjugate of the last |
| 2 x a 5-dimensional (no. 9) | 10 | 1 | 4.4e-5 | 2.2e-5 | 0.56 | the second wave's kind (below) |
| 2'' x a 5-dimensional (no. 15) | 10 | 1 | 7.4e-5 | 1.8e-5 | 0.60 | the opposite pattern (below); open |
| 2' x its conjugate (no. 18) | 10 | 1 | 7.4e-5 | 1.8e-5 | 0.60 | the conjugate of the last |
| 3 x a 5-dimensional (no. 13) | 15 | 2 | 7.7e-5 | 2.0e-5 | 0.76 | not read |

- **Eight bundles carry zero modes, ten in all.** At the second setting (height 0.69, a cut 1.5 higher, finer points) every
  one shrinks, by 2 to 15 times, while the next value stays between 0.56 and 0.92.
- **The other 132 carry none.** Their smallest values are 0.306 or more at the first setting, and four controls hold at the
  second (0.30, 0.30, 0.57, 0.56).
- **The family triplet,** empty at level 2, carries two waves here.

## Which kind (`digits.py`: the coefficients in the cusp at two heights)

- **The rank-2 pair is of the first wave's kind.** Its coefficients sit only on squares: twice the frequency is lambda^2 or
  -3 lambda^2, with lambda in Z[sqrt-3] of norm 1, 7, 13, 19, 25, 31, 37 and 43 for lambda^2, and of norm 1, 3, 7, 9 and 13 for -3 lambda^2 [corrected 2026-12-23, Review 98]. The squared size, |c|^2, is proportional to the
  norm of lambda^2, with one constant on each part. The two heights agree to 1e-7 or better through norm 729/4, and to 1e-4 through 1849/4 [corrected 2026-12-23, Review 98]. So this is a
  theta series of x^2 again, at the next level.
- **The rank-10 wave in 2 x no. 9 is of the second wave's kind.** It has weight at the norms 1, 13, 25, 37, 49, 61, 73, 97, 109,
  157, 169, 181 and 193. These are the norms 1 mod 12 and 7 squared. It has none at the prime norms 7 mod 12 (7, 19, 31, 43,
  67, 79), each of which its lattice of frequencies holds. A zero is read only where the lattice has a point. That is the pattern of the field of twelfth roots of unity (B2040), now with a character of higher level at 2. A
  wave of sqrt2 would have weight at 7, and one of sqrt6 none at 13.
- **The rank-10 wave in 2'' x no. 15 has the opposite pattern.** It has weight at every prime norm 7 mod 12 below 700 (7, 19,
  31, 43, 67, 79, 103, ...). It has none at the prime norms 1 mod 12 that its lattice of frequencies holds (13, 109, 181 and 193;
  37, 61, 73, 97 and 157 are not in it). Its squared sizes take a few
  values that do not grow with the norm: 2.066 at 7, 31, 79, 103, 151, 199 and 271; 2.931 at 19, 43, 67, 139 and 307; nine times
  these at others. Here twice the frequency is half-integral, and its norm is read as the prime's. On that reading the wave is
  of none of the three kinds B2040 names. Twelfth roots would vanish at 7 and 19, sqrt2 at 13 and 19 mod 24, sqrt6 at 7 and 13
  mod 24. What it is, is open. Its conjugate, in 2' x no. 18, was not read separately.
- **The rank-15 waves' kinds are not read** in this arc.

## What it means

- Both known kinds recur at the next level, each in more than one bundle. Neither is a single wave.
- B2040's lead stands as it was. No wave of sqrt2 or sqrt6 is seen among the waves whose kind is read. One wave fits none of
  the kinds named, on the simplest reading of its frequencies. Before it counts as a new kind, its frequencies must be matched
  to ideals properly.

## Not claimed

- That the 132 carry no zero mode below the solver's resolution. The gap is a numerical fact at two settings, not a proof.
- The kinds of the two rank-15 waves, the kind of the opposite pattern's wave, or any closed form for the new ones.
- That level 4 exhausts anything.

## What it leaves

1. What the wave with the opposite pattern is, with its frequencies matched to ideals; the kinds of the two rank-15 waves (P-889).
2. A second derivation of this census (agy-002, M100).
