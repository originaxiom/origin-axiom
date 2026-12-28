# B2121 — How two stand to each other who have not done the same: undo the one, then do the other

**Verdict: PROVED,** and textbook in all its parts, the theorem too. **The use is the web seat's,** of its own accord (A181, row 2433): it had taken from main's list its own sentence that lay there, *this record has no sentence on how the parts of a whole stand to each other,* and answered it. Main has made the numbers again with a program of its own (`verification/how_two_stand.py`), the same. *In section 5 stood a reading of main's; the web seat had been asked to say so if it was wrong, and it was* (A183, row 2439). Data-free. **0 of 19.** **Read hostilely by agy-exp (M150, row 2478): the theorem stands, and the title of section 3 did not.**

![Half the trace of undo the one, then do the other: for a turn between the two it falls from one through nought to minus one, its square a chance; for a length it rises from one, and is the size of a ring](figures/one-number-asked-of-two.svg)

## The question

The moves say one thing of two: *each is what the other is not.* The opposite pair is the one whole of two that every move leaves as it is, if both do the same (row 2392). **And if one does g and the other h?** (P-955.)

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /undo the one|how two stand|opposite pair/: 0 of 1860 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /half (the|its) trace|trace .{0,40}(chance|hand)/: 1 of 1860 arcs on main match (PROVED 1); 0 register rows match (none)`; `VERDICT topic-sweep /Bargmann|no two of them/: 0 of 1860 arcs on main match (none); 0 register rows match (none)`.
- *On record:* B2053 and B2055 (the hand of odd runs), B2064 (the trace of an odd run on the doublet), B2107 (the size of a ring), B2102 (what a ring can be told by), row 2392 (A176).
- **Literature** (from memory, the web seat's and main's): the overlap of a pair with itself after two different turns; that three states have a sign or a phase that no two of them have is Bargmann's (1964).

## 1. The theorem

**Theorem.** *Let g and h be two-by-two matrices of determinant one. Of the opposite pair, after g on the one and h on the other, the part tr(g^-1 h)/2 is still the opposite pair.* *Proof.* Both doing the same leaves the pair alone. So only k = h g^-1 on the second is left to look at, and det(1 + k) = 2 + tr k says that the mixed part of 1 and k is tr(k)/2. QED

> **How two stand to each other is half the trace of: undo the one, then do the other.** Call it their share.

- What both have done at the beginning, or at the end, drops out. *Not everything that both have done:* if the one does l r and the other r l they have done the same things, and their share is not one.
- It is the same from both sides.
- No lengths are used, so it holds for matrices that stretch as well.

## 2. At the common point it is a chance

There a history is one of 24 turns of three axes, and the square of the share is the chance that two who are asked together are still found an opposite pair.

| the turn between them | how many of the 24 | the chance |
|---|---|---|
| none | 1 | **1** |
| a quarter | 6 | **1/2** |
| a third | 8 | **1/4** |
| a half | 9 | **0** |

*The mean is 1/4, which is what two have who know nothing of each other.* For one tick against none it is 1/4, for three ticks 1. If both add l or r by a coin of their own and nobody keeps count, the chance goes 1, 5/8, 13/32, 41/128 and on toward a quarter. **Nothing is lost there, only renamed:** who knows the turn between them knows which question to the one belongs to which question to the other.

## 3. Where it is nought there is no hand

An odd run, carried exactly, has an imaginary trace on the doublet, and there is a hand where it is not nought (B2064). *That trace is twice the share.* So, for an odd run closed as there, with matter as the undisturbed state:

> **Let the one go once round and the other stay. There is a hand just if there is a chance to find them still a pair.**

*Here stood that the hand is the sign of how they then stand to each other, and it was the title of this section. It is wrong as it stood (agy-exp, M150, hostile, row 2478; main again, the same numbers).* The count of B2064's theorem 4 is plus one for each of the 28 rings below. The sign of the share is plus for 10 and minus for 18; and if l is written with the other sign, which is the same turn, 14 of the 28 change theirs. *(A reader of Review 103 found 13 and 15. Both are right: written in the eight ways that there are, with l, with the exchange and with the i that goes along with it, it is 10 and 18, 12 and 16, or 13 and 15, main again.)* *So that sign belongs to how the moves are written, and not to the run.* Main's program had taken the share without its sign, and so could not have seen it.

*This is why the runs without a hand are those that turn the cube by a half:* there the number is nothing. Of the 42 odd rings of up to eight adds 14 have none and 28 have one (main again; so in B2073). *It is no rule for even runs, and if matter is the forms (B2071) the link is gone,* since then every closed odd run has its hand.

## 4. On the records it is the size

The even histories are two-by-two matrices of determinant one on the two records too, and there half the trace of a ring is cosh(L/2), L its length in B2107; for l r it is 3/2. **So the size of a ring is said of two as well: it is how one who has gone round once stands to one who has stayed.** *Here the square is no chance,* since it is more than one: these matrices do not keep lengths. With a turn by an angle beside the length, as in a curved space,

> |share|^2 = (cosh L + cos angle)/2.

*On the surface of all shapes L is, up to one number for all, how often the ring is met by all the others (B2107). So how far two have grown apart is how often the one who went was met on the way* (main).

*With no length that is the chance of section 2. With no angle, cosh L is how many times slower a clock goes that moves with the rapidity L. That is a reading: nothing moves here* (the web seat).

**Hand, chance and size are one question, asked at two places:** *how do you stand to one who has stayed?*

## 5. Three can be at odds, and no two of them show it

Take nothing, l r and r l; and take nothing, l r and l l r l. In both cases each two of the three stand at the chance 1/4. *But the product of the three shares is 1/8 in the one and - 1/8 in the other* (the web seat; main again).

**What the sign says** *(the web seat, A183).* Each part's own sign is free. If the product is plus, the three signs can be chosen so that all three shares are plus. If it is minus they cannot, and one of the three is always at odds.

> **Two can always be brought to agree. Three can be at odds, and no two of them show it.**

*In books that is called frustration.* Of the sets of three among the 24 turns that hold *nothing* and have no share nought 48 can agree and four cannot (`verification/three_and_four.py`).

**It does not say which way round.** A share is the same from both sides, so the product is the same whichever way one goes round. *Which way round is asked first of four:* what turns its sign then is tr(ABC) - tr(ACB), A, B and C the three differences between four parts, and 1,260 of the 1,771 sets of four that hold *nothing* have it (the web seat; main again).

*[Here stood main's:* two can only stand to each other, three can go round, one way or the other, *with a list of three likenesses, a ring that can be told from its reverse, the arrow in two tables of masses, and the hand of a closed way in space. Those three are about which way round, and this is not. The first two of them are one number, - det(a b - b a) for two matrices in three places (B2081); that the rest are more than a rhyme nobody has shown. Each says* at least three *for its own reason, and none says three.]*

## 6. On the two records three do have a way round *(main; known)*

There what lies between two is an act that can be undone, and one can count in it how often the one add is done less how often the other, what is undone counting the other way. For a ring of l and r that is the l less the r. *From the other side it is the opposite, and an exchange of the records turns it over.* Go round three who have done three things, and add up the three. **If pairs said everything that would be nought.** If all three differences stretch it is nought, or six, or minus six: 2,828, 255 and 243 of 3,326 at chance (`verification/three_on_the_records.py`; three and minus three come in as well where a difference shears or turns). *The other way round it is the opposite, each time; and after an exchange as well, which was tried where all three stretch.*

*Why six.* Do l, undo r, do l, and nothing has grown: it is a quarter turn, and has cost three adds. Twice that is a half turn, which up to a sign is nothing. **So three who have done three things come back, gone round, to nothing or to a half turn, one way or the other.** It is the least thing that has a way round at all, three places on a circle.

*Known:* the number is Rademacher's (1956), and what three say Meyer's (1973) and Atiyah's (1987), from memory. **So main's sentence of the first hour, that three can go round, one way or the other, is wrong at the common point and right on the records,** where another number stands in the place of the share.

## What stands against it

1. All of it is about two-by-two matrices. A half trace is the simplest thing that one can ask of two of them.
2. Section 3 needs matter to be the undisturbed state; the argument has a field of forms, and there the link is gone.
3. Section 5 is about shares that are plain numbers. States with a phase between them have more to say, and there the way round comes in with three (Bargmann).
4. A chance at the common point and a size on the records are the same function at two places. *That they have anything to do with one another beyond that is not said.*

## Not claimed

No size and no strength of anything. A reason for three. That anything in nature is a pair of this kind.
