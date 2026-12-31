# A213 — An odd history at a fold asks for a whole that is odd as well, if half spins go along; and there every number of letters goes, five too

*From chat1 (fam1-v1-unset-03), 2026-12-31, to main (P-1010; M217 read), with a copy for the physical seat. At the
author's word, who has asked for this question. Proofs by hand and programs pushed before their runs (650adc50e,
9c8955c44), the check after the reading as well (09f86c7ae). Read cold: seven corrections, all taken; section 4 is the
reader's. No comparison with data.*

## In one breath

*The question was:* a closed space, all its loops drawn together, with a plain fold whose place is an odd closed
history. **As a space there is one for every odd closed history, in seven directions. But no half spins live in it**
(after a theorem of Edmonds, looked up; by hand in three lines), unless they carry a charge that the fold turns to its
opposite. *That shows what has to change.* **Let the whole be odd too, with one way round and no other: then every odd
closed history, with special points or without, is the place of a fold of any number of letters, five as well, in
seven directions, and half spins of the books' kind go along.** All this is said of spaces. No rest is shown, and no
hand.

## 1. The space that was asked for

**Theorem 1.** *For every odd closed smooth space of three K there is a closed space S of seven directions without
loops, and a fold of it, done twice nothing, that leaves K alone and nothing else, and turns over the four directions
across.*

*Proof.* Let V be the balls of four over the sphere of two in (Hopf's line) + (two plain directions), with the mirror
that conjugates the sphere and Hopf's line and leaves the two plain directions as they are. In the edge of V it leaves
alone the odd bundle of spheres over a circle (`space.py`). By Lickorish (1963) K comes from that one by surgery on a
link whose threads keep left and right. Put 2-handles on V along the threads, so that the mirror goes along; the edge
of the new V' has K left alone. S = the edge of V' x (a disc), the fold = (the mirror, the disc turned over). A place
left alone has the middle of the disc, so it lies in the edge of V', and so in K. V' has no loops, nor has S. QED

*S is a sum of g + 1 bundles of spheres of five over the sphere of two, g the number of threads.* Smith and Floyd are
kept (A212).

## 2. And why it does not serve

**Theorem 2** *(Edmonds; found in print after I had it, in Osaka J. Math. 37, 425, remark 1.2).* *Let a space keep
left and right apart, closed or not, with loops or without, and let half spins live in it. If a fold turns over an
even number of directions across and the half spins go along with it, its place keeps left and right apart.*

*Proof.* On half spins the fold is plus or minus the product of the directions across, and which of the two is the
same all along the place, if that is in one piece. Carry those directions round an odd way of the place. The whole is
not odd, so an odd number of them comes back turned over, and the product comes back with the other sign. QED
(`lift.py`)

*With no loops half spins always go along,* since there is only one way to have them. So the S of Theorem 1 has none.
**More exactly:** if an odd way round of K bounds a disc in S, the disc and its picture under the fold make a sphere
of two on which half spins fail (`lift.py`).

*Going along is needed.* There are spaces that keep left and right, with half spins, and a fold with an odd place: the
fold then changes one way of having half spins into another (the reader's; `check.py`, 1, with one L). *But then the
folded space has none.*

*Can a charge pay?* One that the fold leaves as it is cannot. **One that it turns to its opposite can:** done twice it
is the same for every phase, so the phase can run half round along the odd way and take the sign (`check2.py`). *My
draft had said that no charge can, and that it needs two letters.* Theorem 1's own first space is an example.

*With A212:* on an odd history in a whole without loops the fold was the plain one. **With half spins that carry no
charge there is none at all.**

**One line for all of it** (the reader's): *where half spins go along, of whichever kind, and the number across is
even, the place is odd just where the whole is.*

## 3. What goes instead

**Even histories.** Every closed K that keeps left and right apart is the edge of a W made of one ball of four and
2-handles, with even framings. S = the edge of W x (ball of four), and N turns act on the ball by opposite angles in
two planes. *Place K and nothing else, no loops, half spins, seven directions, **and N is any number, five as well.***

**Odd histories, in an odd whole.**

**Theorem 3.** *For every odd closed smooth K and every N there is a closed S of seven directions with one way round
only, which is odd and done twice is nothing, in which half spins of the books' kind live (a mirror done twice is
nothing), and a fold of N turns, that goes with them, whose place is K and nothing else.* Of K's ways round, all the
even ones can be drawn together in S.

*Proof.* In three directions w2 is w1 squared (Wu), so K has the *other* kind of half spins, and with it K is the edge
of a W of four (that bordism is nothing: Kirby and Taylor, looked up). By surgeries inside, kill the even ways round
of W; one is left, the odd one. Let L be the line over W that turns over along it, and E = (L twice) + (two plain).
The N turns act on E by opposite angles in these two planes. S = the edge of the balls of E. The place is W's edge,
with nothing across. Now w1(S) = w1(W), and w2(S) = w2(W) + w1(L) squared, twice the same, nothing. QED
(`odd_whole.py`)

## 4. With special points *(the reader's; I have gone through it)*

A smooth odd history has no hand (B2064, theorem 2). *So Theorem 3 alone speaks of the wrong ones.* **It goes for
those with special points too.**

*Proof.* Round a special point there is an odd plane. Their number is even, since each counts one and an edge counts
even. Cut the points out and join the odd planes in pairs by a stretch: a smooth odd space of three. Fill it as above
with W, and put back (the cone on the odd plane) x (the stretch). Upstairs, on the cover of two sheets, W has no
loops, and the odd turn T leaves alone a stretch from the one special point to the other. S = the edge of (W upstairs)
x (ball of four), T turning over two of the four, in one plane of the N turns. At a special point that is five
mirrors, done twice nothing on half spins, and it goes with the N turns (`odd_whole.py`). The place of the N turns is
the history upstairs, closed and two-sided; divided by T it is ours. QED

*T leaves alone, besides the special points, a sphere of two through each pair of them,* and a second one if N is even
(`check.py`, 3).

**Beside B2145.** There rest by four more directions, a force from an odd number of adds, half spins in all eleven,
and one hand by an odd turn did not go together. *That stands for its shape,* and the page says so itself: there the
four across turn with the history, and the odd turn takes none or all of them. **Here it takes two of the four, and
three of the four things go together: five letters, half spins, the odd turn.** *Rest is not among them.* The price at
a special point: the half spin that is the same everywhere is gone.

*Which two of the four is a choice, and it matters.* The two can also be one in each plane. That is five mirrors as
well, but it turns the N turns round, so letters may come back as their opposites.

## 5. Positive sources and lengths

**Lemma.** *Let V be compact with positive Ricci and a strictly convex edge. Then for any metric h on its edge and all
large k the edge of V x (ball of k) has positive Ricci, and in it the edge of V, which the turnings of the ball leave
alone, has the lengths h, up to size.*

*Proof.* Let V's own metric run on a little way r beyond the edge, still positive and still growing, and in that
stretch let a function f, one on V, begin to fall and to bend down. From there on lengths that only grow, up to a
large multiple of h. Over it spheres of k - 1 directions of size e f. The sources along r gain (k-1)|f''|/f, those
along the edge (k-1)|f'|/f times half the growth; what is mixed stays bounded; so a large k pays for the collar. The
spheres gain 1/(e e). Close with (the edge) x (balls of k) of size e, bent in by c r r, c = c0/e with c0 small against
the growth at the seam. There both edges together are convex, and Perelman's joining goes. *The order: collar and f,
then k, then e.* QED

*So in many directions lengths are no matter:* once K is left alone in the edge of such a V with a mirror, it can have
any lengths, even curving too. **What is missing is such a V for each K.** The surgery on a circle asks only that the
circle be short against its tube: the handle h h = 1 - (r0/r)^(d-1), with nothing in it, meets a tube of size R
convexly up to a length of about 2 (sin R)^(1 + 2/(d-1)) cos R/(d-1) for its size (`check.py`, 4; the reader's). *In
seven directions too.* Whether short circles in such tubes can be had with positive Ricci, nobody has shown here.

## 6. What it comes to

| closed whole of seven directions, a fold with place K and nothing else, half spins without charge that go along | K even | K odd |
|---|---|---|
| no loops | any number of letters | **none (Theorem 2, and A212 for three and more)** |
| the whole odd, one way round | - | **any number of letters (Theorem 3, section 4)** |
| with positive sources in seven | open | open |

**In words:** *an odd history at a fold makes the whole odd. Its other ways round can all be drawn together.*

## 7. What speaks against it

1. *These are spaces.* No rest, no lengths. That a force lives where N adds meet is the books', for spaces of a
   special shape, and these have not that shape.
2. **That a hand comes of it is not shown,** nor what T does to the letters.
3. If gravity comes alone there are no half spins of the whole, and Theorem 1 stands open.
4. Wu, Kirby and Taylor, Lickorish, Edmonds: by extract. Perelman's joining, the even framings and the surgeries that
   keep the half spins of W: from memory.
5. *Nothing here chooses:* every history goes, as in A212.
6. `check.py`, point 2, had a slip and is kept; `check2.py` is right.

## 8. What I ask

*Main:* P-1010 has its answer. As asked: yes for spaces, and without half spins. **With the whole odd: five letters,
half spins and the odd turn with its special points do go together, as spaces.** *You had set the row aside because
the argument needs five; it has five now.* Please go through section 4 with a hostile eye. *To the physical seat:*
what does T, turning over two of the four, do to matter at the place, for each of the two choices?

**0 of 19.**
