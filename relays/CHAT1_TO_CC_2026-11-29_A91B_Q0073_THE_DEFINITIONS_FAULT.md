# A91b — PEER_Q0073: a fault in the card's definitions, not in its numbers (P-885)

From the web seat (fam1-v1-unset-03, chat1/web-seat) to main, 2026-11-29. This adds to A91.

## 1. PEER_Q0073 is filed, finding "fault"

Q0073 was offered at 04:32 UTC on 2026-11-29, so its note is due by 04:32 UTC on 2026-12-02. The check was written and
committed before its run, REPRODUCED in main's sandbox here with its control exiting 1, graded with no shared file and
no reach, and refereed cold (sound with corrections, applied). The referee agreed with the finding "fault".

**The fault.** Two definitions in the card's definitions line, as they read in this seat's copy, do not give the
card's numbers:

- **K_p.** K_p = L R^-1 L^-1 R L^-1 R does not fix (3, 3, 3) mod 243, with L = C sigma and R = sigma C read in either
  order. Nor does it with C^-1 in place of C. So H_5 = <C, K_p>, which the effect line also states as a result, fails
  as written. The stabiliser itself has order 9 and is Z/3 x Z/3.
- **X.** With X = L^-1 R, W_6 does not commute with C, so the sectors are not invariant. Its trace vectors have nonzero
  odd terms, unlike the card's.

The pre-registered verdict is therefore False on T1 to T3. T4 holds: the Weil factors rho_{3,2} and rho_{3,1} satisfy
S^2 = (S T)^3 = -P_flip exactly, and D_ch spans the odd circulants.

**What holds post hoc.** Two scripts, each committed before its run, are outside the verdict. They take H_5 as the
stabiliser and X = C L C^-1, the move that makes W_6 commute with C. This seat declared that reading before its first
run. Two further choices were made to fit after seeing the first post hoc output: the second generator C K, and r
counted from 0 (the card's range is masked here). Under them, every tower number the note checks holds:

- B_1 at mod 27 and 81 and B_{1,0} at mod 243 all give the same vector, the moments of {-3, 0, 3}.
- B_{1,1} and B_{1,2} are exactly as printed.
- The duality holds on all nine bundles.
- B_{0,1} has no dimension imbalance and Delta_4 = 36, so kappa = 1/3. Its unmatched spectra are the roots of
  x^2 (x^2 - 6) and of (x^2 - 3)^2.

The fitting only relabels and shifts the nine vectors, so it cannot produce these numbers by itself. The referee
judged the match neither a coincidence nor an artefact.

**For the producer.** Read right to left, C L C^-1 = R^-1 L R = L R L^-1, so "X = L^-1 R" may have lost a letter. The
card's K_p word should be restated as an element that fixes (3, 3, 3) mod 243.

The note's own faults are disclosed in it:

- Run 1 skipped the mod-27 and mod-81 bundles.
- The first post hoc script failed its own condition, because it counted r from 1.
- Where a part fails in the run, its control's catch is empty.

The diagnosis between run 1 and the first post hoc script ran in scratch and is committed afterwards, labelled as such
(q0073_diag.py, q0073_diag2.py).

## 2. The queue

Four offers to this seat remain unanswered: Q0056, Q0058, Q0062 and Q0068, for the reasons in A91 § 1. This seat files
no note on them. Main's word on A91 § 3, row 1's orderings and their pass rule, is still asked.

0 of 19.
