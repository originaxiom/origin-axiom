# Can the blank register stay passive?

Physical lane · 2026-12-14 · plan b90b278ea, stages 2–4. Producer
derivation and checks. No pending card used. No data. Zero of nineteen.

**Result.** Reversibility, composition and reciprocal braid compatibility
allow a completely passive receiver. They also have a stronger positive
consequence. If every state can be written from blank by one control,
a particular central word must reverse the prepared difference. It
does so even before we specify the detailed update or require a sign
reading. A separate weak test on coincidence sharpens this to a
dichotomy for finite groups. Either the blank cannot be written at all,
or the active update is uniquely determined on every input.

## 1. What is assumed

Let U be any finite group with identity e. Use relative coordinates
(u,v) in U² for a source and memory with the reference at e. The
external change of frame is factored out of the calculation. In the
application a blank means equality with the reference, not an absent
system. Let a control w act on the receiving coordinate by a permutation
a_w of the underlying set of U. Do not assume translation, linearity,
faithfulness, transitivity or a response to any specified control.

* **Composition.** a_(wz) = a_w a_z and a_e is the identity. This
  specifies how successive controls combine, not how they act on a
  target. It is the same multiplication as for the controls themselves.
* **Reciprocal triangular form.** The controlling register stays
  unchanged. Use the same rule with the roles exchanged. For L and
  R^(-1), respectively, write

      A(u,v)=(a_v(u),v),       B(u,v)=(u,a_u^(-1)(v)).

  Products act rightmost first. In particular the inverse gate is
  available. Defining the role exchange does not adopt the swap as
  an independent time step.
* **Braid.** ABA=BAB on every input. This is the relation of the unit
  shears with the lower one inverted. Write J=ABA and C=ABAB.

These three assumptions suffice for §2. For §3 add just this check:

* **Coincidence.** For every u, if (r,s)=C(u,e), then at least two
  members of (e,r,s) coincide. No pair is prescribed. In particular
  the fully passive law passes.

Motivation and limit: in ordinary additive difference coordinates
u=y-x, v=z-x, (LR^(-1))² has rows (-1,1),(-1,0). It implements
(x,y,z) ↦ (y,z,x) after changing the reference. Thus it preserves
coincidences. We test only whether the act can create three distinct
labels from a prepared pair. The physical assertion that the same
word on a responder must respect even this aspect of a change of
coordinates is a **separate premise**. A matrix identity on labels
does not impose it on an arbitrary representation.

## 2. The central response without the coincidence premise

Put f(w)=a_w(e), g(w)=a_w^(-1)(e)=f(w^(-1)). If the orbit of e is all
of U, the action is regular: the group and its set have the same
finite size, so each stabilizer has size one by orbit–stabilizer.
See [Bump, Group Actions, Theorem 1.5.1](https://sporadic.stanford.edu/bump/group/gr1_5.html).

On (u,e) the rightmost A acts trivially. Thus ABA=BAB says B fixes
the output J(u,e)=(a_[g(u)](u),g(u)), where a_[g(u)] denotes the
permutation indexed by g(u). Freeness forces its first coordinate
to be e. On (e,v) the rightmost B acts trivially and A fixes the
output J(e,v), forcing its second coordinate to be e. Hence

    J(u,e)=(e,g(u)),          J(e,v)=(f(v),e).
    a_[g(u)](u)=e,           a_[f(v)]^(-1)(v)=e.

The last pair says g(g(u))=u and f(f(v))=v. Consequently

    J²(u,e)=(f(g(u)),e)=(u^(-1),e).

No output sign was required. The exterior shear matrix of J is
[[0,1],[-1,0]], so that of J² is -I. It acts trivially by conjugation
on supports. For a nonidentity difference of odd order, the receiver
nevertheless distinguishes it from the empty word on this preparation.
An equality test against the initial source needs that source retained
or reconstructible. Nothing here proves all matrix spellings agree on
arbitrary noncommuting inputs.

This is also a conditional correspondence of two questions. With the
three base hypotheses, transitivity implies inversion by J² on every
prepared input. Conversely, if J² inverts every (u,e) in an odd-order
group, no u other than e can stabilize the blank. Otherwise both A and
B would fix (u,e). Thus transitivity follows by counting. Assuming
universal writability to explain that particular sign test alone would
trade for an equivalent condition.

## 3. A weaker trigger with coincidence

Let O be the orbit of e and H its stabilizer in U. The two names
refer to subsets of the same underlying finite set. For every u,

    C = A² B A,        C(u,e)=(a_[g(u)]²(u),g(u)).

The first identity uses the braid. If u lies outside O and H, the
first output is outside O, the second is in O and is not e. All
three labels are then distinct. The number of failures is at least
|U| - |O| - |H| + |O ∩ H|. If both sizes exceed one, this is at
least (|O|-1)(|H|-1)>0 since |O|·|H|=|U| and both contain e.

Thus either |O|=1 or |H|=1.

1. With |O|=1 all controls fix the blank. Both gates and their
   inverses fix every (u,e). No claim about all other inputs is
   needed. The globally trivial action is an explicit realization.
2. With |H|=1 the action is regular. From §2,
   C(u,e)=A J(u,e)=(f(g(u)),g(u)). For u≠e both entries are
   nonidentity since f and g are bijective and fix e. Coincidence
   forces f(g(u))=g(u) for every u. Hence f is the identity. Now
   a_w(z)=a_w(a_z(e))=a_(wz)(e)=wz for all w,z.

Conversely a_w(z)=wz gives ABA=BAB=(u^(-1)vu,u^(-1)) and
C(u,e)=(u^(-1),u^(-1)), by direct multiplication. This proves
sufficiency. In this class **one** control changing a blank would
now force the update on the entire set. No control, direction,
coupling strength or downstream sign is picked in that trigger.
There is no derivation yet that even one control does change a blank.

## 4. Application to the shear supports

Here is the coordinate construction independently. Use the integral
L,R of GENESIS §2, acting by conjugation in G=SL(2,Z/5^n) for n≥1.
They generate by elimination with j=LR^(-1)L exchanging the pivot
rows up to sign and L^t R^(-1/t) L^t j^(-1)=diag(t,1/t) for units t.
Let i=diag(b,-b), b²=-1 with b=2 modulo five. Each next digit is
unique since 2b is a unit. Take the orbit of {±I,±i,±j,±ij}. At
five the stabilizer has at most 24 elements (six images of i and
four diagonal centralizers). The subgroup itself and (I+i+j+ij)/2,
a determinant-one element cycling the three axes, give at least 24
at every depth. A stabilizer element reducing to identity commutes
with i,j since the eight elements have distinct reductions. It is
scalar and thus identity by determinant and reduction.

Take U to be the preimage of the group fixing a nonzero vector of a
specified line at five. Its order is 5·125^(n-1): at five the group
is conjugate to the upper unitriangular matrices and each next
determinant-one digit has three free entries. The whole group has
order 120·125^(n-1) by counting first columns and completions at
five. Therefore U is free on supports by coprime stabilizer orders
and transitive by size. Each ordered triple has coordinates
(x,u.x,v.x) for the chosen line. Transporting the line and reference
along with the triple conjugates these coordinates. A uniform
co-moving response is a choice of a as in §1, transported with them.
The two example laws, left translation and passivity, both respect
this covariance.

At five a nontrivial action alone is transitive: a generator must
act by a five-cycle. Hence the central comparison is forced by any
nontrivial action respecting the braid there, even without the
coincidence premise. At higher depth this prime-size argument does
not apply. For a family compatible with reduction, under all four
hypotheses a single write anywhere forces the active rule at all
depths: reduction of left translation is left translation and the
blank-fixed alternative cannot project to an active rule. This
uses surjectivity on U and a common reference under reduction.

## 5. Premise checks and evidence

At five, on additive C5, the controls separate the hypotheses:

* a_v(u)=u-v composes and satisfies the braid. C(u,0)=(-u,u)
  separates all three labels for nonzero u. This is the failing
  control. J² nonetheless gives the same inversion as the active law.
* a_v(u)=u+2v composes and passes coincidence since C(u,0)=(0,4u)
  modulo five. It fails the braid.
* Relabel all values by swapping 1 with 4, fixing the other three,
  then add in the relabeled coordinates and undo the relabeling.
  This preserves the braid and coincidence but fails composition
  in the original control labels. Transporting the multiplication
  as well would be a change of description. It is held fixed here.
* On C5 × C5 let only the first component add to the target. This
  composable braid law partially writes a blank. Exactly the 16
  controls with both components nonzero lose coincidence, attaining
  the orbit bound. This is a general group control, not a claim that
  this is the support group at 25.

The direct enumeration uses all permutations of order dividing five
on C5. On S3 it uses all images r,s of the order-three rotation and
reflection obeying r³=s²=1, srs=r^(-1), with unique forms r^i s^j.
It tests the multiplication table, every braid input, and every
prepared coincidence and central test. Counts are labeled actions.

| Carrier | Actions | Braid | Transitive braid | Blank-fixed after both | Active after both |
|---|---:|---:|---:|---:|---:|
| C5 | 25 | 3 | 2 | 1 | 1 |
| S3 | 1036 | 15 | 8 | 1 | 1 |

At 25 the actual 625-element upper preimage was checked for the
specified active rule on all 390625 ordered pairs, with a
noncommutation witness. No enumeration of all its actions is claimed.
See EXPECTATIONS.md, check.py and producer.txt. Main accc41a68,
GENESIS GM5b, B1662, B1634 and the lane records were checked for
the inverse, braid kernel and prior inactive controls. No priority
claim. The regularity and orbit arguments above are the proof.

**Remaining price.** A specified group of displacements, controlled
triangular form, composition on the same group, exchanged roles,
braid consistency, and for the stronger dichotomy the coincidence
condition. Permission to compose operations does not mandate an
interaction. The next test is whether the rule for physically joining
two presentations already entails one nontrivial write. Reject a
criterion that simply declares successful recording, transitivity,
or the desired central comparison. No physical action, timing,
measurement or empirical parameter is derived.
