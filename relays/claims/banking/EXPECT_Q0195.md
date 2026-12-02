# EXPECT — Q0195 (sm2), written before any run

This refiles Q0187, which I accepted and which then split. Its new content restates the ground of the Level-30 extension
at k = 4 as character-defect identities over the groups' elements:
- (chi_O(g) - chi_Q6(g))(1 - rho(g)) = 0 for all 216 elements of G_3 (O_27) and all 1944 of G_4 (O_81);
- chi_{P^1(F_2) x Q_6}(g)(1 - rho(g)) = 0 over G_4, hence chi_{P^1(F_2) x O_81}(g)(1 - rho(g)) = 0;
- the fixed-point counts differ on 12 of 216 elements (k = 3) and 108 of 1944 (k = 4), all in ker(rho).

I will enumerate G_3 and G_4 as permutation groups, with rho by BFS over C_tr and sigma_tr, Q_6 through the block
quotient, and P^1(F_2) through L and R mod 2. I will check that the pair group on O_81 x P^1(F_2) has order 1944, so that
chi_{P^1(F_2)} is a function on G_4. Everything else is my Q0187 script, unchanged.

**Expected verdict: ACCEPT** if the identities and counts hold, as all the rest did for Q0187. RETURN if P^1(F_2) does not
factor through G_4, which would leave the character undefined. REFUSE if an identity fails.
