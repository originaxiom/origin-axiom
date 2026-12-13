# Can a relative change survive restoration of the source?

Physical producer, 2026-12-13. A finite mathematical control for
P-887's response and input questions, under plan b90b278ea. The
classification and protocol below are independent of outstanding
cards. No empirical comparison or physical parameter reduction.

## 1. Statement and hypotheses

Take five positions X. A receiver frame is a list of the five labels
without repetition, its first entry the position y and the rest an
ordering of the other four. There are 24 frames over y. Relabel the
positions by the even permutations G=A5 on the left. Frame convention
changes K=S4 act on the last four slots on the right. The actions
commute. A source also has a frame, but the interaction sees only its
position x. It leaves that entire source intact.

Classify all deterministic, reversible responses F_x on the receiver
that obey

    F_(g x)(g f k) = g F_x(f) k,    g in G, k in K.

The number of receivers, the restricted source access, reversibility,
and this symmetry requirement are hypotheses. The receiver position
is allowed to change. It will follow that it does not.

| Receiver and relabeling | Complete set of responses |
|---|---|
| A position only, A5 | Identity |
| A frame, A5 | Identity, T and T inverse |
| A frame, enlarged to S5 | Identity |

The two active responses have period three. They achieve the **same
binary registration** in the protocol below. Thus an active response,
if demanded, has a forced readout in this class. Identity obeys all
stated symmetries. No result here requires an interaction to occur.

## 2. Why this finite model is relevant

The two unit shears of GENESIS generate SL(2,F5) by row reduction.
In particular L^t R^(-1/t) L^t gives the antidiagonal matrix with
entries t and -1/t for every nonzero t. Products of these and their
inverses give the determinant-one diagonal matrices. Work in that
finite quotient. This choice does not exclude other rungs.

Here is a direct construction of the five positions and their frames.
The group has 24 times 5 elements, by choice of columns. Square roots
of -I are all conjugate to diag(2,3) by a determinant-one eigenbasis.
Their centralizer has size four. In such a basis four antidiagonal
matrices of determinant one anticommute with the root, and each of
these squares to -I. Together the commuting and anticommuting matrices
form a quaternion group of order eight. It is the unique such group
containing the given root, since every member must commute or
anticommute with it. Thus the thirty roots partition into five sets
of six. These five subgroups are the positions. Ordered anticommuting
pairs form the 24 frames in each.

For clarity, the conjugation image on five labels is precisely A5.
It is transitive. A nonidentity fifth-order shear cannot lie in a
stabilizer of order 24, hence induces a five-cycle. The shears give
only even permutations. Each quaternion subgroup modulo the centre
acts freely on the other four labels. Indeed it is the unique Sylow
2-subgroup of its own normalizer, so a root normalizing any support
must lie in that support. These are three double transpositions per
fixed label, hence all fifteen double transpositions. They generate
A5 since (ab)(de) times (bc)(de) gives (abc). The kernel is the centre
by the orders. In particular no support is privileged.

For the frame identification, take an abstract quaternion group with
ordered generators i,j. Its 24 automorphisms are the determinant-one
signed permutations of its three imaginary axes. They permute faithfully
the four unoriented body diagonals of a cube. An ordered pair at y
is an isomorphism from this group to the quaternion subgroup at y.
The y stabilizer in G is A4 and acts faithfully by automorphisms there
(the only matrices commuting with both generators are scalar). It acts
on the four body diagonals as A4, hence transitively. The four other
positions and the four diagonals are isomorphic A4-sets: each has a
point stabilizer of order three, all such stabilizers are conjugate.
The identification is unique since the centralizer of A4 on four
letters is trivial. Transport it to every support. This gives the list
model above. The two Nielsen substitutions (A,B) -> (A,AB),(AB,B)
on each pair generate the full right convention group: their induced
transpositions generate S3 on the axes and their squares flip the two
individual signs. No selected imaginary direction is needed.

If source substitutions and level-five target conjugations are carried
by a common letter, its fourth power acts only on the target and its
fifth power only by substitution on the frames. So the two covariance
tests can also be made with those letters. Assigning them to separate
participants in the writing protocol below is an additional operation.

## 3. Exhaustion, including the inactive law

For fixed x a reversible map commuting with K descends to a permutation
of the five K-orbits (receiver positions). This permutation must commute
with the A4 fixing x. It fixes x since x is the unique common fixed
label. On the remaining four the centralizer is trivial: the stabilizer
of any one of the four fixes just that one there. This proves the
bare case and forces every framed response to preserve y.

Over each y, a map commuting with all slot permutations is a permutation
of the four labels other than y applied on the left. To see this, fix
one list, compare it with its image and apply all right permutations.
This left permutation must commute with the stabilizer of (x,y).

* If x=y this subgroup is A4, giving identity.
* If x differs from y it is the cyclic group rotating the other three
  positions. Its centralizer among permutations fixing y is exactly
  itself. A commuting permutation must fix x and can only rotate the
  three others.

There is one orbit of ordered distinct pairs. A choice for one pair
extends uniquely by conjugation to all pairs, since it commutes with
the pair stabilizer. Thus there are exactly three global laws. Under
the enlarged symmetry the off-diagonal stabilizer is S3 and its
centralizer fixing y is trivial. An odd relabeling interchanges the
two active laws. This is a test of the symmetry premise, not a claim
that odd relabelings are legal or illegal in the full theory.

## 4. Write, restore, test a later operation

Start from an aligned pair (f,f) at y. This preparation includes a
second record and a shared initial orientation. Choose any five-cycle
W and a power t from 0 through 4. Move only the source to W^t f at x.
Apply one fixed active law to the receiver using x. Undo W^t on the
source. The final state is (f,F_x(f)). No input is irreversibly erased.
The inverse motion uses the known preparation and its schedule. We have
not built a controller that resets an unknown source unaided.

At x=y nothing is written. Otherwise the relative permutation on the
four labels other than y is a three-cycle with unique fixed label x.
Consequently, with initial frame known, all five inputs have distinct
outputs. With only simultaneous even relabeling and common slot changes
allowed, the reachable final pairs for **one fixed active law** have
two orbits. The initial data (f,x) have just those two orbits by
transitivity and the stabilizer of f under the combined action.
The protocol is equivariant as a function of (f,x) and injective since
x can be recovered from the pair. For the two different active laws
the two inverse three-cycle classes need not be equivalent under A4.
The same binary test below works for either law.

Use the product operation in B2000 on the restored frame (A,B) and
receiver (C,D). Write (U,V)=(AC,BD). For no departure both entries
are -I. After a departure the relative three-cycle permutes the three
imaginary axes cyclically, independent of signs. Thus U and V are
different noncentral axes. Their commutator is -I. It follows that

| After restoration | Trace of [U,V] | Does the later shear L² return the exact product pair? |
|---|---:|---|
| No departure | +2 | Yes |
| Any nonzero departure | -2 | No |

Indeed L² sends (U,V) to (U,U²V), and U² is I or -I respectively.
This exact return test requires a marked pair. Reading only a single
unbased character could miss the sign change. The central commutator
itself distinguishes the cases, even under common changes of frame.
Using this product as a physical interrogation would need a coupling
that implements it. No external apparatus has been derived.

At fixed x the inverse active law undoes the first and three identical
writes restore the receiver. A common motion of both initial frames,
followed by the write and the common inverse, never leaves alignment.
The negative control fails precisely there. If each final frame can
instead be relabeled independently the contrast is also lost. These
distinctions implement the simultaneous-frame test of the plan. See
[Bartlett, Rudolph and Spekkens, §II.C, especially (2.18)](https://arxiv.org/pdf/quant-ph/0610030#page=7)
for the invariant-operation criterion in a quantum reference-frame
setting. The finite proof here is classical.

## 5. Which numbers are fixed?

For each x a nontrivial response fixes the 24 frames above x and
permutes the other 96 in 32 three-cycles. Its permutation matrix on
the complex vector space of all receiver labels therefore has spectrum

    1 (56), exp(2 pi i/3) (32), exp(-2 pi i/3) (32).

These are eigenvalues of an update. They are neither family counts nor
energy levels. The two-orbit contrast has two distinguishable symbols.
Calling it one bit of capacity requires perfect discrimination, and
assigning an entropy requires a preparation distribution.

Taking every allowed response into account does not dictate how to
combine them. For example, even with inverse symmetry and every law
receiving positive probability, the family

    P_p = (1-p) I + p (T + T^(-1))/2,     0 < p < 1

is admissible as a supplied probabilistic mixture. It has eigenvalues
1 and 1-3p/2. For a departure from alignment the chance of a mark
after one such draw is p. At p=2/3 equal weights give a projection.
This is a counterexample to inferring a probability from mere inclusion.
These mixtures are not additional deterministic reversible permutations.

Alternatively, if the permutation is interpreted as a quantum step
exp(-i H dt / hbar), relative phases constrain energy differences only
modulo 2 pi hbar/dt. Relative to the unit phase the two offsets are
±2 pi hbar/(3 dt) modulo that spacing. A time step, branch choices,
quantum interpretation and energy origin have not been supplied by
the symmetry. Even a positive Hamiltonian could be rescaled together
with inverse time. No measured parameter is calculated.

## 6. Scope and evidence

Read with main accc41a68, GENESIS §§1–3, the ladder qualification in
docs/THE_WEAVE.md, B1600 and B2000. The November 18 rate-cone note
in reports/physical_bridge_2026_09_05/foundational_primitive_audit_2026_11_18/
already prices a stochastic clock in a different six-state space.
The current check uses abstract permutations rather than any earlier
producer. Expectations and source were sealed at d95503e69, outputs at
f77142687. Two laws times 120 frames times 24 five-cycles times five
powers gives 28,800 marked trials, including repeat preparations.
The finite checker exhausts the stabilizer centralizers and tests both
laws, all reference changes and the reset comparison. The proof
identifying the concrete group and the interpretation of phases need
separate review.

The meaningful restriction is conditional. A non-disturbing active
write of this type requires retaining frame information. The binding
of two records, the aligned preparation, relative motion, occurrence
and direction of the interaction, reset schedule and physical readout
remain to be earned or eliminated. An observer, subjective experience,
a matter action and gravitational dynamics do not follow here.
