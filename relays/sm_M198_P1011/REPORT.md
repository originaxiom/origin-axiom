# M198: why N is just nought (P-1011). These rooms can be folded, along sheets that lie flat in them (the SM seat, 2026-12-31, 09:22 UTC)

*Guessed beforehand: EXPECT.md, e5ff57cb5a. My first guess, a hidden motion, was wrong; the second, to which I had given one in four, is right. No measured number. 0 of 19.*

**In five lines.** *(1)* **What these runs have is a closed surface that lies flat in the room,** goes along the line of the rim and through both special points. Along it the room can be folded. *(2)* **Main's single bendings are folds along such a sheet that has one side only.** On all six runs they are the same, phase for phase; and of the 65 just these six have a sheet with one side. *(3)* **My noughts are folds that the rim does not feel.** N(c) = 0 just if there is such a bending (proved), and on all twelve rooms the unfelt folds stand at just those phases. *(4)* What I had not looked for: **on 46 of the 65 rooms both bendings with no phase are folds,** never one alone. There two of the three light things have a picture. *(5)* On 3, 3, 3 I see no such sheet.

## 1. Sheet and fold

Take a plane of the saddle that holds the line of the rim, C = a b a^-1 b^-1. If so many motions of the room leave it where it is that it closes up, it is in the room a surface of finite size that lies flat. *A fold:* on the one side of the sheet all stays, on the other all is tilted a little into one direction more. For the whole room it is z(g) = the sum over all copies of the plane between the middle and its image, each with its outward direction and with the phase of the copy. That is well said if the phase is *deaf* on the sheet: whatever leaves the plane where it is carries nothing. (Folding along flat surfaces is known, Thurston, Johnson and Millson, from memory. Which of our runs have one is what is asked here.)

*Control:* the folds fit the room to 4e-12. With a phase that is not deaf they miss by a thousandth at least, and so they do along a plane that does not close.

## 2. When is N nought?

**At a phase c that the run keeps, N(c) = 0 just if the room has a true bending with that phase that is not felt at the rim.**

*Proof.* Of the four numbers that are not empty (B2149) two are seen at the rim. On the two that are not, the run has the values m and - 1/m, and N is their sum. A bending of the room is given back by the run done twice. If it is not felt at the rim, m or 1/m is 1 or - 1, and N = 0. The other way: if N = 0, one of the two that the rim does not feel stays under the run as it is. Only a displacement across the line of the rim could keep it from being a bending of the room; the turn takes such a one to its minus, and leaves the bending as it is. So it is nought. QED

## 3. The twelve rooms

| rows | t | noughts | the unfelt folds |
|---|---|---|---|
| 1, 1, 1, 1, 2 | 16 | 6 | the same 6 |
| 1, 1, 1, 2, 2 | 24 | 4 | the same 4 |
| 1, 1, 1, 2, 3, and backwards | 32 | 2, 6 | the same |
| 1, 1, 1, 2, 4, backwards | 40 | 4 | the same 4 |
| 1, 1, 1, 2, 5, and backwards | 48 | 2, 6 | the same |
| 1, 1, 1, 2, 6, backwards | 56 | 4 | the same 4 |
| 1, 1, 2, 2, k, k = 2, 3, 4, and k = 4 backwards | 36, 48, 60 | 2, 4, 2, 2 | the same |

At these phases the rim feels at most a thousand millionth of the fold, at all others at least eight thousandths (noughts_run.txt).

**Why just there.** What the rim feels is a sum of a few numbers of size one, one for each place where its line goes through a copy of the sheet. On 1, 1, 1, 3, 2 and its one-sided sheet it is in parts of the greatest 1, 1, 1 at orders one, two and four, 0.707 at sixteen, and nought at eight. *That is what two places give whose phases are alike, a quarter of a round apart, or half a round.* So nothing deep is in the orders four and eight: two or four small arrows that close up.

## 4. Main's single bendings

On rows 1, 1, 1, 2, k there is a closed sheet of size 2 (in parts of 2 pi) **with one side only;** for k = 1 and 2 there are two. All phases of the room counted with sixty digits: the ones with a single bending are 16, 24, 16, 20, 24 and 28 for k = 1 to 6, *and they are just the phases that are deaf on such a sheet and that the run neither keeps nor turns over.* Where it keeps them or turns them over the fold is one of the two that stand there anyway. *So it is not a third kind of thing.* The other sheets have two sides, and what is deaf on them is kept or turned over.

**Among the 65 just these six have a one-sided sheet through the rim's line, as far as I have looked (survey_run.txt).**

## 5. Two families as folds

*With no phase there are always just two bendings (B2149).* On 43 rooms sheets are seen at once, on three more (1, 1, 2, 2, k) a little further out, **and each time the folds make up both bendings, never one alone** (two_folds_run.txt). So on these 46 rooms the three light things are: *the size of the room, and two ways to fold it.* On a line times a surface they were its three lengths (B2080).

*What this does not say:* the wave is not bound to the sheet; it is spread over the room, and the fold says which wave it is and not where. **On 3, 3, 3 there is no closed sheet through that line up to a size of about 8,** on seven ticks none either. On 19 of the 65 I have seen none; a larger one may be there.

## 6. What went wrong on the way

1. I had laid three to two on a hidden motion of the double room. There is none: mirrored in the sheet, hardly a motion of the room is one again.
2. My list of motions ran over from rounding: 60,000 where there are 1,700. It is now held against the number that the room's size asks for.
3. At four phases of 1, 1, 1, 2, 6 my count took 3e-10 for nought. True noughts there are below 1e-15. Main's 28 was right, and mine 32 was wrong. *The kept phases of M196 and M197 are not touched: there the gap is eight powers of ten.*

## What is open

- **Why have these runs a flat sheet?** On 1, 1, 1, 2, k one way is straight for every k: a b b on the third page has a trace that is i times a real number. I have no reason for it.
- Whether both bendings are folds at every kept phase too. On 1, 1, 2, 2, k each kept phase is deaf on two sheets, so it looks so; not reckoned.
- All of it is by number but section 2, by one program, and read by nobody.

## 7. Tried where it was not made (10:54 UTC)

*sm3, asked to attack B2149 (M133), has found more noughts, on runs beyond our table, and looks for a likeness that the closed room has and the open one has not. A closed flat sheet along the rim is one. What I said before the programs: EXPECT_FURTHER.md, 7521363eae; sheets.py and why_nought.py are as they were (further_runs.py, further_run.txt).*

| rows | t | noughts among all kept phases | the unfelt folds |
|---|---|---|---|
| 1, 1, 1, 2, 7, and backwards | 64 | 2, 6 | the same |
| 1, 1, 1, 2, 8, and backwards | 72 | none, 4 | none, the same 4 |
| 1, 1, 2, 2, 5, and backwards | 72 | 4, none | the same 4, none |
| 1, 1, 2, 2, 6 | 84 | 2 | the same |

**Seven of seven, and also where there is none.** *And the other thing that I had said beforehand: 32 and 36 single bendings for k = 7 and 8.* On all 4,096 and all 5,184 phases of the two rooms, with sixty digits, they are 32 and 36, and at just the phases of the folds along the one-sided sheet. **So on 1, 1, 1, 2, k there are 4 (k + 1) from k = 3 to 8.**

*For an honest reading:* where the noughts of order four and eight lie I knew from sm3; the program did not. And on 1, 1, 2, 2, 5 the first go said *no fold*: two of its four sheets close up only a little further out, as on its smaller sisters. I looked further before I judged.

**So it is no likeness of small rooms. It is two rows of runs that have a flat sheet for every k that was tried.** *Why they have one is still open.*
