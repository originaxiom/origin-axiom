# B2097 — If what there is has one spin in all directions, the letters' among them, a turn of a history's three directions takes every letter to its opposite, and it cannot act otherwise; and of what is its own opposite the turn has to take an odd number of letters over, so that it cannot do nothing; that is a reason for a line which the argument puts in, for one of its ways and not for the other; three and two do not come from it

**Verdict: PROVED** (two short theorems by hand, and by exact matrices; data-free). Main's note was under seal at 03:49 on 2026-12-26 (SHA-256 b9de070667b5944d799973b8d2b155340aab54c4dd7f7f7f43d8fe38072d6924, `verification/sealed/`). **agy-exp, blind, has the same** (M134, row 2329), *and had all of it written down before it had run anything:* every letter over, no other way, whatever comes besides a move of the force, the measure standing, all five in four dimensions; it adds that with an odd number of further directions there would be two ways, and that with no time among the directions the second theorem would come out the other way round. A hostile reading is asked of sm3 (M57). It answers P-939, one of the three reasons that sm2 finds missing in the argument (M50). *The reading on which it stands, that letters are directions of a spin like the others, is a reading.* No run is picked. **0 of 19.**

## The question

A closed odd history closes along a turn that takes its three directions over. `docs/THE_ARGUMENT.md` says further that the turn does something to the letters, and nobody could say why it should. In B2091 it may leave them, or take two over, or all five. *Is there something in what a turn is, or in what there is, by which it has to?*

## What is put in

- D further directions, one of them a time, and the three of a history; T takes the three to their opposites.
- For theorem 1: **what there is has one spin in all directions, and the letters are written on directions as well, two for each.** A letter is put in by one half of its two and taken away by the other. *Every book on Spin(10) writes them so.*
- For theorem 2: **a field is its own opposite;** and T done twice is nothing.
- *Not put in:* what T does to the letters; that a measure stands on the history itself.

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /why .{0,30}turn .{0,50}(letters|do something)|letters? .{0,40}directions? of (a )?spin|spin in all .{0,30}letters/: 0 of 1837 arcs on main match (none); 1 register rows match (QUEUED 1)` (P-939 itself).
- **B2085** has in a bracket that T may leave the letters or take them all over; **B2091** goes through all numbers of letters, and shows what comes with all five: the measure stands on the history itself, what moves a place is matter and what moves a letter is force or scalar, no thing can be matter. It says that a field can be its own opposite only where the measure stands. **B2095** has two of five, as a move of the force.
- **Literature** (from memory): that turning over an odd number of directions tells the hands of the rest apart is in every book on spinors, and is used for folds since Horava and Witten (1996).

## 1. What a turn does to letters

**Theorem 1. Let there be one spin in all D + 3 + 2 N directions, D even. What T does to it is fixed up to a number. On a product of k letters it does (-1)^k, times the hand of the further directions.** *Proof.* To each direction belongs one element of Clifford's algebra, and all of them anticommute. A turn over of the three has to go with the three elements and against all others. The product of the three does that. If another operator does it too, the two differ by something that goes with every element, and with one spin in an odd number of directions only numbers do. Now a letter is put in by a sum of two of the others, so T goes against it: T times a letter is less the letter times T. On k letters that is (-1)^k; and it goes against every element of the further directions, as their hand does. QED (`verification/one_spin.py`, five cases, every entry 0, 1, -1, i or -i.)

*Nothing is done to the letters' directions, and yet to the letters.* **So of B2091's three ways the one in which all letters are turned is what a turn does,** if letters are directions. And what an even product of letters is, and what an odd one, is told by the hand of the further directions: that matter with an even number of letters has the one hand, and with an odd number the other, comes with it.

## 2. What is its own opposite

**Theorem 2. Let four divide D, and let a field be its own opposite. Then the turn takes an odd number of letters over.** *Proof.* For the changes of places, which are this line's matter: the opposite takes the hand to the other, a form of degree p to degree 3 - p, and k letters to the N - k others. T does (-1)^p to the first, up to one sign for all, and -1 for each turned letter to the second. So it does the same to a thing and to its opposite just if 3 and the number m of letters turned are together even. QED (B2091 has this step.) *For a thing with a spin in all directions, one of them a time,* it comes out of the turn done twice: such a thing is real where there is one, in four further directions for one, two, five or six letters and not for three or four; T is fixed there up to a sign; and with whatever else it does to the letters it is nothing when done twice just if it takes an odd number of them over (`verification/one_spin.py`).

**So it cannot take none.** *And what it does besides theorem 1 is one of the force's own moves:* for an odd N the letters taken over besides are N - m, an even number.

**The measure stands on the history itself then,** since three directions and an odd number of letters are taken over, and the volume and the letters' integral change their signs together. *These are three names for one thing: that the measure stands, that a field can be its own opposite, and that the number of letters turned is odd.*

## 3. What it means for the argument

| what letters are | the turn does | the measure | reason | the forces |
|---|---|---|---|---|
| **directions of a spin, like all others** | every letter over (B2091); in four dimensions and without an anomaly nothing besides | **stands** | **this page** | one, SU(5); what parts it has to be put in |
| labels that a force mixes | none, or two of five, as a move of the force (B2095) | up to a sign | none | the known ones, with two |

**The one way has a reason for the turn and none for three and two; the other has three and two and no reason for the turn.** *And in the first, that matter is a change and not a thing follows* (B2091, theorem 2): of the things, the products themselves, the odd ones are taken over and do not stand.

*For the count:* of the lines of B2091's list three are one, that the turn takes the letters over, that the measure stands on the history itself, and that a field is its own opposite. Whether the last is what *the least that has a spin, once* already says is for a strict count, which is asked (M162).

## 4. What it does not give

- **Three and two.** With two of five taken over besides, three are turned in all, and that has an anomaly in four dimensions (B2091). *In this reading the turn cannot part the letters.*
- *Why exactly one number of dimensions.*
- *Anything of the history's own.* One folded direction does the same, as sm3 has shown for B2095: one is odd as well as three.

## What stands against it

1. **It is a reading.** If letters are directions, their own turns are Spin(10), which holds SU(5) and more; this line's algebra has the changes of letters into products of letters, and there SU(5) is what keeps a length. Nobody has shown that letters are directions.
2. Theorem 2 puts in that a field is its own opposite. With complex fields and no such wish the turn is free up to a phase, and may do nothing.
3. *This line's matter is not the least thing with a spin but a change, with the history's own spin beside.* Theorem 1 speaks of what the letters' part of T is; the rest is as in B2085.
4. It was looked for.

## Not claimed

That letters are directions. That nature takes this way and not the other.
