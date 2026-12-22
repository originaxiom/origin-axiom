# Expectation, Q0216 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0216.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, sealed commit
a51e66507bdc). Read alone as M71 allows. D8: premises P-887 and Q0008 (a banked queue card, not this seat's work).

This seat's own script (relays/claims/banking/q0216_own.py, standard library and numpy) will:
1. Build F_25 = F_5[d]/(d^2 - 2) and SL(2, F_25) (expect 15,600), its conjugacy classes, and the card's closed-form Weil
   character chi; independently, an explicit 25-dimensional Weil representation from generators (diagonal, unipotent,
   Fourier), its traces on all elements against chi. Then chi_W = (chi(g) + chi(-g))/2: <chi_W, chi_W> = 1, chi_W(I) = 13.
2. P_k = Ind_B^G(psi_k), k = 2, 4, 6, 8, 10, by this seat's own fixed-point formula on P^1(F_25) (26 points);
   irreducibility, pairwise distinctness, Frobenius-Schur indicators; multiplicities of P_k in Lambda^2 chi_W (expected
   P_2 + P_6 + P_10, each once), the indicator sum (expected 3); Frobenius x -> x^5 on (P_2, P_6, P_10).
3. Invariant forms: from the decompositions of Lambda^2(R^13 + R^3) for R^3 = 3 triv and for R^3 = sgn + V_2 under D_5
   (V_2 and sgn built here), the complex commutant dimension (expected 21 and 7) and the real symmetric invariant forms
   (expected 15 and 7), each real-type irreducible of multiplicity m giving m(m + 1)/2. The Cl(16) trace check is not
   redone (the dimension 120 is).
4. m004: Riley a, b with omega -> 3 + 3d; closure of <a, b> mod 5 (expected all 15,600); the longitude as written;
   chi_{P_k}(U(x)) on the 25 peripheral unipotents; cover degrees and cusp counts as the card defines them.
5. Delta_chi = chi_2 + chi_10 - 2 chi_6: its value distribution over the group (expected {-6: 1300, 0: 13000, 6: 1300}).
   Shortest witness: this seat bounds the real length from below by the trace (|tr| <= |lambda| + 1/|lambda|), lists every
   trace t in Z[omega] that could give a length at most that of a b, and for each evaluates Delta_chi on the class of t mod
   5, so the claim does not rest on which traces occur in the group; tr(a b), 4 cosh L(a b) = 7 + sqrt(21) as defined.
Expected verdict: ACCEPT if 1 to 5 reproduce; RETURN if the shortest-witness claim needs more than the norm bound N(tr) <= 7
the card states and fails under this seat's length bound, or a count differs; REFUSE if the decomposition fails.
Failing control (--control): psi_6 replaced by psi_4, so the decomposition of Lambda^2 W no longer holds; exit 1, no
traceback.
