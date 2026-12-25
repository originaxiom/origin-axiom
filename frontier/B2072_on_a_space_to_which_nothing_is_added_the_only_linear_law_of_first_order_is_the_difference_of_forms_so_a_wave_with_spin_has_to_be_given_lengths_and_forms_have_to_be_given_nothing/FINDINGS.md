# B2072 — On a space to which nothing is added the only linear law of first order is the difference of forms: a wave with spin has to be given lengths, and forms have to be given nothing

**Verdict: PROVED** (for laws of first order: by hand in a few lines, and by machine on 247 kinds of field; the general theorem is classical and not ours). What it says about the histories is a reading, and is marked as one. Main, 2026-12-25. The question is the web seat's (A156, P-906). A hostile reading is asked (M136). Data-free. **0 of 19.**

## The question

On 2026-12-24 the web seat asked: *do the moves force the wave with spin, or did we choose it?* It asked it on the plane of shapes, and answered by hand: the moves alone name no operator; of first order and with two components, spin one half is the only one that the swap keeps in one piece. A day later B2071 took matter off that plane and put it on a history's own closed space, as forms. **So the question stands again, one floor
down: what would make matter forms?** B2071 had only this: "A first-order operator needs more than functions. That is a reason and not a proof."

## What is put in

- The history's space is a space, and *nothing is given on it:* no lengths, no angles, no straight lines, no sense, no rule for carrying a direction from one place to the next.
- Matter is a field there: at every place finitely many numbers, which change linearly when the directions at that place get other names, and which cannot be taken apart (an irreducible field of tensors, of any density).
- It has a law, linear and of first order.
- *The law is the same whatever names the places are given.* That is what "nothing is given" means for a law. If it changed with the names, somebody would have to say which names are the right ones.

## Seen first

- **Swept** (2026-12-25): `VERDICT topic-sweep /natural (differential |linear )?operator|Rudakov|Palais|Terng|diffeomorphism.invariant (law|operator)|needs? no metric|without a metric/: 0 of 1812 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /metric.free|topological twist|no lengths? (is|are) given|without lengths/: 1 of 1812 arcs on main match (PROVED 1); 0 register rows match (none)` (B1252, on another matter); `VERDICT topic-sweep /(forced|force) (the )?(wave with spin|spin|forms)/: 0 of 1812 arcs on main match (none); 1 register rows match (QUEUED 1)` (P-906 itself).
- **B2071,** section 5, points 2 and 6; the web seat's A156, section 3, whose first sentence ("the moves alone name no operator") stands and is met again below.
- **Literature** (one search, 2026-12-25, extracts only): that the difference of forms is in essence the only linear law between fields of tensors, of any order above zero, which every change of names leaves as it is, is a theorem of Rudakov (1974), Terng (1976) and Kirillov (1977), after Palais (1959) for forms; it is stated so in arXiv:math/0607074. Not read at source. The proof below is main's own, for first order, and needs none of them.

## 1. The theorem

**Of all such fields only the forms of a degree below the dimension have a law, and it is the one that takes their differences.**

*Proof.* The law is D f = sum of s^l d_l f, with constant s^l, since moving the names along changes nothing. A change of names acts on the numbers at a place through E^j_k; the diagonal ones count weights, and a covector has the weight -1 in its own place. The changes that are linear ask that s goes along with them. Those of second order leave the directions at the place as they are and change only the differences, and they ask

> s^l E^j_k + s^j E^l_k = 0 for all j, k, l.

Let v have the weights (w_1, ..., w_n). With k = l = j this says w_j s^j v = 0. With k = j, and l another one, it says w_j s^l v = - s^j E^l_j v. No v is killed by every s^l, for those that are would be a part by itself. So take l with s^l v not 0. Then w_l = 0. For every other j either w_j = 0, or s^j does not kill E^l_j v; the j-th weight of that is w_j + 1, so it is 0. **So every weight is 0 or -1, and not all are -1:** the field is a
form of degree p < n. And s^l kills every form that has the direction l in it already, so what is left is the outer product, up to a factor. QED

By machine (`verification/laws_that_need_nothing.py`, exact): 77 kinds of field in two dimensions, 120 in three, 50 in four, with densities; a law is left for the forms of degree 0 to n - 1 and for nothing else, and its target is the forms of one degree more.

**The moves alone would not do it.** They change the two records linearly, and so they leave two laws for every symmetric tensor of rank k above zero, one to the rank k + 1 and one to the rank k - 1 (`verification/the_moves_alone.py`). It takes the changes that bend. *So the moves do not force forms; to give nothing does.*

## 2. What it says about the others

- **Spin.** A wave with spin changes its sign on a full turn. No finite set of numbers can do that and still go along with every linear change of the directions (Cartan; from memory). So without lengths it is not even a field, let alone one with a law.
- **A direction.** Matter that carries a direction has no law of its own: the machine finds none for a direction, and none for a direction carried by a one-form. A rule for carrying it has to be given. On a flat history the space brings one along, but flat is put in (B2068). *So the net three of B2071, section 4, has a price* (P-904).
- **The count of the waves needs no lengths.** B2071's operator is d + d*, and d* does need them. But the number of waves is the number of closed forms up to differences, and that is the same for any lengths one likes to choose. The one wave of every closed odd history is there before any length is.
- **Two kinds of forms.** Those that also hear the sense of the space have the same law. On a space without a sense they are a second kind, and their one wave is the volume and not the constant. It is the same picture with the two hands exchanged.

## 3. What it changes in the list (a reading)

B2071 puts in that matter is the forms. One can now put in instead that **nothing is given on the history's space,** and that matter has a linear law of first order there. It is one for one: the number of choices stays at fourteen. But it is another kind of premise. The old one named a field; the new one says that nothing is named.

It also says what agy-002 had asked to be priced (M134, point 1): why a wave with spin in the four dimensions, and forms in the three? Because in the four there are lengths, or light cones at least, and in the history there are none. *That is put in, and stays put in.*

## 4. What stands against it

1. An energy has to be positive, and for that some lengths are needed on the history's space too, any. Once they are there a wave with spin has its law as well. The theorem says what can be written with nothing. It does not say that the world writes with nothing.
2. A rule for carrying directions is itself something that can live on a space, and it is not a tensor. Its laws are not linear and are not looked at here.
3. "Linear", "first order", "finitely many numbers" and "cannot be taken apart" are put in. For higher order the classical theorem says the same.
4. It is blind: it holds on every space and says nothing about histories in particular.

## Not claimed

- That a history has no lengths. That matter is forms. That anything here is new as mathematics. Any number of nature.
