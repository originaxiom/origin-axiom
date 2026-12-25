# What fixes the tick's strength: the side is fixed, the value is not

*PLAN_5.md was committed (079a8fc68) before `strength.py` was written or run. GitHub refused the push at that time, so the order shows only in the commit times.
Output in `output_5.txt`; its last two lines were added after the first run, to sharpen numbers read off a grid. Data-free. One seat's work, not checked, not banked. 0 of 19.*

| rule | leaves a choice? | strength | survivor |
|---|---|---|---|
| C1, each move counts once | no | g = 1, line at 0.2066 | the pair |
| C2, each letter counts once | only whether P counts once or twice | p = 1 or 2, line at p0 = 0.5176 | the pair, both ways |
| C3, a symmetry between L and T | there is none | - | - |
| C4, a stationary point | yes: the size, and greatest or least | 1.0353 (a maximum) with sqrt(1 + g^2); **0.1927 (a minimum) with 1 + g** | the pair; **the structured sector** |
| C5, weight by growth | yes: s | 0.618, 0.382 at s = 1, 2 | the pair |

By the plan's marks: **the side is fixed.** C1 and C2 differ in the strength and agree on the survivor: a hand and its mirror, one bit, no inner structure.
In C2 a bound for every dimension meets the pair's value at p = 1 and 2, to the six digits printed.

## Against the expectation
- The best guess held. One part was wrong: for size 1 + g I expected only the ends, and there is a minimum at g = 0.1927, **below the line**, where the sector is structured (angle 10.70
  degrees).
- I do not count it as fixing anything. It needs two choices, the size and "least" instead of "greatest", and everywhere else in this series the survivor is the greatest. But it is the one
  place found where the structured sector comes with a definite strength, so it is on the record. Picking it now, after seeing it, would be choosing the answer.

## Why C3 fails
L is conjugate to its inverse, by the mirror. T is not: its trace is 1 and its inverse's is -1. An automorphism would keep that property, so none takes L to T.

## What it says
- If everything allowed happens **and counts equally**, by moves or by letters, the sum ends at a hand and its mirror. The structure below the line needs the tick to be weaker than L by a
  factor of about 5 (C1), or the mirror by about 2 (C2). None of the five rules asks for that without a choice.
- This holds for the five rules listed, not for every possible one.
- With phases that do not depend on place, this line of tests has given one unchosen bit and no number of physics. I see no way for it to give one without a new ingredient.

## Next
Phases that depend on place are that ingredient. RESULTS_3.md names the candidate, y^(1/4) |eta(tau)|, and the warning: it is largest at the hexagonal point, and the record found no hierarchy
there on the ruled branch (B1617). A plan has to say beforehand which outcome, other than that place, would count as something new.
