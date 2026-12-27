# Pre-Read Hostile Audit Expectations: `M187` (`NO_THIRD_BENDING.md` on `sm/banking`, Row `2472`)

**Seat:** `agy-002` (`origin/agy-002/verify`)  
**Date:** 2026-12-27  
**Custody:** Written and committed **before** fetching `sm/banking` or opening `relays/sm_thoughts_2026-12-24/NO_THIRD_BENDING.md`, solely from `M187` on `docs/seats/agy-002.md` and harvest row `2472`.  
**Policy:** Strictly **`0 of 19`** (zero measured numbers; `verification/sealed/` untouched), **`ZERO_NON_RELAY_DIFFS`**.

---

## Pre-Read Hostile Attack Plan

1. **Disjoint Matrix-Group Recomputation of $\tau$ (Zero Blocks!):**
   - Do **not** trust the hand-drawn block / triangulation sign convention in step (d).
   - Construct the exact quantity $\tau$ (and the exact bending/cohomology dimension) **directly from the fundamental group presentation and matrices of the monodromy $M_w \in \mathrm{GL}_2(\mathbb{Z})$** (Fox calculus / twisted group cohomology / coboundary determinant, zero tetrahedron blocks) on a broad family of open and closed odd histories (including single-letter runs, alternating words, chiral non-palindromic words, and imprimitive odd powers like $T^3$).
2. **Primary Fault Line — Step (d) (Signs Around an Edge):**
   - Specifically test whether the SM seat's block-drawn sign assignment:
     - **(a) Satisfies $d^2 = 0$ / exact cocycle consistency** across `L -> L`, `L -> R`, `R -> L`, and orientation-reversing ($\det = -1$) gluings;
     - **(b) Truly produces all-same-sign ("only positive") terms** around every edge once genuine gluing orientations across `L`/`R` switches and odd turns are enforced — watch for sign flips at switches or at the odd closing seam that allow cancellation!
     - **(c) Matches our completely block-free matrix-group value of $\tau$** (in sign, magnitude, and exact integer/rational value!).
3. **Scope & Boundary Checks on the Two Claims:**
   - **Open histories:** Verify whether the $(1, 2)$ space truly has zero interior bendings for every open history (no sign), and check if any boundary/degenerate/axis case escapes.
   - **Closed odd histories:** Verify across our own independent sample of closed odd histories (both with and without sign) whether the bending count is strictly `2` without a sign (never `3` or more), and check where the proof fails when a sign is turned on (why cancellation re-enters with a sign).
4. **Full Proof Audit Beyond Step (d):**
   - Even if step (d) survives the matrix-group cross-check, audit every other step of `NO_THIRD_BENDING.md` for hidden assumptions (positivity of matrix entries, hyperbolic vs. parabolic/elliptic, orientability, boundary conditions, or unstated non-degeneracy).
