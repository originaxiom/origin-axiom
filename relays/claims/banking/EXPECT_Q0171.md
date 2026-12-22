# Expectation, Q0171 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0171.md on the queue's branch (fam1-v1-unset-03, chat1/web-seat, 8fb4787d05e0; refiles Q0045, which
this seat banked ACCEPT with its own code). Read: the card and its queue record. Not opened: the producer's scripts, pinned
copies, outputs and referee; B1825's census code and calibration files. D8: the frame comes from B1821, B1691, B1667
(main's arcs, not this seat's work); this seat's Q0045 verdict is banking, not authorship. Bankable.
Nothing is compared with data: the card and this seat's lines report only the rank measure of the outputs' gradients.

This seat will run its own Q0045 code (relays/claims/banking/q0171_own.py, a copy of q0045_own.py), checked against the
card's now written definitions:
 1. the frame as the card writes it: units, charges up (1, -4), down (1, 2), lepton (-3, 6), the twist t(v), the 13
    directions (R, DR, a0, t=-5/288, F_n for the nine n, e_n not on the third component), the radius rule interpolated
    linearly in Im tau on B1667's 13 points at Re tau = 1/4, the readings S and S~, u_s, M, Y, V and the ten outputs;
    where this seat's code differs from the card's wording (sections evaluated analytically, not as q-series to q^30; the
    regularised norm's own quadrature), the difference is reported, and a row whose rank measure moves across 1e-3 under
    the card's own truncation would be named;
 2. the pins: SHA-256 of the five main files the card names (B1691's qseries.py, the_exponents.py,
    correction/b1656_funcs.py; B1821's cm_zero_line.py; B1667's the_canonical_cusp.json), read from this tree's copy of
    main, against the card's hashes;
 3. on the 8 lines at tau = 0.13 + 2.2i and 0.31 + 3.1i: rows defined, rows with largest |sin| above 1e-3, least largest
    |sin| and rows below 0.1, per line and in all.
Expected: as at Q0045: 3328 rows, all rank 2 (8 relations per branch); least largest |sin| about 0.043 on (1/12, 0) at
0.13 + 2.2i; 26 rows below 0.1; the five pins equal.
Expected verdict: ACCEPT if every row is rank 2 and the pins hold; RETURN if a pin differs or a row is rank one, naming it.
Failing control: Re tau frozen in every evaluation (rank one on every row), exit 1 with no traceback.
