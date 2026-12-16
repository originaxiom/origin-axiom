# Does registration force a first distinction or a unique whole?

2026-12-17 · physical seat · foundational countermodel exercise.
Producer proofs and tests for review. No change to GENESIS. 0 of 19.

**Verdict.** The candidate below permits an empty world. Once two
records can be distinguished, it forces exactly one record with
empty contents and a common infinite structure. A precise requirement
of realizing every compatible extension instead forces a unique
maximal structure, even starting from the empty model. A different,
operationally motivated requirement selects a smaller unique structure.
These two agree on every bounded-depth observation type. Both the
primitive semantics and the extra requirements are exposed below.

## 1. What is being tested

At main accc41a68, GENESIS §1 marks PF1–PF3 postulated. PF2 is not
deduced from PF1. Keeping every allowed history in the ledger assigns
no weights. PF5 asks for one orbit of the entire self-consistent
outcome. Uniqueness of an abstract set of records would only be a
part of that duty.

B1869 and B1876 already expose dependence on a chosen selector.
The physical seat's OWNER_POSSIBILITY_REALIZATION_CANDIDATE_2026_11_08.md
separates accounting for possibilities, realizing them and dynamics.
The 2026-11-18 foundational primitive audit already gives the full
inverse objection. On a complete state s, a true inverse gives
R(U^(-1)U(s))=R(s) for every state test R. Erasure of a projection
does not establish full undo. No earlier unreviewed result is assumed.

This exercise tests a new candidate relation **upstream of the grammar**.
It neither assumes nor refutes the two integer records, their moves
or any of the thread constructions. The following is an explicit
mathematical choice of meanings, without a claim of literary priority.

* A domain V may be empty. Each x in V registers a finite set r(x)
  of members of V. Edges point from a record to its contents.
  No preferred point, colors, coordinates, order of inputs or time.
  Both cycles and infinite depth are initially allowed.
* A depth-zero view is a single symbol * for every x. Recursively,

      p_(n+1)(x) = {p_n(y) : y in r(x)}.

  Equal views merge. A reader can tell which types are present,
  without counting how many indistinguishable copies occur.
* Separation means any two different records differ at some finite
  depth. It implies injectivity of r. In particular anonymous copies
  with identical contents cannot be introduced as new records.
* Finite closure requires a record for every **nonempty** finite
  subset of V. This is an actual realization postulate, stronger
  than listing possible configurations. No initial record for the
  empty subset is built in.

Depth is an inspection limit. It need not be a physical clock. An
empty model has a mathematical definition supplied from outside.
It is a test of existential import in the conditions, not a model
of the absence of logic itself. Compare [Free Logic, inclusive
semantics](https://plato.stanford.edu/entries/logic-free/).

## 2. The first distinction runs in both directions

If every record has a nonempty input, all views at depth zero agree.
Inductively the next view is the same singleton everywhere. Separation
then implies at most one record. This step requires no closure axiom.

Consequently, if two records differ, some e has r(e)=∅, and it is
unique. In the other direction, if e exists, finite closure provides
a distinct record of {e}. It follows that exactly these cases occur.

1. V is empty. There are no finite nonempty requests.
2. V consists of one record of itself.
3. V contains e and at least two records. Then r is a bijection from
   V onto all finite subsets of V. Repeated singleton formation
   starting from e gives infinitely many different records, since
   their maximum path lengths increase.

Thus **a record of absence is forced by a first distinction** in this
model. It does not follow that absolute absence produces that record.
The empty collection, the actual record e of that collection, and
an empty domain have different logical types. Adding the empty request
to closure explicitly incurs the existential assertion ∃e r(e)=∅.

## 3. What every nontrivial realization shares

Let H be the hereditarily finite sets, formed from ∅ by finite set
formation, with r(x)=x. They embed uniquely in each model of case 3
by recursion, since each requested finite set has exactly one record.
The image consists precisely of records of bounded descending depth.
Indeed an edge reduces the remaining depth bound by one. Conversely
every finite construction has a finite bound.

Every node of height h in H is identified, even against arbitrary
other records in case 3, by its view at depth h+1. For height zero
only e has empty contents. For positive height its child types at
depth h already identify each child by induction. Equality of the
sets of types then forces identical contents and hence identity.
Views refine with depth by forgetting the last layer.

Write T0={*} and T_(n+1)=the power set of T_n. Every possible type in
T_n occurs in H. Given a requested set of child types, take one
finite representative of each and form the corresponding record.
Hence all nontrivial models have exactly the same **sets of local
views** at each finite depth, of sizes 1,2,4,16,65536,... .
These are combinatorial counts. No observation probabilities follow.

This gives a sharp test for uniqueness. Suppose each x must have
some finite depth n(x) at which its view identifies x against **all**
other records in the actual model. Since H already supplies that
view, x must belong to H. Conversely the height argument proves
that H passes. Among nontrivial models this condition is equivalent
to the whole being H up to isomorphism. Finite recognition per record
still allows unbounded complexity across the whole.

The quantifiers matter. Pairwise finite distinguishability allows a
different depth for every rival. Finite identification requires one
finite depth against all rivals of a given record. There is no
uniform depth bound on all records in either statement.

## 4. Counterexample even after excluding all directed cycles

Inside H put a_0=∅ and a_(i+1)={a_i}. Adjoin a sequence b_i for
i≥0 with contents {a_i,b_(i+1)}. There is no cycle, but there is an
infinite descending path. Each b_i differs from every finite-height
node eventually, since a view tests existence of a path of its depth.
Two b's with distinct indices differ at some finite depth, since
their finite markers differ, and a sufficiently deep view separates
both finite markers from the two infinite successors.

At each subsequent stage add one fresh record for each missing finite
set of existing nodes. Keep old contents unchanged. No cycle is
introduced. At each stage distinct child sets in the previous stage
are separated by inspecting sufficiently deeply to distinguish all
members of their finite union. This proves separation inductively
including comparisons with old records. The countable union is
closed because any finite request occurs at a finite stage. It is
a countable acyclic alternative to H. It disagrees on whether every
record belongs to some finite collection closed under taking contents.

This does not make the two models indistinguishable by *all* tests.
The matching statement concerns the spectrum of unlabelled rooted
views at each finite depth. Global quantification, an externally
named persistent record, multiplicities and measures are different
observational resources. In particular no single finite tree can
imitate b_i at all depths. For every proposed finite depth a suitable
finite tree can do so.

## 5. A strong reading of “everything compatible happens”

Here is a different uniqueness principle. Require that no proper
extension satisfying §1 can add records while keeping the entire
contents of each old record unchanged. This is maximality under
conservative extensions. It applies also when there are no records.
It fixes a unique model up to isomorphism, distinct from H.

To see this, represent a record by its entire sequence of views.
Let M contain all such sequences realizable at roots of finitely
branching directed graphs. This is a set inside the product of the
finite T_n. Equivalently, use countable rooted graphs since a root
has at most countably many reachable successors. For a sequence in
M, take the set of sequences of the children of any representative.
This set is well-defined. If one child sequence were missing in
another presentation, some finite depth would distinguish it from
all the finitely many alternatives at once. The parent views would
then differ one level later.

The resulting M satisfies separation by construction. Every finite
set of child sequences, including the empty set, is realized by
joining representatives under a fresh root. Its finite views equal
the defining sequences by induction. Each model of §1 embeds in
M by its views with its old contents exactly preserved. Conversely
M cannot have a proper such extension because any extra record
would duplicate a sequence already present. This proves the claim,
including uniqueness. For a proper image one can rename the copy
of the old model inside M to keep its members literally fixed.

This is the finite-powerset construction from [Adámek, Milius, Moss
and Sousa, Corollaries 4.43 and 4.46](https://www.mat.uc.pt/preprints/ps/p1229.pdf#page=62).
The least generated and final structures are standard. The interpretation
as two tests for the proposed principle is the point here.

Three costs accompany this strong reading.

* It tests counterfactual extensions even of an empty world. Nothing
  in §1 requires doing so. With that extra requirement, the empty
  and singleton models really are excluded without picking an
  individual existing seed.
* Keeping old outgoing contents fixed permits new records to refer
  to old ones. If both incoming and outgoing neighborhoods must be
  frozen, this embedding argument does not apply.
* It admits records without finite identification, including an
  infinite chain. It also does not license arbitrary infinite input
  sets. For instance the views of a record of {a_0,...,a_k} stabilize
  at each fixed depth as k grows. The number of distinct child types
  in the limiting views grows without bound, so no one finite input
  set realizes all those limits. Finite compatibility at every depth
  and compatibility with a single finitely branching witness differ.

Maximality and finite identification therefore cannot both hold in
the nontrivial model class. They are two proposals to discriminate,
not deductions from GENESIS. The fact that M is a mathematical
solution cannot by itself show that such a whole is instantiated.

## 6. Change just the ability to count

Keep the register sets, separation duty and nonempty closure, but
form each next view as the **multiset** of the previous views.
Distinct records can then be seen without a record of emptiness.
Start with three records A,B,C whose contents respectively are
{B}, {C}, {A,B}. At depth one C stands apart by degree. At depth
two A and B differ. All rows are nonempty.

Complete all missing nonempty finite requests in stages as in §4.
The separation proof works also for multisets. The resulting system
is infinite, has no empty-content record and even avoids self-loops,
though it contains longer cycles. Thus the §2 implication is sensitive
to how the registering operation compares indistinguishable inputs.
Allowing a counter before deriving distinguishability is a substantive
choice. No conclusion covering every meaning of registration follows.

## 7. One architecture does not settle its evolution

Even grant H. On two active records x,y consider the reversible laws

    F0(x,y) = (y, x △ {y}),
    F1(x,y) = (y, x △ ({y} ∪ y)).

Here △ is symmetric difference. The first toggles the other record.
The second also toggles the records it contains. Each rule uses only
the supplied two records and the same membership relation. Neither
calls an external clock, a chosen sequence or a fixed blank.

For either toggle set K(y), the inverse sends (u,v) to
(v △ K(u),u). Exchange conjugates the law to its inverse. If the
rank of x is at most that of y, x cannot contain y and neither can
y itself. Both outputs have second rank exactly rank(y)+1 since
their new second entry contains y and no higher-rank member. Thus
both have indefinitely growing orbits on the same starting sector.

With e=∅, x={e} and y={x}, their next second registers are {e,y}
and {e,x,y}. Any automorphism preserving membership on H fixes
everything by induction on rank. Consequently there is no relabelling
of the underlying register structure intertwining these two ordered
laws. This is a counterexample to deriving the next operation just
from this common structure, reversibility, exchange and growth.
It does not claim two PF5 outcomes for the actual OA grammar.

There is a sharp additional assumption that selects F0. Suppose a
response takes a finite collection S and one active token y from
an infinite set. It is injective in S, always changes S, returns a
finite collection, and commutes with all permutations of tokens
acting on S and y. Then the response is S △ {y}.

Indeed the stabilizer of y and S permutes the infinite exterior
transitively. Finiteness forbids any exterior token in the output.
It also permutes S minus {y} transitively, so either all of that
part is kept or none. Dropping a nonempty part would give the same
output on some distinct renamed input fixing y, against injectivity.
The membership of y must therefore flip. Conversely this flip
satisfies the conditions.

This symmetry is stronger than transporting the actual membership
relation. It forbids inspection of a token's internal relations.
For example, renaming x while fixing e and y already distinguishes
the second law from a response depending only on token identities.
On H every finite collection is available, so the argument applies
as a **separate interface restriction**. It would be circular to use
this restriction to eliminate context-dependent alternatives and
then claim that the foundation ruled them out.

## 8. Checks and the next discriminating exercise

The producer checks at 48875d32a include all 66067 directed graphs
through four nodes with loops allowed, the counting control, finite
types through depth four and 128 pairs of finite mimics and longer
continuations. The first four type counts are individually small.
The test at depth four uses all 65536 shapes. The graph enumeration
separates the closure test from the leafless collapse test since no
nontrivial finite model satisfies closure. The second script at
0623fc911 compares both dynamics and their inverse and reversal
identities. They differ on 240 of 256 inputs. Both deliberately
false controls fail as sealed. See EXPECTATIONS.md, LAW_EXPECTATIONS.md,
producer.txt and laws_producer.txt. These calculations do not replace
the infinite proofs. No independent review is claimed.

For a future experiment fix the observer's accessible relations
before choosing any evolution. Compare two active records of equal
status under an identity-only interface but with different nested
contents. Determine from the admitted couplings whether that
difference changes an actual next transition. If so, the strong
token symmetry above is inadmissible. If the difference provably
cannot propagate in the whole permitted context, quotient it with
the apparatus included. The two laws were chosen here as controls.
No empirical quantity has been consulted or inferred.
