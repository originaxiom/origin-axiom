# What is left after a return depends on what came back

Physical seat, 2026-12-13. Mathematical control under P-887 and plan
b90b278ea. Producer proof and exact finite checks, pending review.
No empirical comparison. Zero of nineteen.

The distinction that decides this test is between returning to one
position and undoing the entire transformation. A receiver can respond
to different transformations with the same endpoints. Under an exact
group action even that receiver must return on an identity word.

## 1. Test class and independent construction

Take X={0,1,2,3,4}, G=A5, a fixed receiver position y=0, its even
stabilizer H=A4 and K=S4 acting on the four labels other than y.
The source is at x in X. The receiving frame is an ordering of those
four labels. The source moves while y stays fixed. An update of the
frame commuting with all permutations of its slots must multiply
the frame on the left by a single element of K. Indeed one frame
determines the update at every frame by right translation. We impose
covariance under H, acting simultaneously on all labels, moves and
measurements. Enlarging this to K is a separate test. Since y was
arbitrary the rule extends by relabeling to all choices of y.

These hypotheses retain a receiver, an orientation convention and an
event boundary. They restrict how the two participants can affect one
another. No claim about every register, hidden state or clock is made.
In particular the fixed y is a reference, not the assertion that a
physical apparatus with this reference already exists.

To realize the labels from the unit shears, reduce the upper L and
lower R modulo five. They generate SL(2,F5) by elementary row operations.
The roots of -I are conjugate to diag(2,3), each with a centralizer
of size four. The group has 120 elements by column count. In a root's
eigenbasis the four antidiagonal matrices of determinant one anticommute
with it and square to -I. They and the four commuting elements make
the unique quaternion subgroup containing that root. This partitions
the 30 roots into five supports of six. J=L R^(-1) L is a root.
Call its support 0 and label its successive conjugates by L as
1,2,3,4, using g X g^(-1) as the left convention. The five are distinct
since a normalizer has order 24 by conjugacy. Direct matrix multiplication,
also checked in check.py, gives the permutations

    L = (0 1 2 3 4), J = (1 2)(3 4), R = L J L = (0 3 4 1 2).

The last identity is projective. The two even generators generate all
60 even permutations by closure. Thus the abstract test is realized
in this quotient. No choice of one rung as a physical world follows.
All claims here are proved independently of earlier pending cards.

## 2. Seeing only the endpoints

Suppose the receiver applies E(a,b) in K on a change from a to b.
Use E(a,a)=1, E(b,a)=E(a,b)^(-1), and
E(ha,hb)=h E(a,b) h^(-1) for h in H. No path independence is assumed.
Paths multiply with the last update on the left.

Set B_a=E(0,a) and change frame convention at position a by B_a^(-1).
This transports every later comparison too. The new edge rule

    D(a,b) = B_b^(-1) E(a,b) B_a

has identity on every edge touching 0. There are three possible B
families since B_1 must commute with the 3-cycle stabilizing 0 and 1,
whose centralizer in K has order three. An interior ordered pair has
trivial stabilizer in H. The image D(1,2) determines all the rest.
Reversal requires J D(1,2) J = D(1,2)^(-1), or that J D(1,2)
square to identity. In S4 there are ten possibilities including identity.
Hence there are 30 rules before composition is tested.

Now write r=R^(-1). The exact unit-shear relation L r L = r L r
holds over the integers. It holds even on the based substitutions
L:(a,b) -> (a,ab) and r:(a,b) -> (ab^(-1),b), since either composite
sends the pair to (ab^(-1)a^(-1),a). Require equal receiver updates
for these two descriptions. At source position 1 the paths are

    1 -> 2 -> 1 -> 2     and     1 -> 4 -> 0 -> 2.

The first gives D(1,2) by reversal. The second gives D(1,4) by
normalization. Their equality and covariance make D(1,2) commute
with the 3-cycle fixing 1 and taking 2 to 4. Thus D(1,2) fixes 1.
By reversal its inverse also fixes 1. But D(2,1) is conjugate by J
to D(1,2) and fixes 2. The only power of that 3-cycle fixing both is
identity. All D are therefore identity. In original conventions the
three surviving rules have E(a,b)=B_b B_a^(-1). Every closed product
telescopes to identity. This holds at all lengths.

A tempting counterexample acts on each interior edge (a,b) by swapping
a,b and the two remaining nonzero labels, fixing every edge at 0.
It is covariant and reversible. The two paths above give different
double transpositions. This is the deliberate failure in the control.
An instrument that records the chosen spelling can distinguish these
paths, but then it does not descend through this relation.

## 3. Retaining the move as well as the endpoints

Instead let D(g,x) in K update the receiver when the source at x
undergoes g in G. Require

    D(hg,x) = D(h,gx) D(g,x),     D(1,x) = 1,
    D(k g k^(-1),kx) = k D(g,x) k^(-1)     for k in H.

This requires descent through the entire finite quotient, stronger
than imposing the braid alone. The previous theorem and this one
have different input alphabets. This is the usual stabilizer construction
for a transitive action. Compare [Stix, Proposition 8](https://arxiv.org/pdf/0902.1653#page=4)
on restriction and reconstruction of nonabelian cocycles. The
additional covariance and the counts are checked directly below.

On loops at 0, d(h)=D(h,0) is a homomorphism H -> K equivariant for
conjugation by H. It is either trivial or the inclusion. Indeed the
only proper nontrivial normal subgroup of A4 is its Klein four group,
as is seen from the conjugacy classes of sizes 1,3,4,4. An image through
the cyclic quotient would commute with H by covariance and hence be
trivial. An injective image is the unique index-two subgroup A4 of S4.
Equivariance and the homomorphism rule then imply d(h)^(-1) h centralizes
A4, whose centralizer in K is trivial.

Choose t_x in G taking 0 to x, with t_0=1. Put q_x=D(t_x,0).
Every arrow is determined by

    D(g,x) = q_(gx) d(t_(gx)^(-1) g t_x) q_x^(-1).

* For trivial d the q form precisely the three B families above.
* For the inclusion define s_x=t_x q_x^(-1) in S5. Now
  D(g,x)=s_(gx)^(-1) g s_x. Changing t_x makes no change to s_x.
  It sends 0 to x, s_0=1 and s_(kx)=k s_x k^(-1). To find s_1
  commute with the 3-cycle on 2,3,4 and send 0 to 1. The choices are
  (0 1) times each power of that cycle. All three extend by covariance
  and satisfy composition. They are odd off 0. In particular this
  response requires allowing odd receiver updates on crossings of 0,
  even though the source permutations are even.

Within each set of three, a position-dependent covariant convention
change on receiver labels relates all representatives (take the ratios
of their q families). No such change identifies trivial with faithful
loop action. Requiring the extra K covariance leaves one of each type,
the identity and the law with s_x=(0 x) off 0. Requiring all receiver
updates even instead leaves only the three flat laws.

Thus an additional duty to detect **any** nonidentity loop at 0 selects
the faithful type in this model and forces fidelity on the entire
stabilizer. Imposing that duty would itself be an input. In particular
the original five-position action is faithful on G even when the
receiver does nothing. Faithfulness of the source does not pay for
faithfulness of the recording.

## 4. What the receiver can distinguish

In the faithful case returns to position 0 act by the 12 stabilizer
elements. Exactly one has order one, three have order two and eight
have order three. They yield those exact return periods on an ordered
receiver frame by repeating the same loop. These counts classify
transformations, not their probabilities. For example J fixes 0 but
changes the receiver by a half-turn. In contrast L^5 is identity in
this quotient and cannot write. Every sequence whose **total** g is
identity has D=1. Reversing all interactions undoes their effects.

If the source also carries a faithful ordering, returning that entire
ordering to itself requires g=1. If source and receiver are both
rotated by the same stabilizer element their relative orientation is
unchanged. One must retain a comparison, or implement a different
physical write, to observe a difference. A protocol that separately
writes to memory and undoes only the preparation can have a mark after
source reset because it does not reverse the write. This distinguishes
the earlier controlled protocol from a single action on this quotient.
None of these statements excludes a record in a finer history space.

## 5. Three inequivalent meanings of closure

As a separate test take any cyclic three-state update T and mix I,T,T^-1
with weights 1-p,p/2,p/2 for 0<=p<=1. Write Pi for the uniform projection.
Then

    P_p = Pi + (1-3p/2)(I-Pi).

* A stationary state exists for every p. For all p>0 it is uniquely
  uniform, and repeated application converges to it. A unique settled
  distribution does not pick the update.
* Requiring the **whole kernel** to repeat unchanged, P_p²=P_p, gives
  p=0 or 2/3. The latter is the only full-support solution. It removes
  all dependence on the prior position within the cycle in one step.
  It is a projection, not an invertible operation.
* If a stochastic rule on a fixed finite state space has a stochastic
  inverse, it must permute pure states: the two maps are inverse
  affine automorphisms of the probability simplex. Thus exact reversible
  composition on those states forbids a nontrivial independent mixture.
  In this symmetric family only p=0 survives. Deterministic T and its
  inverse are still available separately. Hidden degrees of freedom
  or a one-way coarse observation change the question.

The last point rules out promoting p=2/3 to a forced physical
probability. A fixed outcome, an idempotent kernel and an invertible
microscopic action are distinct requirements. PF5 in GENESIS is a
claim to test. It does not prescribe this kernel or identify the three
requirements. No rate, time unit or measured quantity has been deduced.

## 6. Reuse and checks

Main accc41a68, GENESIS §§1–3, B1600 and B1641. H19 in the listening
ledger already reports multiple fixed projectors. The November 18
physical reports INTERNAL_REGISTRATION_AND_FULL_UNDO.md §7 and
PREDICTIVE_REGISTER_AND_COMPOSITION.md already separate stationary
states from laws and observability from state identification. This
report applies those cautions to exact composition and uses no pending
claim as a premise.

Expectations and independent-of-prior-producers checker at 9a36ceae7,
outputs at f6b6ce783. The code checks the actual five-position letter
permutations with matrices, enumerates all reversible edge rules and
checks all braid starts. For move laws it enumerates homomorphisms by
generator images, extends a trial value on 0 -> 1 to all positions,
tests covariance, all compositions, equivalences and return counts.
The cyclic check is on three exact rational examples. The general
statements rely on the proofs. Only producer checks have run.
