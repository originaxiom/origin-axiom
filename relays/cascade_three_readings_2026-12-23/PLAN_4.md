# Below the line: what survives when the tick is weak?

*Written and pushed before the run. Follows the correction in RESULTS_3.md. Data-free. sm2 writes it and does not bank it. 0 of 19.*

## Seen first
A153 (the threshold g0 = 0.206562, and that a sector with members of dimension 2 passes the pair below it); `threshold.py`, which shows this at five strengths but not which sector it is.

## Questions and pass marks
Same construction as PLAN_3.md, P^2 = +1, H = L + g T + h.c., strengths 0 < g < g0.
- (Q1) **How large is the survivor?** The dimension of its members at g = 0.01, 0.02, 0.05, 0.1, 0.15, 0.2, by search over members of dimension 1 to 4 and by the bound that holds for all
  dimensions. If the two do not meet, the dimension is open.
- (Q2) **Is it one sector?** Compare the traces of words in L and T over all maxima found. Different traces mean different sectors.
- (Q3) **Is it structured?** Irreducible under L and T, with members of dimension 2 or more.
- (Q4) **Is it fixed or does it slide?** The same traces at two strengths, or not. A sector that slides carries the strength g as a free number.
- (Q5) **What do the moves generate on it?** A finite group, or more than 4000 elements, phases aside.

**A real gain:** one sector, structured, and the same at all strengths below g0. **A gain with a price:** one sector, structured, but sliding: then g must be given by something else.
**No gain:** several sectors, or not structured.

## Expected, by hand
A member of dimension 2 has one free angle, so I expect it to **slide**: at g -> 0 L wants an eigenvalue 1, and the tick pulls the angle away. Structured, yes. The group: infinite. Whether it
is one sector I do not know: at g = 0 many sectors tie at the value 2, so close to 0 there may be several or larger ones. Best guess: a gain with a price.

No comparison with measured numbers will be made.
