# B2097 — Of what is its own opposite a turn of a history's three directions has to take an odd number of letters over, whatever a letter is, so that it cannot do nothing; with one spin in all directions, the letters' among them, it takes every letter over, up to a move of their own force; that is a reason for a line which the argument puts in, for one of its ways and not for the other; three and two do not come from it

*[2026-12-26, Review 102: theorem 2 is for numbers of further dimensions that four divides, and the title leaves that out. In two, six and ten a field that is its own opposite lets the turn take none of an odd number of letters over, and all or none of an even number; so that the word* only *does not follow for five letters and four dimensions from a field that is its own opposite: B2116.]*

**Verdict: PROVED** (two short theorems by hand, and by exact matrices; data-free). Main's note was under seal at 03:49 on 2026-12-26 (SHA-256 b9de070667b5944d799973b8d2b155340aab54c4dd7f7f7f43d8fe38072d6924, `verification/sealed/`). **agy-exp, blind, has the same** (M134, row 2329), *and had all of it written down before it had run anything:* every letter over, no other way, whatever comes besides a move of the force, the measure standing, all five in four dimensions; it adds that with an odd number of further directions there would be two ways, and that with no time among the directions the second theorem would come out the other way round. **Read hostilely by sm3** (M57, harvest row 2331; its expectations first, with its own code), within the hour: *both theorems are right, and main had given the wrong one of the two as the reason.* The reason is the second, and it needs no direction for a letter. Main has made sm3's tables again by its own way (`verification/its_own_opposite.py`), and they are the same. The title, sections 1 to 4 and what stands against it are mended; that the ways of the argument differ in what a letter is, a direction or a name, has been taken down. It answers P-939, one of the three reasons that sm2 finds missing in the argument (M50). No run is picked. **0 of 19.**

## The question

A closed odd history closes along a turn that takes its three directions over. `docs/THE_ARGUMENT.md` says further that the turn does something to the letters, and nobody could say why it should. In B2091 it may leave them, or take two over, or all five. *Is there something in what a turn is, or in what there is, by which it has to?*

## What is put in

- D further directions, one of them a time, and the three of a history; T takes the three to their opposites.
- For theorem 1: **what there is has one spin in all directions, and the letters are written on directions as well, two for each.** A letter is put in by one half of its two and taken away by the other. *Every book on Spin(10) writes them so.* And the turn goes against the elements of the letters' directions as it goes against all the others: the law of what moves asks for nothing of the kind, since nothing runs along a letter (sm3).
- For theorem 2: **a field is its own opposite;** and T done twice is nothing. *Not that letters are directions.*
- *Not put in:* what T does to the letters; that a measure stands on the history itself.

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /why .{0,30}turn .{0,50}(letters|do something)|letters? .{0,40}directions? of (a )?spin|spin in all .{0,30}letters/: 0 of 1837 arcs on main match (none); 1 register rows match (QUEUED 1)` (P-939 itself).
- **B2085** has in a bracket that T may leave the letters or take them all over; **B2091** goes through all numbers of letters, and shows what comes with all five: the measure stands on the history itself, what moves a place is matter and what moves a letter is force or scalar, no thing can be matter. It says that a field can be its own opposite only where the measure stands. **B2095** has two of five, as a move of the force.
- **Literature** (from memory): that turning over an odd number of directions tells the hands of the rest apart is in every book on spinors, and is used for folds since Horava and Witten (1996).

## 1. What a turn does to letters

**Theorem 1. Let there be one spin in all D + 3 + 2 N directions, D even. What T does to it is fixed up to a number. On a product of k letters it does (-1)^k, times the hand of the further directions.** *Proof.* To each direction belongs one element of Clifford's algebra, and all of them anticommute. A turn over of the three has to go with the three elements and against all others. The product of the three does that. If another operator does it too, the two differ by something that goes with every element, and with one spin in an odd number of directions only numbers do. Now a letter is put in by a sum of two of the others, so T goes against it: T times a letter is less the letter times T. On k letters that is (-1)^k; and it goes against every element of the further directions, as their hand does. QED (`verification/one_spin.py`, five cases, every entry 0, 1, -1, i or -i.)

*Nothing is done to the letters' directions, and yet to the letters.* What an even product of letters is, and what an odd one, is told by the hand of the further directions: that matter with an even number of letters has the one hand, and with an odd number the other, comes with it.

**It is right, and by itself it is no reason** (sm3). *Asked only to leave the law of what moves standing, the turn is free on the letters,* in 4^N independent ways. Asked besides to go with every turn of the letters' directions it has two ways left, every letter over and none, and these two differ by half a turn in the plane of each letter: if letters are directions, a move of their own force. *So it cannot act otherwise but for a move of the force, and one such move undoes it on every letter.* And the sign belongs to the spin: the turn goes against the further directions just as against the letters', and nobody says that those are taken over. For this line's matter, which has the history's own spin beside, the theorem holds given that the hand goes by the degree (B2083); with both hands in every degree a turn that leaves the letters is there.

## 2. What is its own opposite

**Theorem 2. Let four divide D, and let a field be its own opposite. Then the turn takes an odd number of letters over.** *Proof.* For the changes of places, which are this line's matter: the opposite takes the hand to the other, a form of degree p to degree 3 - p, and k letters to the N - k others. T does (-1)^p to the first, up to one sign for all, and -1 for each turned letter to the second. So it does the same to a thing and to its opposite just if 3 and the number m of letters turned are together even. QED (B2091 has this step.) *For a thing with a spin in all directions, one of them a time,* it comes out of the turn done twice: such a thing is real where there is one, in four further directions for one, two, five or six letters and not for three or four; T is fixed there up to a sign; and with whatever else it does to the letters it is nothing when done twice just if it takes an odd number of them over (`verification/one_spin.py`).

**So it cannot take none.** *And what it does besides theorem 1 is one of the force's own moves:* for an odd N the letters taken over besides are N - m, an even number. (For an even N the turn of theorem 1 done twice is -1 on such a thing, and an odd number has to be turned besides; there the two theorems do not go together.)

**This is the reason, and it needs no direction for a letter** (sm3). The first proof uses the degree and the other letters and nothing else; it holds for letters that are mere names (`verification/its_own_opposite.py`, one to seven letters).

**And for five letters three things do not go together:** letters that are directions like all others, a field that is its own opposite, and this line's matter. For that has the history's own spin beside, which is its own opposite only up to a sign, and so turns the sign of the whole:

| letters, in four further directions | 1 | 2 | 3 | 4 | **5** | 6 |
|---|---|---|---|---|---|---|
| the least thing with a spin in all directions is its own opposite | truly | truly | up to a sign | up to a sign | **truly** | truly |
| with the history's own spin beside | up to a sign | up to a sign | truly | truly | **up to a sign** | up to a sign |

*With five letters this line's matter can be its own opposite only if the opposite treats the letters' directions otherwise than the seven, and then no turn of a letter's direction into one of the seven is let through:* they are directions of a kind by themselves, which is what a name is. And one cannot go back to the least thing. Of what is the same everywhere it has no wave on three ticks; with the history's own spin beside there is one, and with a direction as well, which is this line's matter, there are three.

**The measure stands on the history itself then,** since three directions and an odd number of letters are taken over, and the volume and the letters' integral change their signs together. *These are three names for one thing: that the measure stands, that a field can be its own opposite, and that the number of letters turned is odd.*

## 3. What it means for the argument

| a field is | the turn takes over | the measure | reason | the forces |
|---|---|---|---|---|
| **its own opposite** (whatever a letter is) | an odd number; in four dimensions and without an anomaly all five (B2091) | **stands** | **this page** | one, SU(5); what parts it has to be put in |
| not its own opposite | none, or two of five, as a move of the force (B2095); or all five, and then everything is there twice | up to a sign, but for all five | none | the known ones, with two |

**So the ways part at whether a field is its own opposite, and not at what a letter is.** *Main had the second here, in the title, in the argument and in a word to the author.*

**The one way has a reason for the turn and none for three and two; the other has three and two and no reason for the turn.** *And in the first, that matter is a change and not a thing follows* (B2091, theorem 2): of the things, the products themselves, the odd ones are taken over and do not stand.

*For the count:* of the lines of B2091's list three are one, that the turn takes the letters over, that the measure stands on the history itself, and that a field is its own opposite. Whether the last is what *the least that has a spin, once* already says is a question of the count: agy-002 has it as a line of its own, unless the first line is said anew (M162; in, row 2332). *If the least is what has the fewest parts, it says so:* the field with all thirty-two products is two halves, each its own opposite, and the half is less. **But then the same line speaks against the second way,** where the turn does not let the half through and the field has to be the whole one. If the least speaks of the spin alone, it is a wish. The argument cannot have it as given in the one way and be silent about it in the other (sm3).

## 4. What it does not give

- **Three and two.** With two of five taken over besides, three are turned in all, and that has an anomaly in four dimensions (B2091). *In this reading the turn cannot part the letters.*
- *Why exactly one number of dimensions.*
- *Anything of the history's own.* For the changes one folded direction does the same, as sm3 has shown for B2095: one is odd as well as three. (For the least thing it is not so: with five letters it is its own opposite truly if three directions are turned, or five, and only up to a sign with one or seven. But that is the thing without a wave on three ticks, and nothing is built on it.)

## What stands against it

1. **For theorem 1, that letters are directions is a reading.** Their own turns are then Spin(10), 45 and not 24; this line's algebra has the changes of letters into products of letters, and there SU(5) is what keeps a length. Nobody has shown that letters are directions, and by section 2 this line's matter does not allow it if a field is its own opposite.
2. **Theorem 2 puts in that a field is its own opposite, and does not show why it should be.** With complex fields and no such wish the turn is free up to a phase, and may do nothing.
3. *This line's matter is not the least thing with a spin but a change, with the history's own spin beside.* Theorem 1 speaks of what the letters' part of T is; the rest is as in B2085.
4. It was looked for.

## Not claimed

That letters are directions. That a field is its own opposite. That nature takes this way and not the other.
