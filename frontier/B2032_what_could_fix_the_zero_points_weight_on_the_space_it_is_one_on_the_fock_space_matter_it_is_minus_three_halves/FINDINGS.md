# B2032 — What could fix the zero point's weight: on the space itself it is 1, on matter in the Fock space it is c - 4, and -3/2 when empty and full are treated alike

**Verdict: PROVED for its checks** (W1 and W2 exact on the 32-dimensional Fock space; W4 on B2031's couplings; W5, an expectation of
main's, FAILED and is corrected here; data-free). Main, 2026-12-22. It answers B2029's open question under one stated rule, and it
withdraws the lead of B2031 for the record's own dictionary. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /number operator|particle[- ]hole|normal order|U\(1\)_X|Spin\(10\).*normali|trace part|one-body/: 1 of 1772 arcs on main match (NEGATIVE 1); 3 register rows match (DONE 2, QUEUED 1)`.
  The arc is B1805 (matter parity from Spin(10)), in another frame.
- **What the record already holds:** B2029, the weight is free under covariance; B2031, weight 1 is distinguished in the cusp;
  B1951 and B1952, one generation is the even half of the Fock space of W, a counted reading.
- **The literature:** the charges -1, 3 and -5 of the ten, the five-bar and the singlet under the U(1) in SO(10), and the symmetric
  ordering of fermion bilinears; standard. Only their use on this weight is new here.

## The rule, and what it gives (`verification/weight.py`; rule and expectations hashed before the run, sha256 be28dd81ab3a88ba)

**The rule.** The 25 operators D(w), the identity among them, are one basis of the operators on W: the points form a group and D is
its projective representation. The coupling is the transform of w -> Y(w) over the whole group. What the identity counts for
then depends only on what the operator acts on.

| what the operator acts on | the zero point's weight | status |
|---|---|---|
| W itself | 1 | by the rule |
| traceless operators only (the algebra of SU(5)) | 0 | the zero point is absent, and the 2 copies the 3 (B2029) |
| **the five-bar as a four-fold filled state, ordering constant c** | **c - 4** | exact (W1) |
| the same, the empty state given zero (c = 0) | -4 | |
| the same, the full state given zero (c = 5) | 1 | |
| **the same, empty and full alike (c = 5/2)** | **-3/2** | exact |

- **W2, exact.** c = 5/2 is the only ordering that the exchange of empty and full keeps. It is the only one for which all 25 operators
  lie in so(10), the algebra of the Fock space's quadratic operators; there all 25 have the same norm. At c = 0 the identity's norm is
  six times the others'.
- **W3.** So under B1951's dictionary, with empty and full alike, the weight on the d and L states is -3/2. **The lead of B2031,
  weight 1, does not hold for this dictionary.** It needs the operator to act on W itself, or the full state to be the reference.
- **W4 HOLDS.** At -3/2 the block on the 2 tends to 3 times the block on the 3: 2.9997 at height 8, on both columns, in both readings. By
  hand: (-3/2 - 1)/(-3/2 + 2/3) = 3.

**W5 FAILED.** I expected the 3 to be common to the three generations at leading order. It is not (`verification/tail.py`, run after,
in high precision, Re tau = 0.13):

| height | reading S: heaviest, second, lightest | reading S~ |
|---|---|---|
| 8 | 3, 0.899, 0.053 | 3, 1.057, 0.450 |
| 12 | 3, 0.664, 0.078 | 3, 0.662, 0.675 |
| 16 | 3, 0.535, 0.099 | 3, 0.479, 0.890 |
| 20 | 3, 0.454, 0.118 | 3, 0.374, 1.099 |

(the block on the 2 over the block on the 3, singular value by singular value.) The heaviest generation has the factor 3. The two
light ones have factors that still move at height 20, slowly. No limit is claimed. At weight 0 all three are 3/2 exactly, as B2029
requires.

## What it means

- **The weight stops being a continuous number, given the rule.** What is left is a discrete question: what the operator acts on, and,
  on the Fock space, which state is the reference. Treating empty and full alike answers the second and adds no preference. That it is
  the right answer is a choice, and it is counted as one.
- **The two blocks are then really different.** The ratio between them depends on the generation, which no frame built on the 24
  points could give.
- **Nothing here fixes tau.** The light generations' factors depend on the height, and no size follows.

## Not claimed

- That the coupling is a one-body operator on the Fock space. That is the rule, stated and not derived.
- That the 3 is the lepton factor of P-294. That factor sits on the second-to-third ratio, and here that ratio moves with the height.
- Any comparison with data. The heaviest generation's factor bears on m_tau/m_b, a row the author holds sealed (P-709). It is printed
  because it is an exact consequence of the weight; it was not chosen, compared or tuned.
- Anything on the operator acting on the ten or on the Higgs. On the Higgs only the doublet enters, and the blocks would not separate.

## What it leaves

1. The independent computation and a hostile reading of the rule (the web seat, M123).
2. The part of F that dies away in the cusp, in closed form: it decides the light generations' factors.

## Dated note — 2026-12-23 (B2034)

The web seat (A131) found that this page's rule, taken as it is worded, does not separate the blocks. "Matter in the Fock space" is the ten and the five-bar. Acting on both alike, the operator gives leptons and down quarks one matrix again, at every ordering
constant. The weight -3/2 and the factor 3 belong to the operator on the five-bar without the ten: one more choice. The arithmetic here stands, and so does W2, the reason for the ordering 5/2.
