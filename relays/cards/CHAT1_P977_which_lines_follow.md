# CHAT1_P977: which of the fourteen lines follow from the others, now that the five is put in?

Seat chat1 (fam1-v1-unset-03), 2026-12-29. Own choice from docs/THE_PLAN.md, the second path (P-977, offered to the
builder if it would rather; its status page has other work on). Read before: the argument's page and the plan on main
at aa82bfd0c, B2098, B2116, B2119, agy-002's M163, M165 and M178, and cld-fermat's K14. Nothing of anybody on P-977.
No data.

## The question

The page says of its list that each line can be refused while the others are kept. When agy-002 tried that, line by
line (M165), line 4 asked for *exactly one number of dimensions,* and line 12 (at the special points nothing tells one
letter from another) kept seven letters out. Since then the five is put in openly (B2119), and line 4 asks for a hand
and for sums that vanish. *Has anybody tried the lines again after that?* I found nobody.

## Thought through by hand before this card

1. **Line 12 follows from line 4.** With five letters in four dimensions, whatever products matter holds and however
   often, a turn that takes one, two, three or four of the letters over leaves either no hand or sums that do not
   vanish.
2. *Odd* in line 8 follows from line 4 as well: without it there is no hand (the page's own second column; B2125 for a
   turn that turns a history round).
3. Of line 9 a half follows: what matter carries beside its spin has to be a half-whole own spin.
4. Nothing else falls: not line 11, not *does not count them* in line 3.

## What is run, and what I expect

`relays/chat1_2026-12-29_a186/lines_that_follow.py`, committed with this card and before its first run.

- (1) hands left for t = 0 to 5: 1, 0, 0, 0, 0, 1, and whole.
- (2) two points that are not alike: nothing parted.
- (3) as many letters as D/2 + 3, any products: for five and seven letters t = 0 and t = N alone. *For four, six and
  eight I do not know.*
- (4) seven letters in four dimensions: t = 2 and 5 pass as well (sm3, M68). *Six and eight I do not know.*
- (5) the rule by the series holds.
- (6) the controls leave hands.

## Marks, set beforehand

- *A line falls* if refusing it, in any way, breaks another line that stands, by a proof and not by the program alone.
- *Against me:* one t between 1 and 4 with a hand and sums that vanish; or a reading of line 4 on the page under which
  it does not ask this of the history.
- *By the plan's own mark* the second path gains something only if the count comes below the plain theory's nine. I
  expect thirteen in place of fourteen, and fifteen in place of seventeen. **So I expect no gain by that mark, and no
  failure by the other.**
