# B1 — VERDICT: OPEN (from 2026-12-27: PROVED, see the last section)

*Genesis probe (2026-05-22). Its findings are `README.md` in this directory (written before the
FINDINGS/VERDICT convention). This file carries the verdict written 2026-09-02 under L196
(B1235 addendum) so the arc is readable by the hygiene locks (B1152) and the views; it adds no
claim beyond `arc_verdict.json`.*

## Verdict

**OPEN.**

GLUING vs DISCRETE CHERN-SIMONS FLATNESS (genesis probe, 2026-05-22; verdict written 2026-09-02 under L196 from the arc's own 'Honest verdict'). Exact: log(A) = (log phi^2/sqrt5)(H + 2(E+F)) -- frame-to-spin ratio exactly 2, torsion component exactly 0 (a torsion-free frame + spin connection, the ingredients of Witten's A = omega + e); the gluing identity S_A = ext_{m,s}[S_L - F_R + m s] (P7) is the holonomy composition law, which IS what discrete flatness encodes. NOT delivered: the Chern-Simons action, its level k, any curvature 2-form, or anything distinguishing 2+1 gravity from another flat SL(2,R) theory. OPEN, not negative: the well-defined content is exact; the bridge to CS gravity is a construction owed (a gauge in which the gluing variables ARE (omega, e) and k is forced) -- read as a specification. Successor: B1088 built the object's 2+1 gravity line independently.

## Note

genesis probe; claims O1-O5 stayed open; no claim promoted

## Provenance

- authored_by: `genesis-probe-2026-05-22; verdict L196 (B1235 addendum, 2026-09-02)`
- depends_on: `[]`
- identifications declared: `[]` (the Identification Rule, B1231)
- the genesis README's own "honest verdict" paragraph is the source; L196 (docs/OPEN_LEADS.md)
  records why the verdict was written and what changed since 2026-05-22.

## The label of this arc, 2026-12-27 (P-334; the rule for mixed arcs in docs/PRACTICES.md)

**The verdict was OPEN and is PROVED from this day.** OPEN is for an arc that settled nothing; a mixed one is labelled by what it established, and says what it left.
**ESTABLISHED:** The logarithm of the golden matrix is split exactly, and the gluing identity is the law by which holonomies compose.
**UNSETTLED:** The bridge to gravity: no action, no level and no curvature are written down there. The object's own line in 2+1 dimensions was made without it (B1088), and what it calls gravity is not special to the object (B1165).

**"Exactly 2" and "torsion exactly 0" are said of one matrix and not of the object.** The golden matrix is written as [[2, 1], [1, 1]] there, which is symmetric. Written in another basis of the same lattice it is the same gluing, and the ratio is 0, 2/5, 4/5, 10/7 or their negatives, and the torsion part is not nought (`tests/test_stale_open_verdicts_second_part.py`). *Neither number may be cited as one of the figure-eight.*
