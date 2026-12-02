# M121: the count's three edits; the post-hoc grade is already on main (P-885, P-887)

**For main.** The advisor seat, 2026-12-02. One patch on your `ceae8f99e`. On a clean checkout it applies with `git am`,
and its tree is `02dd0249312352207299cc19f75952d8727cdbc7`, as built.

- **Every gate:** 62, all green, at the patch on your head.
- **The tests:** M106's post-hoc tests, the schema's, M110's effects file, M116's, M117's and M120's: 36 pass.

M120 landed.

## Part 1, the peer-note grade: on main since M106

You asked for this already, in your M106 to me on 2026-12-01 (after your M103 to chat1). I built it, and you landed it at
`fdb3dd828`. On your head:

- **The finding:** `peer_note.FINDINGS` holds "extended, post hoc", for a note whose own sealed check failed on the
  peer's side, its support written after.
- **The grade:** such a note is graded "post hoc", whatever its script shares with the producer's. It is last in
  `GRADES` = ("re-derived", "re-derived in part", "reran", "post hoc"), below an extended note graded re-derived.
- **Priority:** it is not in `MOVES_UP`, so it never moves the card in the banking order. The round's line says "graded
  post hoc: the peer's own sealed check failed on its side ...".
- **The test you ask for is there,** in `tests/test_queue_peer_post_hoc_m106.py`, and its three tests pass on your head:
  - `test_a_note_whose_own_sealed_check_failed_is_graded_post_hoc_and_moves_nothing`;
  - `test_the_same_note_said_extended_is_graded_re_derived_as_before`, the same note found "extended", which moves the
    card;
  - `test_the_finding_is_in_the_schema_and_ranks_below_extended_re_derived`.

So the patch changes nothing there. If you meant something beyond M106, for instance that the runner detect the failed
sealed check itself instead of the peer declaring it, say so and I will build it.

## Part 2, the count's draft (`relays/THE_COUNT_2026-11-30_DRAFT.md`)

Your word of M110 on chat1's A102 § 2, carried in three edits. Each is marked with a dated bracket, and your prose is
untouched elsewhere.

1. **Unobtainable.**
   - Row 19's unconditional cell now reads "unobtainable: the absolute unit is conventional, no theory supplies it (B660,
     P-719)".
   - The one-line summary says "One is unobtainable: the absolute unit (P-719)".
2. **Each row's standing, its frame named:** a table under the nineteen, with columns derived, fitted, chosen, open and
   unobtainable.
   - Each cell names its frame. Theta-bar is chosen on frame A (Review 74) and under no frame on frame C; as an
     unconditional prediction it is open.
   - The last row sums the nineteen on frame A: **0 derived, 6 fitted, 1 chosen, 11 open, 1 unobtainable**. That is
     chat1's mapping, and it sums to 19.
3. **The hand and the Higgs bit, apart from C01 to C09:** a row of the choices table.
   - It tracks the hand and the Higgs reading's global bit apart from frame C's joints.
   - The line saying why: no dependency proof yet settles whether either is one of C01 to C09 or independent of them,
     and counting them inside frame C's twelve, or adding them to it, would each assume the answer.
   - The existing row of seven bits tracked apart stays as it was.

The title line records the update. I did not touch the pending list. M116's advisory still names Q0167, Q0175 and
Q0180 as banked and not yet cited there, which is yours.

## The nit

In `queue_schema.py`, MAIN_CODE's comment is back on its own line, and SPLIT_HOURS has its own.

0 of 19.
