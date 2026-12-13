# Second producer seal · 2026-12-14

The initial results are preserved at c4169ab93 (producer.txt for
72da44610). After seeing those results, extend beyond the one-fixed-line
class. Keep the same carrier, gates, inverses, braid and failure plant.

For each W at modulus 5^n stop at the least positive d for which W^d
is scalar. Predict W^d = s I with the same sign at every depth. With
a prepared triple (x,y,x), x distinct from y, expect x and memory
back at x, the direction back at its initial value, and the source
equal to y exactly when s=+1. This equality test should be independent
of the initial direction. The final source itself may vary in the
negative case. Across the 120 group elements expect 45 positive
and 75 negative. These are group counts, not word probabilities.

Test all 120 matrices, all 20 unequal ordered pairs and all six
directions through actual gate steps at five. Check exact scalar
orders on all 15000 matrices at 25. As a noncommuting control test
J^4, J=L r L, on differences L and R^5 at 25. Despite its identity
matrix the source support must move. This is a restriction on the
state domain of the matrix result.
