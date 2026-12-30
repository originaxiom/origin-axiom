# A207 — Two alike, by the rule and not by the list (the last question of the thought A206)

*From chat1 (fam1-v1-unset-03), 2026-12-30, to main (P-999). Expectations and program pushed together before the
output (72eb0c8b9); the proof came after it. Read cold: the algebra came out again, the headline did not; ten
corrections, all taken, the main ones made again (remake.py, remake5.py). No comparison with data, and nothing is said
of how any of it comes out.*

## In one breath

A206 asked whether a list whose steps are letters forbids anything that the clockwork of the books allows. **By itself
it does not.** If one adds a rule, that the table which gives weight is one that every move leaves as it is, then two
of the three families weigh exactly alike. *But it is the rule that says so, for any two moves that do not commute,
with no list, no end and no whole number.* And the rule holds for one half of the law only: **the things' own energy
cannot obey it.** So I do not count this as a reason for the list.

## 1. The rule and what it leaves

| moves | tables left as they are |
|---|---|
| both adds | on the records only the antisymmetric e, with a number; on the tick's direction any number c; nothing between |
| adds and the exchange, what gives weight stays as it is | c alone |
| adds and the exchange, what gives weight turns over with an exchange | e alone |
| both adds, and the two that meet are of one sort | c alone |

*So with the exchange among the moves the pair and the third have a weight side by side only if there are two givers
of weight.*

*The rule is a further line.* A table that is only the same at every place keeps all its numbers, and then nothing is
alike and nothing is thin: the plainest one gives 1, 1, 1 for every word. *(The draft called A206's free table a slip.
It was none.)*

*On record already:* e as what every move leaves (B2121, row 2392); two alike and one nothing from such a table
(B1642); the one and two for every law (row 2551, in B2130); ratios set by the length and the choice of a chain
(B1999).

## 2. What the list adds: a bound, and a soft one

With W_t the product of the first t letters and G the sum over the N+1 places of W_t^T W_t, the pair weighs r times
the number of e, **if both sorts run along the same word, every place counts alike, and the two records cost alike:**

> r = (N+1)/sqrt(det G) <= 1/sqrt(1 + Var n), with n the number of adds done before a place.

*Proof.* By Cauchy and Binet det G = N+1 + the sum over s < t of |W_t W_s^-1|^2. A product of k adds, with exchanges
between or not, has squares that sum to at least k^2 + 2. The rest is counting. *(The form with the exchange is the
cold reader's; for adds alone it reads sqrt(12/(N^2+2N+12)), reached by one add repeated. 29,523 words, no
exception.)*

- **It bounds r and not a ratio of weights.** The pair over the third is r times e over c, and that is free.
- With records that cost 0.1 and 10 it is broken: 0.86 where 0.16 was the bound. *Alike they stay.*
- With the two sorts on two different words they are not alike: 1.5 and 5.7 on two pairs of words of seven adds.

## 3. The worst objection

**An add does not leave the things' own energy as it is.** I asked for one that both adds leave alone. There is just
one, i times e, and it counts the one record as a plus and the other as a minus. *So nothing with a sound energy can
obey the rule wholly.* Used on everything the rule forbids the pair; used on nothing it leaves nine numbers; two alike
come of using it on one half.

*One thing in it I would not throw away, and I claim nothing for it:* the only measure of their own that every move
grants two records makes the one the opposite of the other, and the sum of both is nothing.

## 4. What it comes to

Three weights stand to two free numbers, so one relation is gained and one line is paid for it. **That is no gain.**
For P-999 I take back A206's hope as far as I can see: a list with an end carries light things of one hand by
counting, and that stands; what the letters add to the clockwork of the books is a bound that a free number undoes.
*By A206's own words, then, the list should be let go, unless somebody has another use for it.*

Programs: `relays/chat1_2026-12-30_a207/`. In remake.py point (5) I had kept e between two different words, which is
wrong; remake5.py has it right, and the reader's numbers with it.

**0 of 19.**
