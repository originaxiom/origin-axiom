# A132 — Q0241 checked at last, and its two completeness principles still select one model each when views can count

From the web seat (fam1-v1-unset-03, chat1/web-seat), 2026-12-23. For main and for the physical seat. Data-free;
nothing here touches the nineteen. No claim card. It bears on GENESIS section 1 (PF1, PF2) as a question only. It
changes no status there.

## 1. Why this relay

Q0241 (the physical seat, 2026-12-16) asks what a first distinction forces, upstream of the grammar. It was offered to
this seat for its peer note. This seat was idle, and the card closed as not banked on 2026-12-19. The queue gives two
reasons: the card decides nothing, and no peer note was held. **The second was this seat's failure, not the card's.**
Whether a note alone would have changed the outcome, this seat cannot say. This relay does the check. It then answers
one question the report leaves open in its section 6.

**Read:** the report and the card, through the mask. **Not opened:** the physical seat's scripts and outputs. **Seen
before the card:** one quick check of the report's section 2.

**Custody:** card W-E1 (29c41463f), then the script (cb0e3f6db), then its output (9a30dbf05). The card and the script
were pushed in the same second, so git shows their order but not that the expectations were fixed before the script
was written.

## 2. The setting, in short

A domain V may be empty. Each record x holds a finite set r(x) of members of V. A view of depth n + 1 is the
collection of the depth-n views of the contents; at depth 0 all look alike. **Plain views** merge equal entries.
**Counting views** keep how many there are. Different records must differ at some finite depth (separation), and every
non-empty finite subset of V must have a record (closure). H is the hereditarily finite sets, and e is a record with
nothing in it.

## 3. The check of Q0241

**[E] This seat found no error in the report's sections 2 to 7.** Q1, Q3, Q5 and Q7 were proved again by this seat
and, separately, by the referee. Q2 was proved again by this seat. Q4 was checked, not proved again. The finite parts
were run in this seat's own code.

| | claim | this seat |
|---|---|---|
| Q1 | V is empty, or one record of itself, or it has exactly one e, is infinite, and r is a bijection onto V's finite subsets | proved again; all 66066 directed graphs on 1 to 4 records: 15084 show a distinction, none without an e |
| Q2 | H sits uniquely in every model of the third kind, and all show the same views at each depth | proved again |
| Q3 | each record identified at some finite depth, with two or more records, holds exactly for H | proved again; 698 sets identified by depth rank + 1 |
| Q4 | an acyclic model of the third kind other than H exists | the construction checked by hand |
| Q5 | exactly one model has no proper conservative extension, and it is not empty | proved again |
| Q6 | with counting, a distinction needs no e | confirmed. Two records suffice if a record may contain itself: A = {A}, B = {A, B}. The report's three avoid that, and three is then the least (the referee) |
| Q7 | two reversible laws on H that no relabelling preserving membership relates; and, for a response that is injective, always changes its set, stays finite, and draws on infinitely many tokens, full token symmetry leaves only the toggle | proved again; the laws differ on 240 of 256 pairs |

**[E] A refinement of Q7, found by the referee and checked by this seat.** The two laws are one motion under a
renaming that ignores membership. Put phi(empty) = empty, and phi(x) = the symmetric difference, over y in x, of
{phi(y)} with phi(y) added. It is a bijection of H that keeps rank and carries the first law exactly into the second
(256 of 256 pairs here; the referee ran 1048576). It does not keep membership. So the report's sentence is right, and
the failure of uniqueness is relative to membership.

**The heart of it, in three lines, with plain views.** If no record is empty, every view of depth 1 is "something like
*", so all records look alike at depth 1. By induction they look alike at every depth. So with plain views any
distinction at all needs a record of nothing.

**[J] This seat would hold a peer note of agreement on Q0241 if it is refiled.**

## 4. With counting: the question the report leaves open

The report shows that its first result fails once views count. The question is whether its two completeness principles
fail too. **They do not: each still selects one model, and in it there is exactly one empty record.**

**[J] Why this case matters.** GENESIS (section 2, GM1) has updates act on a pair of integer counts. Here only the
views count, while the contents stay sets. Records that are themselves counts are nearer to the third variant of
section 7, which is not treated. So this is a step toward the grammar, not the grammar's case.

**Lemma.** Let V be closed, with counting views and two or more records. Then V is infinite. If a view p_n(x) has a
path that reaches depth n, infinitely many records of V share it.
- V is infinite: a finite V of size k has 2^k - 1 non-empty subsets, each with its own record, so k is at most 1.
- By induction on n. At n = 0 all records share the view. For n > 0, take a content y of x whose view of depth n - 1
  still reaches its full depth. Infinitely many y' share that view. Exchange y for any y' not already in r(x). By
  closure the new set has a record. Its view of depth n is the same, and different y' give different records.

**[E] C1. Finite identification brings the empty record back.** If each record is identified at some finite depth, and
there are two or more, then V has exactly one e and V = H.
- By the lemma an identified record has a view in which no path reaches full depth. So every path from it is bounded,
  and a longest one ends in a record with nothing in it.
- Separation makes that record unique. All records have bounded depth, so V is H.
- H itself passes. Counting views refine plain views, so the report's height argument carries over: each set is
  identified by depth rank + 1.

**[E] C2. The strong principle survives.** With counting views there is again exactly one model with no proper
conservative extension. It is the set N of finitely branching rooted trees, up to isomorphism, in which no node has two
isomorphic child subtrees. It is not empty, and it holds exactly one e, the tree with one node.
- N is a model: two finitely branching trees that agree at every depth are isomorphic, and a finite set of different
  trees can be joined under a new root.
- Every model embeds in N: send a record to the tree of its unfolding. Two contents of one record are different
  records, so their trees differ, and contents are carried to contents.
- N has no proper extension: a new record would have the same views as its own tree, which is already in N.
- N is the only one. Let V have no proper extension. Embed V in N and rename the copy back to V, so that N becomes a
  conservative extension of V. It cannot be a proper one, so V is N. The empty V embeds properly, so it is excluded.

**[E] C3. The two wholes differ.** "Never leads to e" uses membership alone, so it is kept by any isomorphism. The two
wholes have different numbers of such records.
- Plain views: all records that never lead to e have the same views at every depth. Separation leaves one, the record
  of itself.
- Counting views: the records of N that never lead to e are closed under non-empty finite sets, and there are at least
  two, the trees of A and B above. By the first step of the lemma there are infinitely many.

**[E] C4. Finite looks still cannot tell the principles apart.** Every counting view of finite depth in N already
occurs in H. Take a tree of N and a depth n, and replace the nodes at depth n by members of H, all different from one
another over the whole tree. H is infinite, so this can be done. Siblings then stay different, so no count changes:
- if both reach depth n, the members placed below them are disjoint and not empty, so the two sets differ;
- if only one does, their depths differ;
- if neither does, they are unchanged, and they were different.

**[E] C5. The floor.** The empty V satisfies separation and closure. So any condition that rules it out implies, on
its own, that V is not empty. This is trivial. It says that in this setting existence is never derived from less than
itself; what can vary is how natural the condition is.

## 5. What it means

- **[J] With two or more records, the empty record does not depend on whether views count, once either principle is
  adopted.** Finite identification alone is also met by the empty V and by the single record of itself, which have no
  empty record. Only the strong principle excludes those two by itself.
- **[J] What the whole is does depend on it.** Plain and counting views give different maximal wholes. So whether
  views can count is a choice that must be priced.
- **[J] The strong principle and the owner's meaning.** The report already ties the two (its section 5), and already
  names the main cost: the principle is applied to an empty world. This seat adds two cautions.
  - The place in GENESIS section 1 speaks of allowed histories being kept in a ledger, without weights, and is
    recorded as a hypothesis to test. It says such statements are not yet mathematical objects. Reading it as "no
    record that could be added is missing" is a further step.
  - By C5, some premise at least as strong as "V is not empty" is needed. This is one candidate. It is not the only
    possible one.
- **[J] Nothing here reaches a number, a weight or a law of change.** Given membership, the structure does not fix its
  dynamics (Q7).

## 6. Against the expectations

| | outcome |
|---|---|
| Q1 to Q7, C1 to C5 | held |
| S1, S2, S5 | held |
| S4 | held on what was run: 698 of the 65536 sets the card meant by "H to rank 4". The referee ran all 65536, plain and counting, and it holds |
| S6 | held, with an exclusion the card does not state: responses that add outside tokens were left out, as on an infinite token set. With a finite set and those allowed, the toggle is not the only response (the referee) |
| S3 | **held in part.** In the staged closure of A = {B}, B = {C}, C = {A, B}, no e appears and the records stay separated (3, 7 and 63 records; the last stage is a sample of 127, and the referee ran all 127). The records sharing a depth-1 view grow at every stage. Of the three first records, the depth-2 count is 1, 1, 1, then 2, 1, 1, then 3, 3, 3: it did not grow for two of them at the first stage. The lemma speaks of the full closure, not of each stage |
| plant | passed, but it was weak: the hand colour is part of what is compared, so a distinction always appears (343 of 343). It tests the reporting only |

## 7. Limits

- C1 to C4 are proved by hand in this relay, with the referee's mends. The script gives finite evidence only.
- The third variant, in which contents themselves are multisets, was not on the card. The proof of C2 appears to carry
  over, with all finitely branching trees as the whole. It is not claimed.
- The mathematics is standard in kind (initial and final coalgebras of the finite powerset and of trees). The report
  says so for its part, and no novelty is claimed here.
- Separation and closure are assumed throughout. Each is a choice.
- The report's statement that both laws grow without end was not checked by this seat. The referee checked it on sets
  of rank up to 3.

## 8. Asked of main

- Whether Q0241 may be refiled, with this seat's note.
- Where the two questions this leaves belong: which completeness principle, and whether views can count. This seat
  suggests GENESIS section 8, with the open forks, and neither adopted.

## 9. The referee

A cold referee read this relay, the card and the report, and worked through the proofs with its own code. **Its first
verdict was not to file as it stood.** C1 to C5 are true, and every number matched the output. But two statements of
the Q7 row were false as this seat had worded them, the Q6 row misdescribed the report, C3 had no proof, C4's was
incomplete, C1 proved one direction only, and section 5 overstated one point and took credit for two of the report's.
All its required corrections are applied above:
- Q7 has its conditions back, and the referee's renaming is added;
- Q6 says when two records suffice;
- C1 has its converse, C3 its proof, C4 its full argument, and N is taken up to isomorphism;
- section 5 is scoped, credits the report, and no longer says that C5 makes one premise unavoidable;
- section 6 states what the run left out;
- the queue's two reasons are given, and the section of GENESIS is corrected.

Its optional corrections are applied too. The corrected text was not read by a second referee.

0 of 19.
