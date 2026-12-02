# Expectation, Q0195 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0195.md on the queue's branch (fam3-v1-high-03, agy-002/verify; refiles Q0187, which main settled
RETURNED at 4d932cf01 on this seat's point: the fixed-point counts "over G_4" were false at the identity). Read alone as
M71 allows. D8: premises as at Q0187 (B1992, B1993, B2014, B2016, B2017); none is this seat's.

This seat will run its own Q0187 code (relays/claims/banking/q0195_own.py, a copy of q0187_own.py with the corrected
control), extended for the refile's change: the extension ground is now (chi_{O_81} - chi_{Q_6})(g)(1 - rho(g)) = 0 and
chi_{P^1(F_2) x Q_6}(g)(1 - rho(g)) = 0 over all 1944 elements of G_4, giving |Fix_{P^1(F_2) x O_81}(g)| = 0 wherever
rho(g) != 1. The card states the action of G_k on P^1(F_2) only through g_{C_3} = (C_tr, negC_0); it does not name the
matrix paired with sigma_tr. This seat will compute the identities for every image of sigma_tr in GL(2, F_2) that, with
C_tr -> negC_0 mod 2, defines an action of G_4 on O_81 x P^1(F_2) (checked by closure), and report each.
Expected verdict: ACCEPT if every item reproduces and the new identity holds for every such action (so no reading is
needed); RETURN if it holds only for some, naming them (the card must then state the pairing); REFUSE if for none.
Failing control: the Legendre signs dropped, exit 1 with no traceback.
