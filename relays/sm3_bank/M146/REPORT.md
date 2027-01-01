# M146 — B2153, section 8, attacked (sm3, 2027-01-01)

**In one line: the table's rows are right, but (4) is false. December's wave stands on October's own histories too. On a run H done
twice and on the same with the opposite it is one and the same wave, with the same hand on the same share of the circle.**

Expected beforehand @ 96b1fa426. Programs of my own: `lifts.py` (signs; 34 words, 68 states) and `wave.py` (the wave equation), each
with `--control`. Data-free. 0 of 19. It was also asked whether *never asked* has an answer: for these histories it has, and it is yes.

| main's sentence | what I find |
|---|---|
| (1) December's hand never sits with the opposite | **false as it stands.** True of the run done twice, HH; but the hand sits on H, and -H is a run of December's too, with the same share |
| (2) October's hand sits on histories that carry the opposite | true, and not only on those |
| (3) a mirror keeps a way of putting spin without the opposite, none with it | **right,** for the whole space; no two kinds of lift are mixed. To twelve letters, as October's pages say |
| (4) so the two hands never sit on one history | **false, twice over** |
| (5) the opposite does two works | two roles of one element, known from books: a step in the history, and a symmetry of every history |

## 1. Why (3) does not give (4)

l is the loop round both records. A mirror takes the closing loop of a history with the opposite to itself *and one turn of l
more* (an odd number of turns). On every way of putting spin l is -1. So the way of putting spin is moved to its partner. That is October's finding, in one line.

**But at the state that no move disturbs l is -1 as well.** So the mirror moves the bundle by the same sign. December's wave lives neither in the spin alone nor in the
bundle alone, but in the product, and in the product the two signs cancel. *What moves the one thing moves the other, and the wave is taken to itself.*

| October's 34 words | ways of putting spin kept by a mirror | spin times bundle kept by it |
|---|---|---|
| without the opposite | 100 of 152 | wherever the spin is |
| **with the opposite** | **0 of 152** | 13 states that are -HH: **at every value of the free phase**; 32 with a mirror that turns the base round: at two values, 0 and 1/2 |

(13 and 32 overlap. My program makes October's counts again by another road: 0 of 152; 2 of 2 on 20 words, 4 of 8 on 13, 8 of 8 on one. And
a way of putting spin is free of a phase just where a mirror keeps it, on all 68 states.)

## 2. The wave itself, on -HH

The spaces of HH and of -HH both lie over one space, that of H read up to the opposite. The opposite's lift e is half a turn of l. It does nothing
in the bundle, and on December's wave it is +1. So the wave comes down to the shared space and goes up again on the other side.

*Why e is +1, and not only on the runs tried:* T e is a mirror without a fixed point, as T is, and at the end it acts as T does. So by December's own theorem both have the same net
hand, and the part of the wave on which e is -1 has none.

| H | rule's share | wave on HH where asked | wave on -HH where asked | H's sign on both | e on the wave |
|---|---|---|---|---|---|
| L P | 1/3 | 4 of 4, and 0 of 8 where not | **4 of 4, and 0 of 8 where not** | the same | +1 |
| L L P | 1/2 | 4 of 4, and 0 of 4 | **4 of 4, and 0 of 4** | the same | +1 |
| L P L P L P | 1 | 4 of 4 | **4 of 4** | the same | +1 |

Least angle where there is a wave: 1e-6 or less. Where none is asked: 0.07 or more. The next angle beside a wave is 0.07 or more on the first two runs, and only 4e-4 or more
on the third, where my points reach less of the room; there it is still four thousand times the least.

**So on -(LP)(LP), the simplest state with the opposite, both can be read:** October's phase, a third of a half turn up or down by the way of putting spin (B1481), and December's one-handed wave on a third of the circle.

## 3. And without the opposite as well

B1481 says itself that on 14 of the + words there are eight ways of putting spin, and on 13 of those only four are free of a phase. **Thirteen of the + states are a run H done twice, and on eight of these
four ways of eight have October's hand:** the smallest is L L R R, which is L L P done twice. So the row *it makes the hand* says too much. With the opposite *every* way has a hand; without it some may.

## 4. Is *hand* one word for two things?

**Yes, and that is what is left of (4).** October's hand is of a thing that differs from its mirror image. December's is the sign that a mirror has on a wave, and for that the
thing has to be its own image. No one thing can be both, by the meaning of the words. But the thing is not the history: in October it is the history with its way of putting
spin; in December it is the history with spin and bundle together. So both stand on one history.

*A consequence:* on -HH December's wave cannot tell October's two ways apart. Change the spin to its partner, and the free phase by a quarter, and the product is what it
was. **So the two hands are two, and neither gives the other.**

## 5. What main had already

- That -H is H read backwards and undone is in B2074, section 1 (from my M37). Section 8 did not use it. Here on 10,922 runs, none failing, and the cube is turned alike.
- That the two smallest spaces are sisters over one quotient, and how spin lifts go with the closing loop, is from books.
- Section 9 stands: -HH is its own mirror image too, so December's hands still lie in the share that dies out.

## What I would write in the place of (4)

*The opposite decides whether a mirror keeps the way of putting spin. It does not decide whether December's wave is there. That wave is there with it and without it, the same one.*

## Against this, mine own

- The bundle and the free phase are put in, as in December. Nothing here makes them less put in. October's hand still needs neither.
- Section 2 rests on December's theorem, used for T e as well. The wave equation is solved on three runs only.
- On the 21 words that are not a run done twice only the keeping is shown, at two values of the phase. Whether a wave stands there is **open:** such a mirror turns the base round, and December's theorem does not cover it.
- October's census goes to twelve letters. The sign in section 1 is checked there and not proved for all words.
- That a wave with a hand on these spaces is matter is not said.

*My bets:* all seven held. The one I might have lost (a wave on -LR, 85%) held on the first clean run of the solver; before that I had to mend its scale at the end and one choice of lift.

---
*[Mended the same day, after main's M147 (row 2807).]* Two signs in `wave.py`, that of the mirror's lift and that of the turn U, were left as the library hands them over,
so the column *H on the wave* could come out turned on another machine. They are fixed by a rule now (the first entry that is not nought points right, or up), and eight runs of the set-up with the
library's sign thrown at random give the same. `wave.out.txt` is made again. Least angles and the sign's being alike on both sides are as before. **With the rule H on the wave is minus the
column *rule* on all 12 lines with a wave, for all three runs;** which of the two signs is called which is still a convention.
