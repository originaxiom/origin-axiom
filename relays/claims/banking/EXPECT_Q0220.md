# EXPECT — Q0220 (sm2), written before any run

Q0220 refiles Q0147, which I returned because K_L and B(s) sat in a certificate and joint reduction was not defined. Both are now on
the card. I will rebuild from its definitions, without main's code or the producer's:
- c* as the root of Im tr(T_A T_B) on [0.689, 0.692], by my own Taylor transfer matrices; Markoff's relation; the two-real-trace root at
  Re tau = 1/400; the density from the Frobenius basis at the puncture and the one real constant that makes it periodic; L_2; area 2 pi;
- K_L by my own quadrature (cusp coordinate near 0, Gauss panels elsewhere); its reality, S_2 symmetry, condition number, commutator;
- the pencils, B(s) at s = +1, -1, 0 and for the even sum; the singular-value ratios; the flat comparison; random GL(3, C)^5 frames;
- the four toggles.

Points to watch: B = 0 at s = 0 and B(+1) = -B(-1) should follow exactly from K_L real and S_2 symmetric, so I will test them in high
precision with that structure imposed. The reduction rule (max(0, eliminated - active)) is the card's own accounting; "net 0" is
only as strong as that rule.

**Expected verdict: ACCEPT** if the printed digits reproduce. RETURN if a number needs a choice the card does not give.
