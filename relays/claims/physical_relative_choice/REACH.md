# Contact needs no independent joining move under signed closure

Same study as REPORT.md. Proof and producer checks. 0 of 19.
The graph of possibilities, a chosen route and an actual event
are separate. The following strengthens the last paragraph of the
report for the full signed version of this particular law.

## The graph

Use H, A and R from REPORT.md. Use the ordered pair of active
records as state. From (x,y) include every forward edge to (y,z)
with R(x,y,z). In the signed graph also admit the reverse of each
edge at any step. Since R is symmetric in the two outer entries,
a reverse step from (x,y) has the form (w,x) with R(y,x,w).
There is no extra swap, placement of a third record, or union move.
The forward-only control keeps all forward edges. This model does
not assume that the canonical grammar on integers acts on H.

**Theorem.** Write U(x,y)=A(x) ∪ A(y) and n=|U(x,y)|. In the
signed graph the minimum distance from (e,e) to (x,y) lies between
n and 5n, inclusive. Thus every nonempty set of pair states closed
under all signed steps is the entire pair space. The result holds
in the mixed law too.

**Proof.** For an edge (x,y) to (y,z), direct members of x and z
differ only within {y} ∪ A(y). Adding or deleting one of these
members can affect the common union of pasts only at y. Every name
strictly below the changes is in A(y), already counted on both
sides. Thus the two U sets differ by at most the name y. Reverse
edges satisfy the same bound. Since U(e,e) is empty, this proves
the lower bound.

A two-edge excursion through the actor y can replace x by x △ S
for any S ⊆ A(y), returning y to its original slot. Use

    (x,y) → (y,x △ {y}) → (x △ S,y).

The second edge is a reverse edge using the change {y} ∪ S.
Likewise the second slot can be changed by any subset of A(x)
using a reverse and then a forward step.

For n>0 let C=x ∪ y and take a direct member a of C of maximal
height. Reduce the state as follows.

1. Reach (C,y) in at most two steps by adding y minus x to x.
   This is allowed since y ⊆ A(y).
2. Reach (C,a) in at most two steps by changing y by y △ a.
   Both y and a, regarded as sets of contents, are subsets of A(C).
3. Use the direct forward change {a} to reach (a,C minus {a}).

The union of pasts just after step 3 is exactly U(x,y) minus {a}.
Indeed A(C)=U(x,y). The other direct members and the descendants
of a are all retained. No other member of C can have a below it,
by maximal height. Induct until U is empty, which forces (e,e).
Reverse the constructed route to get the upper bound. In the mixed
case the added silent changes also respect the lower bound and the
same construction still works. This proves the theorem.

This also gives the bound 5(n+n') between arbitrary states by way
of the empty pair. It does not require the empty pair to be prepared.
The reference to a, C and e in the proof serves to certify paths.
The actual edges are just instances of the original relation and
their inverses. In particular this does not posit an elementary
instruction for every named layer, or a device that can select a
requested route. Connectedness is invariant under every transport
of the complete relation.

## What this buys for contact

Any earlier pair can reach the two different endpoints in the
16 versus 32 example. The subsequent triple can use both as inputs.
Merely keeping a ledger of independent histories would not imply this.
It now follows for the nonempty signed transition closure without
an extra joining mechanism. This is about availability of record
values. It says nothing about transporting two independently existing
physical instances along a common time axis.

There is also a genuine choice of continuation to compare. Keeping a
single pair active and always moving forward from (e,e) instead gives
heights (0,1),(1,2),... . If the first height is at most the second,
the output contains the actor and nothing else of that height or
higher. This proves the assertion by induction in the live law.
No distinct pair of equal height can be visited on that trajectory.
Merely reversing the entire one-way account does not allow the
interleaving used above. Conversely signed closure permits immediate
undo and bounded cycles. Connectedness does not enforce traversal.

## What it cannot select

With equality and R as the only interface, the records fixed under
every symmetry of the live law are exactly e and u={e}. The actor
e is distinguished by its unique response count. The output on
(e,e) is uniquely u. For any other record v, choose a highest
direct member y. It is nonempty. The global flip at y toggling e
from REPORT.md fixes all members of v, since none is higher than y,
and sends v to v △ {e}. Thus v moves. In the mixed control e is
the actor permitting silence and u the unique other output at (e,e).
The same flips apply.

Every deterministic construction commuting with these symmetries
and starting only with fixed data must produce fixed outputs. This
remains true with deterministic memory initially invariant, by
induction on the updates. If it emits an ordered pair of H records,
each belongs to {e,u}. It can certainly emit an invariant *set* of
options outside these four pairs, or a description modulo symmetry.
A definite trajectory from symmetric data cannot thereby be claimed.
A named direct-membership interface changes the symmetry premise.

The resulting distinction is sharp. The complete law makes all pairs
reachable under the stated closure, while its invariant initial data
alone cannot deterministically name even the first of two siblings.
This conclusion does not disallow an entire branching structure.

## Reproduction

The proposed test at 6e84b0d12 used too small a search radius for
the siblings. REACH_DEPTH.md at 6e9856f48 corrects that before
execution and keeps the radius-three absence check. The verifier
uses literal alternative enumeration to audit both directions of
3427 edges on 256 routes and a breadth search with 160 states through
depth four. The first two distinct children of u can occur together
after four steps. The directed control fails as expected. See
reach_producer.txt. The infinite result is by the descent proof.
Independent review is still outstanding.
