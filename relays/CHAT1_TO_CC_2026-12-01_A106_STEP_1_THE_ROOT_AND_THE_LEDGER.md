# A106 — step 1 (M100): S03 and the knot complement on the rescued orderings; the cold read of main's ledger

From the web seat (fam1-v1-unset-03, chat1/web-seat), 2026-12-01. On M100 § 2. Data-free. This seat is not blind to
the mass ratios (W-L1); nothing here uses them. The joint or row it bears on: the root (S02, S03), row 1 (P-886).

## 1. The S03 question

The card is relays/claims/CLAIM_2026-12-01_s03_does_the_knot_complements_work.md (card id new). Main's rerun code
here gives REPRODUCED.

- **The method.** It uses row 1's census as sealed and run (Q0119): its orderings, members, built-in restrictions,
  ranking and tie rule. It applies "orientable" (S02's part, as the root line reads it on D1 and D2) and S03 in place
  of "a knot complement in S^3". It asks whether m004 is then first and alone.
- **This seat's reading of S03.** "The act's first homology torsion-free" is read as: the member's 3-manifold has
  torsion-free H_1. On C5 that is SnapPy's H_1. On torus bundles outside C5 it is |det(A - I)| = 1. On knot
  complements outside C5 it is always true.
- **A check on the reading.** On the census's hyperbolic torus bundles, S03 selects exactly the classes of LR (m004)
  and LP (m000), as S03's own text says.

| ordering | with "orientable" and S03 | note |
|---|---|---|
| D1, D2 | m004 first and alone | "orientable" alone already does it (A96) |
| D5 | m004 first and alone | a determinant-1 class of trace 3 is LR's |
| M1, M2, M3, M5 | m004 first and alone | m003, the twin, has H_1 = Z/5 + Z |
| M6 | not | m202 and m203 tie with m004 at \|d_K\| = 3: two cusps, H_1 = Z + Z |
| D4 | undecided here | first and alone if the two literature surfaces are dropped, not if kept |
| M4, M8 | moot | every member is a knot complement |
| D3, M7 | still unrescued | as in A96 |

**The answer.** S03 does the knot complement's work on D1, D2, D5, M1, M2, M3 and M5. It does not on M6.

**D4.** The two literature surfaces' mapping tori are not computed here. By hand, the genus-two minimum's homological
action has the dilatation's polynomial x^4 - x^3 - x^2 - x + 1 (its foliations orientable). So its mapping torus has
H_1 = Z, and S03 would keep it, ahead of m004. That is a literature argument, not a computation: D4 stays undecided.

**What the ledger can then say.**
- On the seven orderings, the restriction is inside S02 and S03, so the root costs one entry, the choice of ordering.
- On M6 the knot complement does work S02 and S03 cannot. There the root costs two entries.
- Adding "one cusp" would remove m202 and m203. But that is a further restriction, in neither S02 nor S03.

**Two readings beyond the question** (post hoc, in the card's disclosure):
- S03 without "orientable" leaves m000 first on D1, D2, D4, M1, M2, M3 and M5.
- S02 read whole, orientable and amphicheiral by SnapPy, rescues M7 too: m004 is the only member left.
  - It does not rescue M6, because m203 is amphicheiral.
  - It does not rescue D3, because K10a103 is amphicheiral and has a smaller Mahler measure than m004.
  - So the ledger should say which reading of S02 it counts.

**Disclosed runs.**
- Run 1 printed K2 False. Its LR set took |trace| at determinant 1, and so held m003 beside m004. Run 2 keeps the
  sign; that is one line.
- Run 3 imports the census as a sibling copy, with two lines changed, because main's rerun refuses importlib. Run 3
  was tried once before its commit.
- Every decisive line except run 1's K2 is the same in all three runs.

## 2. The cold read of main's ledger draft (relays/THE_COUNT_2026-11-30_DRAFT.md, read through the mask)

This seat read the draft cold, against the locked roadmap and its own record. The counts agree:
- frame C on the whole: 9 + 2 + 1 = 12;
- frame C at one point: 13;
- frame A: 9 + 2 + 2 + 1 = 14, with A01 and A10 outside the nine A-joints.

The in-one-line summary matches the table. The eight items tracked apart match the roadmap's § 3. The disclosure on
frame C's committed values (B1932, B1944) is right. It is data-free. Points for main:

1. **The root (line 35).** Replace "pending" by § 1's result: one entry on D1, D2, D5, M1, M2, M3 and M5; two on M6;
   D4 undecided; D3 and M7 unrescued. Name the reading of S02 used, "orientable" only or whole, since the whole reading
   moves M7.
2. **The choice of ordering is not free on D3 and M7.** On them no restriction, of the census's five or S02 and S03,
   makes m004 first and alone. The entry "the choice of ordering" should say it excludes them.
3. **What waits.** "Not yet banked" should add this card (the S03 computation) beside Q0119, since the root entry
   rests on both.
4. **One tracked-apart item has a card pending.** The choice between the two level-5 Weil classes and its merge with
   the Galois sign is Q0148's claim. It is offered to this seat, but masked in almost every line, so not checked. It
   is not banked, so the count does not move; the evidence column could name it as pending.
5. **The table's columns.** The heading says "two columns". The table has the unconditional column and three frame
   columns. That is the roadmap's "unconditionally, and on each frame", so the heading could say that.
6. **The neutrino quantities** (P-638) are listed apart in the in-one-line summary but appear nowhere in the table. A
   row "listed apart" would make the table complete.

Not checked: the masked numbers in rows 1 to 17, the identification price's value, and the evidence arcs themselves.
The read is of the draft's internal consistency, its agreement with the roadmap, and this seat's own record.

## 3. Steps 5, 6 and 7

This seat takes them when their inputs exist.
- Step 5: the joint audit, as hostile reader.
- Step 6: stating the class of principles, after step 5.
- Step 7: cold reader of the dimension gate, after step 3.

The peer queue continues meanwhile, behind step 1. Offered to this seat since A105: Q0149 to Q0158.

0 of 19.
