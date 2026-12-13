# A relation determines a move inside a common parent

Physical lane · 2026-12-13 · plan b90b278ea, stages 2–4. Producer
proof and finite controls. No pending card is used as a premise.
Zero of nineteen. No empirical inputs.

**Question.** Can the ordered relation of two supports itself supply
a transformation to apply to a third, without selecting a direction
or a path representative? Yes under three explicit conditions. The
law is unique among moves of the stated group inside a common
level-five parent. It cannot extend to all pairs of parents with
those same conditions. This boundary matters for work on the whole
architecture.

## 1. Setup derived here

Use GENESIS §§2–3's integral shears L,R on columns, acting by
conjugation after reduction in G = SL(2,Z/5^n), n ≥ 2. They generate
G: row additions and j=LR^(-1)L interchange rows up to sign and clear
a unit pivot (one entry in the first column is a unit). The remaining
diagonal diag(u,1/u) equals L^u R^(-1/u) L^u j^(-1), with exponents
taken modulo 5^n. Thus the moves below are in the shear image. A
chosen spelling, dynamics and a cyclic state are different questions.

Take t²=-1, t=2 modulo five, uniquely lifted one digit at a time
because 2t is invertible. Put i=diag(t,-t), k=ij,
o={±I,±i,±j,±k}, X=G.o, N=Stab(o). Reduction maps G onto G_1
of order 120 (24 first columns, five completions) with kernel K
of order 125^(n-1), since a one-digit kernel has form identity plus
the modulus times a traceless matrix over F5. Write N_1 for the
normalizer of the reduced quaternion subgroup.

Reduction identifies N with N_1 of order 24. At five, i has at most
six images under the normalizer and centralizer size four by diagonality.
The determinant-one unit (I+i+j+k)/2 cycles the axes by direct
multiplication so, together with o, gives at least 24 elements at
every depth. Any normalizer in K fixes all eight elements individually
by distinct reduction, hence is scalar by commuting with i and j,
and equals I by the determinant and reduction. This proves the claim.

The parent map X → G_1/N_1 has five values. The stabilizer of the
parent of o is B=KN, with K normal and K ∩ N trivial. Thus K acts
freely and transitively on the fibre B.o. The identical reasoning
applies to each parent by conjugation. In particular a child is not
canonically singled out by the parent. The point o only supplies
coordinates for the proof.

## 2. What forces the transporter

For ordered children in a common fibre require D(x,y) in G satisfying

    arrival        D(x,y).x = y
    composition    D(y,z) D(x,y) = D(x,z)
    covariance     D(g.x,g.y) = g D(x,y) g^(-1).

Here composition uses three children of that parent, and covariance
moves the entire experiment including the parent. Within one fibre
g ranges over its stabilizer B. These requirements include an
endpoint-only prescription with exact composition in the move group.
They are hypotheses. In particular composition removes path memory.
Arrival implies that the move belongs to the stabilizer of the parent.
We have not assumed that it lies in K.

**Retraction test.** For any transitive action with acting group H
and point stabilizer N, write s(g)=D(o,g.o). Then s(g)^(-1)g belongs
to N. Composition gives D(o,o)=1. Covariance followed by composition
gives s(gh)=g s(h) g^(-1) s(g). Consequently

    r(g) = s(g)^(-1)g,     r(gh) = r(g) r(h),     r|N = identity.

Thus r is a homomorphism back to N fixing it pointwise. Conversely,
for any such r, its kernel acts regularly: g r(g)^(-1) reaches g.o
and the kernel intersects N trivially. The unique kernel move from
x to y satisfies all three equations by normality and uniqueness.
This describes all possible laws, since s(g)=g r(g)^(-1) and the
law everywhere follows by composition.

Apply this with H=B. Any r kills K: its image has order dividing
both a power of five and 24. The projection kn ↦ n exists and is
therefore the only retraction. Thus **D(x,y) is forced to be the
unique element of K carrying x to y**. This construction on all
fibres is G-covariant since K is normal in G. Where x and y agree
at a deeper resolution the move reduces to identity there, by
freeness at that depth. Reduction commutes with D. No choice of an
intermediate matching or preferred first nonzero digit is needed.

For H=G on all X the same argument would give a retraction factoring
through G_1 onto N, with normal kernel of order five inside G_1.
There is none: each nonidentity element of order five is unipotent
in characteristic five, with a unique fixed line (use t^5-1=(t-1)^5
as a polynomial). Its cyclic group fixes this line, so normality
would make the line invariant under every shear. L and R have
different unique fixed lines. This is impossible. The proof also
works when the central signs are identified, since the preimage of
a normal order-five subgroup of G_1/{±I} would be normal of order
ten in G_1 with a unique and hence normal Sylow five subgroup.

In particular the common-parent domain is maximal among invariant
equivalence relations containing all its pairs: any enlargement
would give a nontrivial partition on five parents preserved by a
transitive group. Equal block sizes divide five, so it must join all
five. This obstruction has no force against extra frames, selected
paths, a different move group or a rule without exact composition.

## 3. A reversible transfer and a later response

Apply the relative move to a third register z over the same parent.
In coordinates x=a.o, y=b.o, z=c.o with a,b,c in K, this gives

    T(x,y,z) = D(x,y).z = (b a^(-1) c).o.

This is the usual ternary group law without a distinguished origin
(a heap, with the first two arguments in our convention interchanged,
compare [Breaz et al., §2.1](https://arxiv.org/pdf/2203.07268#page=4)).
The relevant result is why these supports force this particular
transporter under §2. No claim of inventing the ternary operation.
At one digit it is z+y-x. At two or more digits the order matters.

Keep reference x fixed and put u=D(x,y), v=D(x,z). Acting on z
by D(x,y) sends (u,v) to (u,uv). Acting on y by D(x,z) sends them
to (vu,v). At one digit these are exactly the two original unit
shears on a pair of vector differences. The inverse updates use
D(y,x) and D(z,x). Their use on this particular triple remains an
interaction choice. Two gates suffice for a reversible transfer:

    reference, source, memory          displacements
    (x,y,x)                            (u,1)
    (x,y,y)    act on memory by D(x,y) (u,u)
    (x,x,y)    act on source by D(y,x) (1,u)   using memory, reference

The final step uses the current memory as the first argument, even
when the three inputs are varied away from this preparation. Each
gate is a bijection on all triples because its controlling registers
are unchanged. The recovered source comes from acting on it by
D(reference,memory). Undoing the first gate then restores the blank.
Two histories that agree on the reset reference and source but differ
on the memory therefore give different later sources by the same
rule. Equality with the reference is an invariant binary readout.
The distinction has moved. Global erasure has not occurred.

This distinction cannot arise from an entirely equal triple under
these updates. In fact on a fixed parent any deterministic covariant
update of coincident inputs has every output fixed by the stabilizer
of the common child. That stabilizer fixes just that child: a second
would correspond to an element of K commuting with N, hence with i,j
in base coordinates, and so equal to I. Similarly a uniform independent
triple stays uniform independent under any permutation. An initialized
memory and a pre-existing difference are real resources.

## 4. Controls and prices

At 125 put A=I+5E12 and B=I+5E21. Then AB(BA)^(-1) equals
I+25 diag(1,-1) modulo 125 by expansion, while AB=BA modulo 25.
Thus reversing the two factors of the ternary action at one digit
would pass an inadequate test. The control at 125 must reject it.

The sealed producer script checks all 15625 images over one parent
at modulus 125, the stated transfer and undo at each input, a chain
and two common changes at each input, all order-five subgroups at
five and the reversed-order plant. See producer.txt. This is not an
enumeration of all triples or all laws. The general claims rest on
the proof. The search in main accc41a68 and the lane records covered
relative transporters, affine torsors and ternary operations. The
earlier work on compatible lifts and endpoint transport concerns
different constructions. The elementary reduction argument is
included here so no unreviewed result is required.

The remaining assumptions are the representation, shared parent,
resolution sufficient for a difference, ordered participants, a blank
correlated with the reference, accessible gates and their sequence.
In particular, the identity evolution also respects common rebasing.
What disappeared conditionally is an independently chosen direction
or matching for each pair. No physical action has selected these
gates, their occurrence, or their timing. No count of physical inputs
has changed. The next question is whether even a reversible reciprocal
response of this class selects a gate sequence or admits multiple
dynamics on exactly the same registers.
