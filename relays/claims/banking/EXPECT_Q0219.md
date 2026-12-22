# EXPECT — Q0219 (sm2), written before any run

Q0219 refiles Q0177, which I returned because the Fix(C) Schur complement and the model collar were not defined. Both are now
written out. I will keep my Q0177 code for the collar geometry and the two registers (unchanged claims, which reproduced), and add:
- O_27 as the 72-point orbit, G_3 of order 216, the stabilizer H_3 of (1, 1, 1) of order 3, fixing Fix(C) pointwise;
- W_6(B_j) for j = 0, 1, 2 with random coset sections, exactly over Q(omega); hermitian;
- the 3 x 3 Schur complements of 7 I - W_6(B_j), positive definite; W_tri with no sqrt(-3) part and equal for B_1, B_2, the same
  under different sections and either choice of generator of H_3;
- the model collar -i sigma_3 (x) I_8 d_u with the two chiral boundary conditions: kernels 8, 4, 0.

Points to watch: the card asks r(x)(1,1,1) = x and also r(p) = id on Fix(C); the two conflict at (4,4,4) and (7,7,7), which does not
matter if W_tri is independent of the section. chi_2 is the conjugate of chi_1, so W_tri(B_1) = W_tri(B_2) and "no sqrt(-3)
part" are one statement, not two.

**Expected verdict: ACCEPT** if this holds. REFUSE if W_tri has a sqrt(-3) part or a kernel count differs.
