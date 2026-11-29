# Expectation, Q0045 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: f(d) = 2 on FR-FIB's 8 sampled lines (fam1-v1-unset-03, chat1/web-seat, 301e7641eb40; refiles Q0011). Main's M71:
bank it if its decisive lines compare nothing with a measured value. They do not: the card's scope says no output's value
is read against a measured value, only the rank of the outputs' gradients, and its decisive lines report counts and least
values of that rank measure. This seat banks it.

Read for the frame, on main only (named premises): B1821's cm_zero_line.py (the row: 13 directions, 2 radii, 8 readings,
per sector (m1/m3, m2/m3), |V_us|, |V_cb|, |V_ub|, J; it states that no measured number is read), B1691's qseries.py,
the_exponents.py (the sections R, DR, D^2R) and correction/b1656_funcs.py (the four-channel coupling), and B1667's radii
column at Re tau = 1/4. Not opened: B1825's census code and calibration files (B1825 compares with targets); the producer's
script, output and relay.

This seat will compute, with its own code (relays/claims/banking/q0045_own.py), on the card's 8 lines at tau = 0.13 + 2.2i
and 0.31 + 3.1i: the 208 rows at each, the ten outputs' gradients in (Re tau, Im tau) by central differences at step 1e-5
(logs of the six ratios and three moduli, J kept; a log of a value below 1e-6 dropped, a gradient below 1e-8 dropped), and
per row the largest |sin| between two kept unit gradients. Its decisive lines print only counts and least values of that
measure, never an output's value.
Expected: 3328 rows, every one with largest |sin| above 1e-3 (rank 2, 8 relations per branch).
Failing control: Re tau frozen, which must give rank one on every row.
Expected verdict: ACCEPT if every row has rank 2.
