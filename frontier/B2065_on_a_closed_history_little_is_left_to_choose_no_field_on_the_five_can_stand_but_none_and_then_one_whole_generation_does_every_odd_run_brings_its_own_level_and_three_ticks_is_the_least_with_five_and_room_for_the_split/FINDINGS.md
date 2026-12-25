# B2065 — On a closed history little is left to choose (the SM seat's, section 1 found by main as well): of all fields on the five only one can stand, none, and with it one whole generation of one hand; of all doublets only the undisturbed state at the quarter has a hand; every odd run brings its own level, and the tick's is five; and three ticks is the least history that has five for its level, room for the split, and no axis

**Verdict: PROVED** (finite lists gone through whole, and short arguments; exact; data-free). The SM seat's (its pages of 2026-12-24 and 25, harvest rows 2199 to 2201), every statement made again by main with its own code, section 1 also found by main under seal; agy-002 and sm3 on the question of section 4. 2026-12-25. **The questions of P-903, P-908 and P-909.** Read hostilely by agy-002 (M127, harvest row 2203), with its own code and its expectations first: the statements stand; their limits are said more sharply below, and the count of section 6 was too kind and is mended. A weave result: every closed run with an odd number of swaps; none is picked, though section 5 names one. **0 of 19.**

## Who found it, and when

- **Section 1** stands in the SM seat's expectations for main's six questions on the closing, written by hand before any run; their hash was public at 23:29 on 2026-12-24 (+0100), the text at 00:00. Main found the same at 00:27, with the same 3, 14 and 42 (the seat's page with these numbers was public at 00:00), and sealed it (SHA-256 77290e6f57292a9b8391693e9de97415b70c5cec89d1792d58e8b9266412f3f9, `verification/sealed/ONE_WHOLE_GENERATION.md`), without having read it. A blind card on it (M101) was out with agy-exp and is taken back.
- **Sections 2, 3 and 5** are the SM seat's alone. **Section 4:** main asked the question (P-908) and got one answer wrong; agy-002, sm3 and the SM seat each answered it by itself.

## What is put in

- B2064's table, rows 1 to 6 and 8, with the axis the least one that the state allows. Not put in: row 7, that the field on the five is still.
- That what stands on a closed space is free of anomalies: nothing there can carry them off.
- On the fibre nothing of SU(5), or a sign.

## Seen first

- **Swept:** `VERDICT topic-sweep /t t \+ 4|t\^2 ?\+ ?4|trace.{0,40}own level|level.{0,40}(comes with|brought by).{0,30}(run|act|tick)/: 1 of 1805 arcs on main match (PROVED 1); 0 register rows match (none)`; `VERDICT topic-sweep /(closed|closes|closing).{0,80}(field|holonomy).{0,60}(SU\(5\)|five)|quantised holonomy|Fibonacci group/: 0 of 1805 arcs on main match (none); 1 register rows match (QUEUED 1)`, which is P-909 itself.
- **GENESIS SE3** postulates the tick as the ground and its level as the prime its discriminant is, 5; B1876 and B1884 say what level a ground names, by its lines and by its discriminant. Section 3 gives that second reading another face.
- **Literature.** The groups of section 4 are the Fibonacci groups F(2, k), finite for k = 1 to 5 and 7 and for no other k; for even k the groups of closed spaces over the figure-eight (Helling, Kim and Mennicke, 1998; both from the seats' search extracts, not read by main). That a holonomy at a point where space is folded is quantised is standard for orbifolds (from memory).

## 1. What can stand on a closed run

A field T of SU(5) along the run goes over the closing for the matter, along T T with an axis of order n, only if T^(2n) = 1 *(M127: the gauge field alone would allow SU(5)'s centre as well, 15, 70 and 210 classes; the neutral state, the ten and the five-bar together do not)*: its angles are whole multiples of 1/2n with a whole sum. An open run has a four-dimensional family of fields; a closed one has a finite list. The charged hands are free of anomalies only if all fifteen are equal (the SM seat, B2064's row 2192). Going through the lists (`verification/closed_and_still.py`):

| the cube turned by | least axis | fields that close | free of anomalies | what stands |
|---|---|---|---|---|
| nothing | none | 3 | **1: no field** | **one whole generation, one hand** |
| a quarter | 2 | 14 | **1: no field** | the same |
| a third | 3 | 42 | **1: no field** | the same |

That nothing charged stands would be free of anomalies as well, and it does not occur. **So on a closed run "the field on the five is still" is no choice (row 7 of B2064's table goes), and neither is "a whole generation": nothing else can stand *(of fields that commute; of those that do not, the end of this section has the tick, and what can be said of the others)*.** The moves' own action on the five (B2056) is out on every closed run: on the tick and on three ticks it does not go over the closing, and where it does the hands never balance (`verification/field_on_the_five.py`, all 2880 pairs of cube and
level five). With three times the least axis a second field appears, with the angles 0, 0, 0, 1/2n, -1/2n: the axis has to be the least, and that is put in (section 6).

**By hand, and one formula** (main, added 2026-12-25; `verification/hands_by_the_formula.py`). The matter waves are forms (B2064), so for matter with any flat coefficient V the net number of hands is the Euler number of the closed space with coefficients V, and it is counted at the two special points alone:

> hands of V = 1/2 x the sum over the two special points of ( dim V[T = 1] - dim V[T = -1] ), whatever the axis.

It agrees with B2063's sums on all 944 states of the lists above. On a run that leaves the cube unturned T has the signs t_i, an even number of them minus, and the sum over the exterior algebra's even part of (hand) x e^(weight) is 1/2 [ prod (1 + t_i e^(x_i)) + prod (1 - t_i e^(x_i)) ] with the x_i summing to 0. With no minus sign the second product begins at the fifth order: no anomaly, sixteen hands. With two it begins with -2 x_1 x_2 x_3, over
the three plus signs, a cubic anomaly; with four with -8 x_1. *So only no field at all stands.*

**Commuting is not needed** (after M127, point 4; `verification/beyond_commuting.py`). On the closed tick every flat field of SU(5) can be gone through, the 42 that commute and 86 that do not: *of all 128 just one is free of anomalies for the group it leaves, no field at all.* On other runs a field that does not commute leaves a group of smaller rank than SU(5)'s four, and the Standard Model's has rank four: nothing of it is missed by looking at fields that commute.

## 2. The state and the hand are one premise

Take any doublet of the two records in SU(2) that the run keeps, at any phase, on a space closed with the least axis. **It has a hand just if it is the undisturbed state at the quarter, or at the quarter's mirror.** For the hand is counted where l is -1 on the state; in SU(2) that is l = -1, and the common point is the only state with it (B2064, section 7). And of the phases that close, only 1/4 and 3/4 have a hand (gone through in the lock, `test_only_two_phases_of_a_closed_doublet_have_a_hand`, on the lists of `verification/closed_and_still.py` and B2064's `two_closings.py`; for a third of a turn the odd
twelfths close, and only those two of them have one).

*Sharper, and for matter of any size (the web seat's A163, row 2234): the net hand is that of the part on which l = -1. Where l is 1 the two special points cancel, and on the rest T turns the parts into one another and is silent. So the hand does not need l to be a number, only a part on which it is -1.*

So "the undisturbed state" and "no extra sign" (three choices in B2064's count) can be said in one: *the doublet has a hand.* It is a trade, the SM seat says, and not a gift: put in the one and the other comes out.

*What "in SU(2)" leaves out (M127, point 2):* doublets that are not unitary, where a trace of -2 does not make l = -1; states of more than two dimensions; and doublets of U(2), the undisturbed state with a phase on each record, of which a run may keep some. That last one is a question of its own (P-911).

## 3. Every odd run brings its own level

On one count modulo an odd N a run of trace t can act as a number r, with r r = t r + 1, since its determinant is -1. **It has r r = -1 just if N divides t t + 4.** There the run's two directions fall together, and as their product is -1 the square of either is. (`verification/own_level.py`: traces to 79, N to 399, no exception.) So each odd run has a level of its own, the odd part of t t + 4, its discriminant. **The tick's is five.**

| run | trace | cube turned by | least axis | own level | parities kept |
|---|---|---|---|---|---|
| **L P, the tick** | 1 | a third | 3 | **5** | none |
| L L P | 2 | a quarter | 2 | none | one |
| L L L P | 3 | a third | 3 | 13 | none |
| **L P L P L P, three ticks** | 4 | nothing | **none** | **5** | **all three** |
| L L P L P L P | 6 | a quarter | 2 | 5 | one |

And these are the levels of P-903, those at which -1 is a square, so that the swap can act on one copy and a hand can stand: if r r = -1 modulo N, then N divides the own level of L^t P with t = 2 r. **So no number has to be put in for the level beside the run** (P-903). *That the matter's index IS the run's own level is still put in. It is SE3 said for every odd run, and nothing on this page forces it, least of all where the moves leave the five alone (M127, point 3; this read "so the level need not be chosen beside the run").*

## 4. How often must the tick be done to be nothing? (P-908)

With x_0 = b, x_1 = a and x_i for b carried i times round, the tick's relations are x_i x_(i+1) = x_(i+2): **the tick is Fibonacci's rule.** Done k times to be nothing it leaves

| k | 1, 2 | 3 | 4 | 5 | 6 | 7 | 8 and more |
|---|---|---|---|---|---|---|---|
| things | 1 | 8, the group 2T of the undisturbed state | **5**, and T T is j to -j: 3 + 2 | 11 | no end: the crystal | **29** | no end |

*Main's page of P-908 said "from seven on no end". That was a count that had not finished, and it is wrong: at seven there is an end, 29 (sm3 and the SM seat, each by its own count; main's count again, `verification/seven.py`).*

**Why the state and the five do not fit into one another** (agy-002, sm3 and the SM seat, each by itself): the state closes on the tick for axes of order 3, 9, 15, ..., all odd; the five things ask for T^4 = 1, an even order. Even against odd, and it never ends. What stands between them is exactly the parity: going round the axis as often as the state asks does j to -j to the five (sm3). On runs that turn the cube by a quarter both close at four; the least such run with five for its own level has size four (the SM seat).

So the five that is the matter's index stands beside the closed space and is not carried round by it. That is section 1 again: the field is off.

## 5. Where there is room for the split

With no field on the five, what can sit on the fibre is a representation of the group in which a and b are the same as their images under the run. **For the tick that group is trivial,** whether the field commutes or not: its crystal carries a whole generation with all of SU(5) unbroken, and the split cannot stand there. (B2064's table did not show the clash of its row 8 with the tick.) The least closed histories with room are L L P, with an axis of order two, and **three ticks, with no axis.** *(That is room for a sign. A phase w of order three can carry the split too, as diag(w, w, w, 1, 1), where the run keeps one: L L L P does, and the histories of trace six. 2026-12-25, B2067.)*

**Three ticks has everything at once:** five is its own level; it leaves the cube unturned and closes without an axis (agy's reading, B2064); its closed space is flat, the wave on it is a constant; all three parities live on its fibre, so the split has room. *No smaller run has five and room; no other of up to seven adds has five, room and no axis.* "Why it should be done three times, I do not know" (the SM seat).

## 6. The table of premises again

B2064 counted seventeen choices of yes or no and three whole numbers. Row by row:

| row of B2064's table | there | here | why |
|---|---|---|---|
| 2, the closed space | 3 | 3 | "the least axis" stands where "an axis or none" stood; a longer axis would be a number |
| 3, the state | 4 | 4 | (2 for whoever puts in that the doublet has a hand, instead of the state and its two signs) |
| 6, the five | 3, and the number five | 3 | that the index is the run's own level is one of the three; the number then comes with the run *(and which run it is was not counted here; it is now, P-920, B2075, section 4a)* |
| 7, the field on the five is still (a third blind answer, 2026-12-25: harvest row 2231) | 1 | **0** | follows from rows 2 and 6 *(for matter in one version, as everywhere on this page; P-914)* |
| the others | 6, and the numbers four and three | the same | |

**Sixteen, and the whole numbers four and three.** *(With matter said to be the forms: fourteen, B2071.)* *Mended after M127: this said fourteen, which is what is left if the hand is put in. But the hand is what the line wants to get out, and a trade is not a saving.* Picking a history would not lower this: with three ticks "the least axis" goes, the pick of one history out of endlessly many comes in, and that the matter's index is the run's own level still has to be said. No run is chosen here.

## Not claimed

- That three ticks is the history, or that anything asks for the least (GENESIS ranks nothing least or first; P-893). The least axis is put in, and counted.
- Anything for fields of SU(5) that do not commute, on other runs than the tick, beyond the remark on the rank in section 1. Anything for fields that are not flat.
- That there are three generations. If matter carried a direction, its three waves on the closed space of three ticks would be the crystal's three directions (the SM seat; P-904). Nothing here says that it does.
