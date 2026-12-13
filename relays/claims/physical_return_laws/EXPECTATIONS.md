# Five-position return laws, 2026-12-13

Physical producer under P-887. Data-free expectations set before testing.
Work from permutations on X={0,1,2,3,4}, independently of pending cards.
A source has position x. A receiving frame over fixed y=0 consists of an
ordering of the other four labels. Require receiver slot covariance,
even relabeling covariance fixing y, reversible maps, identity for a
null move and sequential composition. No duration or preparation weights.

Test two classes and retain the first failure.

1. Response depending only on ordered endpoints. Require reverse edges
to undo, and the L r L = r L r relation for upper shear L and r the
inverse lower shear on X. With L=(01234) and J=(12)(34), R=L J L,
r=R^-1, this is the projective level-five action. Check the permutation
model against matrices. Expect 30 edge laws before the braid check and
three after, each flat on every closed path. Plant a reversible
nonflat rule using the product of the two disjoint transpositions on
the four nonzero labels for each interior edge. The --retain-plant
control must fail at braid consistency with exit 1 and no traceback.
2. Response to the actual A5 element and the incoming position.
Check all compositions, not just the braid. Enumerate possible restrictions
to the A4 stabilizer by images of generators, then all possible values
on one arrow 0 -> 1, extending by covariance. Expect six laws in total,
three flat and three faithful on loops, and two under the enlarged S5
relabeling condition. Faithful laws agree on returns to 0, with 1,3,8
possible stabilizer elements of orders 1,2,3. Only the flat laws have
all updates even. Require a return of the entire level-five element to
identity to erase every record in this class. Count classes modulo
position-dependent covariant changes of receiver convention.
3. Separately check exact rational composition on the cyclic
three-state mixture at p=1/3,2/3,1. Expect stationary uniform state in
all cases and idempotence only at the middle test value. The proof must
distinguish stationarity from stronger hypotheses.

This tests histories with different retained data. A law resolving
only a position, an exact group action, and a microscopic history are
not assumed equivalent. No scientific premise is taken from a card
waiting on review.
