# EXPECT — Q0130 (sm2; refiles Q0020), written before any run

Q0020 was returned under K4/K10 because frame C was given only by reference. This refile writes frame C out in full
(pinned to B1945's determinant_law.py and cusp_mixing.py on main) and states every case.

**What I expect to recompute.** Main's frame, written in beside my scripts, generalised to one point (a, b) of any order
and all three sectors, with the card's explicit end L. That is the same code path as B1945's parts (B1940's frame_mp is
the extended-precision copy).
- **SM-C23:** T, S and M covariance, (tau, v, L) → (g tau, v g^-1, L + ln|c tau + d|), of the 15 invariants at the 3
  named moduli and 20 named points, within the card's 1e-40. Also the three plants breaking: the unmoved point, the
  unshifted end and the wrong action.
- **SM-C24:** at x = 13/100, y ∈ {30, 40, 50}, L = 22493/10000, over all 288 order-30 pairs:
  - the 240 with 5 | den(a) are aligned (min |V_kk| ≥ 9/10 at y = 50), hierarchical, and converge to one 1/60-grid
    9-tuple on 30–40 and on 40–50;
  - they fall into 12 classes of sizes 5 × [6,6,6,6,4,4,3,3,3,3,2,2];
  - none of the 48 others converges.

**Expected verdict: ACCEPT**, if the covariance and the census reproduce. B1945's code is main's, and the card's
numbers are claims about it.
