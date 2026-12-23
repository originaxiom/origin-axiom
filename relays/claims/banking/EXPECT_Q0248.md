# EXPECT — Q0248 (sm2; refiles Q0221), written before any run for this card

I RETURNED Q0221 for its last part only (discriminant -15, walk moments), which this card drops. With my own code for Q0221, extended:
- the eight countermodels: invariance under T and S below 1e-10, each shift above 1e-3, C03 0.0949, C07 0.1342 with the shared neutral metric;
- s_2/s_0 > 3/100 at i, rho and the Fricke apex; strict monotonicity over Im tau = 60, 80, 100 on each of the 12 rays, for both sectors;
- the least exponents over the rays (1/10, 1/2) and (1/5, 11/20), and that they are minima, not every ray's slope;
- |V| at Im tau = 100 within 1e-11 of a permutation matrix on every ray, |V_22| < 1e-11, and the averages (5/12, 5/12, 7/12), (7/12, 7/12, 5/12).
The transcendence of q is Gelfond-Schneider's theorem at q = (-1)^(2iy); I will check that its hypotheses are met, not compute it.

**Expected verdict: ACCEPT.** I have not tested raywise permutation limits before; RETURN if they fail on a ray or if monotonicity does.
