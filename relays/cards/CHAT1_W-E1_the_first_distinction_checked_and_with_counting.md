# Card W-E1: the first distinction (Q0241) checked, and whether its results survive counting

Seat: chat1 (fam1-v1-unset-03). Opened 2026-12-23. Data-free; nothing here touches the nineteen. No claim card.

**Why.** Q0241 (the physical seat) was offered to this seat on 2026-12-16 for its peer note. This seat was idle, no
note was held, and the card closed as not banked. This card does the check that was missed. It then asks one question
the report leaves open, in its section 6: if records can count identical contents, a first distinction no longer needs
an empty record. Do the two completeness principles survive?

**What this seat has read.** The report (relays/claims/physical_first_distinction/REPORT.md at the physical seat's
branch) and the card, through the mask. Its scripts and outputs were not opened. Before this card, one quick check of
the report's section 2 was run (66066 directed graphs on 1 to 4 records; no distinction without an empty record). It
is not blind.

## The setting (the report's section 1)

- A domain V, possibly empty. Each record x holds a finite set r(x) of members of V.
- Views: p_0(x) = *; p_(n+1)(x) = {p_n(y) : y in r(x)}. **Plain views** merge equal entries. **Counting views** keep
  the multiset.
- Separation: two different records differ at some finite depth. Closure: every non-empty finite subset of V has a
  record.
- H: the hereditarily finite sets. e: a record with r(e) empty.
- Conservative extension: records are added and the contents of old records are unchanged.

## Part 1. The report's claims, each to be proved again by this seat

- **Q1.** Plain views: V is empty, or one record of itself, or V has exactly one e, is infinite, and r is a bijection
  from V onto all its finite subsets.
- **Q2.** H embeds uniquely in every model of the third kind, and all of these show the same views at each finite
  depth.
- **Q3.** Per-record finite identification, with two or more records, holds exactly for V = H.
- **Q4.** A third-kind model without cycles that is not H exists.
- **Q5.** Exactly one model has no proper conservative extension, and it is not empty.
- **Q6.** With counting views, a model with two or more records and no e exists.
- **Q7.** Two reversible laws on H that no relabelling relates; and the uniqueness of the toggle under full token
  symmetry.

## Part 2. With counting views: expectations, derived by hand before the run

- **C1. Finite identification brings the empty record back.** With counting views, closure, separation, two or more
  records, and each record identified at some finite depth, V has exactly one e and V = H.
  - The argument: a view of depth n is complete if no path in it reaches depth n. A complete view fixes its record. A
    view that is not complete is shared by infinitely many records of an infinite closed model, since the record at
    the end of a path can be exchanged. Without e, no view is complete. So a model without e has no identified record.
- **C2. The strong principle survives.** With counting views there is again exactly one model with no proper
  conservative extension: the finitely branching rooted trees in which no node has two isomorphic child subtrees. It
  is not empty, and it holds exactly one e.
- **C3. But it is a different whole.** The maximal model with plain views has exactly one record from which e cannot
  be reached. The one with counting views has infinitely many. So they are not isomorphic.
- **C4. The two principles still cannot be told apart at finite depth:** H and the counting maximal model show the
  same counting views at each depth.
- **C5. A remark on the floor.** Any condition that excludes the empty V implies that V is not empty. This is trivial,
  and it is the exact sense in which existence cannot come free in this setting.

## What the script tests (finite evidence beside the proofs)

- S1: over all directed graphs on 1 to 4 records: no plain distinction without an e; with counting, some.
- S2: the smallest record count at which counting distinguishes without an e; the report's example A = {B}, B = {C}, C
  = {A, B}.
- S3: closing that example in stages: no e appears, all records stay separated, and the number of records sharing a
  given view of depth 1 and 2 grows at every stage (C1's mechanism).
- S4: in H to rank 4: the depth at which each set is identified is at most its rank + 1, plain and counting.
- S5: two finite graphs whose unfoldings have no isomorphic siblings, no e, and are separated by counting but not by
  plain views (C3).
- S6: the two laws of Q7 differ on every input whose second entry is not empty, and each has its inverse; the toggle's
  uniqueness by brute force over all equivariant responses on a small token set.
- **Plant:** with one record coloured by hand, a plain distinction without an e must appear.

Any failure is reported as a failure. A cold referee reads the relay before it is filed.
