# B4 — VERDICT: OPEN (from 2026-12-27: PROVED, see the last section)

*Genesis probe (2026-05-22). Its findings are `README.md` in this directory (written before the
FINDINGS/VERDICT convention). This file carries the verdict written 2026-09-02 under L196
(B1235 addendum) so the arc is readable by the hygiene locks (B1152) and the views; it adds no
claim beyond `arc_verdict.json`.*

## Verdict

**OPEN.**

BKL BILLIARD / GUTZWILLER / GOLDEN KASNER -- BOUNDED OBSERVATION, THE PROGRAMME'S MOST-CAVEATED MATERIAL (genesis probe, 2026-05-22; verdict written 2026-09-02 under L196). Computed: the figure-eight orbit is the shortest primitive modular-billiard orbit and the leading Gutzwiller term (37.8% share, ratio ~1.13 to the next -- first among equals, not dominant); u = phi gives golden Kasner exponents in geometric progression; Kasner's sum rules hold for every u. Derives NO selection principle: every Kasner solution solves vacuum Einstein; BKL is the near-singularity regime only; 'dominated by the shortest orbit' is semiclassical. Kept OPEN and fenced exactly as its README fences it (the legacy walk-backs are the reason).

## Note

genesis probe; every caveat load-bearing; no claim promoted

## Provenance

- authored_by: `genesis-probe-2026-05-22; verdict L196 (B1235 addendum, 2026-09-02)`
- depends_on: `[]`
- identifications declared: `[]` (the Identification Rule, B1231)
- the genesis README's own "honest verdict" paragraph is the source; L196 (docs/OPEN_LEADS.md)
  records why the verdict was written and what changed since 2026-05-22.

## Three sentences mended, 2026-12-27 (P-334; the builder)

- **On the billiard the figure-eight's orbit is not the shortest, and it is not primitive.** A billiard has mirrors. The golden step, [[1, 1], [1, 0]] with determinant - 1, is a glide along the same line, so that the ball is back, at the same place and in the same direction, after 2 log phi, half of 4 log phi. LR is that step taken twice. *On the modular surface, which has no mirrors, the sentence holds.* A ball followed by reflections shows it, and an orbit of trace 4, which needs its whole length, shows that the test can say no (`tests/test_stale_open_verdicts_fourth_part.py`).
- **The share of 37.8 per cent** left out orbits with words longer than ten. To trace 17 it is 36.8, and it runs to about 34. The "ratio of 1.13" beside it belongs to another weight, 4 log phi / root 5; by that weight the share has no limit and falls below 4 per cent at the same cut.
- **The Kasner exponents** are in a geometric progression by their sizes; the first one is negative.

## The label of this arc, 2026-12-27 (P-334; the rule for mixed arcs in docs/PRACTICES.md)

**The verdict was OPEN and is PROVED from this day.** OPEN is for an arc that settled nothing; a mixed one is labelled by what it established, and says what it left.
**ESTABLISHED:** The lengths, the weights and the Kasner exponents at u = phi are exact.
**UNSETTLED:** Any reason why nature should take that orbit: the page says that it gives none. Three of its sentences are mended in the note above.
