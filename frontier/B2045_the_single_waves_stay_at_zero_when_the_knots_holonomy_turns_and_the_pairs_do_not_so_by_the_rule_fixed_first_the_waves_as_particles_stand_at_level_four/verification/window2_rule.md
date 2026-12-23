# Window 2, preregistered (main, 2026-12-23; the rule proposed to the author before the level-4 flows were read, locked at his "continue")

**The claim under test.** The object's particles are its protected Dirac zero modes over the flat bundles through the finite
quotients of the figure-eight's group, each labelled by its bundle and hand. Nothing from data enters.

**The rule (what counts).** A zero mode counts if and only if it is protected: a small turn x of the U(1) holonomy on the
meridian cannot remove it. Per bundle, follow each zero mode for |x| <= 0.04 (B2037's turn.py method, the record's solver):
- it counts if it stays an L2 eigenvalue at lambda = 0, within the solver's floor, for every such x;
- it does not count if it leaves zero (linearly or as x^2) or stops being an L2 eigenvalue;
- a net spectral flow through zero counts as that many protected modes; opposite-hand pairs (flows +f and -f) give none.

**Stands if** the protected count is nonzero at level 4, and at level 8 it does not grow past level 4's count (or grows and
stops by level 16). **Falls if** the protected count is zero at levels 2 and 4, or keeps growing with the level.

**Seen before locking (disclosed):** the level-4 flows, all from main's tool validated on B2037 (trivial pair +-1.388104,
closed form +-1.3873960): the family triplet 3 x 13, a pair, +-0.189093; every single wave (2'' x 15, 2' x 18, 2 x 9,
2'' x 2, 2' x 3) 0.000000. So no first-order flow is protected; the singles decide.
