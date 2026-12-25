# Why there could be three copies (the SM seat, 2026-12-25, on P-904, at the author's question)

Thought, not banked. Checks: `order.py`, `order_run.txt`. No value is compared with a measured one. Main's seals on P-919 and on the rule of M112 are not known here. This page is about a principle and not about a consistency condition.

## In one sentence

**Three is the least number of copies with which a history can be told from the same history run backwards.** With one or two, the two are the same for every state, and nothing that comes of the one could outweigh what comes of the other. *(11:17 UTC: this holds for words, and for two masses on the copies. For a state that stands on a closed odd history three is not enough, and there is a proof: WHAT_HAS_TO_STAND.md.)*

## 1. What is exact

Let two records act on n copies, as matrices of size n, up to one common change of basis. Read a history (a word in the two) backwards.

- *Size one and two:* no state can tell. The trace of every word is a polynomial in tr a, tr b and tr ab, and reading backwards changes none of them. (All 1022 words to length nine have the same polynomial as their reverse.)
- *Size three:* almost every state can. The shortest word that tells has six acts, a a b a b b. For two whole-number matrices of determinant one its trace is 64, and backwards 62.

In the quarks' language this is known since 1973 (Kobayashi and Maskawa): with two kinds of mass, matter and antimatter can differ only if there are at least three generations. The two kinds of mass are two records on the copies. A state of two records of size three has ten numbers, and ten is six masses and four numbers of mixing.

**In pictures:** between two things one can only go there and back, and that is the same both ways. Three is the first number of things that one can go *round*, and there are two ways round. The tick passes the three things that two records compare round in a ring, and the tick undone passes them the other way.

## 2. It is the undisturbed state, one size up

Put n things in a ring and take the two plainest questions about them as the two records: a = *which one,* b = *the next one.* Every add leaves this state as it is, for every n (for even n up to a phase on the records; tried to n = 7).

- *n = 2:* it is our undisturbed state. Once round both records is -1, the same in both senses, and the swap gives the same state.
- *n = 3:* once round both records is a third of a turn, and the other way round it is two thirds. *The swap gives the mirror image.* So three is the least size in which the undisturbed state comes as a left and a right.

## 3. What it would mean here

This line finds matter of one hand on every closed odd history. But which hand is a name: the world of the other hand is the same world with matter and antimatter renamed. That stays so with one copy and with two. **Only with three can the hand be more than a name.**

The principle says that existence is what is left of a cancellation that cannot complete. A history and its reverse are such a cancellation. With fewer than three copies it completes, whatever the state is.

## 4. Why not four

- Two records are exactly three things compared (three half-turns, three strands: B2074). If a copy belongs to one of these things there are at most three.
- *Three from both sides, and only for two records.* k records compare k + 1 things. The least size that tells an order from its reverse is 3 for two records and 2 for three or more. The two numbers agree for k = 2 and for no other k.

So the three would come with the two that everything starts from, as the five comes with the history and the four with the five.

## 5. What speaks against it

1. It says what three copies are good for, and not what makes them. Nothing here ties a copy to a thing (P-904, M130). *(09:49 UTC: B2076 has a field that would; section 6.)*
2. By itself it gives *at least* three.
3. If the neutral state has a mass of its own (the quarter allows it: WHAT_THE_CUSP_CARRIES_OFF.md), two copies are enough for a difference there. The statement is about masses that join the even to the odd half.
4. The state of section 2 cannot lie on the history's own two records. An odd history takes it to its mirror image, so both would have to stand, and their hands cancel. It would have to live in the masses, and this line has none.
5. That a history must not be the same as its reverse is a reading of the principle. It is the author's to accept or not.

## 6. After B2076 (added 2026-12-25, 09:49 UTC)

B2076 was not known to this seat when the page was written. It has a field in which a copy is tied to a thing: *the forms with a direction.* If matter is that field, point 1 of section 5 is answered. Exact, on the history of three ticks (`ring.py`, `ring_run.txt`):

- *Its three waves stand in a ring.* One sits on each direction. The tick passes each to the next, and after three ticks each is back. The tick undone passes them the other way round. So once through the history is once round the copies.
- The kind (2, 3) of B2076 does the same. *Three copies of the forms do not:* there the tick leaves every copy where it is.
- So the two questions of section 2 have a home there. *Which one* is the direction, and *the next one* is the tick.

**What it takes for this history to be told from its reverse.** Let one mass have the numbers l1, l2, l3 on the three directions, and let the other pass each copy to the next with a number c. The least trace that tells is

    2i (l1 - l2)(l2 - l3)(l3 - l1) Im(c c c).

So the three directions must all be different, and there must be a phase once round the ring. Between two things there is no such phase, since there and back is c times its own conjugate.

**B2076's rule and section 3 make one sentence.** *The least field that has a hand has eight numbers. The least whose hand can be more than a name has twenty-four.* P-904 asks now why matter should carry a direction. This is a candidate: with less, a history and its reverse are the same for every state. It stands and falls with the reading in section 3.

**Against it, still:**

1. The free fields do not tell. Once round the ring is the closed history itself, and on a wave that stands that is one. The phase has to come with the masses, and this line has none.
2. Of the three kinds with twenty-four numbers the sentence picks none. The ring speaks against the plain copies, and does not choose between the other two.
3. The ring is there because the history is one thing, which turns the three directions, done three times. On other histories this seat has not looked. *(10:52 UTC: now it has; section 7.)*

No count is given here, since one is out (M38). Main's seals of this morning are not known to this seat.

## 7. Every odd run done three times (added 2026-12-25, 10:52 UTC)

Let R be any odd run, done m times (m odd) and closed without an axis, and let matter be the forms with a direction. By B2076 there are three net waves. R tells them apart: it multiplies them by 1, by z and by the inverse of z, where z is a primitive m-th root of one (`ring_all.py`, `ring_all_run.txt`).

- *For m = 3 they are 1, w and w w, one ring, whatever the run R is.* Section 6 had this for the tick only. *(sm3's M38 has since shown that the law keeps the three apart as one, the measure of distance itself, and two. The run multiplies the one by 1 and the two by z and its inverse. So they are a ring of three numbers, and only on the flat history can they be chosen as three alike.)*
- *For no other m do the three make a ring.* For m = 1 nothing passes them round.
- The kind (2, 3) does the same. Plain copies stay where they are for every m.

This is B2076's sum over the special points with a phase put in, so it leans on that page, whose hostile reading is out. It is checked without any such sum where the records' own three things can serve as the direction: for the 12 odd runs to size 8 that pass these three round, linear algebra gives one net wave each for 1, w and w w. (Where a run leaves the three things in their places, the ring is one of the space's directions and not of the things.)

**A new objection, and what it leaves.** *While the ring is exact, nothing is told.* Two masses that both go round with it commute, and then a history is the same as its reverse. So the three times must not be quite alike.

- On the flat history of three ticks the three lengths are free (B2068), and may differ.
- On a hyperbolic history that is a run done three times nothing is free (B2073). There the three times are exactly alike, and masses made of the history alone would tell nothing.
- A history that is no run done several times has no ring, and needs none: its three waves are simply unlike. So the ring is a picture of the phase and not a condition for it.
