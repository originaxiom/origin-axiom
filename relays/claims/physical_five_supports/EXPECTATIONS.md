# Shared-source transport test, 2026-12-13

Physical producer, P-887 stages I–II of b90b278ea. Data-free continuation
of b82a92c38. Frozen targets for a producer check, no independent verdict.

Use all ordered anticommuting pairs of determinant-one matrices over F5
squaring to -I. Let support mean the quaternion subgroup they generate.
Append a letter by Nielsen substitution and inverse conjugation by the
same letter's matrix mod 5. This is the change of a map from a based free
group to the level-five group under change of both coordinates. Whether
the two actions must meet this way is the question. Retain ordinary
substitution as an alternative and avoid inferring physical evolution.

Check all frames and both letters. Expect 120 frames on five supports,
one orbit under the combined action and five separate 24-frame orbits
for substitution alone. The fourth power of L should keep the abstract
frame while cycling the five supports. L^(-4) R^4 L^(-4) should fix
exactly one support. Its five translates should separate all five by
the return of each endpoint up to sign. Check the whole source set,
including the inverse reset. Expect moving the entire probe with a frame
to preserve the answer.

For every pair of frames classify the commutator of their coordinatewise
product by actual conjugacy in SL(2,F5). Expect common transport to
preserve its class. Expect central outcomes exactly for equal supports.
Recover the six Q0106/B2000 channel multiplicities as class sizes in the
histogram, orders 1,2,4,6,10,10 with counts 1920,960,1920,5760,1920,1920.
Do not merge the last two classes by matrix trace mod 5. No acceptance by
floating tolerances. No three-body or spectral calculation.

Run check.py and its --omit-transport control. For the control remove
the target action while keeping both letters and the full frame set.
Require exit 1 without traceback at the orbit comparison. Failure on any
target of the ordinary run is a first failure to retain. A pass tests a
finite representation and a conditional interrogation, with no input
reduction or selection of the physical coupling asserted.
