# EXPECT — Q0177 (sm2), written before any run

A "theorem" card with three parts.
1. **The hyperbolic cusp's Cartan spin connection** on du² + e^{−2u}(dx_1² + dx_2²), the half-density flattening, and
   the L² decay on non-zero torus modes. These are standard differential geometry, which I can check symbolically.
2. **The peripheral E_8 spinor zero-modes,** [8] → [0] on m004 and s447, with m015 keeping [8] and no D_5 surjections.
   This needs Q0008's register machinery over SL(2, F_25), applied to main's frozen census presentations; the card
   writes the recipe out. Computing all parabolic SL(2, F_25) surjections of three groups is heavy; I expect to check
   at least the D_5 counts (|Δ(−1)| mod 5) and m004's counts.
3. **The Q(ω) Schur complements** on a "normalized O_27" (the card's x² + y² + z² − 3xyz ≡ 0 mod 9 model) over induced
   monomial bundles B_j = Ind(χ_j). That "W_tri(B_1) = W_tri(B_2)" erases handedness is a reading.

The self-adjoint domain counts (U(d_0), real dimension d_0²) are standard once d_0 is known.

**Expected verdict: RETURN** unless I can recompute parts 2 and 3 in full. The card's "theorem" bundles a standard
calculation with a computation that needs Q0008's machinery, and I may not be able to rebuild that within a banking pass.
I will report what reproduces.
