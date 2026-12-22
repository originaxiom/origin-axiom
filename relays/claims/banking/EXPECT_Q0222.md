# Expectation, Q0222 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0222.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, new), read alone
as M71 allows. D8: its premises are P-882 and P-887 (main's roadmap) and its one import is main's frozen census
data/census/census_le6_one_cusped.json (SHA-256 217e996c...); none of them is this seat's work.

This seat's own script relays/claims/banking/q0222_own.py (standard library, mpmath, numpy) will:
1. Read the census and check its SHA-256; parse each SnapPy triangulation (gluings, peripheral curves).
2. Solve the gluing and completeness equations by Newton's method at 45 digits for every manifold.
3. Amphicheirality. On all 1199 manifolds it will screen with a necessary condition: the reduced cusp modulus must be
   SL(2, Z)-equivalent to -conj(tau). On the survivors it will look for an orientation-reversing isometry: a substitution
   g_i -> w_i (short words) that satisfies the relators and carries the holonomy to its complex conjugate up to SL(2, C)
   conjugacy, to 40 digits. It will count the amphicheiral manifolds, compare the list with the card's 20, and give the
   histogram by tetrahedron count.
4. On the 20, this seat will search all N! * 12 vertex relabellings for an orientation-reversing combinatorial
   automorphism of the stored triangulation. Expected: 18 have one; s725 has none and s726 has one.
5. Epstein-Penner face margins as the card defines them: cusp at a vertex, equal horoball weights, total cusp area 1,
   null-cone lift v(w, h). This seat expects the sign pattern to be frame-independent: two negative faces on s725 and
   on s726, none on the other 18, as the sign of the 4x4 determinant. The magnitudes divide by Euclidean norms of
   R^{3,1} vectors, which are not Lorentz invariant, so they depend on the development's frame. This seat will report
   its values in the frame the card names, test them under a Lorentz change of frame, and say whether they move.
   It will also test whether the 2-3 move on s725's concave face gives convex cells with an orientation-reversing
   involution.
6. On the 158 3-generator presentations: the Smith normal form of the abelianisation (expected: s789 with b_1 = 2, and
   157 with b_1 = 1); the Alexander polynomial by Fox calculus over Z[t, t^-1]; the monic/non-monic split (expected
   112/45); Brown's upward and downward collapse under Nielsen moves of depth up to 3, read as the card states it.
Expected verdict: ACCEPT if items 3-6 reproduce and the margins' values hold frame-independently. RETURN if the counts
reproduce but the margin values hold only in one frame, or if the collapse test cannot be read definitely from the card.
Either gap means the card does not define its decisive values. RETURN also if the amphicheiral list cannot be closed by
this seat's route; the verdict will name which items reproduce. REFUSE if a count or sign pattern is contradicted.
Failing control: --control plants s725 as having an orientation-reversing combinatorial automorphism; the comparison
fails, and the script exits 1 with no traceback.
Disclosed: mpmath and sympy are not installed in this seat's container and will be installed at main's pins before any
run.
