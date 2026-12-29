# B2125 — That a history closes is put in: coming back nearly holds no family, and whatever turns round and turns space over is, done twice, the half turn and never nothing

**Verdict: PROVED,** section 2 in a few lines and tried in whole numbers. Section 1 is the closed line's (row 2497), read here and not made again but for its first program. *Attacked the same day by sm3 (M84, row 2504): the theorem stands, section 3 is mended in three places, and section 4 stands and is stronger.* No history is picked; data-free. **0 of 19.**

## The question

The argument needs a history that closes after an odd number of exchanges, and whose turn done twice is nothing (line 8). The rule under which nobody chooses the next letter gives closed histories no chance (B2123, section 4). *So the one half of the record stands on what the other says never happens* (the closed line, row 2493). Can the same be had without closing?

## What is put in

- A history that stretches, closed or not: on the surface of all shapes it is a straight line.
- A family has one hand only if the turn turns the space over (B2064).
- For section 3: a sign on the records, any but none (line 13).

## Seen first

- **Swept** (2026-12-27): `VERDICT topic-sweep /folded (line|history)|fold.{0,20}both ends/: 0 of 1865 arcs on main match (none); 1 register rows match (QUEUED 1)`; `VERDICT topic-sweep /its own reverse/: 4 of 1865 arcs on main match (PROVED 4); 6 register rows match (DONE 1, QUEUED 5)`; `VERDICT topic-sweep /done twice.{0,30}(nothing|opposite)/: 4 of 1865 arcs on main match (PROVED 4); 8 register rows match (DONE 4, QUEUED 4)`; `VERDICT topic-sweep /comes? back nearly|nearly closes?/: 0 of 1865 arcs on main match (none); 1 register rows match (QUEUED 1)`.
- *On record:* B2064 (the turn), B2087 and B2098 (what hears a sign, and what a turn that tells letters apart does to a family), B2090 (one is bound), and the argument's own sentence that a folded line cannot do it, since its second end hears the sign.
- **Literature** (from memory): that a motion which turns a closed way round is of order two on the plane of shapes is in every book on that group (reciprocal classes: Fricke and Klein; Sarnak, 2007).

## 1. Coming back nearly holds nothing

The closed line has asked it, with its marks set beforehand (RELAY_NEARLY.md on its branch; P-975). A history that closes, with the turn done twice nothing, holds one family, and three with the signs. Closed and left open at the end it holds none. **A stretch at which it nearly closes holds none, the more exactly the longer it is alike.** *What makes the one is that the turn done twice is nothing.*

Its reader found another *nearly:* a place at which the history nearly reads the same backwards with the records exchanged. There a count with that turn put in is one, and it does not mind that the likeness ends. *Could one fold the history there, and have a family without closing anything?*

## 2. No turning round will do

> **Theorem.** *Let a move of the two records, together with time turned back, carry a history that stretches into itself, and let it turn the space over. Then done twice it sends both records into their opposites. It is never nothing.*

*Proof.* With time turned back the space is turned over just if the move N of the records has determinant + 1. Then N moves the surface of all shapes without turning it over. It carries the history's straight line into itself, backwards. The only such motion of that surface is the half turn about a point of the line. So N N does nothing to any shape, and N N is 1 or - 1. If it were 1, N with determinant + 1 would be 1 or - 1 itself, and neither turns a line round. So N N = - 1. QED

*(If the turn also shifts the records by a part of a step, N N is - 1 with a shift; that changes which places stay and not that four do.)*

*Tried in whole numbers:* on the 100 closed histories of up to seven letters there are 22 ways of turning round that turn the space over, each of them the half turn when done twice. The 102 that do not turn it over are nothing when done twice, *and they give no hand* (`verification/no_turning_place_closes.py`; matrices with entries up to nine).

**So one can have a turn that is nothing when done twice, or a hand, and not both, by turning round.** Only closing gives both.

## 3. What it leaves, and what becomes of a family there

*Written again after sm3's attack. Here stood that any sign but none is heard on two of four lines; that is true of a sign by itself, but the turn has to carry it.*

*Both records into their opposites* goes with every add and every exchange. So it is not a thing of the turning place: whoever folds there has it at every step, and it leaves four places of the two records where they are.

1. **Of the three signs the turn keeps one and exchanges two.** So only that one can be there at all.
2. **Three lines and not four.** Of the four places the turn keeps two and exchanges two. Folded, the two that are kept are lines that end, each at a point where the turn itself stands still; the two others are one line that runs through.
3. **The line that runs through hears the sign. The two that end do not, but their ends do:** the turn about the one and the turn about the other differ by a way on which the sign is minus.

*(Main again, on 430 turns with two of the entries up to 40, no exception.)*

**What becomes of matter there** (sm3; its count by waves was not made again, and the way to it by hand was followed). Each end gives half a count. For letters without the sign the two halves add; for letters with it they cancel, whatever else the turn does to them.

| net, at one turning place | letters without the sign | letters with it |
|---|---|---|
| no label | 1 | 0 |
| a direction (line 10 as it stands) | 1, of the other hand | 0 |
| any sign but none (its plainer reading) | 0 | 1 |

**So every family is parted, the three is one, and the sums do not vanish** (the last by sm3's hand alone). The two readings of line 10 leave the opposite halves of a family.

## 4. What it says

> **That a history closes is put in, and so is that the turn done twice is nothing.** A history whose letters nobody chooses has no chance to close *(to say the same for ever, that is; of joining the ends of a stretch the rule says nothing, B2131, section 5)*; a stretch at which it nearly does holds no family; and a place where it turns round, and turns the space over, has a turn that is not nothing when done twice, parts every family, and leaves one where there were three.

*That is no fault in the argument, which says in line 8 what it puts in.*

**And for one history there is no third way** (sm3; followed by main). A move that carries a straight line on the surface of all shapes into itself, and turns the space over, shifts the line, and then the history closes; or turns it round, and that is section 2; or it is the mirror along the line itself. The last is nothing when done twice, and would be just what is wanted. *But it keeps two directions of the records in whole numbers, so that the line runs from one end without letters to another, and no letter is ever done in it.* It is no history. **What is left is a crowd.**

## What stands against it

1. Section 3 counts net and at the points, by the plain law; what the lines hold in pairs of both hands is not counted. sm3's waves were counted on a flat space with this turn; that it is the same on a history that stretches rests on the count being the two ends' alone.
2. Section 4 is said of one history by itself. *A crowd of histories has not been looked at:* there the closed ones happen beside the others (B2124), and *closed* is put in with the first word.
3. That a hand needs the space to be turned over is taken from B2064.

## Not claimed

That a history without an end holds nothing at all: the count with the turn put in is one, at the turning place, and what it counts is open.
