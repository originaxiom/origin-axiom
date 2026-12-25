# K10 read hostilely

*2026-12-25. Expectations first (`EXPECTATIONS_BEFORE.md`), written before `RELAY_K10.md`, `K10/first` and `K10/second` were opened. Data-free. 0 of 19.*

## Verdict: stands with corrections

The lemma stands. The form c, its numbers and the counts drawn from it stand; I have them again by a route of my own. **The mirror is no longer only seen: it is proved below.**
What does not stand is what the page builds on the numbers: that another coupling would give no more, that the three strengths come from a shape with no dial, that
this is the first such place, that B2080 is answered, and the count of what is put in.

## Findings, in order of weight

### 1. The ratios are the coupling's, and the page says that another coupling "gives no more"

*Where:* section 1, "**Any other coupling without derivatives gives no more.** [...] Only the numbers in front differ, and they are the same on every history."

*What is wrong.* The second sentence is right and undoes the first. All that is read off later (2 : 1 : 1, 3 : 2 : 1, the seven directions, three different numbers, the
smallness) hangs on the numbers in front. Three symmetric tensors give five numbers without derivatives (`couplings_out.txt`): tr a tr b tr c, three of the kind tr a tr bc, and tr abc. If the two matter
waves are treated alike, four numbers in front are left on g and the bendings. That is three ratios to choose, and no history sets them.

*How I know.* Take tr abc in the place of the volume, on the same histories (`couplings.py`):

| | the volume | tr abc |
|---|---|---|
| along g, every history | 2 : 1 : 1 | **1 : 1 : 1** |
| the ring, five and seven ticks | 3 : 2 : 1, at y0 y0 = 1/5 | **2 : 1 : 0**, at y0 y0 = 1/2 |
| any direction beside g that returns itself | one strength is sqrt3 y0 | **one strength is exactly 0** |
| three ticks, the scalar along the edges as x, y, z | the numbers of the matrix (0 z y; z 0 x; y x 0) | **x : y : z, anything** |

In general along g it is |3 P| : |Q| : |Q| for P y0^3 + Q y0 r r + c. *The same freedom comes in a second time by the norm:* g and the bendings are two fields that the law never mixes (B2076, section 6; sm3), so
one norm for both is a choice unless matter is said to be one field with one norm.

*The page's reason for the volume* is that it "needs no lengths". That is a reason and not a proof. The norm of the waves and their law use lengths; and main took back the same argument once, because a closed history
brings lengths of its own (P-906, S309l, on B2072).

### 2. Three different numbers come out where the history says nothing

*Where:* "In short": "the three are **different on ten of twelve histories, and fixed;** on five ticks and seven ticks, whose form is 0, they are 3 : 2 : 1"; section 6: "**A place where three different numbers come from a shape with no
dial on it.**"

*What is wrong.* 3, 2 and 1 are three different numbers. So they are different on all twelve. On five and seven ticks c = 0, the history gives nothing at all, and still there are three. **So that they differ is the coupling's doing and the scalar's
direction's, and no sign of the history.** What the history does is to break the ring into six directions and to move the numbers. And there are dials: the numbers in front (finding 1) and the direction.

### 3. "The first place on this line" is not so

*Where:* "It is the first place on this line where three kinds of one thing get three different numbers that nobody has set."

*What is wrong.* B2079 has it already, from this same session's K7: three parities, three lengths, 0.344569, 0.503958 and 1.400303, on F F F L F L L L F L L, fixed by the shape, with no scalar, no coupling and no
direction. There the numbers are set by nobody in a stricter sense than here. Here somebody sets the scalar, the coupling, its norm, that the direction returns itself, and which one. (B2067's three
versions are no such place: they get no three numbers. B2080, section 3, has numbers for two waves, not three.)

### 4. What is put in is counted three ways, and all are too low

*Where:* "It rests on four things that are put in"; section 5, whose list has seven.

*What is wrong.* Four and seven do not agree. And the list leaves out:

- **E17,** "no further field, of matter or of forms". A scalar breaks the entry as it stands. (A scalar has no hand, so the number four does not fall; but the entry must be said otherwise.) The page never names E17.
- **Its place in the five.** `PLAN_K10.md` says that it "is left aside here". The relay does not say it. Charged matter of one hand gets a strength only from a scalar that is no singlet of SU(5), and a scalar five that serves u, d and e must stand
  in the odd version (B2074, section 4). That is not hard to have: the half-turn leaves both bendings as they are (`mirror_out.txt`), so the odd version keeps the weak doublet with all three waves and no triplet. But it is put in.
- **A five is complex.** Then v is a direction in three complex unknowns: four dials and not "two dials". That v is real is one more choice. If "returns itself" is asked up to a phase there are more than seven: on L L F L F L F at least two that no phase makes real, with
  1 : 0.71 : 0.56 (`couplings_out.txt`).
- **"Some directions pick themselves" has no term behind it.** C(v, v, .) has the scalar in it twice and matter's place once. Two fives do not make a five-bar, so SU(5) has no such term and no cube of the scalar. A term of
  fourth degree, |C(v, v, .)|^2, may stand, and these directions are among its stationary ones. That is one more thing to put in, and it does not say which.
- **Such a scalar comes three at a time.** It has the same three waves; so there are three light doublets, and v is a mixture of them. That just these three stand is a law along the history that a scalar has to be given.

The strict count is at the end.

### 5. Unfair to B2080

*Where:* section 6: "B2080's "no masses come out" holds for a constant scalar. For one that changes the history they do."

*What is wrong.* B2080, section 5, says: "**No masses come out.** A scalar that is constant gives all three the same. One that is not would set them apart, and by numbers of the history; there is none on this line." So the second half
of the draft's point is B2080's own, and its reason still holds: no such scalar is on the line. Nor do masses come out here. What comes out is ratios of strengths, for a scalar, a coupling and a direction that one supposes. *And the draft's own scalar
along g is the same everywhere, and gives 2 : 1 : 1 and not three alike.* So "holds for a constant scalar" is not so with this coupling. B2080's sentence is about a scalar that acts as a number.

### 6. The large ratios: stronger than the evidence, in both directions

*Where:* "**The large ratios mean nothing.** One of the three numbers happens to lie near 0."; "Ratios above a hundred do turn up, and just as often when the form is drawn by chance."; "*Nothing in a history makes a strength small.*"; "**no hierarchy is found.**"

*The baseline is fair.* 40 forms are few (three or four hits), but with 4000 it is 8.4 and 10.7 in a hundred, and 9.8 to 13.2 for four other ways of drawing (`strengths_out.txt`). What is said from it is not fair:

- "Just as often" is not what is seen. It is two shapes of nine (a run and its reverse are one), 22 in a hundred against 8 to 11. By chance two or more of nine come in 16 to 23 cases of a hundred. *So the list is too short to tell,* and that is all.
- **All nine shapes have a ratio above ten.** By the draft's own drawing a form has one in 66 to 70 of a hundred, so all nine would in 2 to 4 of a hundred. If A of one history is drawn with B of another it is 21 of a hundred. The page does not say it.
- **"Happens to" hides an exact rule.** Beside g the three strengths are, with k the value of c at the angle of v and k'' its second derivative there,

  > sqrt3 y0,   |3 y0 y0 - 1| / (sqrt3 y0),   |-y0/sqrt3 + r (k'' + 3 k)|.

  The second is v's own, C(v, v, v). It is 0 just where k = 1/(3 sqrt6) = 0.1361. *That is the number of three ticks.* On the nine shapes the greatest c is 0.66 to 1.07 times that number, and on the two with the large ratios 0.98. It cannot go far beyond:
  c is at most sqrt(W)/(3 sqrt6), with W B2080's own number of that wave (`bound.py`). I do not say that this makes strengths small. It says that the page may not say that nothing does.
- "Nothing in a history makes a strength small" fails on the page itself: on three ticks, along an edge, one strength is exactly 0. With tr abc one is 0 always.

### 7. "Two that have not" is one, and the mirror is a theorem

*Where:* "(Seen on all seven such where both numbers are there. That the reversal turns the two bendings as a mirror does is not proved.)"; "missing on the two that have not"; the "ten of twelve".

*What is wrong.* It can be proved (next section). And L F L L F F F F and its reverse have **one and the same two-sided space,** one plane of waves and one c (point 5 of the proof). They are one datum. That their
numbers agree to 0.0001 tests the method; it is not a second case. So there is **one** shape with no reversal, and the list has **eleven** shapes and not twelve histories' worth: nine with a form that is not 0.

### 8. "All of it is real. Nothing here tells matter from its opposite"

True of the three waves, and of the strengths if v is real. With a complex v, which a five allows, one kind of matter gets C(v, ., .) and another C(v*, ., .), and the determinant of the commutator is not 0 for a v drawn at random (`couplings_out.txt`). So the sentence
rests on the choice of a real v. *With a real v something else follows that the page does not say: one scalar gives every kind of matter the same three ratios, and nothing turns one kind against another.*

### 9. Smaller things

- **The title,** "nothing in them can be turned", against section 4, "If v is free there are two dials again".
- "A form of degree three in three unknowns has at most seven of them." Only if they are finitely many; two lines on there is a ring. *Exactly:* beside g there is one direction for each angle at which c stands still. So it is three in all or seven, never five, and
  a ring if c = 0.
- **The bold row** should read 0.1008, 0.0322 and 1.30 (0.100805, 0.032197, 1.29552; `second_program_four_more_out.txt`, `third_route_out.txt`). The angle is given only up to its sign.
- **The second computation is not mentioned,** nor that it did eight histories and not twelve. It has them to six places, without having seen the first. I have run it, unchanged, on the other four: the same.
- L F L L F F F F is not on B2080's list of fourteen. That it has two waves and no more rests on K10 (second program, and mine).
- "held, to 0.00001" cannot be seen in `K10/first`, where the table has a bare 0. `K10/second` has it to 1e-7.
- The strengths are sqrt V times C(v, ., .). "Between 0 and 1.21" should say so.
- `RELAY_K9.md` asks to be kept from two seats until P-923 is answered. This page tells what it proposes. The same request should stand here.
- "If the three kinds of matter are to have strengths far apart" reads as if nature were meant. Better: "Who wants strengths far apart".

## The mirror, proved

**Theorem. Let H be an odd history that is its own reverse, closed with no axis into a hyperbolic space, with two bendings and no more. Then one motion of its two-sided space N turns the plane of the two bendings as a mirror and leaves c as it is. So the angle 3 beta - alpha
is 0 or half a turn.**

*Proof.* 1. *The trace on the waves.* A motion s of N that turns space over has on the plane of the two waves the trace **minus half the sum, over its fixed points, of its trace on the four directions of space-time.** This is B2080's Theorem 3, said for s in the place of T: only the
first and second cohomology are there, and by duality the trace on the second is minus that on the first. (Lone fixed points, each with index one.)

2. *T and the half-turn h do nothing to the plane.* T has two fixed points with trace -2, so its trace is 2; it keeps lengths of waves and there are two, so it is the identity. h T is the turn of the run -H, closes on the same N (B2074, section 1), and has two such points as well. So it is the identity, and so is h.

3. *The reversal.* Write H as a ring U U', both their own reverse. The number of swaps in H is odd, so one of the two, say U, has an odd number. Let S change the sign of the second record, F = U S. Then S U S = -(U inverse), so as matrices **F F = -1 and det F = 1,** and F H F^-1 = -(H inverse). By B2079 (part b,
agy-002's step) F takes H H to its inverse exactly, so it is a symmetry s of N. It turns the way along the run round and keeps the sense of the fibre: **it turns space over.** And s s is the half-turn h. (Mostow: these are motions, and the equations hold for them.)

4. *Its fixed points.* h is not the motion that moves nothing: it is -1 on the first homology of N, which has t t elements and at most two generators, and for t > 2 that is not the identity. Let s fix a place. There it turns space over, so it is a turn by an angle f about a line together with the mirror across it. s s = h is a turn by 2 f; it is not
the identity and done twice it is. So f is a quarter. The trace on space-time is 1 - 1 + 2 cos f = **0.** So by 1 the trace of s on the plane is 0. By 2, s s is the identity there. A motion of a plane whose square is the identity and whose trace is 0 is a mirror. The density has the
sense of space twice, so c does not change under it. Measured from the mirror's line c is even in t, and only cos 3 t and cos t are left. QED

5. *A run and its reverse.* For an odd run S H S = -(reverse of H) inverse. So the reverse of H is, up to a change of records, the run -H read backwards; it has the same N, and its turn is h T or its like. By 2 both turns do nothing to the plane. So c is the same for both, and the angle is the same up to its sign, which nobody can tell.

6. *Powers.* If H is a k-th power, k odd, the shorter run turns N over. At both special points it is the mirror with a turn by 1/(2k), so its trace on the plane is -2 cos(pi/k): a turn by (k - 1)/2 k-ths. So on **every** fifth, seventh or higher odd power c = 0, and on a third power B = 0. (Expectation 2 of the plan, now by hand, given that there are just two waves.)

*Tested* (`mirror.py`, floating numbers): all motions of N were searched for on all twelve histories, the program being told nothing about reversals. Every history that is its own reverse has a motion of order four that turns space over, with two fixed points, trace 0 at both, and it is a mirror on the plane. L F L L F F F F
and its reverse have four motions only, and all four do nothing to the plane. *So there is no hidden symmetry on the list, and no reason for c to be 0 but a power.*

## What I looked for and did not find: these stand

- **The lemma.** det(x g + h) = x^3 - x |h|^2/2 + det h; g over sqrt(3 V) has norm one; C is six times the determinant; 1/(3 sqrt3), 1/(2 sqrt3) and 6/sqrt V are right. On the history itself in the place of N the waves are sqrt2 larger and c is the same.
- **c does not change with the size or with the choice of h1, h2** (the angle up to its sign).
- **T.** The density has the sense twice, and all three waves are left alone by T, so C makes sense on a space turned over. No coupling with the sense once can be made of three such tensors: nine places is an odd number.
- **The waves are B2080's.** T keeps the three of degree one and turns the sign of their three partners of degree two. On the twelve histories nothing of the other hand stands and no other degree, so nothing is left out. *On a history that is not on a list pairs may stand beside.*
- **SU(5) allows it:** ten-ten-five is the same when two copies are exchanged, as C is.
- **The strengths** are the right thing to read as ratios if v is real and each kind of matter has one norm: for a real symmetric matrix the sizes of its numbers. For a complex v it is the singular values.
- **The numbers.** A, B and the angle, by my route on six histories (`third_route_out.txt`), to four places; by the second program on the four that it had not done. 2 : 1 : 1 and 3 : 2 : 1 for the volume. Seven directions on each of the ten.
- **No two of the three strengths are equal** along any of the 54 directions beside g; the nearest two differ by 4 in a hundred (L F L L F F F F, 0.898 and 0.860).
- 17 of 48 above ten, two above a hundred: right. `K10/first/decisive.py` gives its kept output again.
- No number is compared with data, and no level is given to a history that has not got it.

## Sentences to put in the place of the wrong ones

1. *Section 1.* "**No other coupling without derivatives asks the history for more:** what it can say is c. But the numbers in front of the three terms are not the history's, and all ratios below hang on them. With tr abc in the place of the volume the scalar along g gives 1 : 1 : 1, the ring 2 : 1 : 0, and along every other direction that returns itself
   one strength is 0. The volume is chosen here, because it needs no lengths; that is a reason and not a proof."
2. *In short.* "with this coupling and the scalar along the history's size the strengths are 2 : 1 : 1 on every history; along the other directions that return themselves they are three different numbers on every history: 3 : 2 : 1 on five ticks and seven ticks, where the history has no say, and on the nine other shapes numbers that hang on the
   history as well."
3. *In short, the last lines.* "B2079 has three fixed lengths for three parities, with less put in. Here it is the three waves of matter that get three numbers, once a scalar, a coupling and a direction are supposed. *Nothing of that is on the board* (section 5)."
4. *Title.* "K10: on a rigid history the three waves can couple with three different strengths, if a scalar of their own kind is supposed; what the history gives is one form of degree three. A relay to main"
5. *Section 2, the mirror.* "*A history that is its own reverse* has a mirror that keeps c: the angle is 0 or half a turn. (Proved, given that there are two waves and no more: `K10/hostile/HOSTILE_READING.md`. The reversal that turns space over has the half-turn for its square, so its trace is 0 at each fixed point, and 0 on the plane.)"
6. *Section 3, the bold row.* "**L F L L F F F F** and its reverse, one two-sided space | 9.0808 | 0.1008 | 0.0322 | **1.30** (up to its sign)". Under it: "Computed twice by code that shares none: the second had not seen the first and has eight histories to six places; the reader ran it on the other four, and has three by a route of its own."
7. *Section 4.* "If v is free there are two dials again, and four if the scalar stands in a five, which is complex. **We ask that v returns itself.** No term of SU(5) asks it. Beside g there is one such direction for each angle at which c stands still: two or six, or a ring where c = 0."
8. *Section 4, the large ratios.* "**We draw nothing from the large ratios.** Two shapes of nine have one above a hundred, against 8 to 11 in a hundred by chance; nine are too few to tell. All nine have one above ten, against 66 to 70 in a hundred. A strength is 0 exactly where a stationary value of c is 1/(3 sqrt6), the number of three ticks, and the greatest c
   of the nine lies between 0.66 and 1.07 of it. Why, we do not know."
9. *Section 6, point 1.* "B2080 says that a scalar which is not constant would set the three apart, by numbers of the history, and that there is none on this line. There is still none. Here is what they would be for one kind of scalar and one coupling. They are ratios of strengths and no masses."
10. *Section 6, point 3.* "It gives no reason for a small number, and does not exclude one."
11. *Section 6, point 4.* "The waves are real. With a real v all is real, and one scalar gives every kind of matter the same three ratios. With a complex v, which a five allows, neither holds."
12. *Expectation 3.* "held; the reversal's mirror is on every run that has it, by a theorem, and is missing on the one shape that has no reversal."

## What is put in, strictly

Beyond the board of sixteen and one:

| | what | in the draft's section 5 |
|---|---|---|
| 1 | matter carries a direction (two at B2080's strict price, for E04, E14 and the three) | yes |
| 2 | no axis | yes |
| 3 | a further field, so E17 is said otherwise | no |
| 4 | it is a scalar in the five, in the odd version | no |
| 5 | it carries a direction too, with a law along the history that leaves just these three | half: "a change of the history" |
| 6 | it has a value, and the value is real | no |
| 7 | the coupling is the volume, with one norm for g and the bendings (three ratios) | half: "the coupling" |
| 8 | the value lies along a direction that returns itself | yes |
| 9 | which of them (one of seven; up to the mirror, where there is one, of five) | yes |
| 10 | which history (it costs what it takes to name it) | yes |
| 11 | E08 or E15 goes, since no hyperbolic history has the level five | yes, as a proposal |

**Eleven, where the front of the page says four and its section 5 names seven or eight.** Out go E14 and the three, by B2080's trade, and nothing else. *What comes back for it: on one shape three numbers, on each history that is its own reverse two and a sign, on third powers one, on higher powers none.*

## How I looked

Python with numpy; SnapPy for the domains only. `third_route.py` (waves as sums of u^-3 (3 n n - g), matched as tensors across the faces, Gauss points; half a minute a history), `mirror.py` (all motions of N; 15 to 25 seconds a history; the lines beginning with ERROR that the library prints were left out of the kept output),
`strengths.py`, `couplings.py` (a second each), `bound.py` (half a minute a history). Everything in floating numbers, no enclosure. *Not looked at:* couplings with derivatives; whether the volume grows out of any law; histories that are not in the table; loops.
