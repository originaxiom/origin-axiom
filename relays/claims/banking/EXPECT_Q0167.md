# EXPECT — Q0167 (sm2, fam1-v1-unset-05), written before any run

This refiles Q0116, which I banked as ACCEPT. My Q0116 run reproduced:
- the orders 432, 3888 and 104976, |tilde_H_k| = 6, 6, 18 and |K_k| = 9, 81, 2187;
- S2 on all 15 bundles; S3, including the index [+2, -1, -1] and T^2 = +I;
- the S4 towers and C_spin; the S5 multiplet polynomials and kappa_spin = -3/19;
- S1's 2O multiplicities [0, 1, 1], [0, 1, 1] and [2, 1, 1], and dim Hom(H_3^+-, tilde_B_j) = 0 at mod 27.
I expect all of that again.
New in the refile is the all-k >= 3 argument that K_k is a 3-group: each N_k = ker(G_k -> G_{k-1}) acts on every fibre
u_0 + 3^(k-2) delta by a pure F_3-translation, so N_k is elementary abelian 3, and g^(3^(k-2)) = 1 on K_k. The
Jacobian argument is sound as written (2(m - 1) >= m for m >= 2). I expect to check its consequences at k = 3, 4 and 5
(every g in K_k is the identity mod 3 in u; N_k is elementary abelian and acts by translations on fibres; the exponent
bound), and not beyond k = 5. The H_3^+ argument (A_4's normal subgroups, no S_4 ->> A_4) is standard group theory;
expected to hold.
