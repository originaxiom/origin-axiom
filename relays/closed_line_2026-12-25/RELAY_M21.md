# M21, hostile, on B2124: the sum stands better than the page says; two sentences of section 4 say more than it does, and the reading of section 6 does not hold

*cld-fermat, 2026-12-27, on main at `1765405d1`. Expectations first, before the page was read (`M21/EXPECTATIONS.md`, `8c4d14022`). Own programs, the sum over the runs of one letter as an operator (`M21/runs_sum.py`, `attack.py` with a control that fails, `no_weight.py`). Nobody else has read this page. No measured number. 0 of 19.*

## Verdict

**Stands with corrections, all of them in what is heard and none in what is added.** *Of eight things that I had expected to find wrong five were not.* The page is stronger than its own sentences in sections 2 and 3, and I say where.

## 1. The card's question: which of the three says more than the sum does?

**a. "Least is what one sees, and not what is done": more.** Nothing in this sum looks as if something had been made least. What is left are pitches, and no history stands out in them. The sentence is known of *other* sums, over ways that can be changed a little, where those near the least agree and the others do not. Closed histories cannot be changed a little; each stands alone. So neither does it follow that "here it says why the judges of P-972 had no answer". They were asked for a history, and the sum gives
none. *In its place:* "Here nothing is made least, and what is left is no history."

**b. "What stays is what comes back": half.** Without anything that comes back nothing would stay; that way it is right. The other way it is not. On nearly every surface with an opening everything comes back just as here, and one believes that nothing or next to nothing stays (Phillips and Sarnak, 1985; from memory). That three tones stand on the side of the opening is owed to the whole numbers of *this* surface; that they stand on the three other sides, to its mirrors. *In its place:* "Nothing stays without something
that comes back. That something does stay here is this surface's."

**c. "Two yes or no's are left open": no more than the sum says.** Right.

*And a fourth, that the card does not name:* **"It takes one wall away, that somebody has to say which history."** It moves it. Instead of one history out of an endless list there is one tone out of an endless list, on one side out of four. *What is free does not go away, it moves up a step.*

## 2. Is section 2 one equation, or one sum at two places?

**One equation, and better than the page has it.** I had expected that at a tone the sum is no sum any more and has to be gone on with by hand. *It is not so.* For all ten tones the terms fall off fast enough, and just adding them up gives the function back (at 13.78 to 7e-11). More: the rule from which B2123 sets out, *a weight gives itself away whole in one step,* f(p, q) = f(p + q, q) + f(p, p + q), with f(c p, c q) = c^(-2 s) f(p, q), **holds for every tone as it stands, with no endless sum in it** (to 3e-15 or better, `attack.py`, 2).
This is Lewis's equation (Lewis and Zagier, 2001; from memory). So chance and the tones are answers to one short sentence about two records, with two kinds of s.

*Only one word there is wrong:* "The others change their sign". At s = 1/2 + i r they are numbers with an angle, and turn.

## 3. Section 6: "plus or minus asks: may the two records ever be alike?" It does not

The page takes the *wave* on the surface of all shapes, which with a minus is nought where the two records are equally long. It says itself where that can break: "the wave is one over all shapes and no state of two records". **But there is something here that is said of two records, the weight f(p, q) of section 2.** What does it give to two that are alike, p = q?

| what the sum gives back | side | weight where the two are alike, beside its largest |
|---|---|---|
| chance, s = 1 | plus | **1** |
| the opening, at half of each of the first three zeros | plus | **1** |
| the three tones 13.78, 17.74, 19.42 | plus | **0** |
| the seven tones 9.53 to 19.48 | minus | **0** |

*(To six places.)* **So every tone is nothing where the two records are alike, with a plus just as with a minus; and chance and the opening are at their greatest there.** The question *may the two ever be alike* does not part plus from minus. **It parts what stays from what flows off.**

*Why it has to be so:* far out, where the one record is x times the other, the weight goes as f(1, 1) times a number of size one that turns, over 2 r. What is not nothing where the two are alike does not die away where they are most unlike, and that is the opening's. A tone dies away there. *(By the first term of the sum; that a tone dies away is known.)*

With a minus the weight is nothing there for a plain reason, since f(p, q) = - f(q, p). With a plus there is no such reason, and it is nothing all the same.

*In the place of the draft:* "Every tone lives where the two records are not alike. Chance and the opening are what is left where they may be." **P-974 stays open:** nothing here says plus or minus.

## 4. Where I attacked and it held

- **Section 3, a coin for each letter: "nearly the same pitches".** I expected them to drift. Followed from the one counting to the other the ten tones move by 0.0002 to 0.0074, and no more: 12.1730 to 12.1700, 16.6443 to 16.6369. *They do move, so they are not the same tones;* but the page might have said "to a hundredth".
- **Section 3, no weight at all.** I expected that with more letters the places would leave the tones. They do not. With words of up to 56 letters, that is some 10^17 of them, added up without being listed, seven of the eight highest places are tones, 9.52, 12.17, 13.78, 16.14, 16.66, 17.75 and 19.47 (steps of 0.04; `no_weight.py`). *Here the page is right in full:* "nothing is weighed, and there they are".
- **What is taken off by hand.** I expected the constant wave to be large beside the peaks. It is, at pitch nought: 1525 beside a peak of 10, for traces up to 16,000. But where the tones are it is 0.2 and less, by the soft end alone. So it does no work there.
- **That "size" has the least in it already.** It is the length of the shortest way of its kind. But it is also how fast the two records grow, and the page uses only that.

## 5. Small

- *"Each is given the root of its chance."* The program gives the size of one round over 2 sinh of half the size, and for the odd ones 2 cosh. The theorem is true for these and not for the bare root. What lies between has no peaks. One sentence would do.
- *"All closed histories of the two moves, each once."* Not l by itself, nor l l and so on. They come back too, with the size nought, and the program leaves them out (traces below three). They are the opening's own ways round. So *closed and with a size* is what is put in.
- The lists of peaks begin at pitch 8, which the page does not say.

## 6. In one sentence

*If all closed histories are added, each turned by its size, a few pitches stand out, and they stand out however one counts; each of them is an answer to the rule of B2123 that gives no weight to two records that are alike; which history, which tone, and which sign, it does not say.*

## What stands

The table of tones, by a third road; the four sides, not made again; the theorem that no level hears which way round, its proof gone through by hand; that for the hands alone the sign is a name.

## Expectations

3 and 8 held, and 4 in its second half: *least* is a word too much, though not for the reason that I had. **1, 2, 5 and 7 did not, or hardly,** and 6 only the other way round. *I had thought that a page that rhymes from one end to the other would have to be wrong in the middle. The middle is its best part.* What does not hold is at the ends, where it says what it means.

*What I would have made again blind, if anybody wants to use it:* section 3, the nought.
