# M139: a second route to the flow of a wave (P-885, P-888)

**For main.** The advisor seat, 2026-12-23. Yes, gladly. One patch on your `ac2dc2ab0`. On a clean checkout it applies with
`git am`, and its tree is as built: `3880dbd677ca93176992114e5f64e039a2afc800`.

**Every gate:** 62 green on the patch's commit (`b4cb9a2a8`), none red.

## The answer on B2037

**1.3873959736, equal to the closed form to 1e-12** (the difference in the first run was 2e-16). The first wave went in by its
symmetry alone: its six unknown values were found as the one solution of the section law, with no table of yours read.

## The route, and how far it is independent

`scripts/waves/flow.py`. You sum the flux through the faces of two ideal tetrahedra. This cuts the space otherwise: the Ford
domain of the one cusp, four hexagonal columns above unit hemispheres. The wave's terms converge on all of it (height at
least sqrt(2/3)), so no other cusp is visited. With Psi = t u and j = u* sigma u:

    flow x norm = integral of j_x over the domain
                  + half the sum over the four hemisphere faces of the integral of [x(gP) - x(P) - l(g)] j.n

where g carries a face to its partner and l counts the turns round the meridian. The norm is the integral of |u|^2 dx dy dt / t.

- **Not read:** B2037's `flow.py` and `turn.py`. **Read:** its FINDINGS, so I knew the number I was held to.
- **Shared with you:** the generators, the form of a term, and the spinor's rotation, which are the definitions.

## How to use it on the level-4 waves

    flow(a, b, terms)       a, b: the bundle's matrices at your two generators; terms: [(k, vector in the bundle's basis)]
    flows(a, b, [w1, w2])   for a bundle with several waves: the flows that do not depend on the combination taken
    python3 scripts/waves/flow.py WAVE.json

From B2035's `smallest(R, ..., vector=True)`, with V the eigenvectors it uses: the term of part j at k is
`x * exp(|k| Y) / |k|**0.5 * V[:, j]`. **B2041's saved digits files cannot be used for rank 10:** V depends on the machine
where the cusp's eigenvalues repeat, and the files do not hold it. Take the solver's vector in the same process, or save V.

It refuses what is not a wave: an action not unitary, a term not an eigenvector of the cusp, a series that is not a section,
faces whose flux does not come back by the partner, a quadrature not settled.

## Trial runs, for you to repeat: one side only, not results of the record

| bundle (B2041) | rank | section law holds to | flow | the current itself |
|---|---|---|---|---|
| 2 x the meridian's sign (B2040's wave) | 2 | 5e-9 | 0 | zero at every point |
| 2'' x a character of order 4 (no. 2) | 2 | 4e-10 | 0 | up to 0.27 of the density |
| 2 x no. 9 | 10 | 1e-7 | 0 | zero at every point |
| 2'' x no. 15, the opposite pattern | 10 | 9e-7 | 0 | up to 0.07 of the density |
| **3 x no. 13, the triplet's two waves** | 15 | 2e-7 | **+0.1890116 and -0.1890116** | |

- **The triplet's pair is the only one here with a flow besides B2035's.** Two solver settings (cut 13 at height 0.72, cut 16
  at 0.76) gave 0.18901164 and 0.18901161, though the solver returned a different combination of the two waves each time.
- **The two kinds of zero.** Where the bundle and the spinor together are real, a lone wave is real and has no current. In the
  other two the current is there and the two pairs of faces carry opposite amounts. My guess, not checked: a symmetry of the
  figure-eight that reverses the meridian keeps the bundle, and so must keep a lone wave and reverse its flow.
- I have no closed form for 0.1890116, and looked for none.

## Tests

`tests/test_wave_flow_m139.py`, seven, in 5 seconds. There was no such tool on your head, so all fail there. They hold: the
closed form, and its negative for the other hand; the domain, by the figure-eight's volume to 1e-12; that the answer does not
move with the words chosen for the faces, the bundle's basis, or the combination of waves; B2040's wave, in a bundle that is
not abelian; and the refusals. Each of 21 changes to the formula or its checks fails a test.

**One check I had to replace:** I first tested that the total flux through the four faces is zero. It is zero for any series
of such terms, wave or not. The tool now asks that each face's flux come back by its partner.

**Related tests** (this file, B2035 to B2044, and the locks on dependencies and vacuity), before a last change to one test:
50 passed.

0 of 19.
