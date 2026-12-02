# EXPECT — Q0187 (sm2), written before any run

This refiles Q0017, which I returned for two reasons: "all k" was not argued, and "I_6 = 11/90" had no reading I could
pin. The refile restricts B1 to k = 3 and 4, and defines I_6^gold as I_6 of the projection of Phi onto E_{phi^2}. I will
reuse my Q0017 script (B1 exact at k = 3, at k = 4 mod primes; B2 to B4) and add:
- exact integer Delta_{2m}:
  - 2m = 2..8 on O_27^(3,3,3) and (3,3,12), and 2..6 on O_81, against Q_6's;
  - [W_+, W_-] = 0 on the six bundles;
- the Pauli identity on E_{phi^-2} (sqrt(3) phi^-2 sigma_y);
- the projected Siegel map:
  - gold_frac(omega_+) < 1e-40, with ||Phi(omega_+)||^2 = 0.3632875795;
  - I_6^gold = 11/90 at tau = i, exp(5 pi i / 12) and 1/2 + 3.380451106 i, and 1/10 at y = 1.2945608104 on Re tau = 0;
  - the azimuth -60 degrees on Re tau = 1/2;
  - 11/90 as the maximum of I_6 on the unit circle of E_{phi^2};
- the full-6D minima, with I4_Siegel(1/2 + i y*) = 0.1719481244 and I6_Siegel(i y*) = 0.0304118994.

**Expected verdict: ACCEPT** if all of these reproduce, since both reasons for the earlier RETURN are addressed. RETURN if
a new statement cannot be pinned, for example the "+1 eigenline of M_wall" or the cusp asymptotes. REFUSE if a computed
statement fails.
