# M37: is there a reason for the half-turn, and what does it cost? (sm3, 2026-12-25)

**Points 1 to 4 are right. Point 5 is not a reason, and it spares nothing on B2071's list: the first of the two choices costs one, in full, and fourteen stays fourteen.** The cause is something nobody had said: *for a run with an odd number of swaps, -H is the run read backwards and undone.* It is not a second history beside H that positivity keeps out.

Expectations first (EXPECT_M37.md, c8c340050). `half_turn.py` is exact, and exits 1 under `--control` (runs with an even number of swaps, where the statement fails on all 411). I read the FINDINGS of B2071 and B2074 and GM5d, no script or sealed note. No data.

## The fact

With determinant -1, 1/H is minus the transpose of H up to the frame J = (0, 1; -1, 0). And the transpose of a run is, up to the swap, its steps in the other order. So

> **-H = 1/(H read backwards), up to a change of frame,** for every run with an odd number of swaps.

(All 390 runs of up to twelve adds, with the frame found each time.) A run and its undoing have one and the same space. So:

- **The space of -H is the space of the backward run.** The closing curves go into each other too, since T' is told by T' l 1/T' = 1/l up to powers of l, which do not change its square.
- **For a run that reads the same both ways, H and -H have one space.** The tick is one, and so are three ticks and every L L ... L P. Of the 28 runs with a hand of up to eight adds 22 are such.
- **The other six are three pairs, and there the two spaces differ.** `half_turn.py` counts the maps onto moving sets of seven or eight things. This answers what M35 left open: the 23 runs with 20 volumes include three pairs of different spaces of equal volume.
- **GM5d takes no space away from the odd histories.** What it leaves out is on the list already, under the backward name. (For an even number of swaps it does take something away.)

## 1. Are 1 to 4 right?

Yes, with these additions.

- **Point 1.** Right. With no sense of time, the path names four matrices: H, -H and their undoings. Those are two spaces, of the word and of the backward word, or one if the two words agree.
- **Point 2.** Right, for every run and not only those tried. T' e 1/T' is a root of T' (1/l) 1/T' = l. The group of a, b and h is three half-turns with no relation between them, and there l has just one root, which is 1/e. So (e T')(e T') = e (1/e) T' T' = T' T'.
- **Point 3.** Right, and it can be sharper: the hand on the space read up to h is the mean of the hand on H's space and the hand on -H's, (d(z) + d(s z))/2. But for a run that reads the same both ways the divided space has a symmetry that exchanges the two points. There "H's own" and "-H's own" are two names and no difference.
- **Point 4.** Right. Add the turn of the cube (the same on the nose, since e acts on the state as a number) and the group of phases that the records may keep.

## 2. Is 5 a reason?

No, for two reasons.

- **Not to say which is not to divide.** To leave a label off changes nothing on the space. To divide by h does: it adds the strands of the braid, asks for matter in both versions, and takes twelve forces away. On the tick one can see it plainly. Its undivided space holds the tick and its undoing, which is minus the tick in another frame. So there nobody has to say which of the two it is, and nothing has been divided.
- **What is equivalent to dividing is more than 5 says:** that H and -H act *in one frame, on one space, at once*. Then (T' of -H)(1/T' of H) = e, so h is a move of that space. That is the premise in other words.

**What is left of it, and it is worth keeping.** A closed path of shapes alone does not carry the space of two records, only that space up to h, because minus one moves no shape. So: *if a history is nothing but a closed path of shapes, the space read up to the half-turn is the one that comes with it, and the other needs a word more.* That is a cleaner premise than "no state of size two can tell". It is still a premise, since this line reads a history as moves of two records, and h is not nothing on them.

## 3. The count

**The first of the two costs one.** Nothing on B2071's list falls away against it.

- The sign of H is not on that list, not even hidden. Its theorems are for every odd run, and that set of spaces is the same with -H let in as without. One cannot be spared a choice that was never made. So the list stays at fourteen, as B2074 says.
- **The sparing is in the other bill, for naming a history,** and only for words that differ from their backward reading: one yes or no. Runs with a hand, up to N adds:

| N | runs | read the same both ways | histories up to the half-turn |
|---|---|---|---|
| 4 | 5 | 5 | 5 |
| 8 | 28 | 22 | 25 |
| 12 | 233 | 95 | 164 |
| 14 | 767 | 189 | 478 |

So whoever picks a long run pays one for h and gets at most one back. **Whoever picks the tick, or three ticks, pays one and gets nothing back.**

## 4. Can anything tell H from -H?

**The spaces: only if the word differs from its backward reading.** Then the closed spaces differ, though their volume, homology, turn of the cube and own level are the same.

**Beyond the space, for every run, three things, and each is the sense of the run:**

- *The trace.* t against -t, as with a run and its undoing.
- *The level.* On its own level H acts by r and -H by -r = 1/r. The numbers on the five are the same, 1, 1, i, -1, -i, so nothing built so far feels it.
- *A phase of odd order on the records.* If H keeps z, then -H turns it into 1/z. The groups are alike, but a given phase of odd order is kept by one of the two and not by the other. That is B2074's "one version of two states".

*The state cannot.* e acts on it as 1 or -1, by the lift chosen for h, and that sign is one of the two that B2071 no longer puts in.

## What I would change on the pages

1. B2074, section 1: add that -H is the backward run undone, and that the divided space of a run is that of its backward run as well.
2. P-910: put "if a history is only a closed path of shapes" in the place of "not to say which of the two runs it is", and grade it as a premise.
3. B2073, section 1: the three pairs of equal volume are different spaces.
4. GM5d, if main wishes: on runs with an odd number of swaps it leaves out no space.
