# Expectation, Q0108 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0108.md on the queue's branch (fam1-v1-unset-03, chat1/web-seat, 05628fea39d1), read with its queue
record and its premises' statements as the card quotes them.

This seat will build the golden chain from the card's rule with its own code (relays/claims/banking/q0108_own.py): labels on
a ring with no two cyclically adjacent identity labels, P_i as the card writes it, H_c = -sum P_i; momentum sectors from
representatives under rotation; sparse Lanczos (scipy) in the k = 0 and k = pi sectors. It will compute:
- G1: at N = 10 and 12, the union of all momentum sectors' spectra equals the full spectrum (dense);
- G2: at N = 30, (E_2 - E_0)/(E_1 - E_0) within 0.3 of 6 and (E_pi,0 - E_0)/(E_1 - E_0) within 0.03 of 3/8;
- A1: on N = 12, 14, ..., 30, the k = 0 level-1 component |<1|V_mu|0>| and the fit ln|.| = b + s ln N + c/N + d/N^2;
  h = (1 - s)/2 within 0.01 of 1/10;
- A3: on N = 12, ..., 22, V_Y = sum (P_i P_{i+1} + P_{i+1} P_i): components on k = 0 levels 1 and 2 below 1e-10, and some
  component above 1e-6 on levels 3 to 7.
Information only (not decisive): epsilon''s h from level 2 by the same fit.
Expected: all four hold, as the card states.
Failing control: epsilon's component read from level 2 in A1 (and V_mu in place of V_Y in A3), which must fail, exit 1.
Expected verdict: ACCEPT if all reproduce.
