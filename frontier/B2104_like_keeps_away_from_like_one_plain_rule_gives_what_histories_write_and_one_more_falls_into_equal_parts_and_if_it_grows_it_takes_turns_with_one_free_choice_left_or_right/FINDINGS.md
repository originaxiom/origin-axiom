# B2104 — Like keeps away from like: one plain rule in the place of the two moves and of the tick

**Verdict: PROVED** for theorems 1 and 2, which are known (Hubbard 1978; Pokrovsky and Uimin 1978; Aubry 1983) and have short proofs here; **computed** for the rest, which is known as well (Levitov 1991; Douady and Couder 1992; Montgomery 1988). *What is this record's is only where it is put.* Data-free. No history is picked.

![Ten of thirty places taken, every third; and eleven, with three places at which two stand too near, each a third of the new one](figures/one-more-comes-apart.svg)

*Why it was asked.* The author hears that the questions are the wrong ones and has said to go on with them put in other words (P-947). B2102 found two ways to say what histories write. *Is there a law from which they come?* That this record has no law of its own had been found four times (P-073).

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /keeps? away|repel|repuls/: 4 of 1843 arcs on main match (NEGATIVE 2, PROVED 2); 0 register rows match (none)` (other senses); `VERDICT topic-sweep /ground states?.{0,40}(golden|Sturmian|even|uniform)|devil.s staircase/: 0 of 1843 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /phyllotaxis|quantum Hall|fractional charge/: 0 of 1843 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /taking turns|takes? turns/: 0 of 1843 arcs on main match (none); 0 register rows match (none)`.
- **B544** has a neighbour of the still case: a chain on a wavy ground, at the golden winding, stands in the golden word (Aubry), and a circle map locks to it. There the golden number is put in as the winding; and it asked what the carrier holds, and not whether the moves come out.
- **Literature** (searched on the web, 2026-12-26; extracts): that evenly fading rules in a row have the most even arrangement for least, at every fraction (cond-mat/9903163 and others, on Hubbard, and Pokrovsky and Uimin); that one more breaks into parts with a q-th of the charge, in the narrow limit of the quantum Hall layer (Bergholtz and Karlhede, arXiv:0712.1927; 1011.1789); Levitov's plants (his page), and magnets that do the same (arXiv:1002.0622); the surface (arXiv:2110.06008, on Montgomery).
- *Disclosed:* main knew all of it from memory before it asked.

## 1. The rule

There are places in a row, joined to a ring, and there are two kinds, taken and not taken. **Each taken place keeps away from every other.** How much, is told by a cost f(d) for two that are d apart, and all that is asked of f is that it falls and that it falls less and less (convex). *Nothing else is said, and no strength.*

Below b is a taken place and a one that is not.

## 2. Left alone

**Theorem 1.** *Of all ways to take q of n places the one with the least cost is the ring that a history writes with q letters b and n - q letters a (gone round more than once if the two numbers have a factor in common), and no other.* *Proof.* For every k let each b look to the k-th b after it. These q ways, whole numbers, add up to k n. The cost is the sum over k of the sums of f over them, and for each k a convex sum with a fixed total is least when the numbers are as equal as they can be, each k n/q rounded down or up. If that is so for every k, two pieces of the ring with one and the same length never differ by more than one in the number of b; there is just one such ring, and it is the one that a history writes (Morse and Hedlund; B2102, section 7). It is the least for every k at once. QED

By going through every arrangement on every ring of up to twelve places, for three rules that have nothing in common, 1/d, 1/d^6 and e^-d: no exception in 66 rings each (`verification/keep_away.py`).

> **So what histories write is what like does that keeps away from like; and it does not matter how strongly, as long as the push fades less and less.**
>
> *[The last words are the closed line's, M17, row 2446: for a push that falls at every step, but not less and less, 23 of 66 rings come out otherwise; and a cost that rises as the square of the way gives the same rings. So the shape is everything, and* keeps away *is half a name for it.]*

## 3. One more

**Theorem 2.** *Let a row have p of every s places taken, with no common factor, many times over, and take one more. What is least then is the old row with just s pieces of the next kind in it, spread as evenly as can be.* *So the one more is nowhere: it has come apart into s equal parts.* *Proof.* Let p'/s' be the next fraction above p/s with p' s - p s' = 1 and s' at most s. The counts of a row of N s places with N p + 1 taken are those of N - s' old pieces and s of the new ones, and in no other way; and by theorem 1 and the rule of the moves the least row is the even ring of these pieces. QED (147 rows, all p and s up to eight, no exception.)

Every third place taken, ten on thirty: the steps are 3 3 3 3 3 3 3 3 3 3. Eleven on thirty: **3 3 3 2 3 3 3 2 3 3 2.** *Three places at which two stand too near, each a third of the new one; and they keep away from each other too.*

**And when there are many parts, they stand as a history writes them,** by the same theorem: that is the next choice. The choices of a history are what the parts do.

## 4. If it grows

One after the other round a middle, each where the others push it least, and slower and slower, so that it gets crowded.

**Computed, for three rules** (the step from one to the next, `verification/one_at_a_time.py`; which are neighbours, with equal steps taken for granted and for three rules of its own, `verification/it_grows.py`): *If it begins loosely and crowds slowly there is one free choice in it, to which side it goes off the middle line* (the closed line: of two that begin close and crowd quickly one goes to 0.276 and one stays uneven, so that how it begins is a second choice). *[Review 102: for two of the three the first push settles it; for the third, which fades as e^(-3d), the steps stay near a half for long after the push, and the side comes out the other way round.]* From there on the two nearest neighbours of each are the 1st and the 2nd before it, then the 2nd and 3rd, the 3rd and 5th, the 5th and 8th, the 8th and 13th: **each time the two together come in for the smaller one. That is add, then exchange, again and again: the tick.** The step from one to the next goes to the golden part of a turn, 0.382 to the one side or 0.618, which is the same to the other.

## 5. On a surface

Let one stand on a flat surface with two ways round and keep away from its own images. *Of all shapes of one size the least is the one on which the three simplest ways round, a, b and both, are equally long* (Montgomery, for every rule that is made of bells, e to the minus something times the square of the way, with plus signs only, and so for every power and for e^-d; `verification/three_alike.py` for three). **So on a flat surface the rule that gives the histories says the lengths as well.** With three alike the three simplest paths of B2103 have three quarters of all. *(B2103 is on a surface that is curved the same everywhere, with a hole; there the like is known for some rules only, and is not claimed. Here stood that the rule takes away the lengths that B2103 had put in; Review 102.)*

## 6. Where nature does it

*Known, and nothing of it is new here.*

- **Electrons in a thin layer, very cold, in a strong magnetic field** settle at fractions. Rolled up to a narrow ring the layer *is* these rows, and what is put in beyond a fraction comes apart into parts with a q-th of an electron's charge (Tao and Thouless; Bergholtz and Karlhede). At one third the thirds have been measured (1997). *There a history says how much:* the conductance is a fraction of two counts in nature's own unit.
- **Leaves, scales and seeds** come one after the other, each where there is most room. Most plants go by 1, 2, 3, 5, 8, 13; some by 1, 3, 4, 7, and that is an early step that went otherwise.
- *Magnets on a stem* do the same with no life in them.

## 7. What it would do to the foundation

*Nothing is changed here.* GENESIS puts in two records, two adds, the tick as an act, and that none is chosen. Give the rule *like keeps away from like* two whole numbers, how many of how many, and it writes the one ring that belongs to them (section 2); **which numbers is not said by it** *(the closed line, M17; here stood that from the one rule come the words of all histories);* from growth the tick comes, and what is left to choose is a hand (section 4). **What is put in instead:** which fraction it is; places in a row or on a surface, with a distance; two kinds of them; the rule; and for the tick, that it grows one after the other and slowly. Whether that is less is not for main to say (P-948).

## What stands against it

1. It is known, all of it.
2. **A distance comes in,** and the two moves had none. *Taken and not taken* is a distinction of another sort than two records.
3. That the rule is so and not otherwise has no reason here. If like *seeks* like, all taken places stand together, and there is no history but the first.
4. *Slowly* and *one after the other* are put in with growth, and a quick start or an uneven one goes other ways. That a tick is what growth does is computed for three rules and not proved.
5. A row is not a state. What this record's histories do to a wave with spin does not follow from here.
6. The thin layer is many electrons together, and no elementary thing.
7. *One rule, one choice* is a sentence that rhymes. The closed line's rule is to send the reader there first.

## Not claimed

That matter comes about so; that the thirds of section 3 are the charges of quarks; anything about three families; that GENESIS should be changed.
