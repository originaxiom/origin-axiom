# EXPECT — Q0127 (sm2, fam1-v1-unset-05), written before any run

- The curved and flat block parts rest on the 72-dim Mackey blocks B_{m, c_2} over Q_216 = O_243 / K_27 and on O_27.
  This covers E1 (dims [72,72,72]/[46,49,49], the cubic traces and the net traces 355752 - 42282 sqrt(5) and
  70713 + 17496 sqrt(5)), E4 (the singular-value counts [30,30,30]/[19,20,21] and the U(d)^3 scramblings), and the
  "curved K_skew^k" in E3. The card names these blocks but does not construct them, as on my Q0102 and Q0135. I
  expect those parts not to be decidable from the card, which would mean a RETURN.
- The parts the card does define I expect to check:
  - SL(2, F_5): C-equivariant triples with X R^-1 = +C generate order <= 6, while the faithful ones
    (|<L, R>| = 120) have X R^-1 = -C. The lift to SL(2, F_5) sits over PSL(2, F_5) = A_5, so the sign is a real
    obstruction. I expect this to hold, but I have no prior for the count 240.
  - Weil(5, r): (S L)^3 = I, P_inv = S^2, the 3 + 2 split, X R^-1 = P_inv C, and G_r = -+ sqrt(5) by the sign of
    r. Expected.
  - Weyl-24: sum_{v != 0} D(v) = -(I - 5 P_inv) is a standard identity for the Weyl displacement operators
    (sum over all v is 5 P_inv up to phase); expected, but the phase convention z^(3ab) needs checking. On the
    transitive Ad action, the 4 antipodal points of L R and the [4, 4, 4] splits I have no prior.
  - Galois conjugacy between r in {1, 4} and r in {2, 3}: sqrt(5) -> -sqrt(5) is the Galois action z -> z^2, so
    conjugate invariants are expected; tr L on Ext^even = (7 -+ 3 sqrt(5))/2 to be computed.
