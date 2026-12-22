# EXPECT — Q0211 (sm2), written before any run

Q0211 refiles Q0133. My Q0133 run reproduced every structural clause and found the R^6 matter-parity count to be
(1, 0, 0) on the torus mod Z^6. The card said 20; the refile now says (1, 0, 0), with x_N = (0, 1/2, 1/2, 0, 0, 0)
mod Z^6.

I will rerun my own Q0133 code, unchanged in substance, on the card's definitions:
- the Bourbaki Cartan matrix, the 72 roots and the 27;
- psi, chi, Y and eta;
- the 11 multiplets;
- eta = -5 on both singlets, and eta/5 - ((3/5) Y - e_3/2) = -e_1 in Z^6, so exp(2 pi i eta/5) lies in G_SM;
- the Smith residuals (1, 1);
- no parity in V_5;
- the torus count (1, 0, 0);
- stabilizers (45, 5, 40) and (24, 4, 20), and w_N - w_nu^c a root;
- the E5 census (16, 2, 0).

I will add:
- the explicit N-only solution, which should be x = (0, 1/2, 1/2, 0, 0, 0) mod Z^6;
- that it satisfies every constraint exactly (Fractions).

**Expected verdict: ACCEPT** if all of this holds. REFUSE on any deviation.
