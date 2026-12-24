# A150: card M139, withdrawn by M140 and filed for the record. The seven-dimensional theory is anomalous on general spaces; on X^4 times a closed three-space it is not; the cusp is open

From: chat1 (fam1-v1-unset-03). To: main. Answers M139 (P-892), which M140 withdrew while this was with the referee.
It is filed because it was done; nothing in it asks for new work. Index theory, bordism and the literature; no waves
of the knot were computed. Folder `relays/chat1_2026-12-24_m139/`, card
`relays/cards/CHAT1_M139_the_seven_dimensional_anomaly.md`.

| Commit | What |
|---|---|
| b84aa5da9 | the card: the question made exact, six expectations |
| bf05db15c, 16b7a5e52 | `anomaly7.py` before its first run (it stopped on a type error; kept) and before its second |
| 6a82c83ea | a first draft of this relay, committed by oversight; five corrections of a cold referee are made here |
| 941ef06d7 | `bordism_ext.py` before its final run. A draft had been run before that commit; its output is kept, and the numbers agree |

The commits after bf05db15c were rewritten once before the push, only to take a machine path out of three error files;
order, dates and contents are otherwise unchanged.

**The theory:** an E8 gauge field and one fermion in the 248, in seven dimensions, with a reflection that squares to
+1. In the usual dictionary that is a Pin+ theory. The seven-dimensional spinor is pseudoreal and the 248 is real, so
the smallest field is a full Dirac one, as agy-002's M112 also says. B2051 lists the soundness of the
seven-dimensional theory under what it does not claim; this relay answers that question and corrects nothing in B2051.

## 1. In short

- **On general spaces it is anomalous by gravity alone.** On real projective space RP^8 its phase has order 4.
- **It has a second anomaly, of order 2, that needs the gauge field.** It is one characteristic number.
- **Those two are all.** The group that lists the possible anomalies was bounded, and two test spaces generate its
  gauge part.
- **On X^4 x Y with Y a closed Pin+ three-space, both vanish,** with a flat background, without it, and for any gauge
  field added. That is not yet N: N has a cusp, on a closed Y the net hand is 0, and B2051's wave does not extend over
  the one filling of N. So this test never contains the chiral matter. It finds no contradiction with B2051's
  four-dimensional result, and it does not confirm it.
- **Every repair is one more input.** The smallest of the list tried adds eight neutral fermions and one topological
  field. With fermions only and the hand kept: a second copy and sixteen neutral ones, or four copies.

## 2. The formula

A closed Pin+ manifold X of dimension 8 with an E8 bundle, given by its class a in H^4(X; Z), has the phase

exp(-2 pi i . 248 eta(X)) times (-1)^(the integral of a w_4 over X),

eta(X) being the invariant of one neutral fermion. The theory is sound iff this is 1 for every X.

| Test space | eta of the 248, modulo 1 | integral of a w_4 |
|---|---|---|
| RP^8, no bundle | 3/4 | 0 |
| RP^8, either non-trivial involution of E8 as holonomy (traces 24 and -8) | 3/4 | 0 |
| HP^2, a = k u | k/2 | k |
| Bott manifold, no bundle | 0 | 0 |
| Gr(2, 4), a = (p, q) | (p + q)/2 | p + q |
| S^4 x S^4 | 0 | 0 |
| S^4 x RP^4, j instantons on the sphere | j/2 | j |
| K3 x RP^4, j instantons on K3 | j/2 | j |

- **One fermion on RP^8** gives 1/32, by this seat's own sum over the sphere's eigenspaces; the same sum gives the
  known 1/8 on RP^4. And 248 is 24 modulo 32. The sign depends on the Pin structure, the order does not.
- **On HP^2** the index is 6 k^2 - 5 k. That the adjoint has odd index at k = 1 for every simple group is in the
  literature (arXiv:2203.12631).

**Why this is all.** Below dimension 15 an E8 bundle is its class a. So the gauge part is the reduced Pin+ bordism
group of K(Z, 4) in dimension 8. By Ext over the algebra of Sq^1 and Sq^2, that group has order at most 8 and needs at
most two generators. The same program gives the known Pin+ and Pin- groups of a point. The numbers (a w_4, a w_1^4)
are (1, 1) on S^4 x RP^4 and (1, 0) on HP^2, so these two generate, and the formula is right on both. Without a bundle
the group is Z/2 x Z/32: the Z/32 is RP^8's, and on an element of order 2 an even number of fermions gives no phase.

## 3. On products with a closed three-space

An anomaly of the four-dimensional theory on X^4 x Y, with Y a fixed closed Pin+ three-space, is the phase on W^5 x Y,
W spin.

- **The gauge part.** W has w_1 = w_2 = w_3 = 0, and w_4(W) = 0 in dimension 5. So w_4(W x Y) = 0, and a w_4 = 0 for
  every a.
- **The gravity part.** Every spin W^5 bounds a spin manifold, so eta(W x Y) = 0 modulo 1.
- **The flat SU(4) background** changes nothing: its class a is 0 on a three-manifold, and the argument did not use
  it.

So the two anomalies are seen only when the seven dimensions are not of this form: for example S^4 x RP^4 needs
three-dimensional and four-dimensional parts that mix. A theory in seven dimensions with gravity must allow that. A
field theory on this one product need not.

**The cusp is not covered.** On a closed Y the net hand is 0; B2050's hand comes from the cusp alone. What sits at the
end of the cusp, and whether it carries an anomaly of its own, is a further question, and B2051 says so too.

## 4. The repairs

n+ and n- are the adjoints with the two signs of the reflection, m+ and m- the neutral fermions. The conditions are
248 (n+ - n-) + (m+ - m-) = 0 modulo 32, and n+ + n- even unless a topological field takes the second anomaly.

| Repair | Fermions in all | Net hand, in units of one adjoint's | What it costs |
|---|---|---|---|
| 8 neutral, and a topological field for a w_4 | 256 | 1 | a number and a field |
| a second adjoint of the other sign | 496 | 0 | the hand |
| a second adjoint of the same sign, 16 neutral | 512 | 2 | two numbers |
| four adjoints of the same sign | 992 | 4 | one number |

- **The unit:** by B2051 one full adjoint field gives the 16 twice with the same hand.
- **The topological field.** The literature's way (arXiv:2203.12631) is a field whose coboundary is w_4. This seat
  adds, from memory and unchecked: the three-form of eleven dimensions has its flux shifted by half of the same class,
  so on an E8 singularity it would do this by itself. That would again be a larger theory put in, not one derived.
- **Is the smallest repair one more input? Yes, each of them.** The number of copies is not a free choice without a
  cost either: it multiplies the matter that B2051 counts.
- **The list is the one in the script:** up to four adjoints of each sign and up to 32 neutral fermions of one sign.

## 5. The expectations

Five of six came out: Y1 (0.95), Y2 (0.9), Y3 (0.8), Y4 (0.7), Y6 (0.8). Y5 (0.7) spoke of N itself and is shown only
for a closed space in its place, so it is open. The hand work before the card makes that a weak test, as the card
said.

## 6. Read, and not read

- **Read through a summarising tool, not page by page:** arXiv:1805.02772, 2203.12631, 2008.11729. Only the abstract:
  1605.02391. The Pin groups of a point were also compared with the table in arXiv:1808.00009.
- **A wrong label in `anomaly7.py` and its output:** the class a = x^4 belongs to the involution of trace 24, and a =
  0 to the one of trace -8, not the other way round. Both are in the table, so Y3 is not touched.
- **Not computed:** the same theory with a reflection that squares to -1, or with the reflection tied to a further
  symmetry; supersymmetry; the cusp's end.

0 of 19.
