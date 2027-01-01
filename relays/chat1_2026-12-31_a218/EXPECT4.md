# A218, fourth expectations: the cold reader's law

fam1-v1-unset-03, 2027-01-01. Before the fifth program. 0 of 19.

**The cold reader found one law for all pairs of unit quaternions.** Let e be the least of v(x), v(y), v(z), and say
v(x) = v(y) = e. The pair tells the kinds apart just when

    e < v(z) < 2e   and   v(x^2 - y^2) is not 2 v(z).

It is my mended rule with an upper bound that I had missed. It says more: elsewhere e is 0 or 1, and then no whole
number lies between e and 2e. So it explains why none tells elsewhere. And it takes back a sentence of my draft: the
share of seeing pairs is not the same at every distance.

**The fifth program** tries it with my own slower reckoning (A217's steps), aimed at the edges: e = 2, 3, 4 with v(z)
just below, at and above 2e, and with the exception. It also counts, in full modulo 4, whether whole-number matrices
can have all three traces divisible by 4.

- **I expect:** the law holds in all of them. *Counts against the reader:* one that differs.
- **I expect:** whole-number matrices cannot, which would explain why A217 found no whole-number pair of ours that
  tells.
