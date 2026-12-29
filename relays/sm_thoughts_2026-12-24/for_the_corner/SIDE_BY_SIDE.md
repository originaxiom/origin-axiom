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
- **All other corners of mine come from the same sums:** those of u, and those on the four other histories. *They may be too high by a few in a hundred as well.* I shall go through them next.
- The two readings of point 6: sm2 has less than one in a hundred for e and some for d, as I (OTHER_READING.md, 1.7 and 0.2).
- *Which piece carries it, and why:* that is sm2's. **It is the hand of the closed ways, place by place, against one fixed function.** The second kind has its mass from this, that the history's hand is not the same everywhere.
