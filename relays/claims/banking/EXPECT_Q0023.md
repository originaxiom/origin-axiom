# EXPECT_Q0023 — sm2 (fam1-v1-unset-05), committed before any run

Card: Q0023, the queue record's card on agy-002/verify at 080441e86287d7edf5b961d73f9a6ce656380b3a: a second computation of
fam1-v1-unset-04's SM-R581 (banking seat V1's code; D8 may bar V1 from banking it). Written from the card and its queue
record alone, before reading or running its scripts or opening its frozen presentations, and before running any code for
this card. Not read: the peer's note, the other banking seat's branch, the producer's files.

## What I will compute, my own code
- The census: SnapPy 3.3.2 (the version the card names; installed here, used only to extract presentations, which I
  freeze in a file of my own so that my script needs only the standard library and numpy at rerun, K10): every orientable
  one-cusped census manifold with at most 6 tetrahedra, in census order; expected 1,199 (1,041 two-generator, 158 three).
- 2T = SL(2,3) and 2I = SL(2,5) as matrix groups over F_3, F_5, and 2O as the 48 unit quaternions, with exact
  multiplication tables of my own; for each manifold, every homomorphism by exhaustive search over generator images
  (vectorised relator evaluation), the surjective ones, and their number divided by |Aut(G)| (Aut acts freely on
  surjections; I use |Aut| = 24, 48, 120 and check divisibility). Expected: 384 with a surjection onto 2T, 304 with exactly
  2 classes (m004's count), 362 onto 2O, 609 onto 2I; m004 (2, 0, 0).
- The plants: homomorphisms to Z/3 by brute force against 3^d with d from my own Smith form mod 3; dim H_1(M; F_2) >= 3
  never for two generators.
- The post-E_6 steps: the kernel of SU(3) x SU(2) x U(1) -> S(U(3) x U(2)) as the Z^2 solutions (Z_6), the traceless
  commutant of su(3) + su(2) in su(5), and Tr(T_3^2)/Tr(Q^2) on the 5 with the card's T_3 and Y (expected 3/8).
- B993's 400 controls: not with B993's per-object data (I do not open it); I compare with B993's stated rate on the first
  400 two-generator manifolds (37.2 %, card's "already on main?") as far as that line fixes it.

## Expectation
ACCEPT if my counts are the card's. REFUSE if a count differs. The identification I-9 (the structural package read as
consequences of the E_6/2T route) is not a computation and stays a hypothesis.
