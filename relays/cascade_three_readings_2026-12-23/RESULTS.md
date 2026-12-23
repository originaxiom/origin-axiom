# What "cascade" means: the outcome

*PLAN.md was committed and pushed (91d27b7e7) before `cascade.py` was written or run. Output in `output.txt`. Data-free. Not banked: one seat's work,
to be checked by another. 0 of 19.*

| reading | outcome by the plan's own marks | why |
|---|---|---|
| cancellation | **passes in part** | three rules cancel, not one; two of the three leave one sector each; no single state survives on the histories themselves |
| typicality | **fails** | counting by moves gives 1/2, by size tends to 0.415: the answer is the counting rule (as B1813) |
| flow | **passes in part** | the start is forgotten, but every history has its own end: 400 histories, 400 ends |

## Reading 1 in detail
- **The rules.** With phases that multiply, equal strengths and mirror symmetry there are exactly four rules, up to the twelve characters of SL(2, Z). One is
  trivial and cancels nothing. Three cancel. No angle is left free.
- **Where cancelling comes from.** Forward moves alone never meet, so nothing can cancel. With inverses, histories meet, and a rule that respects every
  relation of the group gives them all one phase. Only a rule that breaks a relation cancels: a frustrated rule.
- **What is left.** The maximum over all unitary representations of every dimension is found exactly (the docstring's bound), and a numerical search agrees.

| rule (angles of L, R) | same phase for L and R | largest signed sum, of 4 | the sector that carries it |
|---|---|---|---|
| A (90, 90) | yes, the only one | 2 sqrt 3 = 3.4641 | one representation, dimension 2, image of order 12 |
| C (15, 165) | no | 3.3461 | dimension 2, two sectors, exchanged by the mirror |
| B (15, -15) | no | 3.8637 | dimension 1 only: a phase, no structure |

- **For A and C the survivor is the same object up to phases:** the group of order 6 acting on a doublet, that is the permutations of the three parities of
  the two records (W1, B1600).
- **On the histories themselves** the sum spreads: the largest share of any one place falls with length for every rule. A free motion on SL(2, Z) has no
  normalisable extreme state. So the single sector appears only if sectors are admitted beforehand.

## Against what was expected
Q1, Q2, Q4, A's sector, and readings 2 and 3 came out as written in the plan. Rules B and C had no expectation. The sampled check at large sizes in reading 2 was added
after the first run, because the count by size converges like 1/log.

## What it does not show
- **No value, no force, no family.** The three parities' permutations are the smallest non-commuting image of the moves, and are generic. The surviving number is algebraic.
- **That rule A is the law.** To have one rule instead of three, one more assumption is needed: that L and R carry exactly the same phase. That is a choice, now
  countable: (A1) multiplying, (A2) equal strength, (A3) the mirror, (A4) equal phase, and that sectors are admitted.
- That other kinds of sum (phases that depend on where a history is, not only on its moves) behave alike. They were not tried.

## What would decide more
1. Whether an action already on the record forces rule A's quarter turn, or another rule, on its own. If none does, (A4) stays a choice.
2. Phases that depend on place (an action along the path). There the sum could carry a scale; here it cannot.
3. A second seat's check of the exact bound and the count of rules.
