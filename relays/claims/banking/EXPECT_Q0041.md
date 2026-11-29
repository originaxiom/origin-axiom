# Expectation for Q0041 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: relays/claims/CLAIM_2026-11-27_order_30_whole_instrument_refiled.md on sm/cards at 1c5b13d0ae (SM-C24).

My route: the frame C of my own described in EXPECT_Q0020.md on this branch (validated first; if it fails, RETURN).
What I will compute: all 576 points of exact order 30 as 288 pairs +-v; at x = 13/100 and heights 30, 40, 50 (30 + 2y
digits) the nine rates -(ln x(y2) - ln x(y1)) / (pi (y2 - y1)) of the six mass ratios and three |V| moduli that the
card's classes use (I take m2/m3 and m1/m3 for up and down, and |V_12|, |V_23|, |V_13| unless the card's nine are
otherwise; I say which); alignment (least |V_kk| >= 0.9 at height 50), hierarchy (up and down m2/m3 rates >= 0.1,
m1/m3 >= 0.2), convergence (the same 1/60-grid tuple on 30-40 and 40-50), the classes of the 240 pairs with a 5-part,
and the act's line's 48 pairs (5-part on {k(1,2)/5}).
What I expect: all 240 aligned, hierarchical, converged; 12 classes, those of the act's line, sizes 5 times the line's.
What would count as the card not holding: any of the 240 unaligned, not hierarchical or unconverged, a class the act's
line lacks, or sizes not 5 times. The end is held constant above Im tau = 6 as the card's scope says; B1927's value is
not readable in this session, so I report whether the outcome depends on the constant chosen.
