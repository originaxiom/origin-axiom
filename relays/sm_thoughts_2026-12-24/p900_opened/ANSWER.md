# P-900, this seat's own answer (2026-12-24, kept back until main opens its seal)

Written without sight of main's sealed statement or of the blind seat's answer. The expectation (MY_EXPECTATION.txt) came before any code.

**The question as this seat read it.** Lay a phase over all the runs that leave the cube unturned at once: a character f of their group. How many copies of a state does the whole then carry, in
B2055's sense, by the regularised count of positive minus negative eigenvalues of D on the surface of the runs?

**The answer: one, for every phase, and never three.** For one component of the common point's doublet the count is +1/2 or -1/2 for every f off the walls. So a state (two components) has one unit, whatever its phase.

*Why.* The surface X is the projective plane with three ends; its group is free of rank 3, with c_1, c_2, c_3 round the ends, d through the cross-cap and d d = c_1 c_2 c_3. Its double is the sphere with six ends (level 4), with opposite phases at
the two ends over one parity. With the doublet's own sign, a zero mode is a form of weight one that must vanish to order b_i at one end and 1 - b_i at the other, 0 < b_i < 1: together 3, and such a form has 2 zeros. So D has no eigenvalue 0 off the
walls. Nothing local moves the count (two dimensions, no mirrors on X). So it is constant on each piece the walls leave. The pieces are two: every phase x_i at an end lies in an open interval, and the phase of d is half their sum, or that plus one half.
The sign of the odd runs exchanges them and turns the hand. Filling the three ends gives the projective plane, whose count is 1/2.

*The sign.* With x_i in (-1/2, 1/2) and 2 w = x_1 + x_2 + x_3 + e, the hand of the y-th power of f is (-1)^(y e + sum of round(y x_i)) times 1/2: a product over the three ends and not a sum. That is why three ends do not make three copies.

**Where a three does stand.** On the common wall, when the sign at all three ends is the other one, the forms of weight one number exactly three: the squares of the three thetas, one for each end's parity. They are on the threshold and not bound, and
crossing the walls one after another turns the hand each time and leaves one in the end. For the character with -1 at every end and i through the cross-cap (T T = the parity, laid over all runs) the pieces with an odd number of doublets, Q and L, sit on all
three walls at once, and u, d, e and nu on none.

**Checked** by the sum over the runs themselves (A151's identity, this seat's own code: every odd cyclic sequence with trace to 9000, 17 073 322 of them, 712 044 unturned; the count is the limit of the sum damped by exp(-l^2 / 4 tau)):
- main's numbers first: at A = pi/4, 3pi/4, pi/3, pi/2, 2pi/3, 2pi/5, 4pi/5 the sum is 0.62414 (tau = 7, rising), 0.12500, 0.50000, 0.33333, 0.19591, 0.42621, 0.07379, and B2055's area gives 0.62500, 0.12500, 0.50000, 0.33333, 0.19591, 0.42621, 0.07379;
- no phase: 0.49829 at tau = 7, rising to 1/2;
- ten random phases, five in each piece: extrapolated with one lowest eigenvalue the hands are 0.481 to 0.503 in size, and the ten signs are the predicted ones.
A by-product: X without a phase is 2 (5/8) + 2 (1/8) + 4 n, so the four-dimensional spin character counts n = -1/4 beside them.

*Not claimed:* that this count is the number of generations in four dimensions, or that B2055's surface is a space matter lives on. If a three is to come, on this line it has to come with the triplet, or from the waves on the wall.
