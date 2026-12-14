# Producer check fixed before execution · 2026-12-14

For the two shear generators u=L, v=R^5 at moduli 25, 125, expect
625, 78125 distinct endpoints. Substitute (v^-1, v^-1 u v) along
each edge of the positive generator graph. The normal closure of
the discrepancies between spellings should be precisely the kernel
of (b, c/5, (a-1)/5) modulo five, of sizes 5 and 625. Verify the
projected product and exchange on every generator edge.

Check Fourier and diagonal conjugation in the B1952 convention by
exact exponents at all basis entries. Among all 15625 ordered
pairs of finite Weyl elements expect exactly four noncommuting
solutions to both substitution equations, with generators
zeta^(2k²) Z^k, zeta^(3k²) X^k for k=1,2,3,4. The unphased Z,X pair
must fail. Check each proposed map on all products and both gates.

Run python3 relays/claims/physical_order_quotient/check.py and expect
exit zero with four decisive lines. Repeat with --keep-full to require
the original v^(m/5)=1 relation to survive exchange on the full
matrix record. Expect exit one at 25 with "exchange fails before
reduction". Preserve any discrepancy. No measurements, state,
dynamics, target comparison or admission by another seat.
