# K4, the hostile reading: what can stand on a closed run (P-909), two blind computations read against each other

*Package K4 of `relays/closed_line_2026-12-25/PLAN.md`. Role: the hostile reader of `K4/first/` and `K4/second/`. Data-free. 0 of 19; nothing here changes that count.*

## 0. Expectations, written before the two folders were opened

Written from the task, card M101 (`docs/seats/agy-exp.md`, lines 15 to 23), B2064 sections 1 to 3 and its table, `two_closings.py`, `balanced_only_if_equal.py`, and the pages of B2063, B2053 and B2056. Everything in this section was worked out by hand; no script had been run and neither folder had been listed beyond its name.

**E1. The condition.** A state is (the common point's doublet) x (a weight w of g on a piece of the matter). Phases phi_1 .. phi_5 of g on the five, sum a whole number. Weights: the one, 0; the five-bar, -phi_i; the ten, phi_i + phi_j with i < j; the conjugates, the negatives, with the quarter 3/4 in place of 1/4. The state's phase is t = 1/4 + w. The script's condition (`closes` in `two_closings.py`) is n (2 t + 2 b) = 1/2 and n (2 t - 2 b) = 1/2 modulo 1.
- For the one (w = 0) this is the still state's own condition: n is an odd multiple of the least axis 1, 2, 3 for b = 0, 1/8, 1/6, and no n for b = 1/4.
- For a charged weight it then reads 2 n w = 0 modulo 1. The five-bar gives 2 n phi_i whole; the ten follows.
- So I expect: **g goes over exactly if g^(2n) = 1**, on an axis on which the still state goes over, and on no other axis. (If only the charged states are asked: with c = 1/2 - n/2 - 2 n b the five-bar asks -2 n phi_i = c, the ten asks -2 c = c, and both signs of b ask 4 n b whole, so c is 0 or 1/2 and 3 c = 0, hence c = 0: the same answer.)
- Finite up to conjugation: the classes are the multisets of five elements of Z/2n with sum 0. I expect **3, 14, 42** classes for 2n = 2, 4, 6, and 201 for 2n = 10.

**E2. The three least axes.**
- Orders: at n = 1, one class of order 1 and two of order 2. At n = 2: 1, 2, 11 classes of orders 1, 2, 4. At n = 3: 1, 2, 6, 33 classes of orders 1, 2, 3, 6.
- Hands (net hand -S/2 at t = 1/4 + w): for b = 0, w = 0 gives -1 and w = 1/2 gives +1. For b = 1/8, w = 0 gives -1, w = 1/2 gives +1, w = 1/4 and 3/4 give 0. For b = 1/6, w = 0 gives -1, w = 1/2 gives +1, the other four sixths give 0. The neutral state has -1 for every g.
- **Only g = 1 has all fifteen charged hands equal, in each of the three lists.** All fifteen +1 is impossible (the five-bar would ask every phi_i = 1/2 and the ten would then sit at 0). All fifteen 0 is impossible at n = 2 (two odd quarters add to 0 or 1/2) and at n = 3 (the allowed sixths lie in {1, 4} or in {2, 5}, and neither set has five members with sum 0 modulo 6).
- What stands: at g = 1 the group is SU(5) and all sixteen states have the one hand. At diag(1,1,1,-1,-1) the group is S(U(3) x U(2)), Q and L have one hand and u, d, e the other: not free of anomalies. At diag(1,-1,-1,-1,-1) the group is S(U(1) x U(4)), four of the five-bar and four of the ten against the rest.
- The anomaly: I expect the cubic form and the linear form of the hands on the four commuting charges to vanish together only for equal hands (rank 14 of 15), as `balanced_only_if_equal.py` prints.

**E3. The moves' own action.** With rho the Weil representation of SL(2, 5) on functions on Z/5 (3 + 2), an odd run with matrix M (determinant -1) has g = -rho(2M) on the 3 and +-i rho(2M) on the 2, so g g = rho(M M) and **g goes over at axis n exactly if M^(2n) = 1 modulo 5.** The 120 matrices of determinant -1 modulo 5: 30 of trace 0 (M M = 1, g g = 1, g conjugate to diag(1,1,1,-1,-1)); the two scalars +-2 (g of order 4, phases 1/2, 1/2, 1/2 and 1/4, 1/4 or 3/4, 3/4); 48 of trace +-1 not scalar (M M of order 10); 40 of trace +-2 (M M of order 6).
- At the least axis: trace 0 modulo 5 on every run that has a hand; the scalars on runs that turn the cube by a quarter; nothing else.
- The tick has trace 1: its own action on the five does not go over at 3 or at any odd multiple of 3. Three ticks: trace 4, not scalar: no. Add, add, tick: trace 2: not at 2, but at the larger axis 6.
- **Never balanced:** on the 3 the action is minus a rotation, so u has a weight at phase 0 and d one at 1/2, and these two states have opposite hands on every run that has a hand. This does not depend on the sign left free on the 2.

**E4. A larger axis, and a sign on the fibre.**
- A larger axis n (an odd multiple of the least): g^(2n) = 1 again; more classes, still finitely many.
- **I expect g = 1 to stop being the only balanced field already at three times the least axis:** diag(e(1/2n), e(-1/2n), 1, 1, 1) at n = 3, 6, 9 for no turn, a quarter, a third has all fifteen charged weights within the window where S = +2, with the group S(U(1) x U(1) x U(3)) left. At n = 5 on an unturned run I count five such classes besides g = 1 by hand. As the axis grows the balanced fields fill an open region of the torus (B2063's |phi| < 1/24 on the line of hypercharge). A page that says "only the still field is balanced" without "at the least axis" would be wrong.
- The centre of SU(5): goes over only if 5 divides n; and then the five-bar and the ten get different hands. So the plan's expectation "the centre of SU(5) and little else should survive" fails, and I expect the pages to say so.
- A sign of type 3 + 2 on the fibre: possible only on a run that keeps a parity (unturned: three; a quarter: one; a third, the tick among them: none). g must commute with the sign; the condition is still g^(2n) = 1; the states that feel the parity have the same b (B2063 section 5), so the same hands. At the least axis g = 1 is the only balanced one, the group left is S(U(3) x U(2)), all sixteen with one hand.

**E5. Rows 6 and 7.** Row 7 ("the field on the five is still") is never free on a closed run (no continuous number). Without the demand of freedom from anomalies it is chosen among finitely many (3, 14, 42). With it, at the least axis, it is forced. At a larger axis it is chosen among finitely many again. Row 6 stays a premise; the action it would bring with it (B2056) goes over only on special runs and is never balanced.

**Where I expect a computation to go wrong:** 2n against n in the exponent; the sign of the hand; classes counted up to conjugation against up to conjugation and inversion; "only the still field" said without the axis; the centre; the phases of the Weil representation; "on which runs" said of more runs than were computed; the fibre sign treated without asking that g commute with it; the plan's failed expectation passed over.

*(Section 0 stands as it was written, before `first/` and `second/` were opened. This reader's own computation, `own_route.py`, was also written and run before they were opened; one of its tests was wrong about half turns, where a run's lift may anticommute with a kept parity's unit, and was mended before the folders were opened. After they were opened it was changed in two places that touch no number: it can be imported by `after_reading.py`, and a line it printed twice is printed once. Everything below was written after.)*

## 1. What was done to look

- **Swept** (rule 7), before computing. Last line, with one lane's name replaced by the plan's own words for it, since that name holds a word this folder may not carry:
  `VERDICT topic-sweep /P-909|SU\(5\).{0,120}(closing|axis of order|goes? over)|(field|holonomy).{0,80}(goes? over|over the closing)|what can stand on a closed run/ (full text): 1 of 1805 arcs on main match (PROVED 1); 1 register rows match (QUEUED 1); 6 other lanes match (agy-002/verify 5, agy/qhc-listening-2026-12 5, chat1/web-seat 4, [the assistant session of 2026-12-20] 5, cld/intelligent-fermat-4en5k8 10, sm/cards 5)`
  The arc is B1293, by its verdict line a seat harvest of 2026-09-06 on other subjects; not opened. The register row is P-909 itself; only the head the sweep prints was read. No lane was opened. Main's sealed answer and the answer of the seat that was asked were not looked for.
- **The three sweeps the two pages quote were run again:** each ends with the line the page prints. Of the arcs the second's wider sweep names (B1939, B2057, B2058) the first twelve lines of each page were read here: a harvest and two arcs of the older road (a phase by hypercharge, the end open). None treats a closing.
- **Read:** both RESULT.md pages whole; every script and every kept output of both folders; `condition_before_reading.txt`. Of the record: the card's lines; the pages of B2053, B2056, B2063 and B2064, whole; of B2064's scripts `two_closings.py`, `balanced_only_if_equal.py` and `special_points.py` with their outputs; the two lines of B2056's `two_roads_out.txt` that carry its count (524, 2124); and the rule on words in `scripts/gates/gates.py`.
- **Run, in a copy outside the repository** (the scripts write beside themselves, and this reader may write only in its own folder):

  | script | exit status | time here | kept output made again |
  |---|---|---|---|
  | `first/decisive.py` | 0 | 7 s | byte for byte the same |
  | `first/control.py` | 1 | 66 s | lines 0 to 4, 6 to 8, 11 to 13, 16 to 19, 22 differ: 16 of 26, as the page says |
  | `first/control.py swap` | 1 | 20 s | lines 20, 21, 23, 24, as the page says |
  | `second/decisive.py` | 0 | 5 s | byte for byte the same |
  | `second/control.py` | 1 | 6 s | 18 of 30 lines change, as the page says |
  | `second/control.py --clean` | 0 | not timed | 0 lines change |

  Every other script that writes a kept output (`closing_fields.py`, `moves_field.py`; `closing_and_fields.py`, `anomaly_rank.py`, `hands_two_ways.py`, `moves_on_the_five.py`, `fibre_sign.py`) was run twice with two different hash seeds: all seven outputs came out byte for byte as kept. `gap -q gl25_orders.g` gives the kept file. The four hashes on the pages (first 16 hex digits of SHA-256 of the two decisive scripts and their outputs) and the one of `second/control.py` are those of the files.
- **The hard rules, in every file of both folders:** none of the five words; no path that starts at the root of a machine; no kept `*.log`; no compiled file kept; no measured value; no float in a kept output except the tested bound "below 1e-30" of `hands_two_ways_out.txt`. The string "verify" occurs once, in `first/RESULT.md`, inside the sweep's own line as part of a lane's name; nothing is said to have been checked by another. Personal names: none (the names in "Weil representation", "Fourier transform", "Gauss sum", "Wilson line" are terms).
- **Own computations:** `own_route.py` (before the folders were opened), `after_reading.py` and `compare_lists.py` (after). Section 5.

## 2. How the expectations of section 0 came out

- E1 (the condition, g^(2n) = 1, 3, 14, 42, 201): as expected, in both pages and in `own_route_out.txt`.
- E2 (orders, hands, only g = 1 with equal hands at the least axes, the groups): as expected, line for line (section 3).
- E3 (the moves' own action: g g = rho(M M); 30, 2, 48, 40; where it goes over; never balanced): as expected.
- E4 (a larger axis; the centre; the sign): as expected, with one thing not foreseen: **on third turns, from the axis 15 on, there are fields that leave no charged hand at all** (12 at the axis 15, the centre among them). Section 0 only shows that there are none at the least axes, and its sentence that the centre's five-bar and ten "get different hands" is wrong on third turns, where both get none. Both pages have this right.
- E5 (rows 6 and 7): as expected.
- Of the places where I expected a slip, none was hit by either page: both have 2n; both say "at the least axis" wherever "only the still field" is said; both count classes up to conjugation and give the count up to inversion beside it (10 and 26); both ask that g commute with the sign; both report the plan's two failed expectations in a section of their own.

## 3. The two results read against each other

Each line: what the first says, what the second says, and this reader's own number.

| item | first | second | this reader | agree |
|---|---|---|---|---|
| 1. the condition | n an odd multiple of the least axis and g^(2n) = 1 | the same | the same; also from U itself, with no b (section 5, check 1) | yes |
| 1. searched | grid 1/(4n), n to 10; 1/(10n), n to 3 | grid 1/(240n), n to 12; all multisets in (1/120)Z, nine axes | grid 1/(24n) at n and 3n; grid 1/24 by matrices | yes |
| 1. the count | (C(N+4,5) + [5 divides N] 4N/5)/N; 3, 14, 42, 201, 364, 1463, 2126, 9276 | the same formula; 3, 14, 42; 42, 201, 612; 364, 2126, 7192; 1463, 9276, 32637 | the same numbers | yes |
| 2. the three lists | 3 + 14 + 42 classes with order, group, sixteen hands, both anomalies | the same | the same | yes: 59 of 59 lines the same in all three (`compare_lists_out.txt`) |
| 2. up to inversion | 3, 10, 26 | 3, 10, 26 | 3, 10, 26 | yes |
| 2. free of anomalies | g = 1 alone in each list; mixed anomaly 0 on 2, 5, 10 | g = 1 alone; mixed rank 4 | g = 1 alone; 2, 5, 10 | yes |
| 2. the statement on fifteen hands | rank 14, kernel the equal hands | rank 14, three programs | rank 14; and all 3^15 hands in {-1, 0, +1}: 3 without cubic anomaly | yes |
| 2. the hands a second way | not done (said) | at the two special points, 588 of 588 | the record's own formula typed again: 885 of 885 states of the three lists | yes |
| 3. the group | 240 matrices; pairs 11520, odd 5760 | 240; 11520; 5760 | 240 from generators S and T with their relations tested; 48 x 120 = 5760 | yes |
| 3. orders of g on the 120 odd elements | 2 (30), 4 (2), 12 (40), 20 (48) | the same; GAP on the count matrices | the same | yes |
| 3. where it goes over | trace 0 modulo 5 at every axis the state allows; quarter turns also the multiples of the identity at 2, the rest at 6 or 10 | the same | the same | yes |
| 3. pairs with a hand, least axis | 60 of 240, 384 of 1440, 480 of 1920 | the same | 30, 32, 30 of 120 elements: the same shares | yes |
| 3. named runs | 42 of up to 8 adds: 28 with a hand; 7, 10, 11 | 390 of up to 12 adds: 233; 59, 94, 80 | both, from the lifts and the count matrices modulo 5: 28; 7, 10, 11 and 233; 59, 94, 80 | yes |
| 3. the shortest runs | L L L L F; then L L L F F F, L F L F L F | F L L L L; F F F L L L; nine adds for no turn | the same | yes |
| 3. balanced | on no odd pair (3600 of 3600 have opposite hands on a state of the five-bar and one of the ten) | 0 of 27 classes, either sign of the ten | on no element, either sign of the ten | yes |
| 3. the record's own count (B2056) | not made | 524, 2124, 0, 0, 0, 0 | 524, 2124, 0, 0, 0, 0 from this reader's matrices | second and reader |
| 4. balanced with a hand, m = 1, 3, .. | 1, 2, 6, 14, 31, 54, 98, 152 | 1, 2, 6, 14, 31, 54, 98 | the same, 152 at m = 15 | yes |
| 4. first S(U(3) x U(2)) | m = 13 | m = 13 | m = 13 | yes |
| 4. no charged hand at all | none on no turn and on a quarter (argument, and N to 64); third: 12, 10, 32, 48, 88, 122 | none, none; third: 12, 10, 32, 48, 88 | none, none; 12, 10, 32, 48, 88, 122 | yes |
| 4. the centre | only where 5 divides n; hands opposite, or one of them 0, or all 0 on third turns | the same | the same | yes |
| 4. the ten turned | 0 at the least axes; the centre at the axis 5; 2 more at the axis 7 | 0, 0, 4, 2, 6, 8, 14 on unturned runs, 0 elsewhere | the same | yes |
| 4. the sign on the fibre | 6 and 50 classes; g = 1 alone balanced; not on a third turn | the same; larger axes 5, 24, 68, 167, 331, 620 | 6 and 50, 56 of 56 lines the same in both; 1, 5, 24, 68, 167, 331, 620 | yes |
| 5. row 7 | forced at the least axis; one of 3, 14, 42 without the demand; finitely many at a larger axis, the silent ones counted in; free with the end open | forced; finitely many (2, 6, 14, 31, 54, 98); free only at the open end | as the first | see finding 3 |
| 5. row 6 | count not lowered | count stays; "the group stays whole" | - | see finding 4 |
| the plan's expectations | two failed, said | two failed, said | - | yes |

**Every number that both pages give is the same in both.** The differences, all of them:

1. **The other order of the lift.** First page: "on 18 of them only"; its own output: 16; second: 174 of 390. Finding 1.
2. **The doublet's turn on a named run.** The first takes i U whatever the number of swaps; the second takes i for each swap. Finding 2.
3. **Row 7 at a larger axis.** The first counts the fields with no charged hand on third turns; the second's list leaves them out. Finding 3.
4. **Ranges.** First: m to 15, axis to 45, the ten turned to m = 7; second: m to 13, the ten turned to m = 13, the sign on the fibre to m = 13. No number in conflict; this reader has all of them (section 5).
5. **The runs named.** 42 of up to 8 adds against 390 of up to 12. The second's runs cut at 8 adds give the first's 28; 7, 10, 11.
6. **The group of pairs.** First: the 48 lifts times the 240 matrices. Second: 96 doublets (the lifts with powers of i) and 240 matrices, of which the pairs that occur are half. Both 11520 and 5760.
7. **What one has and the other has not.** Only the first: the count of classes with no mixed anomaly; a factor of the centre on the add; the argument by intervals for quarter turns. Only the second: the hands a second way; the record's count 524, 2124; GAP; the sign at larger axes; the condition written down before B2064's section 2 was opened.
8. **Names.** S(U(1)^5) in the first, U(1)^4 in the second: one group.
9. **The decisive scripts.** First: 26 lines, the five exact in the field of 120th roots and again modulo 241, needs python-flint. Second: 30 lines, the five modulo 241 only, standard library. Finding 6.
10. **Reading.** The second read B2064 whole and says so. Finding 10.
11. **Words on row 6.** The second adds a sentence the first does not have. Finding 4.

## 4. Findings

Each: where; the words; what is wrong; how it is known. Severity in brackets.

**1. [wrong, small] A number that differs from its own source.** `first/RESULT.md`, "Definitions needed to check it from the page":
> "with this order U rho(x) U^-1 = rho(psi(x)) for x = a, b on all 42 runs of up to 8 adds, and with the other order on 18 of them only (`moves_field.py`)"

`first/moves_field_out.txt`, section 1: "and on 16 of them with the opposite order." The script writes each run as its greatest rotation; with that choice this reader counts 16, and 18 with the least rotation (`after_reading_out.txt`, section A). So the page's 18 is not what its script prints. The number depends on which rotation of a cyclic word is written down, so it is not a property of the 42 runs; the second's "174" (least rotation; 170 with the greatest) has the same weakness. Nothing rests on it: the order used is the one that holds on all runs.

**2. [wrong in a table that no claim uses; a difference between the two] The hand of a named run.** `first/RESULT.md`, definitions:
> "The lifts' own signs (B2063, section 1: L up to a sign, the swap i or -i) turn all sixteen hands of a run over together; nothing below depends on that. The lists of item 2 take tr U > 0; the table of runs in item 3 takes U as the product above, so there the one's hand is "+" on some runs."

and the last column of `first/moves_field_out.txt`, section 4. The table takes the doublet's turn as i U with one i, whatever the number k of swaps. Carried exactly, each swap brings its own i: the turn is i^k U (the second has this: "the doublet with the quarter: 96 elements X = i^k U"). The two differ by a sign on the runs with k = 3 modulo 4. Computed here from the integer quaternions (`compare_lists_out.txt`, section 3): with i U this reader gets the printed sign on 42 of 42 rows; with i^k U the sign of the neutral state differs on 15 of the 28 runs that have a hand, all with k = 3 modulo 4. The plainest case: the table prints "-" for the tick and "+" for three ticks; carried exactly they have the same hand, and no choice of the two free signs (L, the swap) changes that, since both runs have an odd number of adds and an odd number of swaps. So the sign the column prints on those 15 runs is not the hand of the moves carried exactly, and the reason the page gives (the lifts' own signs) is not the reason. The task's own wording has "X = i U", which the first followed. No statement of the claim depends on it: going over and equality of the fifteen hands are blind to the sign.

**3. [overstated by its own definition] Row 7 at a larger axis.** `second/RESULT.md`, item 5:
> "**With a larger axis it is chosen among finitely many:** 2, 6, 14, 31, 54, 98 balanced fields at 3 to 13 times the least axis."

The page defines "**Balanced:** the fifteen charged hands are all equal", which includes all fifteen 0, and says itself in item 4 that on a third turn from m = 5 on there are 12, 10, 32, 48, 88 such fields. Those are free of anomalies as well. So on a third turn, the tick among them, the fields free of anomalies number 2, 18, 24, 63, 102, 186 at m = 3 to 13, not 2, 6, 14, 31, 54, 98 (`after_reading_out.txt`, section B). The list is right for "balanced with a hand", which is what the table of item 4 is headed. The first page has it right ("and on third turns the silent fields from the axis 15 on").

**4. [overstated] "Has to".** `second/RESULT.md`, item 5, row 6:
> "The Standard Model's group has to come from row 8, the sign on the fibre, which exists on unturned runs and quarter turns and not on the tick; or from an axis 13 times the least one or more."

What was computed: among flat fields with a holonomy round T and at most one sign of type 3 + 2 along one kept parity, a balanced field leaves S(U(3) x U(2)) only in those two ways. The page's own "Not done" lists the other holonomies on the fibre. They exist: on the tick's closed space a -> diag(-1,-1,1,1,1), b -> diag(1,-1,-1,1,1), T -> the cyclic turn of the first three axes is a flat field of SU(5) (the relations T a T^-1 = b, T b T^-1 = a b, T^6 = 1 hold, `after_reading_out.txt`, section F), and its holonomies along a, b and a b are three signs of type 3 + 2. It leaves S(U(1) x U(2)), of dimension 4, so it does not bring the Standard Model's group either; which hands stand on it was not computed by anyone, and the family of such fields was not looked at. So "has to come from" should read "among the fields looked at, comes only from", and "no such sign on the tick" (second) and "cannot carry the sign" (first) are true of one sign along one kept parity, as the card words it, and of nothing wider.

**5. [wider than computed] The reach.** `second/RESULT.md`, scope:
> "Items 1, 2, 4 and 5 hold for every odd run, because they depend on the run only through the turn b it gives the cube."

The second half of item 4 depends also on which parities a run keeps, and that was computed "on the 390 runs". It is true of every odd run: the first computes it on all 5760 pairs, and this reader on the 1023 odd words of up to 10 adds. The second's own evidence does not reach as far as its sentence.

**6. [a label stronger than its evidence] The second's decisive lines on the moves' field.** `second/decisive.py`, docstring:
> "From memory, not read here: a matrix of finite order that is 1 modulo an unramified prime above an odd p is 1, so orders, equalities and multiplicities of eigenvalues of these finite groups are the same modulo 241 as over the complex numbers."

Its ten lines on the moves' own field, and the two on the lift of a run and on the kept parities (the doublet is taken modulo 241 as well), are computed modulo 241 and nowhere else in that script. The lemma is used with "finite order" and "these finite groups" already granted; a relation that holds modulo 241, such as V V = 1, is not by that lemma a relation over the complex numbers. What makes those lines statements about the complex matrices is the exact script `moves_on_the_five.py` (ring of 60th roots, no reduction), which is not the decisive one. The first's decisive script computes the same lines exactly and again modulo 241. This reader's exact computation (field of 60th roots, python-flint) gives every one of the second's item 3 numbers. So the numbers stand; the second's decisive script alone does not carry item 3.

**7. [checks that cannot fail] Three.**
- `second/moves_on_the_five.py`, line 218: "assert td == pd or True".
- `second/decisive.py`, lines 413 and 418: "Rm = mmul(V, mmul(D, V))" and, among the relations, "and Rm == mmul(V, mmul(D, V))".
- `first/decisive.py`: the line for the half turn prints "each has g^(2n) = 1: True" where the classes found are "[0, 0, 0, 0, 0, 0]"; the flag is never touched there. (The second words the like line "where there are any".)

None hides a failure: the first is dead code beside a formula that handles both cases, the second repeats a definition, the third is an empty truth. They should go.

**8. [rule 4, exposure] A kept output that depends on what is installed.** `second/anomaly_rank.py`:
> "except ImportError: say('(3) sympy is not installed here; skipped')"

and the same for python-flint. On a machine without one of them `anomaly_rank_out.txt` would differ from the kept file. Both are in the task's list of tools, so it did not happen here.

**9. [small] "Nothing is written to disk."** `first/control.py`, docstring. It imports `decisive`, and Python then leaves compiled files in a folder beside it (seen in the copy). The repository ignores that folder's name, so nothing reaches a commit. The second's control switches it off.

**10. [protocol, declared] The reading list.** `second/RESULT.md`:
> "B2064's page was read whole, which is more than the list named (it named sections 1 to 3 and the table of section 6)."

Sections 4, 5 and 7 of B2064 say nothing on fields of SU(5) along a run, so nothing of the blind answer could have been taken from them. It is said plainly, and it is a departure.

**11. [an assumption stated heavier than it is] Theorem 2 with a field in place.** `first/RESULT.md`, scope:
> "Assumed, not shown here. B2064's condition for a field to be smooth over the disc (its theorem 1) and that the closed space keeps the open one's net hand (its theorem 2), used with the field g in place"

and the second likewise. The proof of theorem 2 asks two things of the piece that is put in: that the bundle on it is flat, and that T T has no eigenvalue 1 on the neck. With a field, on the line of a weight w, the first is g^(2n) = 1 itself and the second is that 1/4 + w + b and 1/4 + w - b are not multiples of 1/2, that is, no state on a wall. Both pages compute exactly these two things for every field that goes over, and neither says that this is what carries the theorem to the field. It is not shown again here either; the remark is only that the assumption is the record's proof read once more, not a new one. The second's count at the two special points (588 of 588) and this reader's (885 of 885) agree with it.

**Not a fault, and worth saying more strongly.** Both pages say that between two classes there is "no path" of fields that go over, the first "through flat fields of this kind", the second without the restriction. It holds for all flat fields on the closed space, whatever their holonomy on the fibre: T has order dividing 2n in the closed group, the elements of SU(5) of such order fall into finitely many classes, and along a connected family of flat fields the class of the holonomy of T cannot change. (An argument, not a computation.)

**Looked for and not found.** A statement its own outputs do not support, other than finding 1. A definition changed after the answer: the second's condition is on file, by its own account and by the file's time, from before B2064's section 2 was opened and before its scripts; "balanced" means the same throughout the first page. An expectation of the plan passed over: both pages give the two failures a section. A claim on main's sealed answer: none. A measured value: none.

## 5. This reader's own checks

All exact. Outputs: `own_route_out.txt`, `after_reading_out.txt`, `compare_lists_out.txt`; each script ends with one line that says whether all its tests held, and exits 0.

1. **The whole holonomy as a matrix, from U itself** (a route neither computation used: both read b off U, from its trace or its eigenvalues, and then call the record's function). U as a product of the integer quaternions 1 - i and i + j; (i U)^(2n) computed; on a state of weight w the holonomy of T T done n times is e(2 n w) (i U)^(2n). On all 1023 odd words of up to 10 adds the axes with (i U)^(2n) = -1 are the odd multiples of 1, 2, 3 and none on a half turn. On the 63 odd words of up to 6 adds and all 4095 classes with phases in multiples of 1/24, at the least axis, twice it and three times it: the classes whose sixteen states all get -1 are 3, 14, 42 at the least axis, 0 at twice it, and 42, 364, 42 at three times it, each time exactly the classes of that grid with g^(2n) = 1.
2. **The same by the record's function on a finer grid** (step 1/(24n), at n and 3n, with and without the neutral state): the same classes; nothing on an axis the still state does not allow.
3. **The anomaly, two routes neither computation used.** (a) All 3^15 = 14348907 choices of fifteen hands in {-1, 0, +1}: the cubic form vanishes for 3 of them (all -1, all 0, all +1), the linear one for 18327, both for 3. (b) The group left, on elements that do not commute: for the 1928 classes at the least axis and three times it, the anomaly computed from 5 x 5 integer matrices X that commute with g (minus the transpose on the five-bar, X on each factor of the ten, cube, diagonal entries weighted by the hands). Where the form on the four commuting charges vanishes (9 classes) it is 0 at all eight X tried; where it does not (1919) it is not 0 at one X at least. This is the step both pages take from memory ("an invariant cubic form ... is fixed by its values on commuting charges"). A first version with three X of small entries missed three classes by accident; it is said in the output.
4. **The hands by the count at the two special points** (B2064's `special_points.py`, typed again; the second used the same route with matrices of its own, the first did not): 45 + 210 + 630 = 885 states of the three lists, all equal to the rule.
5. **The moves' own action built another way:** from the generators T and S of the modular group with S^4 = 1 and (S T)^3 = S^2 tested exactly in the field of 60th roots of one, then the swap; one 5 x 5 matrix to each of the 240 matrices of determinant +-1 modulo 5, no clash; g g = rho(M M) on all 120 odd elements; eigenvalue phases by characters; orders 2, 4, 20, 12 on 30, 2, 48, 40 elements; on no element, with either sign on the odd functions and either sign of the ten, fifteen equal hands on a turn that has a hand. The record's own count comes out of these matrices: L on 524, Q on 2124, the singlets on none.
6. **The runs up to rotation, the numbers one page has and the other has not, the lists line by line:** section 3 above.
7. **A flat field on the tick's closed space with three signs of type 3 + 2 on the fibre:** its relations hold, and the group it leaves has dimension 4 (finding 4).

## 6. What stands

- The condition: on an axis that is an odd multiple of the least one, exactly the g with g^(2n) = 1; no field on any other axis or on a half turn; finitely many classes, by the formula both pages give.
- The three lists, all 59 lines, with orders, groups left, hands and anomalies; and that g = 1 is the only field at a least axis whose fifteen charged hands are free of anomalies, with SU(5) whole and sixteen states of one hand.
- The statement the record quotes, for the group left and not only for the four commuting charges.
- Item 3 as both pages have it: where the moves' own action goes over, that it never does on the tick or on three ticks, and that it is balanced on no odd run.
- Item 4: the counts at larger axes; that the still field stops being alone at three times the least axis; the fields with no charged hand on third turns from the axis 15; the centre; the sign of type 3 + 2 along one kept parity (6 and 50 classes, g = 1 alone balanced, the group S(U(3) x U(2)), not on a third turn).
- Item 5 as the first page words it.
- The first page's arguments by intervals (the sum of the phases is 0; never fifteen of the other hand; no field without a charged hand on a quarter turn) were read line by line and hold; every enumeration here agrees with them (`own_route_out.txt`, section 5: 0 in every line).
- The reports on the plan's expectations: two failed (the centre; the still field not alone on unturned runs, at the least axis), and both pages say so.
- Both decisive scripts and both controls do what the pages say.

## 7. The statement of the package as it should read

On an odd run closed along T T with an axis of order n, a flat field of SU(5) with holonomy g round T and none on the fibre goes over exactly if n is an odd multiple of the run's least axis (1, 2, 3 for no turn of the cube, a quarter, a third; no axis on a half turn) and g^(2n) = 1. Up to conjugation there are (C(2n+4, 5) + 8n/5 if 5 divides n) / 2n such fields: 3, 14, 42 at the three least axes (3, 10, 26 up to g and its inverse).

By B2053's rule at the phase 1/4 + weight, a state has the still field's hand if its weight is nearer to 0 than 1/4 - b, the other hand if it is nearer to 1/2 than that, and none otherwise; no state of a field that goes over is on a wall; the neutral state has the still field's hand under every g. The fifteen charged hands are free of the cubic and the mixed anomaly of the group that g leaves exactly if they are equal. At a least axis they are equal for g = 1 alone: SU(5) whole, the ten, the five-bar and the one each once, of one hand (the net count). The sign of type 3 + 2 put along T goes over every least axis, leaves S(U(3) x U(2)), and gives Q and L the hand opposite to u, d and e: its cubic anomaly is not 0.

The moves' own action on the five, g = W(run), has the order of the run's count matrix modulo 5: 2 (trace 0), 4 (twice or three times the identity), 12 (trace 2 or 3), 20 (the rest). It goes over at the least axis exactly on the runs with trace 0, and on quarter turns also where the matrix is a multiple of the identity; on the other quarter turns at the axis 6 or 10; on the other unturned runs and third turns at no axis, the tick and three ticks among them. The shortest runs on which it goes over at the least axis have 5 adds (a third turn), 6 (a quarter), 9 (no turn). Its fifteen hands are equal on no odd run.

At m times the least axis, m odd, the fields with fifteen equal hands and a hand number 1, 2, 6, 14, 31, 54, 98, 152 for m = 1 to 15, the same for the three turns; at m = 3 the second is diag(e(1/2n), e(-1/2n), 1, 1, 1), which leaves S(U(3) x U(1) x U(1)); S(U(3) x U(2)) is first left at m = 13. Fields with no charged hand at all: none on unturned runs and quarter turns; on third turns 12, 10, 32, 48, 88, 122 at m = 5 to 15. The centre of SU(5) goes over only where 5 divides n, and nowhere with fifteen equal hands that are not 0; at the axis 15 of a third turn it leaves none. With one sign of type 3 + 2 along a parity the run keeps (three on unturned runs, one on quarter turns, none on third turns) the fields are the g in S(U(3) x U(2)) with g^(2n) = 1, 6 and 50 classes at the least axes, and again g = 1 alone has equal hands, with S(U(3) x U(2)) left.

Row 7 of B2064's table: at the least axis, if the charged states must be free of anomalies by themselves, forced; without that demand one of 3, 14 or 42; at a larger axis one of finitely many (with a hand 2, 6, 14, ..; on third turns from five times the least axis the fields with no charged hand besides: 18, 24, 63, 102, 186 in all at m = 5 to 13); free only with the end open. The order of the axis is then a whole number put in. Row 6: its count is not changed. If the five is the records' own space, the field the moves would make on it has equal hands on no odd run, so with the demand it has to be off. Among the fields looked at, a balanced field leaves S(U(3) x U(2)) only with the sign on the fibre or from 13 times the least axis.

**Scope.** Flat fields with no holonomy on the fibre except one sign of type 3 + 2 along one kept parity. Anomalies of continuous gauge transformations only. The hand with a field in place is B2053's rule and B2064's theorem 2 read with the field; the two things that theorem's proof asks hold for every weight of a field that goes over. Computed twice inside one session and read hostilely inside the same session; not checked by another seat. Data-free. 0 of 19.

**To mend in the pages.** First: 18 to 16, or name the rotation (finding 1); the sign column of its table of runs, or its heading (finding 2); the empty "True" (finding 7); "Nothing is written to disk" (finding 9). Second: the list in row 7 (finding 3); "has to" (finding 4); the reach (finding 5); what its decisive script rests on for item 3 (finding 6); the two dead tests (finding 7); the optional imports (finding 8).

## 8. Not done in this reading

- Main's sealed answer and the asked seat's answer were not looked for; nothing here is compared with them.
- No wave equation was solved; the net hand on the closed space with a field in place rests on the record's rule and theorem, as in both pages.
- Flat fields with other holonomies on the fibre: one was written down and its relations tested; its hands and the group it leaves were not computed, and the family was not classified.
- Anomalies that no polynomial sees; any energy; Spin(10); any size, mass, angle or coupling.
- The two computations' claim that neither opened the other's folder could not be tested. The code does not suggest otherwise: the matrices on the five are built in different rings, the groups of pairs differ, and what the two share (the prime 241, the planted error) is the first choice the task suggests.

## 9. Files of this folder

| file | what it is |
|---|---|
| `HOSTILE_READING.md` | this page |
| `own_route.py`, `own_route_out.txt` | this reader's own computation of the five items, written before the two folders were opened; about 15 seconds; needs numpy, mpmath, python-flint |
| `after_reading.py`, `after_reading_out.txt` | the checks made after reading (sections A to F); about 40 seconds; imports `own_route.py` |
| `compare_lists.py`, `compare_lists_out.txt` | the kept lists of the two computations read against each other and against this reader's; reads the two folders, writes only here |
