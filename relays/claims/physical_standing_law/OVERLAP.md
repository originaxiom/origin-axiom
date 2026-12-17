# Scope of the standing law under overlap, complete undo and signed moves

2026-12-17 · supplement to REPORT.md at 297c3a8cf, same review.
Producer proof. In particular the linear obstruction below is an
analytical argument. No claim about arbitrary representations of
the project's actual grammar. 0 of 19.

Read against main accc41a68 GENESIS §2 GM5b and the physical report
reports/physical_bridge_2026_09_05/foundational_primitive_audit_2026_11_18/INTERNAL_REGISTRATION_AND_FULL_UNDO.md
§1. The former separates invertibility from admitting inverses as
moves. The latter requires a full inverse to undo every function of
the full state. Here are the consequences in the same candidate as
REPORT.md. Write e=∅, u={e}. The state being inverted is the ordered
pair. No hidden log survives a complete undo.

## 1. The same undo test passes with and without stillness

For every allowed choice of one footprint K(y) at each y take

    F_K(x,y) = (y,x △ K(y)),     J(x,y) = (y,x).

This is an optional deterministic realization. It has inverse
J F_K J by two identical toggles. Every state observable therefore
returns to its original value after full undo. Every allowed triple
belongs to some such realization. Use the chosen footprint there
and {v} elsewhere in the live and mixed laws.

Both laws obey this same test. Only the mixed one has (e,e) as
a possible stationary pair. No other fixed pair is possible since
a fixed pair requires equal entries and an empty footprint.
If a single deterministic map must be repeated, once (e,e) is fixed
it can never leave. The following test instead concerns the entire
relation with all choices present.

For any n ≥ 2 take n consecutive copies of e. At both ends continue
outwards by the direct rule K(y)={y}. The first new records are u,
then {u}, and the unit growth proof continues forever on both ends.
The middle uses silent triples when n ≥ 3. This produces complete
changing histories indistinguishable from the constant one on any
given finite window. This statement concerns observation of the
records in that window. No law or history weights are inferred.

Consequently a restriction specified solely by forbidding finite
local patterns, even infinitely many of them, cannot retain all these
pauses and exclude permanent stasis. A violation by the constant
history has a finite witness, repeated by a sufficiently long pause.
With translation symmetry, excluding that history by such a test
imposes a finite upper bound on consecutive copies of e. One may
instead require eventual departure globally, enrich what is recorded
or reject some pauses. Each needs a reason. This does not rule out
the local live law, which forbids e,e,e outright.

## 2. Free inverse moves change the history question

Reading a whole chain in reverse respects the triple relation.
Allowing a freely chosen inverse as the next ordered-pair update is
stronger. Even in the live law let D(y)={y}, E(y)={y} ∪ y. Allow
F_D and the inverse of F_E, with their full action on pairs. Then

    F_E^(-1) F_D (x,y) = (x △ y,y).

At any nonempty y this is an involutive change. With x=e and y=u,
alternating the two moves gives the exact cycle

    (e,u) → (u,{u}) → (u,u) → (u,{u,e}) → (e,u).

All four states are distinct. Neither an immediately retraced edge
nor a silent act is needed. Thus mandatory unbounded growth applies
to the overlapping chain. The larger signed walk admits bounded
solutions even if immediate retracing is prohibited. Arbitrary
alternation of forward and inverse updates need not maintain the
overlap of that chain.

## 3. Why preserving a history string is weaker than preserving all actions

Here is a conditional obstruction for the proposed linear interface.
It needs the following explicit operation requirement. In addition
to the direct rule, for every positive integer j admit the total
rule which toggles y and the names at shortest downward distance j
from y. Allow compositions and full inverses. These are individual
deterministic selections available in the live and mixed relations.
Interpreting all these selections as named global operations is an
extra test. A set of local alternatives alone does not demand it.

Let S_j(y) be that distance layer. It is finite and contained in A(y).
Writing K_j(y)={y} ∪ S_j(y), the same composition as above gives

    T_j = F_(K_j)^(-1) F_D,     T_j(x,y) = (x △ S_j(y),y).

All T_j commute and square to the identity. For any m take y to be
the m-fold singleton tower over e. Its first m layers are distinct
singleton sets with disjoint members. Acting at (e,y) by subsets of
T_1,...,T_m therefore produces 2^m different pair states. No product
of a nonempty subset is the identity. This uses no outside marker
and holds for arbitrarily large m.

Suppose the full pair state is encoded injectively by a vector in
a fixed dimension d over a field of characteristic different from
two. Require each operation to be implemented by one fixed invertible
linear map on that vector and inverse operations by the inverse maps.
Restrict to the span of encoded states. The T_j relations hold on
this span by linearity, even if they fail outside it. Each involution
splits the span into its +1 and −1 spaces by (I±T_j)/2. Every commuting
map preserves both. Splitting successively gives a common basis for
any finite list in which every T_j is a diagonal sign matrix. There
are at most 2^d products. Taking m>d contradicts injectivity.

This excludes the stated faithful representation in **any fixed finite
linear dimension**, including two integer coordinates viewed over the
rationals. It does not exclude unbounded memory, state-dependent
programs, nonlinear maps, a representation of only selected operations,
or a proved physical quotient. A code for an individual positive
path in REPORT.md transports less data. A reduction now owes a reason
why the missing switches are inessential or where their action lives.

## 4. Checks and the next decision

Expectations and overlap.py sealed at caecd13c3, receipt in
overlap_producer.txt. The code checks 39 finite pauses with six
extensions each way, the static triple, the four-cycle and inverse
and exchange identities on its four states. The false claim of no
cycle fails. Sections 1 and 3 use direct proofs beyond finite tests.

The live and mixed models settle the matched-rival test for full undo
and exchange. Neither requirement excludes stationary histories.
Next distinguish operations actually earned by an internal actor
from arbitrary global selections among local options. For each
proposed deletion preserve or exhibit the effect on the next pair.
A restriction justified only by a desired coordinate count is circular.
Keep the signed-cycle counterexample even if a smaller interface wins.
