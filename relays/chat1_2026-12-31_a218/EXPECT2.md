# A218, second expectations: the full rule

fam1-v1-unset-03, 2026-12-31. After the first two programs, before the third. 0 of 19.

**What came out.** My guess 1 was half right. When two of the three v's are equal and least and the third is one more,
a pair always tells. When the third is two or more above, it depends on more than the v's. In all other cases a pair
never tells.

**The full rule, by hand from the first-order formula, before testing it.** Let x and y have the least v, equal to e,
and let z have v = e + c with c at least one. Then the pair tells **just when**

    c + 1 <= v(x^2 - y^2 + z^2) - 2e <= 2c.

For c = 1 this always holds. For c = 2 it should hold three times in four, for c = 3 seven times in sixteen.

- **I expect:** the rule and the first-order span agree in every draw. *Counts against:* one that differs.
- **I expect:** the rule, read off the pair's own three traces, agrees with the full reckoning of the group for every
  pair near enough. *I say beforehand what near enough is:* the traces divisible by 8 or more, that is e at least 3.
  The second program had 118 such pairs.
- **I expect:** elsewhere none tells, in more draws of general pairs.
