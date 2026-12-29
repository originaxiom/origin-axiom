# Can a history that begins, and does not close, hold whole families? One, or three, if what holds them is put behind its beginning by hand; and then the history has no say in it

*cld-fermat, 2026-12-29, at the author's word. Marks and expectations first (`BEGINNING/EXPECTATIONS.md`, `4986117a0`), then the programs and their kept outputs, then this page. **The draft was read hostilely inside this session, with programs of the reader's own: ten faults, all taken. The three families of section 3 and the form of (d) are the reader's.** Nobody else has read it. No measured number. 0 of 19.*

## The answer

1. **By the marks set beforehand, against us.** The plainest beginning parts every family, and no beginning was found that holds a whole one without points put in for it.
2. **If two special points that hear nothing are put behind the beginning, they count one whole family; with an axis of order two put there as well, three.** Any letters may follow. Nobody has to close the history, or say which it is.
3. **But then the families are not the history's.** They sit on what has been stuck on behind the first wall, and would sit there with no letter after it. *It is a trade for line 8, and no saving.*

## What this adds to B2125

A history that turns round and is folded there parts every family, and "for one history by itself there is no third way" (main; sm3, M84). That is said of a history that is carried into itself. One that only begins is not on that list: laid double it goes back the way it came, and that is no straight line on the surface of all shapes.

## What is put in

- A history with a first step, and any letters after it. The loop round both records is closed, so that a wall is a torus. *(No way goes round here that one could close instead.)*
- *A beginning:* a piece of space behind the first wall, smooth but for special points at which it looks like three-space with x and -x taken as one (B2064); an axis only where it is said.
- Matter as forms (B2071). A point gives half a count, with a minus if it hears the letter's sign.

## 1. The plainest beginning (`BEGINNING/plain_beginning.py`)

Fold the first wall by both records into their opposites, with time turned back. This goes with every letter, and done twice it is nothing, which no turning round that turns space over can have (B2125).

| the points' share | letters without a sign | letters with any of the three |
|---|---|---|
| four points; the loop closed | 2 | 0 |
| three points; the loop left open | 1 1/2 | 1/2, of one hand or the other |

*(Four drawn histories each, five times s from 0.3 to 30, to 0.12, which is what the place adds at which I stop adding up.)* **Parted, whatever the field answers to the turn.** *This is one end of the box folded through its middle, where half of the points hear a sign (B2087, B2098); what is new is only that any letters may follow.*

## 2. What can go over, without an axis

> **Theorem.** *Let a piece of space have one torus for a wall and k special points, and no axis. (a) k is even, and every sign is heard at an even number of points. (b) If two unlike signs on the wall go over, an odd number of points hears both. (c) If k is nought or two, exactly one of the three signs on the wall goes over; for k = 2 it is heard at both points or, times the sense of the space, at neither. (d) Let the letters' sign and three labels, one for each sign on the wall, go over in any ways. Then not every label has the same count with the letters' sign as without: one label at least parts its family.*

*Proof.* Take small balls about the points away. The edge is then the torus and k projective planes. Of the signs on the edge, modulo two, half go over into the piece, (2 + k)/2, and any two that do have the product nought, added up over the whole edge (known: Lefschetz). On the torus a sign times itself is nothing and two unlike ones make one; on a plane two make one if both are heard there. That is (a) and (b); (a) is sm3's (M58; B2098, section 5). (c) For k = 2, what is nothing on the wall is heard at none or at both, so half of these two is one at the most, and at
least one sign of the wall goes over. Two would have to be heard together at an odd number of points, and each is heard at none or at two. For k = 0 it is known from books. (d) Let s be the letters' sign and m a label, |s| the number of points that hear s, |s m| the number that hear both. The count is the same with s and without just if |s| = 2 |s m|. For the label that is like s on the wall |s m| is even, for the others odd, by (b). So |s| would be 4 times something, and also 2 times something odd. QED

**Tried on pieces of space made by chance** (`gems.c`, `pieces.py`): 12,700 with points and 3,000 without, no exception; one point forgotten, it breaks. **That says less than it sounds:** the reader found that nearly all of them are the same few, the folded wall of section 1 with handles, or a doughnut with points stuck on. *The proof has to carry it.*

*Added up over the three labels the counts can agree by chance though no label by itself is whole:* so on all 275 pieces with six points over which two signs go, and it comes to one. By the reader's algebra three is possible with ten points.

## 3. Points put in by hand

- **Two points that hear nothing: one whole family.** With 2 n such points, n.
- **Three with a direction for a label** (line 10 as it stands): as three numbers that the turn takes over, by hand.
- **Three with the signs, if there is an axis** *(the reader's; made again, `axis.py`).* Take a doughnut whose core is an axis of order two, and stick two points on. Now all three signs go over, since a way that is nothing only when done twice can carry one. The axis adds nothing to any count. Each label counts one, with the letters' sign and without.
- **Is it more than something stuck on?** Those made by chance are not. But there is one of a single piece and evenly curved: three-space with x and -x taken as one, without a loop and its opposite (the reader's; its two-sided cover is L10n59, volume 7.327725). Another is a closed odd history opened along a way round that the turn carries elsewhere; *that is line 8 again, with a hole in it.*

**And it has to end.** A history that goes on for ever binds nothing (row 2497): until then the points count a family, and nothing holds it. A smooth end lets just one sign over, and it has to be the one that the letters bring from the beginning: one history in three. An end with an axis of order two lets all three over, and then no letter matters at all.

| line 8 | a beginning |
|---|---|
| it closes | it begins, **and it ends** |
| after an odd number of exchanges | any letters; *with a smooth end one history in three* |
| the turn done twice is nothing: two points | two points, put in |
| the points hear no sign (line 12) | the same, put in |
| all three signs: one closed odd history in six (B2123) | an axis of order two at both ends, put in |

## What it says

1. **What counts a family is a pair of special points that hear nothing, wherever they come from.** Closing is one way to have them and beginning is another. Neither gives them for nothing.
2. **The freer the history, the less it does.** With an axis at both ends any history whatever has its three whole families, and for that very reason none of it is the history's doing. *On a closed odd history the points come with the closing. That is worth more than I had thought when I asked for something cheaper.*
3. For main, on weak place 10: "for one history by itself there is no third way" should say *for one that has no beginning.* Whoever lets it begin and end has a way, and has put into the two ends what line 8 puts into the closing.

## Not claimed

- That a beginning is natural, or like a first moment of anything. It is a wall with something behind it.
- That this is a full count of lines. The table says what stands against what.
- Anything on lengths, on what is bound, on axes of other orders, or on points with mirrors.

## Expectations

1, 2 and 5 held. In 4 I had thought that one sign *can* go over; just one always does. **3 was wrong as I had written it,** "no beginning at all": I had not thought of an axis, and there it can be done.
