# B2105 — Three kinds: when is how much no longer free?

**Verdict: PROVED** for theorems 1 and 2, which are known (Mirsky and Newman, about 1950; Fraenkel's conjecture of 1973, proved for three kinds and up to seven) and are made again here, the second on all rings of up to fifteen places, the first by a search over steady beats of up to forty; **computed** for section 4. *What is this record's is only where it is put.* Data-free, and **no amount here is laid beside a measured one.**

![For whole patches of pulls the amounts of three kinds do not change: a map with 2 : 1 : 1, 3 : 2 : 1, 4 : 2 : 1 and 1 : 1 : 1](figures/where-sizes-lock.svg)

*Why it was asked.* A history says how many and never how much; with two kinds of place every fraction can be had (B2104). *What if there are three?*

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /Fraenkel|balanced (word|sequence)|evenly as (can be|it can)/: 0 of 1843 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /4 ?: ?2 ?: ?1|two alike|2 ?: ?1 ?: ?1/: 0 of 1843 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /covering system|Mirsky|steady beat/: 0 of 1843 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /locks? (at|to|in)|locked amounts|slides?/: 9 of 1843 arcs on main match (NEGATIVE 2, PROVED 7); 9 register rows match (DECLINED 2, DONE 5, QUEUED 2)` (other senses).
- **Literature** (searched on the web, 2026-12-26; extracts): Fraenkel's conjecture and its state (arXiv:math/0611576; a proof for all numbers of kinds is claimed in arXiv:2609.01570, not looked at). Mirsky and Newman, and Davenport and Rado, on beats: from memory.
- *Disclosed:* main knew both theorems from memory before it asked.

## 1. The question

Places in a row, joined to a ring, and every place is taken by one of k kinds. Each kind keeps away from its like by a rule that fades evenly, and hears nothing of the others. For each kind alone there is one best way to stand, as evenly as can be (B2104, theorem 1). *Can all have it at once?*

**With two kinds always:** if the one stands evenly, so does what is left. So for every fraction there is a ring on which nobody is in anybody's way.

## 2. Three at steady beats

Let every kind come at a beat of its own, always the same number of steps.

**Theorem 1 (Mirsky and Newman).** *If every place is taken just once, the slowest beat is there at least twice.* *Proof.* Write x^n for the place n. A kind that begins at s and comes every b steps is x^s/(1 - x^b), and all together are 1/(1 - x). Let b be the slowest beat and go with x to a first b-th root of one. A kind with the beat b grows there without end, and no quicker beat does, nor does the whole. So what grows has to be cancelled, and only another of the same beat can do it. QED

**For three kinds only two sets of beats fit: 3, 3, 3 and 2, 4, 4.** All alike, or one twice as often and the other two alike.

*The slowest never stands alone, for nothing but its like could cancel it.* *[Here stood that this is the first sentence of the programme. It is the other way round (the closed line, M17): that sentence says that something is there because it cannot be cancelled; here everything has to be cancelled, and the like is there so that it can.]*

## 3. Three as evenly as can be

A kind stands evenly if two pieces of the ring of one length never differ by more than one in how often it comes.

**Theorem 2 (Fraenkel, for three kinds).** *If all three stand evenly, two of them come equally often, or they come as* **four to two to one,** *in the one ring* **a b a c a b a.** All rings of up to fifteen places: 51 sets of amounts can be had, 49 of them with two alike, and 4 : 2 : 1 with its double (`verification/three_kinds.py`). *With four kinds, no two alike, 8 : 4 : 2 : 1.*

> **With one kind there are counts. With two there is a how much, and it is free. With three that are all unlike it is not free any more:** either it is four, two, one, or somebody is in somebody's way.

*[The closed line, M17: two things are easily heard as one here.* Fitting *is that nobody is in anybody's way.* Locking, *section 4, is that the amounts stay while the pulls change. With a pull every fraction locks, for two kinds as for three (Aubry; Bak and Bruinsma, 1982). What is new with three is only that they may be in each other's way.]*

*How it comes about:* the first takes every second place, the second every second one of what is left, the third the last; and the ring closes one place short of eight.

## 4. If the amounts may change

Now let the amounts be free, and let each kind have a pull of its own that wants more of it. Every arrangement of three kinds on rings of up to twelve places was gone through, for three rules (`verification/they_lock.py`).

- **With no pull, or the same for all, they go to 1 : 1 : 1.** *So 4 : 2 : 1 is not where they go by themselves.* It is what the wish gives that nobody be in anybody's way, and not what a cost gives.
- **With pulls that are not alike they lock.** For a whole patch of pulls the amounts are the same.

| rule | 2 : 1 : 1 | 3 : 2 : 1 | 1 : 1 : 1 | 4 : 2 : 1 |
|---|---|---|---|---|
| 1/d^2 | **33 %** | 15 % | 5 % | 5 % |
| 1/d^4 | **76 %** | 10 % | 4 % | below 1 % |
| e^-d | **39 %** | 11 % | 10 % | 7 % |

*(The part of all pulls for which three kinds stand. It hangs on how long the rings are that one lets in: for 1/d^2 that of 2 : 1 : 1 is 41, 35, 32 and 30 in a hundred for rings of up to 6, 8, 10 and 11 places. That it is the largest stands, and the percents do not; the closed line.)* **In the patch of 2 : 1 : 1 two kinds are wanted unequally and come out exactly equal.** The rule decides how large a patch is, and for the smallest whether there is one: 7 : 2 : 2 has a patch by two of the three rules and none by the third. *If they come one after the other, and each new place takes the kind that is pushed least, it is the same: 2 : 1 : 1 has the largest patch.* (One rule, `verification/one_after_the_other.py`.)

## 5. What main hears in it

*This is a reading.*

1. **How much is said of several that have to fit.** Of one there are counts; two leave it free; three that are unlike have to fit, and then it is rigid. The web seat had said the first half on the same morning: *how much is not a thing that something has; it is said of two* (A173, row 2363).
2. **A size can be locked, or it can slide.** If it is locked, as here, it is a fraction of counts, and it stays when all around it moves; if it slides it hangs on everything. *Whether that is all there is, is asked* (P-956, P-957).
3. *So of a size that is to come from the counts of a few things one asks first whether it is locked.* That is a question that can be asked of each of nature's sizes without laying any number beside it: does it stay the same when the place, the scale or the surroundings change? Charges do. The strengths of the forces do not, they slide with the size at which one looks; but *how fast they slide is a count* (from the books).

## What stands against it

1. Known mathematics. Section 4 is small rings and three rules.
2. **Three kinds that hear only their like** are a special law. If they hear each other as well the amounts are others.
3. "All unlike" and "nobody in anybody's way" are both put in for 4 : 2 : 1. The first is where one is when one knows what one wants to find.
4. That 2 : 1 : 1 is the largest patch is for pulls taken evenly, and there is no reason why pulls should be.
5. *One, two, three* rhymes, and three is the number that this record wants.

## Not claimed

That these three kinds are the three families, or that 4 : 2 : 1 is the size of anything. *It is laid beside nothing, and will not be without the author's word.*
