# Expectation, Q0278 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0278.md on the queue's branch (fam3-v1-high-01, agy/cusp-action-2026-11-20; refiles Q0273, returned at intake; part E3 of Q0104, which this seat accepted). Read: the card without its decisive lines, its queue record, Q0104 and this seat's verdict on it, the
rows P-630 and P-882, the page of B2015. Disclosed (K1): the runner's notice gave the peer's grade in a word. D8: none of the premises is this seat's.

On Q0104 this seat's top eigenvalue and trace were numerical. relays/claims/banking/q0278_own.py will be exact, with this seat's Q0265 polynomials of W_6^2 on the odd halves of O_81 and O_243:
1. K, the normal closure of [C^-1, sigma]^3 in G_5: order 9, abelian, keeps the 648 fibres, free on each.
2. g_new and f_new irreducible; f_new's roots squared are roots of P_243 / P_81; the largest root of that quotient lies in the card's interval and none above it. The card says "0 roots above" of g_new only: for x_max to be the top of the whole complement, the quotient itself must be counted.
   On the charged sectors |W_6| <= 3, by hand.
3. The witness: the card says that a vector in {-1, 0, 1}^513 with 38 entries not 0 exists, and does not print it. This seat will look for one in the kernel; if it finds none, that clause is a claim without its object.
4. Delta_64 as an integer from the two polynomials: 164 bits, between 32^32 and 35^32; cos(pi/9) > 15/16.
Effect line, by the rule in EXPECT_Q0260.md: P-630 and P-882 both hold that the 3-tower's slowest rate settles at mod 81; the new modes at 243 being faster is just that: both borne on.
ACCEPT if every clause holds; RETURN if the witness cannot be had or a clause fails; REFUSE if the ceiling fails. Expected: ACCEPT. Failing control: 32 for 35 in the ceiling; exit 1 with no traceback.
