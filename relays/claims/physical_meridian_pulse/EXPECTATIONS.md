# Algebra checks · 2026-12-20

Read DESIGN.md at 993bc889b. Ordinary producer tests, no data or
physical simulation. First execution only after the source is committed.

1. Build the meridional weights on the thirteen using field pairs
   modulo sign. Spin lift in the six two-planes gives multiplicities
   (12,13,13,13,13) on 64. Expect 24 fixed and 104 nonfixed directions
   in the odd complexification. No earlier positive scalar geometric
   power than five. After five turns expect only +1 for geometry and
   +i,-i in equal numbers after joining, up to signs for spin.
2. In the real rotation plane check both spin signs, inverse and
   common frame transport. The first and second image amplitudes
   are a unit two-spinor and i times it. Expect temporal expectation
   zero versus absolute value two in the spectator normalization
   J²=-I. Omitting the second image or using its real in-phase
   coefficient gives zero on this component.
3. Check the spinor time/spatial current identity against literal
   Hermitian Pauli vertices on a compact cross-product Lie algebra
   for every four-tuple in a five-vector grid. Expect equality
   of spatial norm squared to four times the sum of all six bracket
   squares, and the temporal bound. The finite sample cannot
   substitute for the general Jacobi proof.
4. Two distinct rational unit directions, also with reversed signs,
   give rank-one null matrices with jointly full span. Check
   coincident directions as the rank-one control.

Run check.py for four DECISIVE lines. With --erase-sheet require exit
one and "lost the quarter-turn on the odd bundle". Preserve all failed
outcomes. Finite checks do not test local PDE existence, the source
construction, or any physical identification.
