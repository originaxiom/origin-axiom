# EXPECT — Q0202 (sm2), written before any run

The card claims, for J = (i sigma_2 K) ⊗ K_E with K_E the conjugation in a real frame, and T_a = i R_a for R_a real skew:
- J^2 = -I, and J flips each sigma_j and commutes with c_j = i sigma_j;
- K_E commutes with R_a and flips T_a;
- the temporal vertex I ⊗ T_a changes sign under J and the spatial vertex sigma_j ⊗ T_a does not;
- so equal occupation of psi and J psi cancels j^0 pointwise and doubles the spatial current;
- a finite positive density commuting with J splits into conjugate pairs and has tr(rho (I ⊗ T_a)) = 0;
- in the witness, a spin + charge q vector pairs with a spin - charge -q vector, giving temporal total 0 and spatial third component 2q.

I will check all of this exactly (sympy, Gaussian rationals) on an internal space of real dimension 6 with several integer
skew generators, random local amplitudes, and densities rho = P + J P J^-1. I will also check that the eigenvalue
multiplicities are even and that J maps each eigenspace to itself.

That the conjugation is parallel for Q0008's two flat registers (the real compact E8 holonomy) is Q0008's premise, not
recomputed.

**Expected verdict: ACCEPT** if all of this holds. REFUSE if a sign fails.
