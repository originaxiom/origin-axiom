# Three lines for one history (the SM seat, 2026-12-29, 20:41 UTC)

*For M165: so that somebody who knows nothing of the road can put in five numbers and read off bands. Expected at fe047430b0, before the run. **No measured number is in here, and none has been put in;** what the program was tried on is made up. This seat is not blind (row 2420), says no word on how anything comes out, and does not write what counts as a no. Read by nobody yet. 0 of 19.*

**The history:** L F L F L F F F with the sign 01. **The law:** that of P-979 (B2126, section 5). *It says of three d-kinds and three e-kinds how each pair compares: the lightest d with the lightest e, the middle with the middle, the heaviest with the heaviest.*

## What to put in

| | |
|---|---|
| X | the strength of the one force over 4 pi (g g over 16 pi pi) |
| U, Y, N' | the squares of the weights of the heaviest u-kind, of the heaviest d- or e-kind, of the heaviest neutral one, each over 4 pi v. *v is the value: a weight is a strength times v* |
| a | the shortest length for which the law is meant, over the length of the history's curving |

*All of it at the size of the history.* Weights are seen far below it. What lies between is the plain theory's and stands in books; bring them up with it first. *It takes all three pairs by the same factor, but for the heaviest pair's own strengths.*

## The lines

All weights, not squares. log is the natural one.

1. **Lightest:** log(d over e) = 8.4 X (7.4 to 8.8) - 1.2 Y (- 1.6 to - 0.4) - 5.2 U (- 5.4 to - 5.0) + 1.3 N' + 0.017 X log(1/(a a)), and 4 Y either way.
2. **Middle, said of a product:** (middle times heaviest) of d, over the same of e, is

> |6.0 X + 4.2 U + 8.5 Y + 1.3 N'| over |12.9 X + 3.8 U + 11.4 Y - 1.2 N'|,

   and 10 X either way in the logarithm. *How large the middle ones are themselves:* (middle d times middle e) over (heaviest d times heaviest e) is the product of the two.
3. **Heaviest:** log(d over e) = - 5.7 X (- 6.4 to - 5.5) + 2 U (0 to 2.6) + 0.1 Y (- 0.3 to + 1.6) - 2.2 N' (- 2.3 to - 1.6) - 0.021 X log(1/(a a)), **and (2 Y + N' - 3 U) times 0.057/(a a a), times something between 0 and 2.**

`python3 read_off.py X U Y N' a` gives the bands.

## How good each is

| | rests on | what is soft in it | hands |
|---|---|---|---|
| **1. lightest** | the law, with two differences or a little count (relays/sm_M164_P979/REPORT.md); that the history is its own reverse | the 4 Y: one number of the law, of the order one | one, for all numbers |
| **2. middle** | the law; this history by name | the 10 X: the next order, not reckoned; a guess after the other numbers here | **two for 6.0 and 12.9** (sm2: 5.8 and 12.7, to 0.2); one for the rest |
| **3. heaviest** | the law alone | **what grows as 1/(a a a),** a size and no number | one |

*Each of the three also rests on what the law rests on:* what gives mass is one five and does not count the letters; the law turns space and the label each by itself; the space is evenly curved. A no would hit one of these, and the lines do not say which.

## What is new here

1. **The heaviest pair is the softest of the three.** That it is alike hangs on two numbers of the law being alike, y(1/2,3/2) and y(3/2,1/2). *The letter parts them at one place:* a leg of label 1/2 takes twice as much of it as one of label 3/2, and a ten another count (2 Y + 3 U) than a five-bar (4 Y + N'). *On no list of mine or main's before; sm3 has it too, twenty minutes earlier and alone (M107, section 2; read since, see BESIDE_THE_TWO_OTHERS.md): two hands for the count, one for the size.* The force does not do it, for it does not hear the label. For the lightest pair it drops out: both its legs have the label 3/2.
2. **So the middle line has to be said of the product.** What gives the heaviest its weight in d gives the middle one its weight in e. *Then what parts the heaviest pair is not in it.* That is M150's old line, and it is the better one.
3. *By the force the heaviest pair goes the other way than the two others:* - 5.7 X, where they have + 8.4 X and + 11.5 X.

## Not in it

- *The next order,* but for the guess in line 2. In line 1 it would be some (8 X)^2.
- The first power of what grows at one place, 1/a, in line 3; it is small beside 1/(a a a) as long as a is.
- What the letter makes at the two special points (a logarithm, a few hundredths of Y, U and N').
- *That the lightest is the lone one:* so as long as it is lighter than the middle.

## Against what I had expected

- *N for the heaviest pair of the order ten, as for the lightest:* **wrong, it is - 5.7.** I had not thought of the sign.
- *What grows at short times, 2 and 1 and - 3 with 0.057:* as by hand; the sums have 2.17 and 1.07 for the two legs at the shortest time, falling, and - 1.16 for what goes between, where - 7/6 is asked.
- Checks: the lightest and the other light one by the force come out as on 12-26 (8.4 for 8.6; 11.5 for 11.6).

## Programs

`read_off.py`, `read_off_made_up_run.txt`; `three_lines.py`, `letter_on_heaviest.py` and their runs. The numbers of lines 1 and 2: relays/sm_M162_P952/REPORT.md, section 3a; relays/sm_M153_P979/REPORT.md, section 2; relays/sm_M163_B2126/REPORT.md.
