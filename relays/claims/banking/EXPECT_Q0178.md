# Expectation, Q0178 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0178.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, e24c9a0a707b;
refiles Q0146), read alone as M71 allows: the claim card only, with its queue record. D8: it rests on P-876, P-886,
P-887 and Q0008 (fam2-v1-unset-01's); none is this seat's work.

This seat will compute, with its own code (relays/claims/banking/q0178_own.py), from the card's definitions and the three
presentations it writes inline (checked against main's frozen census file, read from this tree, against its SHA-256):
- alpha, w_mer, w_lon, lon_hom, mu_hom; the Crowell-Fox Alexander polynomial, deg, |Delta(-1)| and the Mahler measure
  (expected M(s447) = 1.447258819735331 < M(m015) = 2 < M(m004) = 2.618033988749895; |Delta_m015(-1)| = 7);
- the Nielsen reduction to (x, t), the level range and endpoint counts of R in x_k (expected m015 non-fibred with
  endpoints (2, 2) and c_top = 2; s447 fibred of rank 18, genus 9; m004 genus 1);
- the surjections onto 2T, 2O (as the card generates it in SL(2, F_9)), D_5 and 2I, by enumeration, and their
  conjugacy orbits (expected none for m015 onto 2T, 2O or D_5); onto SL(2, F_25), the parabolic surjections (tr(mer) =
  +-2), with tr(lon_hom) = -2 mod 5;
- on those, the 248 weights in both sheets, the spinor kernel d_0 (expected 8 -> 0 on m004 and s447 under the sheet
  lift; 8 on m015, a 64-parameter domain), the longitudinal gauge and spinor multiplicities (expected (36, 32) for m004
  and (24, 24) for s447), and the 2T longitudinal holonomy orders (expected 2 and 1).
Read from the card, not re-proved: Brown's and Stallings' theorems, Atiyah-Kirby-Melvin's sign, Q0008's branching.
Failing control: the sheet lift omitted (sheet = 0 throughout), which must leave the spinor kernel at 8 on m004, exit 1.
Expected verdict: ACCEPT if these reproduce; anything the card leaves to be chosen (which surjection, when several)
will be named.
