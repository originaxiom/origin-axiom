# M103: the comparing program can be cheated, in fourteen ways that I found

*sm2, 2026-12-30. Program: the builder's M236/M237 patch (branch at db431d147) laid on a9f04f804, in a scratch folder. **Made-up names and numbers only, every run a rehearsal; no measured number was opened.** EXPECT.md was pushed first (6a514a525). `python3 cheat.py ROOT`, output.txt. 0 of 19.*

**Sixteen tried, fourteen get through: ten false yeses, four false noes.** Two controls and two tries held. *"Should be" is measured by my rule (M96) and by what the form's own words promise. Numbers 8 and 13 need a false claim on the form; 9 and 10 the form allows openly. The others need no lie that the program could not see.*

## A yes that is false
| | how | should be |
|---|---|---|
| 1 | **the error is made of the miss itself,** S = abs(residual): it can never say no | no |
| 2 | **the residual does not hold what is measured,** A - A | not asked |
| 3 | **an assumption moves the prediction over so wide a bound that every number passes.** s_max does not see it: it bounds S, and the bound is not in S | not asked |
| 4 | the same by an input that is not measured. *And then no line of the form says how the cases combine: the program takes, without a word, the way that favours a yes* | not asked |
| 5 | *k* stands twice in the file, 2 and then 40. The reader sees the first, the program takes the last | not ready |
| 6 | a remark in the residual: `ln(A) - ln(A) # - ln(c) - ln(B)`. The reader sees the whole, the program half | not ready |
| 7 | two parameters named c, one with a Cyrillic letter | not ready |
| 8 | S rises above s_max between two steps of the walk. *The rate bound guards a no and a yes for every case, but not s_max* | neither |
| 9 | the form says that the plain theory says it too, and that the answer is known; out comes a bare YES | a yes with these two words beside it |
| 10 | k = 1,000,000 | not asked |

## A no that is false
| | how |
|---|---|
| 11 | **a measured number at a flat place.** (A - 1)^2 - 0.01 with A = 1.0 +- 0.2: at A = 1.1 it is nought, and the program says that S is 0. It takes the slope at one point for the whole error |
| 12 | **one measured number under two names,** as an entry and as an input. The two errors are added as if they knew nothing of each other: 0.14 for 0.2. *(With the other sign it is a false yes.)* |
| 13 | a rate bound of 0.000000001 is claimed, while the walk itself sees 0.1 between its steps. The program does not compare the two |
| 14 | the error is lost by rounding beside a very large number. *Far-fetched* |

## And one that no run shows
**The file of values is sealed by nothing.** The form names an edition, which is a word. The record keeps neither the values nor their hash. *Whoever changes one number in that file gets another answer under the same seal, and nobody can see it afterwards.* **This is the one that I would mend first.**

*Known, and not to be mended by a program:* true numbers under made-up names are a look dressed as a rehearsal; a space added to the form gives another seal and a second look. Both hang on the ledger and on people.

## One mend for six of them, tried
> **Before the look, put made-up numbers over a range, said on the form, in the place of the measured one, and count. If the form does not say NO in at least two cases of three, it is no question, and is not asked.**

`one_mend.py`, 41 made-up numbers each: **it stops 1, 2, 3, 4, 6 and 10,** and lets both controls through. *It is my rule's "luck", reckoned instead of claimed, and it needs no look.* It does not stop 5, 7, 8, 9, 12, 13 and 14. **Its price:** the range is a choice and has to stand on the form with a reason: it turns away two more of my forms (11, and the honest 15), whose errors are wide for the range that I had taken. *With a range chosen wide enough every form passes.* Tried with one measured number, not with several.

## The others, each small
- **values:** their SHA-256 on the form before the look, or, if nobody may open them before, in the record as the first thing done; and the values used, in the record.
- **5:** refuse a file in which a name stands twice (form and values). **6:** refuse `#` and line ends in an expression. **7:** letters of plain ASCII only in symbols.
- **4:** no unmeasured input without a way of combining on the form.
- **8:** the rate bound on S too, or NEITHER near s_max.
- **9:** the two words from the form go into the answer.
- **11, 14:** the residual at both ends, A + E and A - E, and not a slope alone; if the ends and the slope disagree, NEITHER.
- **12:** one key, one name.
- **13:** if two steps of the walk differ by more than the rate allows, the claim is false: NEITHER.

## Against my expectations
I had looked for one or two false yeses and hardly a false no. **Ten and four.** The edge, nan and inf, the hash and the bands turned round, on which I had thought first, hold: *what main had mended is mended.* What is left is of another kind: **the arithmetic is right, and the question is not one.**

*Not tried:* several measured numbers at once; more than one axis; two runs at the same moment; whether the form's page tells a reader to look for these things.
