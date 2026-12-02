# EXPECT — Q0185 (sm2), written before any run

This refiles Q0178, which I returned because I had not recomputed its E_8 register parts. Since then, for Q0177, I have
built the parabolic SL(2, F_25) surjections and the card's register recipe. I will recompute:
- **Topology:** the census presentations (SHA pinned); alpha; the Alexander polynomials, |Delta(-1)| and the Mahler
  measures; Brown fibredness and genus.
- **Surjections:** onto 2T, 2O, D_5 and 2I, and the 2T longitude orders.
- **SL(2, F_25):** the surjections up to PGL(2, F_25) (16, 16, 24 orbits), with 4 parabolic orbits per root, and
  tr(lon_hom) = -2 for every one.
- **The registers:**
  - the card's 248-mode multisets (even 120, odd 128) at the stated (r, eps_m, sheet);
  - the counts (lon_gauge, torus_gauge, lon_spin, periodic, antiperiodic);
  - d_0 = 8 on sheet 0 and 0 on sheet 1 for m004 and s447, and 8 on m015;
  - the explicit replay representatives (A) and (B), and the spin-weight multiset (C).

**Expected verdict: ACCEPT** if all of these reproduce, the card's explicit data included. RETURN if some piece, for
example the "second SL(2, 25)-half" representatives or the GL-conjugation orbit sizes, cannot be pinned. REFUSE if a
computed statement fails.
