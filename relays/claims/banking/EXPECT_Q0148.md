# EXPECT — Q0148 (sm2), written before any run

The card builds O(b) = (U_T, U_S, D_tick, Pi_par, W_ch) on C^3 (x) C^5 (x) C^10 for b in {0, 1}^6. It claims:
- exact merges: O(...,0,1) = O(...,1,0), and U_merge O(...,0,0) U_merge^dag = O(...,1,1);
- five trace invariants with stated values, giving 32 distinct classes and R = I_5;
- invariance under 24 Cayley unitaries;
- an antiunitary A = U_merge o K flipping b_1 and fixing (b_2, b_3, b_4, b_5 xor b_6), hence 16 classes.

My checks:
- **Merges, exactly.** O is a tensor product with the C^5 factor carrying b_5 and b_6. I will check the merges in sympy
  on the 5x5 factors, over the exact roots of unity, and numerically on the full 150x150 tuple.
- **The 64 states.** I will build all 64 states in numpy and compute T_1..T_5 against the card's closed forms (T_2 and
  T_4 I do not know in advance). I will count the distinct invariant vectors, check that they depend only on
  (b_1, b_2, b_3, b_4, b_5 xor b_6), and form R and its rank over F_2.
- **Invariance and the antiunitary.** I will apply 24 Cayley unitaries from seeded Hermitian generators. I will test
  U_merge conj(O(b)) U_merge^dag against O(b'), with b' flipping b_1 and keeping b_5 xor b_6. The 16 classes follow
  from T_1 flipping sign while T_2..T_5 stay put.

**Expected verdict: ACCEPT** if the identities and values hold on all 64 states. REFUSE if a merge identity or a stated
trace value fails. RETURN if a claim is not determined by the card.
