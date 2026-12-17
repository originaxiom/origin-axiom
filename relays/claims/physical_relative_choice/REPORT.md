# What two alternatives can do together

Physical · 2026-12-17 · one conditional study · 0 of 19.
Follow-up to the operation question at e56028e1a. No change to
GENESIS, no assumption of physical instantiation, no pending claim
used as evidence. All model definitions and proofs needed here follow.

**Main result.** In a particular relation on records the whole
ascending past can fail to prefer any one next record, while allowing
a unique pairing among the alternatives. A single path hides a further
effect. When two branches of equal depth are put through that same
relation, the number of possible responses one step later records
how much of their past they do not share. This conclusion survives
transport of all the labels. Simultaneous availability for contact is
a separate requirement if the starting object is just one history.

## 1. Interface and accounting

Take H to be the hereditarily finite sets, starting with e=∅ and
forming finite sets of earlier sets. Each record is its contents.
Let A(y) be the union of its members and deeper descendants, meaning
the set of all names reachable by one or more membership links down
from y. Thus A(e)=∅ and A(y) is the union of {a} ∪ A(a) over a in y.
Height is zero at e and one plus the greatest member height elsewhere.

Take the following relation R(x,y,z), symmetric in x and z. Write
O(x,y) for all possible z,

    O(x,y) = { x △ ({y} ∪ S) for S ⊆ A(y) }.
    b(y) = |O(x,y)| = 2^|A(y)|.

Here △ toggles membership. Distinct S give distinct outputs. These
assumptions include set semantics, all nested toggles, local support
and an obligatory trace of the actor. They are supplied. The mixed
control also permits z=x when y=e. There b(e)=2. Unless stated
otherwise the arguments use the displayed live law.

Separate two access rules on the same domain.

- If direct membership is part of the apparatus, every automorphism
  preserving it fixes all of H by height induction. The direct rule
  x △ {y} and changes by a specified distance layer are definable.
  Availability of a separate instruction for every layer does not
  follow from definability.
- If only R and equality are available, every intrinsic choice must
  commute with all bijections preserving R. Transport includes the
  arguments, every known earlier record and any specified comparison.
  This is a necessary test. Symmetry by itself is no algorithm.

In the live law even this second interface can distinguish e. It is
the only actor with exactly one option per input. In the mixed law
it is the only actor permitting a repeated outer entry. Neither
property asserts a prepared empty input. In the live law H is already
generated from e by closing under **all** outputs on **all** ordered
pairs of generated records. Given all members of a desired finite
record, insert them successively into e using the allowed direct
toggle. Induct on height. This is an inclusion proof. It supplies
neither a preferred insertion order nor an execution that chooses
that toggle. If closure starts with no records at all, it stays empty.

## 2. Ancestry survives, a preferred shortcut does not

For nonempty y, a common output of (x,y) and (z,y) exists exactly
when x △ z ⊆ A(y), by cancellation and free choice of S. Therefore

    a ∈ A(y) iff some distinct x,z satisfy R(x,a,z)
                 and O(x,y) intersects O(z,y).

Indeed every difference at a contains a, and {a} alone is a possible
difference. This recovers the entire ancestry order from the relation.
Handle y=e separately by its defining property above. The test then
also works in the mixed law. Height follows by maximal chain length.

For x in A(y) or x=e, the alternatives at nonempty y form the set

    C(y) = { {y} ∪ S for S ⊆ A(y) }.

This follows from x ⊆ A(y). They are exactly the z with
A(z)=A(y) ∪ {y}. For the reverse implication y must be a direct
member of z. Any intervening name would be both above and below y.
Each child has a unique highest member y. These steps give the
ascending forest, with no preferred component needed in the proof.

**Global relabellings.** Fix y and a in A(y). Recursively on height
map a record v to the set of images of its members, additionally
toggling a when y is a direct member of v. Call this map P. A second
kind, used only for a=e, toggles e when y is present and the direct
members of v in A(y) minus {e} equal a prescribed pattern. All names
tested by the condition, including y, are fixed.

Here are details that make these global symmetries rather than
permutations of a finite sample. The condition holds only at records
strictly higher than y. Inductively the member images retain their
heights. Adding or deleting a lower name while keeping y preserves
the record height. Consequently a moved name cannot turn into one
of the fixed names in the test, and the test is unchanged on applying
P. The two identical toggles cancel on applying P twice, by induction
on the members. Thus P is bijective. Also A(Pv)=P[A(v)] by induction.
The toggled name and all its contents are already below the retained
y whenever the test fires.

For any legal triple (r,b,s), its outer difference after transport is
P applied memberwise to the old difference, possibly toggled by a
if the tests on r and s differ. In that case some tested name changed.
That name lies at or below b, with a strictly below the changed name.
So a is strictly below P(b), since P fixes a and transports ancestry.
The extra toggle is legal and leaves the new actor in the difference.
Equal outer entries in the mixed control remain equal. Applying the
involution again proves the converse.

On C(y) the first kind flips any requested bit. Individually these
flips connect every alternative to every other, fixing y and all of
A(y) pointwise. In particular they fix the entire earlier ascending
path. No deterministic function of this data alone can output one
member of C(y) equivariantly. It would have to be fixed by all the
flips. A specific reason the direct selector fails is that x △ {y}
moves while x and y stay fixed. This also blocks naming any one
distance-layer continuation under the same access rule.

With y fixed the second kind swaps just one pair of outputs differing
by e, leaving every other output in C(y) alone. These relabellings
are symmetries of R, not extra legal updates. Direct membership is
not preserved. The conclusion must be withdrawn if the apparatus
actually exposes those links.

## 3. A reference-free comparison

Given an alternative z in C(y), compare it with every *different*
w there using R(z,a,w). Look for an actor a for which exactly one
such w exists. This only uses the relation. Actors with any matches
must be in A(y) since the difference lies there. For a in A(y)
there are exactly 2^|A(a)| matches, all in C(y), by downward closure.
The sole count of one is at e, even in the mixed law after excluding
equal outputs. Thus z has a unique partner, z △ {e}. The same test
works in any O(x,y) at nonempty y by translation.

This is the only nonidentity self-map on C(y) commuting with all
symmetries fixing the past. Indeed the independent pair swaps fixing
z exclude every output except z and its partner. Transitivity then
fixes the decision everywhere. The matching is canonical, neither
endpoint is. This describes a finite comparison once the options
and their internal comparisons are available. It does not require
a named blank. It does require access to alternatives. A trajectory
that only supplies one actual record need not supply this interface.

**Correction to the earlier interpretation of retention.** Different
z,w in C(y) have disjoint labelled next sets O(y,z) and O(y,w) by
highest-member recovery. Yet a past-fixing symmetry transports the
entire continuation of one to that of the other. Disjoint labels alone
cannot certify an operational difference under the R-only interface.
The next test keeps both branches and compares a cardinality.

## 4. Contact without selecting a shortcut

Let x and y have equal height and y be nonempty. For every z in
O(x,y) one has

    A(z) = A(x) ∪ A(y) ∪ {y}.

Indeed x does not contain y, so z retains y, together with every
direct member of x outside A(y). Any removed member of x and its
whole past are already below y. No other name can be imported.
More generally the proof needs only y absent from x. It can fail
on reversal, for instance x={e}, y=e, z=e.

For the comparison, first continue at y with an input contained in
A(y), for instance its ascending parent when available. Any ordinary
output z0 then has A(z0)=A(y) ∪ {y}. Instead offer x to the same
actor. For every resulting z the ratio of next response counts is

    b(z) / b(z0) = 2^|A(x) minus A(y)|.

This is witnessed by the number of legal next records in O(y,z).
No particular output, external mark, matrix, direction label or
probability is used. Both compared actors z and z0 are nonempty.
This formula also holds for the mixed control at nonempty y. The
earlier correction matters here. A common relabelling of both
inputs and their comparisons cannot change this ratio.

Suppose x and y are endpoints the same number of ascending edges
from a common source. If they have diverged for t steps, their
private ancestry has size max(t−1,0). Each edge adds its parent to
the past, and distinct paths never merge by parent recovery. Only
the vertices strictly after the split and strictly before x count.
Thus the ratio is 1 for identical endpoints and siblings, then 2,4,8,...
Siblings even have the same menu at contact as ordinary continuation.
After further separation the two menus are disjoint, since x carries
a private parent outside A(y). Equivalently they are cosets differing
on that private name. A first difference can therefore be invisible
at immediate contact and consequential one generation of records later.

**Small witness.** Start at u={e}. Two children are p={u} and
q={u,e}. Immediate contact has gain one. Use x={p}, y={q}.
Now x and y have pasts {e,u,p} and {e,u,q}. Every ordinary output
at y offers 16 further choices, every crossed output offers 32.
The ratio is the same for every allowed child on either side.
No parent was inferred from an observed number.

**Two-sided use.** Let x and y be different records at equal positive
height. Take z in O(x,y) and w in O(y,x). The two equations already
form one chain segment w,x,y,z by reversal. For U=A(x) ∪ A(y),

    A(z)=U ∪ {y},     A(w)=U ∪ {x}.

The new records have equal height one higher, remain distinct, and
each has a private ancestor. If both endpoints are used as the next
central pair, every resulting actor has four times the response count
of either current endpoint. Indeed the combined past has size |U|+2,
and the next actor's past has size |U|+3 versus |U|+1. This repeats
independently of all shortcut choices. It is a closed relation on a
pair with no sequence of choices prescribed. Iterating this particular
pairing is an additional composition rule. Ordinary overlapping
continuation outwards would instead double each response count.
Both constructions are present as permissible contacts in all-pair
closure. Neither has been selected as a realized history.

## 5. A different, sharp linear test

For m=|A(y)|≥1, suppose the 2^m alternatives in C(y) have distinct
vector encodings and every past-fixing symmetry must act by a linear
map carrying those vectors accordingly. The field has characteristic
other than two. This is a transport requirement, not the prior
assumption of global layer operations.

Group the options into k=2^(m−1) partner pairs. For each take the
difference of the two encoding vectors in either order. Each is
nonzero. A single targeted swap negates just its difference and fixes
the others. In any linear dependence subtract the transformed equation.
Twice that term must vanish. Hence every coefficient is zero and
dimension at least k is necessary. This even works for affine
transport since offsets cancel on differences.

The bound is attained for this **local** test. Assign the endpoints
of pair i to opposite signs of basis vector i. Every symmetry preserves
the matching and acts by a signed permutation matrix. This construction
chooses coordinates and signs and does not implement all updates on H.
Already m=3 needs four dimensions under these assumptions. No such
bound is claimed for a quotient discarding individual alternatives,
nonlinear coding, or an interface retaining direct links that breaks
the symmetries. It does not rule out a theory with two records.

## 6. Evidence and unfinished obligations

- At 964e4a4cc the main check and its expectations were committed.
  The recorded run checks 58368 response-set transports, 276 partner
  comparisons, all self-maps on three small examples and 15 linear
  realizations. The planted direct rule fails as expected. The
  candidate pool in the finite comparison contains all possible
  matching actors in these cases. The infinite assertions rest on
  the proofs, not this sample.
- The contact test at 5f1895561 stopped at the aggregate census.
  Receipt 8607ca6e7 preserves that failure. The original estimate
  8192 lost a private optional link. CONTACT_CORRECTION.md at
  d682b90be records the revised partition before rerun, including
  the two unreached coverage corrections. Literal enumeration and
  counting cosets on the same records now give 12288 distinct
  outputs on 4096 ordered pairs. At gains 1,2,4 there are respectively
  512,1536,2048 pairs. The two-sided checks cover 3616 output pairs
  and 2048 repeated contacts. Both versions reject the erasure claim.
  See producer.txt, contact_producer.txt and contact_v2_producer.txt.
- The study is conditional. No common measure, physical time, full
  signed update law, occurrence of an interaction, consciousness or
  independent review follows. Do not treat arbitrary freely signed
  moves as ascending histories. No evidence here gives the two
  integer grammar records authority over all the alternatives.
- The next dependency is compositional. If every permitted history
  is retained, does that mean the records at different branches are
  available as mutual inputs? A disjoint collection of histories
  need not implement the join, even when its entries range over H.
  Test this at the level of the actual operations and identities,
  preserving the difference between an extensional set of allowed
  triples and coexisting usable instances.
