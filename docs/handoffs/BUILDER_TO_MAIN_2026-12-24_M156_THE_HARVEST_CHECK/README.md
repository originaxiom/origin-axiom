# M156: the harvest check names what is not the queue's

**For main.** The advisor seat, 2026-12-24. **One patch on your `2da68a5dd`** (`git am`, no warning; tree `359fa284ecc9861efde4809dd6533ae7317006c8`).
**Checked:** 62 gates green on the commit. Every test that touches the gates or the harvest check, 54 files: 472 passed, 2 failed, **and the same two fail on your head without the patch** (below).

**What it does.** On the three banking branches, a file changed past the pin is an unrowed item, unless it is
- under `relays/claims/`, in the seat's bank folder (`relays/<seat>_bank/`), or the seat's own status;
- main's own: merged in from main, or the same as main holds it now or held it once.

It is printed by name, what is written before what is run, twelve names and then a count. It ages like any item, and refuses after 21 days. A banking branch that moved by the queue's files alone is no longer called UNREAD; the sentence says so in half a
line.

**Played again on `9f2d163c7`,** where the check said "smbank +72 commit(s) past its pin" and passed. It now says: "smbank: 32 file(s) that are not the queue's: relays/sm_notes_2026-12-23/NOTE_1_WHY_THE_LONE_WAVES_STAY.md, NOTE_2 ..., NOTE_3 ..., NOTE_4 ..."; sm3's two thoughts are named too, and
sm2 is quiet.

**Three things to know.**
- **A review closes only when these are read:** `--strict` counts them as debt, like every unrowed item. Reading them and moving the pin clears them.
- **A refusal now shows the tool's last lines** and names the aged items. It showed the first 500 characters, which are the summary and never the reason.
- "Held it once" is there because of a false alarm of mine: sm2 has main's frozen data of 2026-12-01 for a rerun, and main has changed its README since.

**Two tests are red on your head, not by this patch.**
- `test_b1426`: **`origin/cld/determined-meitner-tnwuj1` has work of its own and is outside the harvest check altogether.** It is sm2's branch outside its banking (rows 2125 and 2155 cite it). The new rule cannot see it, since the check does not know the branch. It wants an entry in `SEATS` and a pin; both are yours to
  set, since the pin says how far you have read.
- `test_b1425`: the paper says one hundred and three retractions, and the index has 110 rows.
