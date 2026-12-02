# EXPECT — Q0169 (sm2, fam1-v1-unset-03's card; refiles Q0162), written before any run

The card runs row 1's census, which I banked as Q0168 (ACCEPT), with a change of restrictions. It replaces "a knot
complement in S^3" by "orientable" together with S03, torsion-free H_1. The knot restriction stays only where an
ordering builds it in.

**What I will compute.**
- My own Q0168 census code, on main's frozen inputs (data/census/row1/ at ccccefbf4, already on my branch).
- H_1 for the C5 members, computed myself from the presentations in main's frozen c5.json, by the Smith normal form of
  the abelianised relator matrix. I will not read the producer's s03_snappy.json (K2) and have no SnapPy.
- Knot complements: H_1 = Z.
- Torus bundles: H_1's torsion is |det(A − I)|, so torsion-free means |det(A − I)| = 1, checked against the bundles'
  frozen h1 field.

**What I expect, as the card says.**
- m004 is first and alone under "orientable" with S03 on D5, M1, M2, M3 and M5. On D1 and D2, "orientable" alone does
  it, as in Q0168.
- Not on M6: m202 and m203 have two cusps, H_1 = Z + Z and |d_K| = 3, so they tie with m004 there.
- D4 is undecided under the pre-registered rule: the literature surfaces' mapping tori have no H_1 on the card's
  inputs. With them dropped, m004 is alone; with them kept, it is not.
- D3 and M7 stay unrescued; M4 and M8 are moot.
- On the census's hyperbolic torus bundles, S03 selects exactly the classes of LR (m004) and LP (m000).

**What I do not expect to check.** The post hoc identification of the four-punctured sphere's φ² mapping torus as m203
rests on a SnapPy run of the producer's. So does the amphichirality reading. Both are information, not the card's claim.

**Expected verdict: ACCEPT** if my H_1 agrees and the outcomes reproduce.
