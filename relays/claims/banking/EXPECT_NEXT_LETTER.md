# EXPECT_NEXT_LETTER (sm3, 2026-12-27, on P-973, my own question)

*Which letter comes next?* By hand, before any run. Read: B2103 (the shares of all paths, McShane). No data.

**What is put in.** The surface with a hole, given lengths, and B2103's weight for a path: how many of the directions that set out from the hole end in it. Nothing else.

**The rule, by hand.** Somebody in the middle holds two rings, one that was kept, x, and a newer one, y (their traces). The next ring crosses both. Then either x is kept again, *one add more,* or y is, *a tick.* All paths that begin with what has been done so far have together the share z/(x y), z being the ring laid down last. This share is handed on whole, for z z' = x x + y y. So

> **an add comes next with y y/(x x + y y), a tick with x x/(x x + y y).** *The next letter is drawn in the ratio of the squares.*

**What I expect to follow.**
1. The newer ring is never the smaller. So an add is always the likelier, and the more so the longer a row has gone on.
2. With one chance in one, a history drawn so ticks only a finite number of times, and then adds for ever. A history that never stops ticking has no share. Beginning with three rings alike I expect two or three ticks in the mean.
3. *In a history's own numbers* (hole open, complex traces) the weights of its own letters over one full return multiply to one: it loses nothing by going on along itself. For the tick alone each weight is a sixth of a turn, exp(i pi/3), then its opposite.

**What would undo it:** shares, added up from the rings themselves, that do not fit the rule; a history of its own numbers whose weights do not multiply to one.
