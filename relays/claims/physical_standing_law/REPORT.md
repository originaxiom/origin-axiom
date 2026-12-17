# Can a standing relation require change?

Physical · 2026-12-17 · producer proof for review · 0 of 19.
Plan 66d980fa4. Candidate upstream model. No amendment to GENESIS.
No data, calibration, physical clock or experience assumed.

**Result.** A single symmetric condition on overlapping triples admits
both earlier rival updates and determines all the alternatives in the
specified class. On the nonempty live model every complete history
has a middle of one or two records and grows without bound in both
outward directions. No next move or preferred future is selected.

A weaker test gives the important boundary. If a change must identify
its actor, the only actor that could be silent on this same domain is
the empty-content record. Keeping *all* compatible alternatives there
allows both a static history and changing ones. Even then every history
containing a nonempty record grows without bound in at least one
direction. Whether there is any history at all is a different question.

## A–B. Records, changes and the cost of keeping alternatives together

Work in ordinary mathematics. Allow an empty domain V. A record y has
a finite set r(y) of contents in V. Require every nonempty finite set
of records to be the contents of some record. Start with a common view
p0 and put p(n+1)(y) = {p(n)(v) for v in r(y)}. Distinct records must
differ at some finite depth. Repeated equal types count only once.
Equal rows would give equal views, so r is injective. If no row is
empty, induction gives one common view at every depth, hence at most
one record. A lone self-containing record passes these tests. With
two distinguishable records there is a unique empty row e and r is a
bijection onto all finite subsets. The record e is different from an
empty domain.

Write A(y) for everything reachable down one or more content links.
A footprint D is a finite set of names whose membership changes.
Assume a family M(y) of allowed footprints for each actor y.

1. Each family is nonempty and finite. This lets the whole family be
   represented together using the same finite-set mechanism once all
   finite rows exist. The latter representability is an extra demand.
2. Support is confined to {y} ∪ A(y).
3. For any D in M(y) and a in A(y), D △ {a} is in M(y). Thus nested
   details may be changed independently. This is a substantive freedom.
4. Live version only. The empty footprint is forbidden. This excludes
   local zero change, while allowing complete undo of an operation.

The condition on three positions is

    r(x) △ r(z) ∈ M(y).

There is no orientation here. Symmetric difference, the role of the
middle record and the support convention are modelling choices. They
do not follow from the mere existence of distinctions.

**Classification.** Finiteness of the family implies A(y) finite by
toggling each different a once from one fixed D. A cycle through y
would place y inside A(y). All members of D could then be toggled off,
contradicting 4. Without a cycle every D must contain y by the same
argument, and from one footprint condition 3 generates all the rest.

    M(y) = { {y} ∪ S for S ⊆ A(y) }.

This proof of acyclicity and the formula with *finite* S also works
with infinite families. Given 1–4, any inhabited domain has no
singleton self and must contain e. Every record now has a finite
acyclic past. Unfold the contents recursively. The unfolding is
injective by finite-view separation and gives every hereditarily
finite set by induction from e and row closure. Conversely these sets
H with r(y)=y separate at finite depth by unfolding beyond their finite
heights, and realize every required row and family. Every isomorphism
on H fixes every record by rank induction. Thus the empty model and H
are the only possibilities up to isomorphism.

Maximality against extensions preserving old rows and families would
exclude the empty model. It extends to H, and every self-embedding of
H preserving rows is onto by the same induction. This extra requirement
can select a mathematical structure. It supplies no occurrence of it.

**Price checks.** Allowing no responses makes the empty family pass
the other local tests. Removing support permits, for example, adding a
fixed outside tag to every footprint at e. Dropping independent toggles
permits either singleton menu D={y} or D={y} ∪ y throughout H. Both
are already included in the live law, with different outputs when y
is nonempty. For each deterministic choice D(y) the pair map
(x,y) ↦ (y,x △ D(y)) has inverse (u,v) ↦ (v △ D(u),u). The union
is a relation, with no deterministic branch rule inferred.

**If only individual possibilities must fit.** Here is an explicit
larger rival without finite families. Start with H and new names b_i
for every integer i. Give b_i the child b_(i−1), and also e precisely
when i is a negative square of a positive integer. Close in stages by
adding a fresh name for each missing finite row over the preceding
stage. There is no content cycle. Each b_i has infinite descent and
is distinguished from H by arbitrarily long paths. Its finite views
read the marks backwards to any finite length, since the spine child
has a child and e has none. No two backward tails coincide. Equality
would give an eventual nonzero period in the negative direction, at
odds with infinitely many marks with unbounded gaps. New distinct rows
over already separated names separate at a finite depth by taking a
common distinguishing depth for their finite union and going one step
further. Deeper views determine shallower ones by truncation. This
argument includes all old rows at the stage. Every finite subset of
nested names can be toggled, so all individual responses exist.
The b_i themselves form a complete history. The two neighboring rows
differ by b_i, b_(i−2) and possibly e, with the latter two in A(b_i).
It has no finite-rank middle. The marks construct a rival and are
not inferred. This defeats a universal middle without joint finiteness.

## C. A law on histories, without a supplied direction

Now use H. Supply overlap of consecutive triples along a two-sided
chain. Integers only index adjacency. The existence of such an
arrangement is an additional question beyond the condition on triples.
Every pair extends in both directions, for instance by repeatedly
using {y} at the middle y. Every allowed triple likewise extends.
This is an existence proof, not a prescription of an actual trajectory.

Let h(e)=0 and h(y)=1+max h(a) over children of nonempty y. Exactly
one neighbor of y contains y. Thus one neighbor has greater rank.
If h(x) ≤ h(y), x cannot contain y and z must contain y. Every other
member of z has lower rank than y, by support and the bound on x.
Consequently h(z)=h(y)+1. The same argument reads backwards.
Take a minimum of the nonnegative integer ranks along the chain.
There can be a tie with one neighbor only. For two adjacent minima, both
outward ranks increase by exactly one at each step. For a unique
minimum y, both immediate neighbors have equal rank above it. Indeed
the footprint changes nothing above rank h(y), so unequal neighbor
ranks strictly above h(y) are impossible. The first jump need not be
one. Put y=e, x={{e}} and z=x △ {e}. Ranks are 2,0,2 and the triple
extends. Higher singleton towers give any first jump. Beyond those
neighbors the increments are exactly one. This proves the middle
claim and rules out periodic histories. Reading backwards still
satisfies the same law. There is no globally selected time direction.

### How much is already forced by identifying an act?

Keep H fixed. Replace 4 by disjointness of different actors' menus.
This asks whether a given footprint identifies the actor when an act
is known to have taken place. It does not require distinguishing
acting from doing nothing.

For each y, independent toggles give exactly two possible orbits,
the subsets of A(y) and those same subsets with y adjoined. A menu
can contain either or both. Every nonempty y has e in A(y). Its
first orbit would contain both ∅ and {e}, colliding with any possible
menu at e. So every nonempty actor has exactly the live menu. Distinct
live menus are disjoint because their unique highest-rank member in
each footprint is the actor. Exactly three menus survive at e,

    {∅}         {{e}}         {∅,{e}}.

All three work. Ordered by inclusion on this fixed domain, the largest
compatible law admits *both* choices at e. A constant history exists
exactly when the empty footprint is offered there, and only the
constant e history works. Any history containing a nonempty record
has a higher neighbor there, hence a tail of unbounded unit growth in
that direction. Even the silent-only version has changing histories.
Every pair extends by a fixed legal footprint per actor. Identity on
the toggled contents need not mean an idle pair transition, since
(x,e) goes to (e,x) when the footprint is empty.

There is a useful test for proposed reductions. If two alternatives
at the same actor differ on just one name a, require that singleton
difference to be executable itself. At y={e} the difference {e}
then rules out the silent-only menu. The mixed menu still passes, as
does the live menu. Even this extra composition test cannot exclude
stasis. Counting an idle operation as a separate identifiable source
of the empty change would exclude it, precisely by charging the
distinction in question. Disjointness alone does not earn it.

**What observing composite operations loses.** On a common target
record consider translations T_D(x)=x △ D, forgetting which actor
applied each translation. Under all three laws *every* finite change
is a product of exactly two permitted translations by nonempty actors.
For a requested finite set D choose y=D ∪ {e} as a record in H. Then
D ⊆ A(y), and the two footprints {y} and {y} ∪ D belong to its menu.
Their symmetric difference is D. This includes D=∅ by repetition.
Conversely any such product is a finite translation. The same equality
holds for any fixed length at least two by prepending arbitrary legal
translations and correcting the residual in the last two.

Hence the set of possible resulting target maps at each such length
cannot identify the rule at e. This concerns common-target composition
with repeated actors allowed. It does **not** describe two consecutive
overlapping triples, where the target and actor exchange roles.
Retaining that exchange distinguishes the laws. At (e,e) the next
pair can only be (e,e) under the silent law, only (e,{e}) under the
live law, and either under the mixed law. Observability of a difference
between laws still provides no reason to adopt one of them.

## D. Retention, use and where direction comes from

When x ∈ y, all contents of x lie in A(y). Symmetric difference by
x permutes the subsets of A(y). Thus the permitted z are exactly

    z = {y} ∪ S,     S ⊆ A(y).

Only y is needed now. Its contents include the earlier record. This
regime holds after a nondecreasing pair has produced a new record
containing its middle. In particular it occurs on both outward tails
of every live complete history. Changes to S persist. Each z retains
y as its unique highest-rank child. Two different choices at y force
disjoint sets of next children since each next child identifies its
parent. No external blank, comparison with the lost input, or schedule
is needed for this restriction on the future. There is no derivation
of which child occurs. This proves structural use via possible
successors, with no claim to a self-aware agent.

Equivalently draw an edge from y to z if A(z)=A(y) ∪ {y}. This forces
y to be a direct child of z, since an intervening child above y could
not lie in A(y). It is equivalent to the displayed rule. This forest
is definable from contents alone. Parent uniqueness and finite rank
give a unique root per component. This is the ascending relation,
not every triple in the original law. At e the forest gives {e} as
a child, compatible with the triple (e,e,{e}) in the live law.
Other roots exist, for instance the set whose members are the two
rank-two records {{e}} and {e,{e}}. Neither is above the other.

Starting with m nested names, each step adds one to m. At t steps
there are exactly 2^(mt + t(t−1)/2) distinct endpoints from that
source by multiplication and parent uniqueness. The whole rooted
forest, its possible edges and its fixed paths are distinct objects.
Weights, simultaneous physical realization, and interaction between
different paths have not been obtained from this count.

## E. How much survives at the grammar interface?

Use only the component rooted at e for this comparison. At depth n
the most recent record is mandatory and the earlier n−1 links are
optional. The final record reconstructs the whole path by parent
recovery. At depth n there are 2^(n(n−1)/2) distinct records in this
component. No fixed number of binary moves per edge can be faithful
at all depths, since the number of successors is unbounded.

Read optional links in increasing rank within each step, preserving
the blocks of lengths 0,1,2,... . This gives all binary strings at the
triangular lengths and all infinite binary sequences on infinite rays.
The initial empty block needs the rooted convention to distinguish
depths zero and one. The stream alone does not supply a new move at
that edge. Assign absence to L and presence to R, acting on the left
in chronological order, with L and R as in GENESIS §2,

    L = [[1,1],[0,1]],    R = [[1,0],[1,1]].

Positive words are distinguished by their full based products. The
last applied letter L makes row one dominate row two componentwise
with strict inequality somewhere, R the converse. Subtract the smaller
row and iterate. The identity has incomparable rows. Thus every word
is recovered exactly. Every finite positive string occurs as a prefix.
A prefix ending inside a block need not represent a complete record.

This interface retains the frame, block boundaries and the link
convention. Discarding the frame can identify LR and RL by conjugacy.
Exchanging L and R with both coordinates transported is a change of
description. Reversing the order of links inside a block is another
available code. Nothing here distinguishes unit shears from, for
example, L squared and R squared, which are also faithful by letter
doubling, yet give trace 6 instead of 3 on the corresponding two-letter
product. They are rival representations of the bits, outside the
unit-shear postulate. Hence this test does not select that postulate.

The inverse product undoes a known block on a framed matrix state.
That operation does not implement arbitrary
inverse moves as forward growth in this forest. In particular a
nonempty forward path cannot return to its original rank, whereas a
move and its legal inverse can restore an entire based matrix state.
The full signed grammar and its measuring data remain unearned.
No exclusion of other translations is intended.

## F. Evidence, limits and reopening

- Expectations and check.py sealed at b58a4d5b3. The 66082 family
  masks include the degenerate zero-name test. The disjointness test
  covers the first four actors. Reversal and rank checks cover 2224
  triples across 256 inputs with unrestricted outputs. The path test
  from x={e}, y={x} finds 16384 distinct endpoints and 16 words
  of direct grandparent membership with 1024 lifts each. The silent
  control deliberately checks the constant triple at e.
- Supplemental expectations and blocks.py sealed at 58f495837.
  Through six steps from e, 33867 paths across depths one to six
  round-trip from the tip. At six, 32768 distinct tips and products
  collapse to 32 strings with 1024 lifts each under the single-bit
  projection. Both false demands failed as predicted. See producer.txt
  and blocks_producer.txt for exact output and hashes. These are
  producer checks. The infinite statements require the proofs above.
- The standing relation supplies no choice of law outside its
  hypotheses. Its strongest positive is that a static specification
  can require internal differences across every complete realization
  in a model. Logical compatibility does not enact the structure.
  Even maximality among domains and maximality among response menus
  answer different questions. The latter preserves a static option.
- The mathematical substrate has standard antecedents. For context
  on finite powersets see [Adámek et al., Corollaries 4.43 and
  4.46](https://www.mat.uc.pt/preprints/ps/p1229.pdf#page=62).
  The two directions here concern rank alone. No cosmological dynamics
  from [Barbour, Koslowski and Mercati](https://arxiv.org/pdf/1409.0917)
  enter the argument. No priority claim.
- Reopen on a missing footprint orbit, a merging ascending branch,
  an inability to extend a legal triple, or a bridge preserving all
  the missing operations. The immediate question is whether an
  independently justified requirement on *overlapping* acts rules
  out the static pair, while leaving full undo available. Test it
  on the mixed law first. Mere common-target reachability cannot.
  This question, any physical occurrence, and experience stay open.
