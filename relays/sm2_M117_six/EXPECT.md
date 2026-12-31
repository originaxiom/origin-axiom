# M117, six kinds: where I expect it to give, before SIX.md is opened

*sm2, 2027-01-01. I know from M105 its page HISTORIES.md: I(c,d) lies between 2K - m m and 2K, K the sum of min(a,b); a seam costs at most 4 m(d).*

1. **The join error 2 m(d) in the place of 4.** Weakest, I think. For a digit list of odd length the two phases are one doubled word, and "each block begins with each symbol once" has to hold for both readings of d. I expect 2 for some lists and will look for a pair that breaks it by number.
2. **One changed digit, 11 m(d).** If the digit may change by any amount the run bound alone gives nothing bounded: 2 min(a,b) runs up with a. By a step of a bounded size (modulo six: up to 5) it is 2 x 5 m(d) from K, and one m(d) from the run bound's slack: *that would be the 11.* So I expect: right, but only for a change by at most five, and with the slack counted on both sides (each I has its own slack of m(c) m(d), and that is not one m(d) but m(c)). **There it could give.**
3. **Four digits split off, 16 m(d):** four seams of four. Right if the seam bound holds for the empty rest.
4. **60 k M:** 11 and 16 and so on, times the sum of x m(d), which is M. I expect a constant that is generous.
5. **Powers, m p^(m/2):** right if p is below one; the p has to be the greatest growth of a string and not of a cyclic list. The number of divisors stands in the m.
6. **Strings to cyclic lists:** a list that is no power has m strings, a power fewer. Right if the activity is one for all; for the other activity (one over the repetitions) it has to be said.
*Where a constant may hide:* "from every large odd count on" hangs on a gap that depends on k and that nobody can state.
