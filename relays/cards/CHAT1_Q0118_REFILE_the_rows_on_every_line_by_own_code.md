# CARD: the refile of Q0118 (P-589 (c)), every line, by code of this seat's own

Seat chat1 (web), 2026-12-23, after M130. Committed before any line of the new script is written. No data enter;
nothing is compared with a measured number.

**Why.** Both banking seats returned Q0118. Row 324 was read on a sample whose draw was not on the card, and the
couplings, the exact norms and the line lists were only named, in main's code. The remedy here is one script that
imports none of main's code, writes out every definition, and reads every line.

**What this seat knows already.** All outputs of the returned card: on the sample, median log R2 on the 3 | N lines
0.178 (small-cut) and 0.145 (exact); order 5 equal to 1 within 2e-11; the accessory parameters 0.4014, 0.6651 and
0.6929 at 1.6i, 3.1i and 3.5i; order 12 below 1e-12; order 9 between 1e-7 and 1e-3. So only the full set of lines, the
agreement of two codes and the new formulas are open.

## The definitions, to be written into the script and the claim card

- **Kernel.** For a line (a, b) and w = a tau + b, a sector with hypercharges (q, q') has the twists x = (q a, 2 q b),
  y = (q' a, 2 q' b). The four channels P_s(z), s = 1, i, j, k, are the bilinears of theta functions of modulus 2 tau
  in x and y over theta_1(z | tau); R_s is the residue at z = 0, in closed form.
- **Exact norm.** N_s = the integral of |P_s / R_s|^2 over the Dirichlet cell of 0 less a horoball at the puncture.
- **Coupling.** u_s = sqrt(N_s) R_s, and a 3 x 3 matrix bilinear in u and the Higgs. m1 <= m2 <= m3 are its singular
  values.
- **Higgs.** (-th2^2 (th3^4 + th4^4), th4^2 (th2^4 + th3^4), i th3^2 (th2^4 - th4^4)) on (i, j, k), up to a factor. By
  hand, from the logarithmic derivatives of the theta constants, this is the Serre derivative of the residue triplet.
- **Horoball.** By hand: let y1, y2 = y1 log z + ... be the Frobenius solutions of y'' + (wp/4 + c) y = 0 at the
  puncture, and W = y2/y1. Each generator of the monodromy acts on W; beta is the real part of the image of infinity.
  The horoball is the set where log(1/|z|) - Re(W - log z) > L, with L_2 = pi - beta (horocycle of length 2) and L_max
  = pi/m - beta, m the least trace of a simple closed geodesic. The second uses that arcs measured from the horocycle
  of length 2 have lambda-length equal to the trace.
- **Accessory parameter.** c makes the traces of A, B and AB all real. On Re tau = 0 the traces of A and B are real
  for every real c, which is why the older code got stuck there; the third trace is the condition that decides.

## What is read

1. **Row 324:** every line of exact order N = 5, 10 and 13 to 30, up to sign, as in B1729 (not only seven orders), at
tau = 0.35 + 2.75i and -0.45 + 3.05i, both horocycles, both readings S and S~. 2. **Row 315:** all 27 tied lines of
period 6 (not nine) at 1.6i and 0.5 + 2.4i. 3. **Rows 313 and 316:** the 48 lines of order 12 at 3.1i and the 36 of
order 9 at 3.5i, leptons.

## Expectations

- **E1.** The new L_2, L_max and c agree with the older ones to 1e-6 off Re tau = 0 and to 1e-4 on it. 0.85.
- **E2.** The new spectra agree with the older code on common lines to 1e-7 in the logarithm. 0.8.
- **E3.** Order 5: R1 = R2 = 1 within 1e-8. 0.97.
- **E4.** Median log R2 at the exact norms over all lines with 3 | N lies between 0.05 and 0.30, so far from log 3 =
  1.099. 0.9.
- **E5.** Median log R2 over the lines with 3 not dividing N is 0 within 0.02. 0.8.
- **E6.** For every single order with 3 | N the median is below 0.6. 0.75.
- **E7.** Row 315 on all 27 lines: m2 = m3 within 1e-10. 0.9.
- **E8.** Order 12: m1/m3 below 1e-12 on all 48. 0.9. Order 9: above 1e-8 on all 36. 0.9.
- **Control:** the accessory parameter moved by 1e-3 at 3.1i must fail the test of the three traces.

If E2 fails, the two codes disagree and nothing is refiled until it is known which is wrong.

0 of 19.
