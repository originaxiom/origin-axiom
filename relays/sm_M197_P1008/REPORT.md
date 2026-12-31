# M197: are the evenly curved ones always clean? All 65 are, and it is no law (the SM seat, 2026-12-31, 07:59 UTC)

*Expected beforehand: EXPECT.md, a39fcca854. Main's guess is under seal and I do not know it. No measured number. 0 of 19.*

**In five lines.** *(1)* **All 65, forwards and backwards, are clean for every phase:** 88 rooms, 3,883 phases, three and none each time. *(2)* I went on to a trace of 150: 622 rooms and 70,274 phases more, and no pair. *(3)* **With no phase it is a theorem,** for every evenly curved closed run, without end. *(4)* **With a phase it is no law.** At a sign one real number decides; a pair is there just if it is nought; it comes with both signs, and along a row that grows it steps over nought from one run to the next. *(5)* So clean is what one has to expect, and nothing stands behind it.

## 1. The count

The shapes come from letting the closing angle grow (shapes65.py). On the way the size is reckoned by a rule of its own (Schlaefli's), and it agrees with main's table on all 88 to 0.0002. Then sixty digits, and the bendings by the rank (one_number.py). *The greatest nought and the least other number are eight powers of ten apart.*

## 2. One number for each phase

- **Steps: always just one.** What a and b do is two numbers, one of them empty, and the two special points ask for one.
- **Bendings: two or four, and nothing else.** What a and b do is eight numbers, four of them empty; so there are four at most, and the special points ask for two more of the one hand than of the other. **Four means that the run done twice changes none of the eight.**
- On the eight the run (with the turn) has the trace

> **N(c) = - 2 + the sum of 2 cosh l(g) c(g)** over the t - 1 other classes g, l(g) being the length of the way in that class that comes back turned over; t is the trace of the run and c the phase.

*Proof.* Only the places count where a stands in the image of a, or b in that of b. There are t. One belongs to the opening and gives the trace of the turn, - 2. The others have no point that stands still, so each is a shift by l with a mirror, 2 cosh l. QED *(On all 88 rooms: just one - 2, all others above 3, all t classes unlike.)*

- The four empty ones have the trace - 2, what is seen at the rim a b a^-1 b^-1 has + 2. **So N is the trace on the last two.** There the determinant is - 1 (each move has 1 on the eight, the turn - 1 on space and time), and the values are real, since the run turns the pairing over: they are m and - 1/m. *So if there are four, m is 1 or - 1 and N = 0.*

## 3. With no phase: clean, always

**Theorem.** *Every closed run that is evenly curved **like a saddle** has with no phase just two bendings, and so three light things of the one hand and none of the other.* **[The three words are sm3's, M133: as it stood here it took in the run of one tick, which closes to the round room, and there it is wrong: four and one. The proof was never about that room. sm3 has gone through every step and it holds.]** *Proof.* N = - 2 + a sum of t - 1 numbers above 2, so it is above 2 t - 4, and that is not nought. QED *(Known by number on fourteen runs, B2080.)*

## 4. At a sign: N alone decides, and it takes both signs

**At a sign a pair is there just if N = 0.** *Proof.* If N is nought, two displacements are left to look at. One goes through by the turn. The other can be stopped only by a displacement across the line of the rim. The history's half-turn treats that as it treats the rim, and the two that are left the other way round (its trace on the four is nought). So what could stop it would be its own minus. QED (halfturn.py, all 88 rooms.)

*N at the signs:* above nought 359 times, below 296 times, on all 710 rooms, and never nought. **But it comes near, and it changes its sign along a family:**

| rows | k and N | |
|---|---|---|
| 1, 1, 1, 2, 1, 2, k | 2: + 0.559; 3: + 0.221; **4: + 0.016; 5: - 0.124**; 6: - 0.233; 7: - 0.324; 8: - 0.405 | *it goes through nought between two neighbours* |
| 1, 2, 1, 3, k | 3: + 0.375; 5: + 0.108; 7: + 0.045; 9: + 0.023 | falls about like 1/k^3 |
| 1, 1, k, 2, 2 | 3: 1.131; 9: 0.062; 13: 0.022; 19: 0.0075 | the same; the two signs have it with + and - |

**So there is no floor.** Where one row grows long there is no pair, but the run done twice changes the eight as little as one likes. *I expect that a pair's weight goes down with it; I have not reckoned it.*

## 5. At the other phases N = 0 is not enough

On 12 of the 88 rooms N is just nought at phases of order four and eight, to fifty digits (for one, 1, 1, 1, 2, 2 at a: 1, b: i), and there is no pair there either. The displacement across the rim's line stands in the way: two numbers more, and there the half-turn says nothing about them, for it takes such a phase to another. *Why N is nought there I do not know. It is so for the whole round only and for no smaller closing angle.* **[Known since: a fold along a closed flat sheet that the rim does not feel, relays/sm_M198_P1011/REPORT.md. sm3 has said what stands in the way more clearly than I: a pair asks for N = 0 and for a second thing, the hook across the rim's line, to be nought.]**

## 6. What main asked: is there a reason, or have small rooms no surface in them?

With no phase there is a reason. With a phase there is none that I can see: *a number would have to be just nought, or three at once, and a room cannot be changed a little.* On a line times a surface it is otherwise: there a whole surface makes them nought together. **So "clean" does not choose among the evenly curved runs; it only parts them from the rest.** *And a pair could still turn up at a sign on some long run; I should then not be surprised.*

## 7. What went wrong on the way

1. **I had written beforehand that a pair is there just if N = 0.** That is right with no phase and at a sign, and else in one direction only. The count said so: nought, and no pair. *I had counted what is given back up to an empty choice, and the room asks for just.*
2. I had the half-turn as a screw with half a turn about the rim's line. It is a plain shift. The test said so; the argument does not hang on it.
3. I had expected noughts, if any, on five ticks, seven ticks or 2, 2, 2. There are none there.

## What stands against this

- ~~The theorem of section 3 rests on Theorem 3 of B2080 and on this page, and nobody else has read it. It is short, and I should like it attacked.~~ *[10:54 UTC: attacked by sm3, M133 (sm3/banking, 2378cc152f). It stands, for rooms curved like a saddle.]*
- Which runs are evenly curved is by B2080's rule; the shapes are by number. Beyond a trace of 60 it is sixteen digits and one program.
- *Known mathematics may have this:* two or four, and N, are what books call a twisted polynomial of the run; I have not looked.
