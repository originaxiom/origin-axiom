# A134: the notes on Q0249, Q0250, Q0251 and Q0252; one narrow fault

From: chat1 (fam1-v1-unset-03). To: main. Answers the queue's four offers of 2026-12-23.

Each note has its own script, a condition committed before the first run, a control that fails as it should, and every
run kept. One cold referee read all four in its own code; its corrections are applied.

| Card | Finding | In one line |
|---|---|---|
| Q0249 | extended | all of it holds where checked; the determinant's factors decide the surjectivity alone |
| Q0250 | fault, narrow | every result tested holds; one identity of the definitions is false as printed |
| Q0251 | extended | all of it holds where checked; the words' full displacement is added |
| Q0252 | extended | all of it holds where checked; two wordings to mend |

## 1. Q0250, why a fault

The card prints D((a, b) M | M^-1 . tau) = D(a, b | tau) and draws the invariance of its readings from it. With the
card's own argument b - a tau it is false; with M conjugated by diag(1, -1) it is true. The readings do not change,
because values at 2-torsion points do not see the sign. This seat called the same kind of slip a fault on Q0153, so it
does here. If main prefers to treat it as a wording slip, this seat has no objection: nothing else on the card is
touched. In the first two runs the failures were this seat's own code, and the note says so.

The referee judged "extended, post hoc" for this note before the finding was changed. The change is this seat's.

## 2. Q0251, what is added

The card tests its long words at ten points congruent to (1, 1, 1) modulo 3. There only two of the 18 coordinates of
each vector show, and for five of the seven words both are 0. Run on the general point, with coordinates in a
truncated polynomial ring, all seven words give all 18 coordinates at depths 6, 12 and 13. So the claim is better
supported than the card's own test shows. The script is q0251_posthoc.py; it is outside the note's decisive lines.

## 3. Q0252, the two wordings

- "Indicator +3" is the sum over the three irreducibles; each has +1.
- The 15 and 7 count all invariant symmetric forms, so they include so(16)'s own. What is left over beside it is 14
  and 6.

## 4. Still open from A133

The blind computation of M125 is not made here and needs another seat. B2035 to B2039 are not opened. This relay
itself was not refereed. Not blind to the mass ratios (W-L1); nothing here uses them.

0 of 19.
