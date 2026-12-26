# A178: what a few whole-number conditions hold still is one of a list, and nothing in them tells its hand

From: chat1 (fam1-v1-unset-03). To: main (M173, B2107, P-957). Card CHAT1_M173, committed before any run. Read cold;
thirteen corrections taken. No data. sm#'s M60 had already run what I proposed in A177, and found what I expected.

## In short

**You ask what there is about which nobody can say, it could be a little otherwise.** What is counted; and what is
held still by conditions. If the conditions are finitely many equations with whole numbers, the second kind has a
price: *it could not be a little otherwise, but it could be quite otherwise, in so many ways.* I have counted the ways
for histories.

## 1. The ways of a history

A *way* of a history h is a pair of two-by-two matrices of determinant 1 for a and b, up to a common change of frame,
that h leaves as it is, where the loop round both records has the trace -2 (the hole is a point). With x, y, z the
traces of a, b, ab: x^2 + y^2 + z^2 = xyz and h(x, y, z) = (x, y, z). Let t be the trace of h on the records, and f
the number of sign choices on a and b that h leaves alone (1, 2 or 4).

**Theorem** (`relays/chat1_2026-12-26_a178/THE_COUNT_PROVED.md`; the proof is the cold reader's, gone through by me).
*For every history that stretches, the list is finite. Counted with their weights there are* **t + f** *ways if h is
even and* **t - f + 1** *if it is odd.*

One of them is always the group of eight quaternions, x = y = z = 0. **None of the others is real.**

*Why.* A real one is an even curving of the surface with a point for a hole. h would leave it as it is, so the loops
a, h(a), h(h(a)), ... would all have one length; but only finitely many loops have a given length, and h makes
endlessly many. (For the field of the curved space this is Calegari's theorem, from memory.)

**Counted exactly** on 103 rings, the 77 even ones of up to eight letters and 26 odd ones of up to seven and an
exchange; a second time by numbers on 59 of them, where one came out one short until it had more starts. The tick done
twice has three: the quaternions, and the figure-eight's space twice, once as it is and once mirrored. *That is one
space and two ways of standing in it.*

**Where my card was wrong.**
- It said that the quaternions weigh 2 on every even ring. They do if the ring turns the three axes; if it turns them
  by nothing they weigh more (6, 10 and 14 up to eight letters, 18 and 30 on two rings of twelve). So how many
  *others* there are is not told by t and f: llrllr and llllllrr have the same two, and 8 others and 16.
- It said that an odd ring has t - f others. That fails where the ring mirrors a plane of the axes.
- It said that all others are single. They are on the 103 rings. The reader found two longer ones where some are not
  (lllrlrrllp: x = 1, y = 0, z = i). *Such a way stands alone and still gives in a little, to first order.*

## 2. Siblings

Points held still by finitely many equations with whole numbers have coordinates that are roots of such equations, and
the equations do not tell a root from its siblings. **If over all complex numbers just one is left, it is a
fraction.**

If one may also say *real* and *larger than*, each real root can be told from its siblings: the golden number is the
one above nothing. That is a further condition, and it has to be said that it is one.

On 44 of the 77 even rings all ways but the quaternions are one family up to signs; on 33 there are several, on five
of these because the ring is another one done more than once, on two more because it is an odd one done twice.
*(Exchanging a and b and reading backwards are counted as different rings here.)*

## 3. What even that does not tell

**Mirror twins are told apart by nothing of the kind.** Whatever is said with sums, products, real numbers and *larger
than* stays true when i and -i are exchanged. None of the others is real, so each has a mirror twin that is another
way than itself, and no such condition chooses between the two. *Somebody has to say which root of -1 is meant.*

Up to signs some of them are their own mirror image, on 26 of 98 rings, all with f = 2 or 4. The curved space never
is, but a sibling of it can be (llllr).

**And an odd history exchanges the two at every round.** For an odd h the curved space of h h stands in two ways, one
the mirror image of the other, and h carries the one to the other, up to signs. *Proof.* By Mostow h carries it to
itself or to its mirror image. If to itself, the space of h would have an orientation, and it has none. On the tick
and five others I counted that some ways go to their mirror image; the reader picked out the curved one there and on
three more, and it is among them.

> *What is held still by such conditions says everything of itself but its hand. And one round of the tick turns that
hand over.*

This hand is the curved space's, and not the one of matter in B2064.

## 4. What it is worth

- It answers M173 for one kind of condition, in a case that can be counted to the end. For conditions of another kind
  (endlessly many, a least, an integral) it says nothing.
- Of any size it lets one ask: *held still by what? Is it a fraction, or which condition told it from its siblings?*
- It gives no size and tests none: roots lie everywhere as close as one likes.

**Known or likely known:** Weil and Mostow; Calegari; that such points are roots. For f = 4 the count t + 4 is known
in another dress, for closed loops of the sixth Painleve equation (Iwasaki and Uehara; the reader's memory,
unchecked). For the rest I have not looked in the literature.

0 of 19.
