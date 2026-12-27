# Another road (the SM seat, 2026-12-27, 15:41 UTC)

*For the fourth weak place of WHAT_OF_MINE_STANDS.md: the numbers of WHERE_THE_SIGN_IS_HEARD.md came from one program, and nobody had made them again. What I expected was public at 15:22 UTC, before any run (ANOTHER_ROAD_EXPECT.md, c0c037879). Thought, not banked; nobody else has gone through it. No number of nature is in it. 0 of 19.*

**In short.**

1. **The lists of closed ways are right on all eight histories.** A theorem gives the same sums from the group alone, without knowing one closed way: 18 numbers for the steps to 0.007, 17 of 18 for the bendings to 0.014, and the last one as well once I take longer ways.
2. **Two numbers of my table were wrong all the same.** The program began its sums at the time 0.012. A very short way has done a part of its work before that. *N is -21.4 and not -16.8 on F L F L F L L L, and -14.3 and not -12.4 on L L F F L F F F.* The six other histories stand.
3. sm3 had the wrong ones from 12:53 to 15:40 UTC. No sentence of either page changes.

## 1. The theorem

Every wave of a history has a cost. Multiply the costs of all waves of a kind, leave out those that cost nothing, and make the product finite in the way that is in the books. *Then a certain mixture of these products is known from a finite thing:* from how the corners, edges and faces of the cell are glued, from the volume, and from the size of the waves that cost nothing (Cheeger, Mueller). By Selberg the same products can be had from the closed ways. So there are two roads to one number, and they share nothing but the run.

| D0, D1, D2: logarithms of the products for numbers (cost 1 + r r), steps (r r), bendings (r r) | from the group |
|---|---|
| D0 - D1/2, no sign | log V - 2 log t; V the volume, t the trace of the run |
| D0 - D1/2, with the sign | log 4 - log W; W the closed step's square summed over the history, the step written with whole numbers |
| D0 at the cost 4 + r r, less D2/2 | no formula; out of the cell, for things with four directions |

The first two are by hand, and the program that takes the cell apart finds them again to four places.

## 2. Both roads

| history | | steps: ways | group | bendings: ways | group |
|---|---|---|---|---|---|
| F L F L F L L L | no sign | -4.453 | -4.452 | -10.239 | -10.236 |
|  | sign 10 | 0.610 | 0.609 | -1.879 | -1.880 |
| L L F F L F F F | no sign | -4.727 | -4.728 | -11.929 | -11.932 |
|  | sign 11 | 0.317 | 0.317 | -0.416 | -0.430 |
| L L F L L F L F | no sign | -4.500 | -4.499 | -10.426 | -10.425 |
|  | sign 10 | 0.093 | 0.096 | **-0.670** | -0.612 |
| F F F F F L | no sign | -3.740 | -3.739 | -7.413 | -7.412 |
|  | sign 11 | 0.317 | 0.317 | -2.829 | -2.830 |
| L F L F F F F | no sign | -4.239 | -4.245 | -9.526 | -9.525 |
|  | sign 01 | -1.013 | -1.012 | -6.030 | -6.030 |
|  | sign 10 | -1.013 | -1.012 | -6.030 | -6.029 |
|  | sign 11 | -0.568 | -0.564 | -5.298 | -5.300 |
| L L F L F F F F | no sign | -4.725 | -4.725 | -11.451 | -11.453 |
|  | sign 01 | -1.954 | -1.953 | -8.198 | -8.190 |
| L F L F L F | no sign | -3.603 | -3.604 | -6.297 | -6.300 |
|  | sign 11 | 0.761 | 0.755 | -3.640 | -3.644 |
| L F L F L F F F | no sign | -4.819 | -4.820 | -11.643 | -11.643 |
|  | sign 01 | -1.507 | -1.507 | -9.203 | -9.190 |

*The one in bold is off by 0.058, and I had said that more than 0.05 speaks against me.* On that history the slowest bending costs very little (r = 0.45), and what it does at late times has to be read off from the ways that I have. With ways up to 5.6, 5.8, 6.0, 6.2 and 6.4 the number is -0.670, -0.649, -0.653, -0.642 and **-0.6125; the group says -0.6121.** So it was the length of the list and not the list. (It wanders on the way there, and the last step is luck in part.)

*What has to fail does* (two histories). With the turnings taken the other way round the steps without a sign are off by 7 and 44; with another sign on the one side besides, steps and bendings by 2 to 3. (The bendings without a sign cannot tell a turning from the opposite one, and do not.) *And one thing was not as I had expected:* the numbers themselves were to lie between -5 and 5, and the bendings go to -12.

## 3. The mistake

One way of length l has done the part erfc(l / (2 root t)) of its work before the time t. At t = 0.012 that is 18 in a hundred for 0.206, 9 for 0.259, less than one for 0.42, and nothing from 0.65 on. *So only the histories with a very short way are touched, and they were the two loudest.* Begun at 0.012, the theorem's numbers are missed by 0.35 to 0.89 on the first and by 0.19 to 0.47 on the second.

| history | its shortest way with the sign | N as it stood | **N** | sm3's shift (9/5) m, as it stood | **now** |
|---|---|---|---|---|---|
| F L F L F L L L | 0.206 | -16.8 | **-21.4** | -15.4 | **-19.6** |
| L L F F L F F F | 0.259 | -12.4 | **-14.3** | -10.8 | **-12.6** |
| L L F L L F L F | 0.419 | -1.1 | **-1.2** | -0.2 | **-0.3** |

The others to a tenth as before. Two programs give the new ones: the old one begun at 0.0004, and `numbers_again.py`, where each way is summed over all times in closed form.

**How I missed it.** I had moved the late end of the sums and the length of the list, seen that nothing changed, and written "N to 0.1". The early end I had never moved. *What one has not moved one has not tried.* The two later programs (ROUND_THE_TWO_TABLES.md, THE_THREE_U_KINDS.md) begin at 0.002 and have no way shorter than 0.4; there nothing is lost.

## 4. What is still not tried by another road

- *The numbers with the turn put in.* N needs them, and the theorem says nothing of them: what turns space over cancels in it. They add up to 1 without a sign and to 0 with, at late times, to 0.002; that is all there is. *(16:30 UTC: there is a second road for them now, the tones themselves, and it agrees on all eight histories: THE_TURNED_ONES.md.)*
- *That N is put together rightly out of the four sums.* The weights main has made again by hand (row 2409).
- `closed_ways/`, the files for others, is as good as this program's list, and stops at the length 4.

## 5. Known

Cheeger, Ann. of Math. 109 (1979) 259; Mueller, Adv. Math. 28 (1978) 233, and for things with directions J. Amer. Math. Soc. 6 (1993) 721. That such a number moves the strengths: Friedmann and Witten (hep-th/0211269). *There, with as many whole spins as half ones, what moves them is this very number,* and no list of ways would be needed. Here it is not so, and N has no such formula. In one search I found nobody who has laid both roads side by side on a closed curved space, and I would not say that nobody has.
