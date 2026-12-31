# B2124 — Let every closed history happen, and make nothing least: what does not cancel are the tones of the surface, and each belongs to one side, as the odd histories count with a plus or with a minus

**Verdict: PROVED,** and long known (Selberg, 1956); here it is counted again on some millions of histories and read for what this record has been asking. *What may be of use is the reading, and two yes or no's that it leaves open.* By main; it has been attacked piece by piece since (rows 2485 to 2492, and sm3 on sections 6 and 7), and what fell is marked at its place. No history is picked; data-free. **0 of 19.**

![All closed histories added, each turned by its size: with a plus for the odd ones three tones stand out and the broad hills of the opening, with a minus seven other tones and no hills](figures/what-does-not-cancel.svg)

## The question

Four judges had been asked for the best history, and each ran to an edge (P-972). Three had written before the wall, each alone, that this is what asking for the least does (rows 2447, 2448; main's own page). The author asked the other way round, in plain words: *what if nothing is made least, and everything that is allowed happens; is what there is, then, what cannot be left out?*

**There is one place on this record where that can be tried whole.**

## What is put in

- All closed histories of the two moves, each once; the even ones, and the odd ones, in which the two records have changed places once more by the end.
- Each is given the root of its chance. *(The chance that a closed history goes round once more is, after some rounds, e to the minus its size; B2123.)* And as many places to begin as it is long.
- Each turns: with a pitch r it stands at the angle r times its size. All are added.
- *Not put in:* a history that is better than others, a cost, a least.

## Seen first

- **Swept** (2026-12-27): `VERDICT topic-sweep /Selberg.{0,30}(trace|formula)|trace formula/: 2 of 1864 arcs on main match (NEGATIVE 1, PROVED 1); 2 register rows match (DONE 2)`; `VERDICT topic-sweep /transfer operator|Mayer/: 1 of 1864 arcs on main match (PROVED 1); 0 register rows match (none)`; `VERDICT topic-sweep /(tone|Maass).{0,60}(surface|modular)/: 1 of 1864 arcs on main match (PROVED 1); 1 register rows match (QUEUED 1)`; `VERDICT topic-sweep /cannot cancel|does not cancel|what is left when/: 2 of 1864 arcs on main match (PROVED 2); 2 register rows match (DONE 2)`.
- **The tones had been on record as numbers of the surface** (B2109, where a disturbance comes back by them), **and agy had them from a sum over all rows** (its M71 and M72, 2026-12-26, rows 2377 and 2404): the first three, and besides those that belong to the three kinds of odd and even. Main built the same sum again that night without having remembered it (`verification/one_sum.py`; the first tone right to six places, with forty terms). *It is agy's.*
- **Literature** (from memory): A. Selberg, 1956; for the two sides Venkov, and Efrat (1993); for the one sum Mayer (1991), Lewis and Zagier (2001). The tones: Hejhal; Then.

## 1. What is left

Nearly everything cancels. What does not, stands high at certain pitches and nowhere else (`verification/what_cannot_cancel.py`):

| | peaks, all histories with a trace up to 1,500 (332,000) | up to 16,000 (28 million) | the tones, from books |
|---|---|---|---|
| **the odd ones with a plus** | 13.78, 17.74, 19.41 | 13.78, 17.74, 19.42 | 13.78, 17.74, 19.42 |
| **the odd ones with a minus** | 9.53, 12.17, 14.36, 16.14, 16.64, 18.18, 19.47 | 9.53, 12.17, 14.36, 16.13, 16.65, 18.18, 19.49 | 9.53, 12.17, 14.36, 16.14, 16.64, 18.18, 19.48 |

*Nothing is chosen, and nothing falls.* The even ones by themselves have all ten. **Each tone belongs to one side, and to one only.**

**Theorem (Selberg; the two sides by the same sum).** *For an even, smooth weight that is nothing from some size on, the sum over all closed histories, even plus odd or even minus odd, is the sum of its transform over the tones of that side; and besides there stand the constant wave, which is on the side of the plus and is chance itself, and what comes from the opening, from the folds and from doing nothing, all of which are broad.*

- **The opening is heard on the side of the plus alone:** the broad hills at 7.07, 10.51, 12.51 and on are half the zeros of Riemann's zeta (known). *With a minus nothing comes from it.*

### There are four sides, and not two *(an hour later)*

This page had said that one yes or no is left open. **There are two.** An add can count with a minus just as an exchange can. *More signs there are not,* as long as what is done one after the other is counted one after the other, for the moves with the exchange have just these four (known). `verification/sides_and_families.py`:

| an add | an exchange | the lowest tones | |
|---|---|---|---|
| plus | plus | 13.78, 17.74, 19.42 | the opening is heard, and the constant wave is here, which is chance |
| plus | **minus** | 9.53, 12.17, 14.36, 16.14 | nothing of the opening |
| **minus** | plus | 3.70, 6.62, 8.52, 9.94 | nothing of the opening |
| **minus** | **minus** | 5.88, 8.04, 9.86, 11.49 | nothing of the opening |

*The lowest of the last two are agy's,* for one of its three kinds (3.7033 and 5.8794; M72). **So among these four chance and the opening go together, on one side.** *Not in general (agy-exp, row 2479):* with the three kinds of odd and even for matter and a plus (section 5) the opening is heard and chance is not there, since no wave of that sort is the same everywhere. Main has made it again with a program of its own: at the first place of the opening the sum's determinant is nought to fourteen places, at s = 1 it is 1.66.

## 2. It is one sum with the rule for the next letter

The sum on which B2123 hangs, over k from 1 of (x + k)^(-2 s) t(1/(x + k)), gives something back as it is or with the other sign for certain s only. *At s = 1 it gives 1/(1 + x) back: that is the rule by the share.* At s = 1/2 + i r it does so for the tones, with a plus or a minus as in the table. So chance and the tones are solutions of one equation. **The one that is above nothing everywhere is chance. The others are numbers with an angle, and turn, and they are what is left when everything happens.** *(Here stood that they change their sign; the closed line, row 2492. It has the page stronger than it was: the short rule f(p, q) = f(p + q, q) + f(p, p + q) holds for each tone as it stands, with no endless sum in it. That is Lewis's equation.)*

*And why the root of the chance?* It is not a choice of taste: with it a wave keeps its size when a history acts on it, and its squares are chances.

## 3. It does not hang on how one counts

Main had expected that a coin for each letter would spoil it, since the coin is another rule than the share. **It does not.** With every letter evens, and the root of that, the same tones come out at nearly the same pitches: with all words of up to 22 letters 9.53, 12.18, 13.78, 14.35, 16.15, 16.63, 17.75 and 19.46, *and a hill of the opening at 10.46 (here stood 18.20 as faint; the kept run does not have it).* *So they are in the histories, and not in the counting.* (Why nearly: how many letters a history has and how large it is go nearly together, so that the one weight only moves the solutions a little to one side.)

**And with no weight at all.** agy-002 has begun a campaign of its own on the author's question the same night (row 2461). It had added all words of up to 14 letters, each once and none weighed, and had found nothing above the noise. *It had cut them off hard.* If the end is soft the eight highest places are tones, 9.53, 12.21, 13.77, 14.4, 16.25, 16.56, 17.86 and 19.45 with words of up to 18 letters, and they stand out the more the more letters are let in. **So each happens once, nothing is weighed, and there they are.**

## 4. What it says, and what not

1. **Here nothing is made least, and what is left is no history.** *(Here stood: least is what one sees, and not what is done. That is known of other sums, over ways that can be changed a little. A closed history cannot; each stands alone, and no history stands out in what is left; the closed line, row 2492.)*
2. **Nothing stays without something that comes back.** *(Here stood: what stays is what comes back. The other way round it does not hold: on nearly every surface with an opening everything comes back just as here, and one believes that next to nothing stays. That something does is owed to the whole numbers of this one; row 2492.)* Only closed histories stand in the sum. On a tree on which nothing returns nothing would be left to stand high. *(What is lost of the argument's own matter if a history comes back and its end stays open the builder has worked out: not the hand, but the three and the wholeness of a family; row 2455.)*
3. **Two yes or no's are left open, and nobody has been asked about them: do the odd histories count with a plus or with a minus, and do the adds?** **[Near a beginning they have an answer, if gravity's wave vanishes at its mirrors, as books take it: an exchange is one mirror and counts with a minus, an add is two and counts with a plus. It is the second row of the table; the lowest tone is 9.53, and neither chance nor the opening is on that side (the web seat, A203, row 2692; read by nobody else; as good as that condition).]** *(Here stood one.)* Everything that is allowed happens in all four cases. In one the opening is heard, and in the three others it is not. *Two seats have answered the first within the hour, each alone (sm3, row 2467; the builder, row 2468):* **it is not the history that has a sign, but the thing that goes round.** On the argument's page a thing that is made of k letters comes back from an odd round with a minus for each letter: the force with a plus, one letter by itself with a minus, and matter with both, an even number of letters for the one hand and an odd number for the other. *So plus and minus are there the two hands, and both are there at once.* On the argument's page the odd ones are those that give matter its hand. *That is said of one history, and here it is the surface of all shapes that is turned over. Nobody has a way from the one to the other, and as long as that is so it is a likeness.* **[2026-12-31: for waves without a hand there is one, and it is old (H. Maass, 1949; the SM seat, row 2748, made again by main): a wave that fits round one closed history is a pure tone of a surface, of the one that keeps remainders by the history's own number, and it stands on the side of the plus or of the minus as it comes back. For a hand nobody has it still (P-1009), and so for the hands it stays a likeness.]** **And agy-exp speaks against it** (row 2474): in this sum the sign says whether a wave is even or odd in the mirror, and that is not a hand. If the sum is to hold chance as well, it has to be the plus. **And the builder has made the step that it had named, and has taken its half back** (row 2477): put matter that is the forms on the surface of all shapes, and every one of the ten tones stands there in both hands, two and two, and an odd history has no say in the difference of the hands at all, 1 - 0 - 1 = 0. *On one history the turn leaves two points where they are, and a hand is counted at points; on the surface of all shapes it leaves lines.* **So plus and minus are not the two hands in this sum.** What sm3 says is said of one history and of a thing that goes round it, and is not touched. Not looked at: matter with other labels. (P-974)
4. *It moves one wall, that somebody has to say which history:* in the place of one history out of an endless list there is one tone out of an endless list, on one side out of four *(here stood that it takes the wall away; row 2492).* It does not hold the lengths of three ticks (B2080): what tears them there is a sum over all ways round as well. And the five, the three, and two letters and not four are put in as before.

**No level hears which way round (main, after agy-002's report, row 2484).** agy-002 has shown that none of the six sorts at level two tells a history from its mirror, l and r exchanged, or from its reverse, and thought that from level five on some would. None does.

> **Theorem.** *Keep the records as remainders by N, for any N. No way of counting histories by a sort of that level tells a history that stretches from its mirror or from its reverse.*

*Proof (agy-002, M184).* The exchange is one of the moves, so a history and its mirror are one element up to a change of place, at every level and also in whole numbers. For the reverse write the history as M, with a, b in its first line and c, d in its second; its reverse, for an even one up to the mirror, is M with b and c changed about. Look for Q, with x, y in its first line and y, w in its second, that carries the one to the other: Q M = M' Q. That is the single equation b x + (d - a) y - c w = 0, and Q is to have the determinant x w - y^2 = -1. It is enough to find it by the powers of one prime p; divide b, d - a and c by what they have in common, and call them b', e', c'.

1. If p does not divide b': x = - e'/b', y = 1, w = 0.
2. If p does not divide c': x = 0, y = 1, w = e'/c'.
3. If it divides both, it does not divide e'. Take x = 1 and y = (c' w - b')/e'. Then w - y^2 + 1 is nought by p at w = -1, and its slope there is 1, so that it can be made nought by every power of p, at 2 as well.

So the reverse is at each level one with the history, by a change of determinant -1, which is among the moves. QED *It holds for every matrix in whole numbers, stretching or not.* (Counted besides: levels 2 to 20, every element, no exception; `verification/no_level_hears_which_way_round.py`.)

*Here stood main's proof, by a class and its inverse and Gauss's principal genus. Two seats attacked it within the hour (agy-002, M184, row 2485; the builder, of its own, row 2486). The theorem stands, for the odd histories too. The proof had two gaps: forms that are the same by the remainders by an even N do not yet make the matrices the same, with 3, 7, 4, 9 at level 4 for an example; and what the three numbers have in common had not been divided out. Each of the two came with a shorter proof, and they are nearly the same one.*

*In whole numbers it is otherwise:* l l l r l r r is neither its reverse nor the mirror of it. **And the control says where the hand has gone.** If the exchange is not counted among the moves, every prime level that leaves 3 by 4 hears the mirror, 3, 7, 11 and so on, and the reverse just as often; none that leaves 1 by 4 does (both seats). *But then the odd histories are not in the sum at all.* So as long as the odd ones count, this sum is deaf for a hand, at every level; what could hear one is a thing that goes round a single history (sm3), or a way of counting that is no remainder. Known mathematics.

**And a plain way from the one history to the sum (main; attacked twice within the hour, by the builder, row 2487, and agy-002, M185, row 2488; it stands, and four things were missing or wrong).** Let matter be the forms on the space of the history, and a wave's hand the parity of its degree (B2071). Then every closed odd history holds one hand, the same for all, since the constant alone is left there; and an even one holds none. So to add up the hands of all histories is to add up the odd ones by themselves: *half of what stands on the side of the plus, less half of what stands on the side of the minus.* The ten tones are all in it, three with a plus and seven with a minus, and chance **and the opening** with a plus. Counted from the histories: + 1.17 at 13.78, - 1.53 at 9.53, + 0.90 at 7.07, where the opening is (agy-exp's table, row 2474; the builder).

- **It does not speak against what stands above.** There matter lay on the surface of all shapes, and an odd history had no say; here it lies on each history, and the surface only adds up. They are two questions.
- **For the hands alone the sign is a name** (the builder). If each odd history counts with a minus, the hands of all are the same sum with its sign turned. *So chance asks for the plus, and matter does not ask.* That is so if the hand and the sign are two things that are multiplied; if matter's own sign is already the sign of the count, it must not be counted twice.
- **That all hold the same hand is by the count for one family.** In the first reading of the three it is three times the same, turned about. *In the second (section 5) a history holds three, one or none, and then the hands of all are not the odd ones by themselves:* the tones of the kind of two come in as well, with their signs (agy-002).
- *Here stood that this is put in with "matter is the even half of the forms".* That was wrong. Matter is all the forms, and which parity is called left is put in once for all; the even half is said of the five letters (B2071; agy-002).

*It tells no history from another by its left and right,* and it is hardly more than a way of counting.

## 5. And if each history counts as often as it has families

In the plainer reading of line 10 of the argument matter comes once for each sign on the two records that the history keeps, but for none (sm3; B2118, section 7): three times, once, or not at all. *Count each history that often, and let them all happen.* Then besides the tones of the first two sides others are left: with a minus for an exchange 5.41, 7.22 and 8.27, and with a plus 8.93, 10.86 and 12.14.

**These are the new tones that agy had found on the 26th for its three kinds of odd and even,** 5.4173, 7.2209, 8.2737 and 8.9229 (M72, row 2404), by another sum, and without a thought of families. *Why it has to be so:* a history moves the three signs among one another, and three things that are moved are one that stays and two that turn. How many signs are kept is one, for what stays, and what agy's kind of two says of the history. **So the three kinds of odd and even and the three families of that reading are the same three.** *And the tones of the first two sides come back there once more, 9.53, 12.17 and 13.78: the same waves on a larger surface (agy-exp, row 2479, and agy-002, row 2484, each alone).* *It gives none of them a size. It says that a sum over all histories hears them, and at which pitches.*

## 6. Four ways to hold one drum

*The builder's (row 2489). The numbers have been made again by main with a program of its own; the mathematics is known. The reading that stood below was attacked on the day it was written, and one word of it fell.*

Folded up by the moves, the surface of all shapes is half a triangle, and it has two kinds of edge. *Where the two records are alike,* equally long, the exchange changes nothing. *Where they stand at right angles,* one of the two can be turned about and nothing changes. A wave that comes back with a minus from a turn that leaves a place alone is nought at that place. If an exchange counts with e and an add with s, the first kind of edge asks for e and the second for e s:

| an add | an exchange | nought where the two are alike | nought at right angles | tones of the drum |
|---|---|---|---|---|
| plus | plus | no | no | chance and the opening are here |
| minus | plus | no | yes | 3.704, 6.621, 8.524 |
| minus | minus | yes | no | 5.880, 8.043, 9.862 |
| plus | minus | yes | yes | 9.536, 12.176, 14.364 |

**So the four sides are four ways to hold one drum, and there are four since there are two kinds of edge.** The nine tones are those of section 1, here from no history at all; held on a wrong pair of edges the drum gives 5.694, 7.819 and 9.600, which is on no list (`verification/four_ways_to_hold_a_drum.py`). Chance needs every edge free, and the opening lies between two edges, one of each kind; so in one part alone they go together.

*The reading was (the builder's):* with a minus for the exchange nothing is met where the two are alike, and so plus or minus asks whether the two records may ever be alike.

**They are, in every round of every closed history** (sm3, row 2491; main had it the same day by hand, without having seen it). On the folded surface a history runs like a ball on a table, and:

> A history of n letters, with c changes from one letter to the other in going round, meets the edge of right angles n times and the edge of being alike n + c times.

One tick is at right angles once and alike twice. sm3 has a proof in a few lines and 16,356 histories in fractions. Main has counted again without folding, by listing the lines that part a point from its image: 36 histories, no exception (`verification/how_often_alike.py`).

**So the minus is no ban on being alike. It is a sign that is paid each time.** A ban would leave no history to add up, on any side. The table and the nine tones stand; what falls is the word *ever*. (There are ways that never are alike, and they have the same tones; but they stay within two half triangles and spell no word. *That is why the drum needs no history*; sm3.)

**And the question does not part plus from minus at all** (the closed line, hostile, M21, row 2492). Section 2 has something that is said of two records and not of a shape: the weight f(p, q) that the rule gives them. What does it give to two that are alike?

| what the sum gives back | the exchange counts | weight where the two are alike, beside its largest |
|---|---|---|
| chance, and the opening | plus | 1 |
| the three tones of the plus | plus | 0 |
| the seven tones of the minus | minus | 0 |

**Every tone is nothing where the two records are alike, with a plus just as with a minus.** With a minus the reason is plain, f(p, q) = - f(q, p). With a plus it is another: what is not nothing there does not die away far out, and a tone does. Main has made it again for four tones, two places of the opening and chance, with a program of its own (`verification/tones_where_alike.py`). *So to be alike or not parts what stays from what flows off, and not the one sign from the other.*

**What is left of the search.** A history runs the same way with the plus and with the minus, so that no line that only says how a history runs can decide between them. *(Main had written besides that with the minus the two are never found alike. That is true of a tone with a plus as well, and says nothing of the sign; it is taken back before it was landed.)*

*Where it can break:* the wave is one over all shapes and no state of two records, and that its sign is theirs is a reading. "Alike" at one of the two edges of that kind is said of the second and the third shortest, and the count is of both together.

**And beyond remainders** (agy, of its own, 2026-12-29, row 2558; the size of eight tried by main with a weight of its own, `verification/which_way.py`). *While the exchange is one of the moves nothing whatever tells a history from its mirror,* since the mirror is the history carried by a move. **The reverse can be told, but by no remainder:** a way of counting by matrices tells it only from the size eight on, and there needs a table of three by three whose phases cannot all be taken away. And the sum over all histories stays deaf even then, for each history stands in it beside its reverse. *With an add counted by a sixth of a turn left and right are heard, and then every odd history counts for nothing* (agy, row 2559).

## 7. Whose sign is it? Each of the four sides belongs to a thing

*Main's, exact, and known mathematics. **The reading was a draft,** and has been attacked by sm3 (row 2506, nothing broken) and by agy-exp (row 2555, half a sentence broken). That the sign belongs to what goes round and not to the history was said by sm3 and by the builder first (rows 2467, 2468); the builder's further step, that the two signs are the two hands, is withdrawn (row 2477) and is not taken up here.*

Ask of a thing made of two records what an add and what an exchange do to it. If each only multiplies it by a sign, it stands on one of the four sides of section 1.

| the thing | an add | an exchange |
|---|---|---|
| nothing | plus | plus |
| **the area of the two records** | plus | **minus** |
| **the order of the three signs** that two records can carry (line 13) | **minus** | **minus** |
| both together | **minus** | plus |

- *The area* is there only if two records that are exchanged cost a minus, as the letters of line 2 do. Then it is the one thing that the two make together, beside nothing. Records that cost nothing make no such thing (tried to degree eight).
- *The order of the three signs:* an add exchanges two of the three and leaves one, and so does an exchange. So each of them turns the order about.

**What our matter has of it.** One piece of matter is a form, with a sign on the records in the plainer reading of line 10. *It has the first two sides, both, and neither of the others:* three things that are moved among one another have one combination that stays, and none that only changes its sign. **Two or three pieces of unlike signs taken together have the other two.** In that reading unlike signs are unlike families (`verification/what_two_records_make.py`).

> **But only three have them alone** (agy-exp, hostile, 2026-12-29, row 2555; the parts followed by main by hand). The program had looked for what an add and an exchange multiply by a number, and had passed over what they move about among itself. Two pieces of unlike signs are three things: the order, *and a pair that is moved about.* In the sum over all histories that pair brings the opening and tones of the first two sides back in. So *two* pieces do not stand on one side, and three do. One piece has such a pair as well. The table above stands for what is only multiplied.

**And if matter carries a direction instead, no add ever costs a minus, however many pieces are taken** (sm3, row 2506; its proof followed by main). An add leaves one record as it is and puts it to the other; less nothing, it is nothing when done twice. So on the records, on directions, on forms and on whatever is built of them, the only number by which an add can multiply is one. *A sign knows the records by twos, and there an add done twice is nothing, so that it can count with a minus.* So the two readings of line 10 part here: a direction has two of the four sides, a sign on the records all four.

> *The reading.* **Plus or minus is not a choice between two worlds. It says which thing goes round.** A thing without records counts an odd history with a plus, and the area counts it with a minus, and matter has both. That an *add* costs a minus is heard by one thing alone: by three families together. *(Here stood: by two or three.)*

*Where it can break.* The sum of section 1 is one over the surface of all shapes, and that each side of it is the sum for the thing in this table is by the signs alone; a thing that goes round may bring more than its sign. *It does, as soon as it is more than a sign (row 2555). Two records that cost nothing, taken twice, are three things that no sign tells of, and their sum has the tones of the area where they were and the first side's moved by one.* And that a record is a thing of line 2 is put in: it is what a form is, and no line of the argument says it of the records themselves.

## What stands against it

1. **All of it is known mathematics.** That it fits what was asked is a reading.
2. *What in the world would be a pitch, or a tone,* is not said, and nothing is laid beside it. *(And that a thing cannot fall does not say that it cannot run away: agy-002's rings, cut and joined, keep what they go round in all, and grow as long as they are let; row 2461.)*
3. The surface is put in with its even curving, by the sizes. (B2107 has them find themselves, for closed surfaces.)
4. The part of the constant wave is taken off by hand, and the largest sizes are let go softly; with a hard cut there are hills beside each peak.
5. That histories are added, and not their chances, is put in. *It is the whole difference between a chance and a tone.*

## Not claimed

That anything in nature is such a sum. A reason for the plus or for the minus.
