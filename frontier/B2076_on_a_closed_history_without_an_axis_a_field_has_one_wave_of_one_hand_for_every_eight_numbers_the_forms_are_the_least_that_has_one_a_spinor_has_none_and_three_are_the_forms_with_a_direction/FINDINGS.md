# B2076 — On a closed odd history without an axis a field has as many waves of one hand as an eighth of its numbers: the forms are the least field that has one, a spinor by itself has none, and three generations are twenty-four numbers, which the forms with a direction have

**Verdict: PROVED** for its statements (exact; by hand, and by machine; data-free). Main sealed them on 2026-12-25 at 06:42 and 07:00 (SHA-256 053e3a7af210c7d4c0755f35b097a612f09436ba02428440423231b3d7e4686f and d5c61bf4058bbd6d55de7ffe0139c5d56041d62611dfc9809dc49e2173b1d751, `verification/sealed/`), and agy-exp found them blind
(M111 and M112, harvest rows 2249 and 2250; its expectations committed first): the same rule, the same list, the same on the axis and on spin. *In one point it was right and the seal was not (section 4).* **Read hostilely by sm3** (M38, harvest row 2254; its expectations first): the theorems stand. *The three of section 6 is one and two, and not three alike; and the trade of section 8 takes no whole number off the list.* Both are mended at their places. The questions of P-904 and P-906. No run is picked. **0 of 19.**

![Every field that has a law, by its size and its hand](figures/an-eighth.svg)

## The question

This line says that matter is the forms on a closed history (B2071), and has no reason for it (P-906). It says that there are three copies, and has no reason for that either (P-904). **Is there anything about other fields that the forms do better? And how many waves of one hand could another field have?**

## What is put in

- A closed odd history is read as a space, closed along the turn done twice (B2064). Section 1 is for a history without an axis; section 2 has an axis of any order.
- A *natural* field: at each place it has some numbers that turn like tensors, so that they come back after one full turn; no phase of its own; a left half and a right half; and a linear law of first order from the one to the other that fails in no direction. Sections 3 and 4 are about fields that are not of this kind, those with spin.
- *Not put in:* which field it is.

## Seen first

- **Swept** (2026-12-25): `VERDICT topic-sweep /(eighth|divided by eight|multiple of eight).{0,80}(hand|numbers|components)|(hand|index).{0,60}(eighth|/8)/: 1 of 1816 arcs on main match (PROVED 1); 0 register rows match (none)` (another eight); `VERDICT topic-sweep /carr(y|ies) a direction|forms with a direction|spin.?3/2|Rarita/: 1 of 1816 arcs on main match (NEGATIVE 1); 2 register rows match (QUEUED 2)` (B280, that the state's own size four is two doublets and no triplet; the rows are these questions); `VERDICT topic-sweep /spinor.{0,60}(no hand|by itself|half a wave)|no spin structure/: 6 of 1816 arcs on main match (PROVED 6); 1 register rows match (DONE 1)`.
- **The web seat's A164** (harvest row 2239): the least such field whose law takes it back to itself is all the forms; its referee adds that the size is always a multiple of eight. **A163** (row 2234): on a field with spin the hand is that of the part on which the loop round both records is minus one. **B2071,** section 4: a direction gives three without an axis, and one with. *What is new is the rule for all, and what it says of the two questions.* **B1475 to B1483:** on the open histories that are their own mirror pictures no spin structure is its own mirror picture; the like of section 4, on another space.
- **Literature** (from memory): the number of waves of one hand less the other on a space with special points is a sum over them (Atiyah and Bott; Kawasaki); the laws of first order that are natural are Stein and Weiss's gradients, and which of them fail in no direction is Branson's.

## 1. An eighth

**Theorem 1. On a closed odd history without an axis the net hand of a natural field in one piece is, up to a sign, the number of its numbers divided by eight.** (*In one piece:* the law does not leave two parts that know nothing of each other. Parts add up, each with its own sign.) *Proof.* There are two special points, and the run's T is x to -x at each. The law is of first order, so it turns its sign round under x to -x; in one piece, therefore, x to -x is one sign on the whole left half and the other on the whole right half. With d numbers in each half a special point gives (d + d) divided by 2 and by det(1 - (-1)) = 8, and the two together give d/4. With 2 d numbers in all that is an eighth. QED

**So every such field has a hand; its size is a multiple of eight; and the least one has eight numbers, and is all the forms.** (A164 has the last by another way.) *What these fields are, sm3: every one of them is a spinor times a bundle R made of the space's own turns, R with a half-whole spin, and its hand is half the size of R. The pair (l, l + 1) is R of spin l + 1/2, and the forms are the least, spin 1/2.* All kinds up to size 32, by machine as well (`verification/hand_and_size.py`):

| numbers | hand | the kinds, by the l of their pieces (2 l + 1 numbers each) |
|---|---|---|
| **8** | **1** | **the forms** (0, 1) |
| 16 | 2 | two copies of the forms; or (1, 2) |
| **24** | **3** | three copies of the forms; **the forms with a direction** (0, 1, 1, 2); or (2, 3) |
| 32 | 4 | five kinds |
| any other | | none has a law |

**Theorem 1a (agy-exp's).** *A field has a law just when its left half pairs off into pieces (l, l + 1), and its right half is the same with the sign turned round.* Such a piece has 8 (l + 1) numbers and a hand of l + 1. (Along a direction the law keeps the turn about it. On the part that does not turn it can only go from l to l + 1 or back, since the cross product with the direction gives nothing there; so each l must find a neighbour.) So the kinds with a hand of H are the ways to write H as a sum of whole numbers, one, two, three, five and so on, and no size but a multiple of eight has a law at all.

## 2. With an axis

**An axis is a crease.** Closed with an axis of order n a history is the same space as closed without one, with the angle round one closed line cut down to an n-th of a full turn. *(So for all that goes round the axis without a turn. A field of the forces may turn there by an n-th; to smooth the axis away is to take such a field out, and not to carry it along, says the web seat, A166. That nothing of the kind stands is on the board, E16.)* Forms do not feel it, since an Euler number does not hear how a space is creased, and so they have one wave for every axis (B2071). A field with a direction does feel it: a direction is turned on the way round.

**Theorem 2. With an axis of order n the kind (l, l + 1) has a hand of as many as there are numbers j among l, l - 2, ..., -l that n divides; for even n such a j counts with the sign of (-1)^(j/n).** *Proof.* The odd powers of T are mirror turns about the axis at the special point; the sum over them of the traces, divided by det(1 - T^k), comes down to the mean of the turns' numbers e^(i j f). QED (`verification/with_an_axis.py`.)

| kind | no axis | order 2 | 3 | 4 | 5 and more |
|---|---|---|---|---|---|
| the forms (0, 1) | 1 | 1 | 1 | 1 | 1 |
| (1, 2) | 2 | 0 | 0 | 0 | 0 |
| (2, 3) | 3 | -1 | 1 | 1 | 1 |
| the forms with a direction | -3 | -1 | -1 | -1 | -1 |

*For an even order no piece has a hand of more than one (agy-exp); so with such an axis a two or a three is had by copies only.*

(The sign is the other hand: a direction turns round under x to -x, so its waves are of odd degree where the forms' one is of even. Which of the two is called left is not said by anything here.)

## 3. A spinor by itself has none

A spinor with its mirror picture has four numbers, and an eighth of four is a half. *There is no half of a wave.* In detail: whatever phase it has and whatever the axis, each special point gives 1/4 or -1/4 (`verification/one_spinor.py`; agy-exp blind, M111, with a proof in closed form), so the net number is 0 or a half, and since it is whole it is 0. The web seat's A163 says why: the loop round both records is minus one on a spinor and one on every phase, so the two special points take each other away.

**So no number of spinors with phases has a hand.** Two of them have one if they are tied together by a doublet on which the loop is minus one as well (agy-exp). They have eight numbers then. That is how this line began, with the undisturbed state (B2064); and near every place it is the forms.

## 4. Read up to the half-turn, spin has no home

The half-turn h turns the closed space by half a turn round each strand of its braid (B2074), and h h = 1. A number that comes back only after two full turns is multiplied by -1 when a half-turn is done twice. **So no field with spin lives on that space by itself.** Numbers that come back after one full turn need nothing.

**And no phase helps** (agy-exp, M111; main's sealed note had said that a quarter of a turn put in by hand would do, and was wrong). The run takes the three strands to one another, and since three is odd one of them has an odd period. Going round it once the run turns space over and keeps the strand's direction, so it mirrors the plane across it, and a turn to the left becomes a turn to the right. On spin a half-turn to the left and one to the right are each other's negative; a phase knows no left and right (`verification/minus_the_run.py`). *What does help is the doublet again, and then it is the forms.* *(sm3: there is a second doublet that gives spin a home, on which the half-turn is i and -i and the run exchanges the two. It has no hand. So: no home with a hand, but the forms' doublet.)*

## 5. Why forms

*The forms are the least field that can have a hand on a closed history at all.* Between forms and spin, says the web seat (A164), one of three questions has no reason on either side: whether matter's numbers come back after one full turn or after two. It has one now: after two there is no hand, and up to the half-turn no home. That is a reason. It rests on one thing that is asked for and not found: that something is to have a hand. It does not say that matter is no larger than it must be. *Strictly counted it takes nothing off the list: among the fields whose numbers come back after one turn the forms are still picked (agy-exp).*

## 6. Three

**Three generations are twenty-four numbers for each state of the five.** Two of the three kinds of that size are not three copies of something. One of them is easy to say: *the forms with a direction of the history.* On every closed odd history without an axis it has three waves more of the one hand than of the other, and nobody has put a three in. *(But the dimension of the history's space, sm3: k directions would give 3 to the k, and that it is one is put in. And the three are not three alike. The space's own way to carry a direction keeps two parts apart, the forms once more, with one wave, and the kind (1, 2), with two; the law never mixes them. The one is the measure of distance itself, the same at every place on every history. The two others are the first waves on this line that could be of another shape on another history.)*

On the two flat histories one can see them. On three ticks, of the 24 constant forms with a direction just three stand: the first direction with the first difference, the second with the second, the third with the third. They are the three edges of the box, whose lengths are free (B2068). On the tick, whose box is a cube with one length, one stands: the three of them together.

## 7. No condition asks for it

*Could the three be wanted by the theory itself, so that nothing need be put in?* Main had sealed an answer (06:16, `verification/sealed/`), and the web seat gave its own blind (A165, harvest row 2247): **no condition of the quantum theory, small or large, asks equal copies of this matter to be three.** In four dimensions conditions add up over copies, and one copy is healthy. On the history's own dimensions the run turns space over, and then only conditions with powers of two can be left. The web seat leaves one place open, an axis of an order that three divides; there main's answer is that forms do not feel the crease, so it can be smoothed away. *(It stands as long as no field of the forces turns round the axis, the web seat, A166; and on the board none does.)*
*What the web seat keeps of it: "a three that counts places is not yet a three that counts hands."*

## 8. What it does to the list

**"There are three copies" would go out, and with it the last whole number. "Matter carries a direction of the history as well" would come in.** *That is a trade:* one yes or no for one yes or no and a number.

There is a second thing to pay. For the forms the axis did not matter, and for a direction it does: there must be none. Main holds that this puts nothing in. An axis is a crease, a crease costs a source, and *nothing else is there* stands at the head of the list *[no ground for a no since 2026-12-31, P-1014].* Who charges it comes to one choice more, and on the board it is charged.

So it would be sixteen choices and no whole number, where there are fifteen and one (that the fields are flat is counted among them, S01). *(Later the same day one more was counted in, which history it is, E15: sixteen and one, and the trade would leave seventeen and none.)* agy-exp counts it the same, blind (M112): the three would go, for one choice more than "there are three copies" had cost; and it names a third price, that the law of a field with a direction is not the only one of its kind, as d + d* is, and that the count is only a net one. *Nothing is changed on the board before the page has been read hostilely.*

**It has been read, and nothing is changed** (sm3, M38). "One direction" is a whole number still, one out of none, one, two and on, as section 9 had feared; and "no axis" costs a choice, since the strands of B2074 are creases as well and are let stand. So the trade would be one choice dearer and would leave a whole number, a smaller one. *What is gained is not in the count: the three is tied to the dimension of space, and the three waves are no longer copies.*

## 9. What stands against it

1. *It is known what one wants to get.* Among the kinds of field one has been found that gives three. A reason why matter should carry a direction is not here.
2. The law of a field with a direction uses the lengths of the history (A163), so it says yes to P-906's own question, whether matter may.
3. It is a net number. On a curved history pairs of both hands may stand beside the three; on three ticks there are none.
4. Without an axis the tick closes into a three-sphere turned over, and not into the crystal of B2064. *The round sphere has four such waves of the one hand and one of the other, one pair more than it must.*
5. *One direction* is one out of none, one, two, ...: a whole number in other clothes, somebody will say. It is the least that is not none.

## Not claimed

- That matter is the least field with a hand, or that it carries a direction. That there are three generations for a reason. Any number of nature.
