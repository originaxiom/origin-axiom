# One history up to joint relabelling, without a distinguished representative

Scope supplement to the same study. Read REPORT.md §§1–4 and REACH.md.
Same H and live R. No change to the signed graph or the grammar.
This answers the finite-context question in STATE entry 4. Producer
proof and controls. No physical or existential claim.

## 1. Can a second input or a finite history select a growing record?

Consider any initial data fixed by every R symmetry fixing all
records through height h pointwise. This includes any individually
given records through h, their ordering and their mutual relation.
A measuring device that directly names higher links or retains a
noninvariant convention may violate the hypothesis. Require all
construction and updates to commute with transport of that data.

Let v have height k>h. Pick any highest direct member y, of height
k−1. For each S ⊆ A(y), the global flip from REPORT.md §2 with mask
S fixes everything through height k−1 and takes v to v △ S. Indeed
it is the composition of the individual flips at y. All direct
members of v are fixed and the condition that y is present holds.
The differences obtained are distinct. A chain descending from y
shows |A(y)|≥k−1. Thus an invariant family of possible records
containing v must contain at least 2^(k−1) records at that height.
This is a lower bound on the number of individual alternatives,
not the memory for a compressed description of the family.

Consequently an individually named record cannot grow past max(h,1)
under deterministic equivariant updates from the stated data.
Induction works even if the constructed memory grows at each step,
since the initial pointwise stabilizer still fixes the entire new
state under transport. The same argument applies to each named
coordinate in an ordered tuple. A finite number of initially present
participants cannot by itself evade this bound. If the output is a
set of alternatives and its cardinality remains bounded by K, then
any new height k>h has 2^(k−1)≤K. A tower of singletons through h
supplies an example attaining the lower bound for the first ascent.
One can take the full response set at its top with input e.

Allowing direct membership changes the question. The rule that
always toggles just the actor gives a growing path from (e,e).
It commutes with membership-preserving bijections but fails the
R-only test. Nondeterministic choices and random outcomes also fall
outside the pointwise deterministic conclusion.

## 2. A pair with no preferred endpoint or externally named blank

In the live law e is defined by its response count one. Its only
self-response is u={e}. Now O(e,u) consists of the two distinct
records p={u} and q={u,e}. Retain the whole pair without naming a
preferred member. Use the following composition on each pair (x,y),

    x' ∈ O(x,y),     y' ∈ O(y,x).

Keep all simultaneous possibilities. Exchanging the endpoints
exchanges the equations. This composition is a stated choice. If each
endpoint is to act once on the other using R, with both outputs
retained and no extra correlation constraint, these are exactly the
possibilities. The premise to do this at every stage is not a theorem
of R. No particular masks or externally supplied order are required.

For any distinct pair of equal height let U=A(x) ∪ A(y). As proved
by the union calculation in REPORT.md,

    A(x')=U ∪ {y},   A(y')=U ∪ {x}.

The two new records have the same height one greater, are distinct,
and retain different private names. If m is the common past size of
each input record and i the size of their intersection, the update is

    (m,i) ↦ (2m−i+1, 2m−i).

For p,q the starting values are (2,2). The next are (3,2), (5,4),
(7,6), ... . Thus m at stage n≥1 equals 2n+1. Every actual choice
gives the same counts 4,8,32,128,... of options per endpoint. The
index n counts applications of the composition. It is not time.
Relative contact does something a single independent continuation
does not. After the first step the number of responses per endpoint
grows fourfold per application, versus doubling on an ascending path.

## 3. Do the choices give different histories under this interface?

All finite prefixes of the same length from this fork are related
by a **single joint automorphism of R**. This transports every input,
output and possible continuation together. The assertion even holds
for entire infinite histories. Here is the construction.

First align the initial ordered pairs by the flip at u toggling e
if necessary. Suppose (x,y) and all previous records already coincide
between the two histories. To align the first new record use the
flip at y with mask the difference of the two first outputs. It is
a subset of A(y). The flip fixes all earlier records and toggles
exactly this mask on the first output. That output contains y and
the other one does not, since the latter has x as its only direct
member at the input height. Thus the second output is untouched.
Align it independently by the corresponding flip at x. This extends
the matched prefix and proves the finite statement by induction.

For an infinite pair of histories the successive compositions stabilize
on every bounded height, since each new correction fixes all records
through the current height. Every composition preserves height, so
its stabilized restriction to each finite height segment is a
permutation there. The restrictions agree, giving a bijection of H.
Any triple is contained in a finite segment, so the bijection preserves
and reflects R. Thus the full histories coincide up to one transport.
No oriented representative is preferred, and no uniqueness for other
compositions or stronger interfaces follows.

## 4. Why the relation must travel with the participants

Using the fork p,q, all eight members of O(u,p) ∪ O(u,q) belong to
one individual orbit. Flip at u if needed to align the parent, then
flip at that parent to align the optional links. Two distinct members
with the same parent have identical ancestry. A pair from different
parents differs by one private ancestor on each side. The next
response counts after contact are 16 and 32 respectively. The two
cases cannot be related by a joint symmetry since cardinality is
preserved. Hence replacing each record separately by its individual
orbit before composing loses a demonstrable effect. The intersection
size i is an example of sufficient additional data for the count
recursion, with equal height and distinctness retained. No claim
that it captures every observable is needed.

## 5. What was checked and what remains

pair.py at 7ab3bf07b failed its width check, preserved at 02b3e19d8.
It put all endpoints in the ordinary empty-input menu. This is false
precisely where private ancestry contributes. For a reciprocal output
v with highest member y the mask orbit is {v △ S for S ⊆ A(y)}.
It is O(x,y) for the actual other input x. It need not be O(e,y).
At the second step, the older private name in x is mandatory and
outside the optional set. The correction at 1f5087e1a checks this
directly. All 4096 ordered endpoint occurrences there fail the old
ordinary-menu test, as predicted before the rerun. The corrected
tests transport 2, 32 and 2048 ordered histories, including both
sets of possible futures. The deliberately independent orbit
reduction fails. See PAIR_CORRECTION.md and both receipts.

The reciprocal construction shows how a whole evolving relation can
be unique up to simultaneous transport while individual representatives
remain undecided. The next discriminant is the rule that chooses which
participants update together. Outward continuation from the same
central pair is also allowed. One cannot select the reciprocal law
by preferring its growth rate. Nor does uniqueness of a history class
turn it into an event, select a measure or establish experience.
