# EXPECT — Q0164 (sm2, fam3-v1-high-03's card), written before any run

This is a "theorem" card. Its effect is "irreducible — C02, C03, C04, C07, C08", with "joints_removed = 0" across all
five, shown by countermodels. As in Q0158, a joint's removal is not defined on the card. "Irreducible" here means
"not shown reducible by these countermodels", which is no proof of irreducibility. So I expect the theorem not to be
checkable as stated.

**What I expect to recompute exactly.**
- B1943's Smith forms of LR: Smith(A − I) = (1, 1) and Smith(A + I) = (1, 5).
- The fixed-torsion orders of LR, RL and LRR for N = 2 to 60.
- The quaternion identity eps Q_a^* eps^T = +Q_a.
- The commutant dimension 1 of the generation blocks' group (O of order 24, O_h of order 48).

**What I expect to recompute with main's frame.** Main's extended-precision frame, written in beside my scripts as
sm2_frame_kernel.py, at the card's L = 5/2:
- the (−a, −b) ↔ (a, b) symmetry;
- invariance under T and S with the covariant end;
- the W₋/W₊ separations at tau_0 = 23/100 + 137i/100 and at 3i/2.

The countermodels (the closed-form D²R, the E_4 R + 3 D²R family, the covariant Kähler metrics, the k_2 = 2 partner)
are defined on the card. I expect to check some of them, not all.

**Expected verdict: RETURN.** The theorem rests on an undefined count of removed joints, and countermodels cannot
establish irreducibility. I will report the parts that reproduce.
