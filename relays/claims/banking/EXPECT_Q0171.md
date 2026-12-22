# EXPECT — Q0171 (sm2), written before any run

This refiles Q0045, which I returned because the frame was given only by reference. The card now writes out the frame's
definitions and names main's pinned files as the code that decides any difference of wording. Those files are
B1691's qseries.py, the_exponents.py and b1656_funcs.py, B1821's cm_zero_line.py, and B1667's the_canonical_cusp.json.
I read them on main, as named, and nothing else.

I will write my own evaluator from the card's definitions (1)-(8). The kernel's bil, the theta sums and the quadrature
layout follow b1656_funcs.py, where the card does not spell them out. The rest is my own code:
- the directions from mpmath theta constants and Eisenstein series, with D_k = q d/dq - (k/12) E_2 taken analytically
  (q d/dq E_2 = (E_2^2 - E_4)/12) and theta derivatives by mpmath at 40 digits;
- the radii interpolated from the json's Re tau = 1/4 column;
- the residues and regularised norms;
- u_s, the dual basis, the coupling and the SVDs.

I will then form the ten outputs at tau, tau +- h and tau +- ih for every branch of the 8 lines at both tau. I will count
the rows (V defined, ratios and moduli above 1e-300 at all five points) and take central-difference gradients with the
card's dropping rules. The rank on a row is 2 when the largest |sin| between kept unit gradients exceeds 1e-3.

The card does not state its printed sample figures (the least largest-|sin| per sample, or how many rows fall below
0.1). I will print mine; the claim I test is the stated one: all 3 328 rows are rows, and rank 2 on each.

**Expected verdict: ACCEPT** if all 3 328 branches are rows and each has rank 2. REFUSE if some row has rank 1, or the
count of rows differs. RETURN if my evaluator cannot be made to agree with the card's definitions where they are
ambiguous.
