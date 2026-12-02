# Expectation, Q0169 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0169.md on the queue's branch (fam1-v1-unset-03, chat1/web-seat, f1e454d98b11; refiles Q0162), read
with its queue record. D8: it builds on row 1's census as refiled (Q0168), fam1-v1-unset-03's work; this seat banked
Q0168 (its verdict a check of that work, not work of this seat's), and builds on its own Q0168 script here, as a banking
seat may. S02 and S03 are read as the card writes them; the scoreboard file is not opened.

This seat will compute, with its own code (relays/claims/banking/q0169_own.py, extending its q0168_own.py), from main's
frozen files at ccccefbf4 (in this tree, checked against their SHA-256): S03 as torsion-free H_1, computed here by
abelianising each member's presentation (Smith normal form of the relators' exponent sums) for C5 members and knots,
and from |det(A - I)| = 1 for torus bundles outside C5 (H_1 = Z + coker(A - I)); the checks K1 (the presentation's H_1
agrees with |det(A - I)| = 1 on the C5 objects that are census torus bundles; the card says 26) and K2 (S03 on the
census's hyperbolic torus bundles selects exactly LR's and LP's classes, m004 and m000); then, on each ordering under
its own built-ins, with "orientable" and S03 and no knot restriction beyond the built-ins, whether m004 is first and
alone.
Expected: first and alone on D1, D2, D5, M1, M2, M3 and M5 (on D1 and D2 with "orientable" alone); not on M6 (m202 and
m203 tie with it); D4 "undecided" by the card's pre-registered rule (alone with both literature surfaces dropped, not
with both kept); M4 and M8 moot; D3 and M7 not. The post hoc readings (m203 as the four-punctured sphere's bundle, S02
read whole with amphicheirality) need SnapPy and are not recomputed.
Failing control: m003's H_1 read as torsion-free (K1 must fail), exit 1.
Expected verdict: ACCEPT if these reproduce.
