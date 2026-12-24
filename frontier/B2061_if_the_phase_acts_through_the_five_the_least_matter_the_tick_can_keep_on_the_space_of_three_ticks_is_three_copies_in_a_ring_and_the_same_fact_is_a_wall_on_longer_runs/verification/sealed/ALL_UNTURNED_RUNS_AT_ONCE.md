# Sealed before it is computed: all the runs that leave the cube unturned, taken together and each weighed by its own length (main, 2026-12-24)

The count promised to the author: "take all these runs together and count the waves there". In the sense of B2055: the regularised count of positive minus negative eigenvalues of the Dirac operator on the surface N0 of the unturned runs (the projective plane with three punctures), with a phase psi laid over them (WHERE_A_THREE_COMES_FROM.md).

**By hand, before any code.**
1. N0 has no mirror and no corner, and a cusp gives nothing (B2055, step 2: the trace of D' against the heat kernel is 0). So the count does not move with psi, except where a puncture's whole phase passes 1 (a wall) or an eigenvalue passes 0; off the walls there is no form of weight one (its degree is -1), so no eigenvalue is 0.
2. The phases off the walls form two pieces, exchanged by a sign on the odd runs, which turns the count round. So the count is +c or -c, one number c, for EVERY phase.
3. With the phase -1 at each puncture the surface can be closed by three discs without changing the count: c is the projective plane's own, 2 (1 - 2 + 3 - 4 + ...) = **1/2** for one line. For the common point's doublet, two lines: **1.**
4. In terms of B2055: the 24-fold cover splits the count over the representations of the double cover of the 24 rotations, 2 e_2 + 2 e_2' + 4 e_4 = +-1/2, where e_2 = 5/8 and e_2' = +-1/8 are B2055's two numbers and e_4 is the one of the four-dimensional representation. So e_4 is one of -1/8, -3/8, -1/4, -1/2.

**So the count is one, not three, for every charged piece.** That version of the idea is dead if this holds. *It fails* if the sum over the runs gives anything but a half (within 0.01) for one line.
