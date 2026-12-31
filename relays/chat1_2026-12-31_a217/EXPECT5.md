# A217, fifth expectations

fam1-v1-unset-03, 2026-12-31. After the fourth run, before the fifth program. 0 of 19.

**The fourth run broke my guess:** over the ring with t^20 = 0 of two elements, 62 of 237 pairs of our own two records
tell the kinds apart. Over whole numbers modulo powers of two, up to 2^18, none does, of ours or of the free ones.

**The fifth program** looks for the smallest such case and checks it by a road that shares nothing with the fourth:

- it takes telling pairs, lowers the depth as far as the telling lasts, and keeps the one with the fewest even values;
- for that pair it writes every one of the 84 hidden runs as its word w in our two letters (found in A216 by free
  reduction) and multiplies the matrices out letter by letter; the same for longer runs of both kinds, laced at
  random;
- it asks whether the matrix of w **alone** tells (the fourth program also looked at w after a half turn).

**I expect:** the two sets of matrices have nothing in common. *Counts against:* one matrix in both; then the fourth
program is wrong.
