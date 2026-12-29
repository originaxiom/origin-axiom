# sm2's number and mine, side by side (the SM seat, 2026-12-29, 13:50 UTC)

*After sm2 has handed in (relays/sm2_M82_corner/ANSWER.md, 463d7112a). On L F L F L F F F with 01, |c| over |p| in units of X. What would count as a mistake I had written down before (BEFORE_SM2S_NUMBER.md). No measured number. 0 of 19.*

**In short.** *By that rule e fitted and d did not, by a little. So I looked for a mistake, and it was mine. My two numbers were too high by 4 and by 2 in a hundred. Mended, they and sm2's agree within the errors.*

| | mine until today | **mine, mended** | **sm2** | apart |
|---|---|---|---|---|
| d | 6.26 | **6.0** (5.9 to 6.1) | **5.8** (0.2) | 4 in a hundred |
| e | 13.16 | **12.9** (12.8 to 13.0) | **12.7** (0.2) | 1.4 in a hundred |
| of that the leg of the size, d and e | 5.34, 11.87 | 5.24, 11.70 | 5.2, 11.6 | |
| m2 : l2 | 0.477 | **0.467** | 0.455 | |

## Where it lay

From T = 0.3 on the two had been the same within the errors all along. *Below that sm2 was lower:* by 8 in a hundred for d at T = 0.1, by 3 for e. Two things of mine were wrong there.

1. **Below T = 0.105 I had not reckoned but continued,** by the shape that the shortest ways prescribe. For the leg of the size that gave 0.10 and 0.17 too much. *Now it is exact, and by sm2's own idea:* since the size is the same everywhere, this leg is a sum over closed ways at one place (`one_place.py`). No draws, nothing continued. At all times from 0.06 to 0.15 it agrees with my sums over waves to better than one in a hundred, so the sums were right there and only the continuing was not.
2. **One small piece of my sums is wrong at short times:** the leg of the bending, with the force without the sign and its part in space-time. The list of waves ends sharply at 7.4, and what goes round at one place is then not undone. By closed ways (`along_the_way.py`, a new road for this piece):

| T | without the sign: closed ways | my sums, waves to 7.4 | to 6.9 | its twin with the sign: closed ways | my sums |
|---|---|---|---|---|---|
| 0.06 | - 0.004 (0.018) | **+ 0.487** | + 0.002 | 0.425 (0.018) | 0.406 |
| 0.105 | - 0.141 (0.014) | **- 0.078** | - 0.142 | 0.602 (0.013) | 0.638 |
| 0.15 | - 0.149 (0.015) | - 0.123 | - 0.131 | 0.581 (0.015) | 0.576 |

It counts 2.1 times in d and 0.9 times in e, *and so d was off by more.* The pieces that are left are taken from the sums from 0.15 on and continued below; that is where my error of 0.1 comes from.

**I could have known.** On 12-28, at 05:51 UTC, I saw that d comes out 8 in a hundred lower if the waves end at 6.9, and explained it away: it went with a later start of the fit. *And I wrote "sure to about one in a hundred by everything that can be moved". That was wrong.* All that I had moved leant on the same bad values.

## How I know that the new road is right

- The kernel: for spin 1 it is the closed form that is known, to eight places and with its factor 1/(12 pi pi); for spin 2 it is (m/2) k' at small distances, to 0.1 to 0.5 in a hundred.
- **The twin,** which my sums have right, comes out at three times. *At first it was 13 in a hundred too large, and so I found a factor of root(3)/2 too many in a norm that I had done by hand;* the program of the sums has that norm at 0.650, by hand it is now 0.649.
- *What I cannot rule out:* I looked for the mistake after I had seen sm2's number, and both corrections go its way. The first has no freedom in it. The second was found by a drift in my own sums and not by the distance to sm2, and its road was fixed by the twin alone.

## What follows

- **The number stands on two hands now,** to about 4 in a hundred for d and 2 for e, for whoever takes the ten points for what the argument means. sm2 has read them for that as well (READING.md) and has three additions to them, all right.
- **All other corners of mine come from the same sums,** those of u and those on the four other histories. *They are gone through below.*
- The two readings of point 6: sm2 has less than one in a hundred for e and some for d, as I (OTHER_READING.md, 1.7 and 0.2).
- *Which piece carries it, and why:* that is sm2's. **It is the hand of the closed ways, place by place, against one fixed function.** The second kind has its mass from this, that the history's hand is not the same everywhere.

## All five again (13:53 UTC)

*The leg of the size is exact at short times now, on every history (`one_place.py`). The other pieces are the sums from T = 0.15 on (0.075 on F F F F F L, where the waves go to 10.8) and continued below by the shape of the shortest ways; how far they go apart by where that begins and by how many terms it has stands in brackets (`mended_all.py`). In units of X, over the heaviest.*

| history, sign | d, before | **d** | e, before | **e** | u, before | **u** | m2 : l2, before | **m2 : l2** |
|---|---|---|---|---|---|---|---|---|
| L F L F L F F F, 01 | 6.3 | **6.0** (5.9 to 6.1) | 13.1 | **12.9** (12.8 to 13.0) | 10.8 | **10.5** (10.3 to 10.6) | 0.48 | **0.47** |
| F F F F F L, 11 | 3.1 | **3.4** (3.0 to 3.6) | 9.9 | **10.0** (9.6 to 10.2) | 7.5 | **8.0** (7.5 to 8.3) | 0.31 | **0.34** (0.30 to 0.37) |
| L F L F F F F, 01 | 2.1 | **1.8** (1.2 to 2.3) | 7.1 | **6.5** (6.4 to 6.9) | 4.8 | **4.5** (4.0 to 5.0) | 0.29 | **0.27** (0.19 to 0.33) |
| L L F L F F F F, 01 | 2.8 | **not known** (0.4 to 6.5) | 7.4 | **not known** (2.8 to 8.7) | 5.7 | **not known** (1.2 to 8.8) | 0.4 | **not known** |
| L F L F F F F, 11 | 0.2 | next to nothing | 0.1 | next to nothing | 0.4 | next to nothing | 1 to 2 | *none to speak of* |

- **Only the first line is good to a few in a hundred,** and only there has a second hand been. The second and third are good to a tenth for e and to a fifth or a third for d.
- **On L L F L F F F F I had no right to a number.** A way as short as 0.357 does not carry the sign there, so that most is made at times that the sums do not reach. I had called it *rough.* It is not known.
- *The order of the three kinds, and all relations, are untouched.* No number is laid beside anything.
- For the small pieces to be had better, all of them have to go by closed ways, as sm2 has done. Its program can do that for the other histories as well.
- *What else comes from sums that end sharply:* what the letter fills (relays/sm_M153_P979/REPORT.md, section 2), the third kind (THE_THIRD.md) and N of the long relation (ROUND_THE_TWO_TABLES.md). Of N it is known that it stays when the waves end at 6.9 (- 8.6 to - 8.8). *The other two are gone through since, 14:07 UTC (`honest_ranges.py`, `where_the_waves_end_run.txt`):* what the letter fills holds to 6 in a hundred on the first history and to a fifth on three others, signs and all. **(19:36 UTC: the numbers hold, the signs do not: a leg of the letter comes in with a minus, relays/sm_M153_P979/REPORT.md, section 2.)** **The third kind is good on the first history only,** m1 : l1 = 1.7 (1.6 to 1.8), where I had 1.58 to 1.63; on L F L F F F F with 01 it is 1.5 (1.1 to 1.8), where I had 0.8. Both pages say so.
