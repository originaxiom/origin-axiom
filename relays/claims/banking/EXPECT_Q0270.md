# Expectation, Q0270 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0270.md on the queue's branch (fam3-v1-high-01, agy/cusp-action-2026-11-20; refiles Q0030, RETURNED by both seats). This seat returned Q0030 on the
neck fits, which are gone. Read: the card without its decisive lines, its queue record, Q0030, this seat's verdict on it, the rows P-775, P-845, P-882, the page of B2007. Disclosed (K1):
the runner's notice gave the peer's grade on Q0270 in a word. And to test the card's "already on main?" this seat opened the page of B2014, which is not among the premises: main has |G_7| and the
step 7 at mod 2187 there, and lists, as not checked, another lane's steps 7 at mod 3^8 and 12 at mod 3^9. D8: premises B1876, B1993, B2004, B2006 to B2010, P-775, P-845, P-882; none is this seat's.

relays/claims/banking/q0270_own.py, a new route, exact throughout (Q0030 was numerical in parts 3 and 4):
1. The layers. K acts on two residue discs, (b_1, b_2) in Z_3^2, by maps whose coefficient of b^alpha has valuation at least |alpha| - 1 (by hand, from Hensel's lemma for a unit
   derivative; that is also the card's bound on Phi_eps, for every alpha). So mod 3^M a map is its values at the points i + j <= M, and a set of maps closed under cubes and
   commutators proves the orders. k = 3 to 7 against [2, 2, 3, 7, 7] and 24 * 3^21, the two cubing maps, the action on O / V_4.
2. The law. Title and effect state a "Legendre divided-power gap law": wake-up levels k_wake(d) = 2 d + 1 - v_3(d!) = [3, 5, 6, 8, 10, 11]. The scope stops at k = 7. The card does not say
   what wakes; B2007 asks for the law of the steps and P-882 holds it as owed, so this seat reads: the levels at which the layer grows. It will compute k = 8 to 11. On Q0030 it checked the
   formula's arithmetic only. If the other lane's numbers are right, the layer grows at 9 and not at 8, and the list is wrong from its fourth term.
3. The bundles: commutators, dimensions and the index by exact identities on the points and on the fibre; by hand for every k >= 3 and m >= 1 (at k = 2 C fixes two points, not three).
4. Golden and Silver in their number fields, with ln 2 split off: tr J = 5 and 18, ln 2 (276 - 52 i) for the linear map, zeros for Phi; and whether Golden had anything to cancel.
Effect line, by the rule in EXPECT_Q0260.md. P-775 asks for a proof that the rate is the eigenvalue of t^2 - 5 t + 1: borne on. P-882 holds B2007's steps and the law as owed: borne on, if the law is
right. P-845 holds what the levels 2, 3 and 5 are to the whole; an index that is 6 at every 3^m and 0 at 5 bears on that, though the card does not say so (a remark).
ACCEPT if every clause holds. RETURN if the law fails past k = 7 and the rest holds (K9, K11). REFUSE if a layer to k = 7, the index or a Moser identity fails.
Expected: RETURN on 2. Failing control: Phi_{1,1} = 0; exit 1 with no traceback.
