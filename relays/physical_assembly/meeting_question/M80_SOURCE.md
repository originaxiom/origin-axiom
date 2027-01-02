# M80 step 1 · What enters the comparison?

Physical · P-1021 · before the new count · main d0532d002 · physical 4dd750931

**The first possible extra premise is an equality of visits.** A closed path, a marked position on it, and a visit on the oriented traversal need different indices. For example, two uses of the same itinerary may ask about the same stop on different circuits. The path and stop agree. The visits need not.

## Read against the implementations

| Source | Input, operation and result | What is already identified? |
|---|---|---|
| B2106 FINDINGS 15–23, 31–39, 53–57, 80 and verification/one_two_three.py 45–49 | Products of trace-free matrices in one basis, including the triple trace and Gram constraint | Each participant has one matrix in that calculation. Line 80 calls the comparison of records supplied. This calculation cannot take arbitrary pair-specific incarnations as a single triple. |
| B2106 FINDINGS 41–49 and verification/two_meet.py 24–45 | Two rings, two readings, two start indices. An order reversal across equal intervening letters identifies a crossing. | A shared edge for this pair. No third index, and no binding of the first index across calls. |
| B2121 FINDINGS 19–23 and 62–74 | Pair shares computed from the same three assigned elements can have negative product. | The share is a scalar. Its sign product is not the product of the three coordinate changes. The latter can telescope even when the former is negative. |
| [REGISTER §1](../../claims/physical_registration/REGISTER.md) and [check.py 58–80](../check.py) | Each odd word is doubled, the even case has both initial phases. Weight 1/2 each. Count sign changes along pair shift orbits in both readings. Weight each start 1/4. | The sum returns a scalar per pair. The multiplication of two input weights does not prescribe a coupling between three lists. |
| [match.py 84–126, 179–196, 236–248](../contact/match.py) | A raw edge map followed by two separate single-turn reductions. | Reusing one raw passage was possible before reduction. The reduced point forgets the pass. The mismatch index belongs to a comparison and need not be the point of intersection. |
| [PHASE](../contact/PHASE.md), [VISITS](../contact/VISITS.md) | Each path can be indexed at a particular ray visit. One pass label per incidence determines the sign of the reduced determinant in this simple mirror case. | A join using the very same visit on both incident pairs is well-defined. These programs never require that join between distinct pair calls. |
| B2107 FINDINGS 21,43,53,61 | Uses totals to update sizes. | Identical pair lists give identical totals before this operation. No test of a population here. |

## Two completions to try

Keep the original three words and all their pair outputs. Compare only the indicated local fibres of the three pair lists. Outside them nothing is changed. For this test the extra operation is a joint accounting whose projection onto each edge returns its original local list, including any start, direction and pass labels. There is no assumption that it is a probability in nature.

* One completion uses the same visit on both incident edges. Take compatible triples of raw rows. Try weight 1/8 per such triple from the three 1/2 input weights. This is a candidate common event.
* The other takes the product of the three local pair lists, retaining separate occurrences even for the same middle path. Try weight 1/64 per triple of rows. It describes three comparisons. Do not require it to be a single event. When an actual common triple of matrices is requested, both descriptions retain exactly the same original paths and the same common-lift construction on them.

These two extensions ask whether the edge data alone select their own joint accounting. If a source calls for a single map per vertex, the second cannot answer that request just by multiplying three independently chosen edges. Conversely if a source only asks for a pair, neither may discard any of its rows. The test below must check that the proposed weights really project correctly before this distinction is invoked. This is a scoped source trace, not a claim of absence in every branch.
