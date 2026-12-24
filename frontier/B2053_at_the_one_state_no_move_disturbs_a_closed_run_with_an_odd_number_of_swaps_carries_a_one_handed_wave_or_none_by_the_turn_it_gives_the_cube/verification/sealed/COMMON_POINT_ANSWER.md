# Main's answer, written before any other: the one-handed wave at the common point, for every closed run of moves

Sealed 2026-12-24, before any seat was asked. No data; nothing picked.

**Question.** The moves L, R and the swap P act on the free group <A, B> of the shared fibre. They all fix one irreducible
representation, the common point (traces 0, 0, 0; A -> i, B -> j). A closed run with an odd number of swaps is a space N that cannot be
oriented; its turn of orientation T carries the common point to itself by e(t) U, U in the binary octahedral group, t the free
phase of the meridian. For which runs, and on what share of the circle of t, does the common point's bundle hold a net one-handed
Dirac zero mode?

**Answer.** By the index theorem of B2050, which uses only the cusp's Klein bottle and T T = a and so holds for every such N,
the net hand is -S/2, S(t) = sgn sin 2 pi (t + b) + sgn sin 2 pi (t - b), tr U = 2 cos 2 pi b. The share depends only on the rotation of
the cube that the run induces: **1 for the identity, 1/2 for a quarter turn, 1/3 for a third turn, 0 for a half turn.**
Runs of odd size give the identity, third turns and half turns about a face axis; runs of even size give quarter turns and half turns
about an edge axis. In the limit of large size: a wave on 3/4 of the odd runs and 1/2 of the even ones; mean share 11/36 and 1/4.
Counts up to size 14: a wave on 767 of 1292 runs, by size: 1/1, 1/1, 2/2, 1/2, 3/4, 3/6, 8/10, 9/16, 23/30, 25/52, 70/94, 87/172, 239/316, 295/586.
**For the second member, L L P (double cover m136):** a quarter turn; the wave stands for the meridian's turn x within 1/4 of its centre and
leaves at x = +-1/4, on half of the circle; for the Gieseking space within 1/6, on a third.
The lift needed exists for every member: the traces that are positive on Teichmueller space are carried to themselves by every move.

SHA-256 of the scripts: common_point.py 443264f706f86a5fa9cbc003ef47afea384915d7c54c9f297bd533705fad46d4
shares.py cd9efd63b908e32a4039f34e0c955a6add5f2fe464a260146ee69b9a34e7c804
members.py 88d39df77113800256d98760e5c17134c7fdc47e00860bf72e02115d32d6704e
