# M75 · Can one meeting identify the two records?

Physical seat · P-1018 · phase 1, steps 1–4 only · computed once · no data or physical credit

> **Scope correction after SM3 M149.** [The same-side comparison and its limit](APPROACH.md) treat directed approaches separately from positions. The 6/14 result below counts fixed rows of the signed, one-turn returns. Squaring both returns gives eight nonzero fixed rows at all 20 placements. A projective line test gives a third count.

**Yes for projective records at a fully specified crossing of the two lines in the same surface of shapes.** The common edge with its direction and sides gives an identification up to an overall sign. **No in general for the pair of instants at which the two paths occupy the same quotient shape.** In the small case even the number of shared fixed rows can then be ambiguous. For two spaces merely described by separate histories there is no common edge given. This is a consequence of the specified geometry of an encounter. It does not cause two histories to meet, select a crossing or give an update rule.

[Beforehand](BEFORE.md), 68565f127. Main f38c10ca9, M75, M76. Main's summary disclosed the other reader's totals and interpretation. This page and both programs were completed without opening that reader's derivation or code. The totals were known targets.

## 1. Three different inputs

1. **Independent cyclic words.** No relative origin is included. The fixed rows of each return live in their own copy of the dual record space. An identity matrix inserted between independently rotated words fails the test in §4.
2. **Two matrices in a shared frame.** Here the comparison is already supplied. The axes in this placement may miss. The shared frame permits simultaneous basis changes.
3. **A specified occurrence of a W b facing b W a** in B2106 §4 with different a,b. Keep the two positions, shared turns W, direction of reading, initial side and both forks. Paths are periodic. Include the other reading of the second path, transpose of the turn sequence in the sense of reversing order and exchanging left and right. Use [REGISTER §1](../../claims/physical_registration/REGISTER.md) exactly. An even digit list has two starting phases at weight 1/2. An odd one is taken twice at weight 1/2. Powers count their traversals. Each raw pair contributes 1/4. Never infer the occurrences from their sum.

In the third input a **coarser observation** would keep only which position on each closed path maps to a common point of the quotient. The extra information at a resolved encounter consists of the relative placement there. A shape with a symmetry can admit several placements. The distinction matters even for a single pair of positions.

## 2. One edge, no common starting point

Use the B2106 triangle coding. L and R are the upper and lower unit positive shears, J exchanges the axes, S has rows (0,−1),(1,0). A digit t is L^t J. With a left start the alternating turns give the original digit product G for even run count and G² for odd. The other phase conjugates by J. Reading in reverse uses S because S inverse L inverse S = R and conversely.

Use frames P and Q at the beginning of the common stretch, after the differing turns. From the two original origins multiply the initial phase matrix (identity or J), then S if the path is read backwards, then the turns before this edge in that reading. Use the same local Farey flag for the two paths. The matrix

    T = P Q^(-1)

takes the second axis into the frame of the first on columns. Equivalently it sends a row r on the first path to r T on the second, by comparing r P with (r T) Q. This uses the common geometric record lattice, not a claim that every conceivable field on that lattice is identified. Under the changes of origin A,B the returns become A^(-1) G A and B^(-1) H B and T becomes A^(-1) T B. The rows are multiplied on the right by A and B. Changing the traversal representative multiplies T on the left and right by powers of the respective returns. Neither change alters the shared fixed-row count.

Sliding through a common prefix Z replaces P,Q by P Z,Q Z. T stays fixed. At an empty middle there is still one shared edge, with the two paths turning differently immediately on both sides. Keep both orders and both readings. No arbitrary choice of a subsequent common turn is allowed.

**Why projective uniqueness holds at that resolution.** An edge with its endpoints distinguished by the two labelled sides and with the adjacent triangle on the outgoing side specifies three ordered vertices. The two forks and the directed passage supply those labels in an aligned reading. A Farey edge has a unimodular endpoint basis and the adjacent vertex can be represented by its sum after choosing signs. Matching the three vertices gives an integral projectivity. In coordinates fixing 0, infinity and 1 an integral automorphism is ±identity. Jointly swapping the side convention changes neither projective matching. Reversing the joint traversal works likewise projectively. If one retains only an abstract equality of substrings, no such identification of two arbitrary fibres follows. The argument uses the actual triangle and its two sides. No basis at an unrelated point is chosen as a blank.

**Stabilizers before counting.** For an independently forgotten sign on either flagged frame the invariance equation over the integers, reals or F3 is −T=T, forcing a linear map of signed records to vanish. A *simultaneous* minus imposes no condition. The geometric identification of lines and the induced invertible map on symmetric squares survive. These are nonzero responses. In explicit generator coordinates a map commuting with both L and R has zero off-diagonals and equal diagonal entries by multiplication. Only ±identity are integral units. Specifying signed primitive bases or a positive lift on an oriented edge adds a convention. In particular J S = −S J. On the test pair, after moving into the same windows, raw forward duplicates agree as signed matrices, while raw backward duplicates differ by a minus. This does not erase the projective identification.

A meeting does not generally conjugate the complete returns. That would require G T = T H, impossible for the invertible maps in the example since the traces are 3 and 12. Coincidence of fixed rows at a point is a weaker condition.

## 3. Two ways of counting

[match.py](match.py), d5e566522, [first output](FIRST.txt), f14087175. Expectations committed first. Tested against planted errors, 5 of 5 caught. [Further expectations](DETAIL_EXPECT.md) and [detail.py](detail.py) at a111b8df8, [output](DETAIL_FIRST.txt) at b4b8c28c6, one more of one caught. Run with python3 -B from this directory. No scientific package or measured input. The script imports the previous check.py only for recovery of the old scalar.

**Turns.** At each pair of previous mismatches find the first later mismatch. Keep reversed order, compare the axis test even at failures, and carry the frame along the entire middle. Check for a crossing by the strict B2106 inequality with G and T H T inverse. Exchange paths by inverting T. Verify the scalar from the raw count against the simultaneous-shift method. On the small pair the two readings each give 6,8,4,2 raw starts at middle lengths 0,1,2,3. Both empty branches occur three times per reading.

**Return axes, independent of the turn-list enumeration.** For a positive return with entries a,b,c,d its invariant semicircle has centre (a−d)/(2c) and squared radius centre²+b/c, from the fixed-endpoint polynomial. Use upper half-plane points (x,y²), including conjugation in the action for determinant minus one. The positive attracting end is to the right. Choose a rational starting abscissa on this axis and end at its image under one return. Use the half-open interval. The bisections in window only make the search smaller. The chosen endpoints and all membership tests are exact. For a transverse placement there is a unique normalization of the two axis points into their respective windows by powers of G,H. Change T with them. The windows count **one supplied traversal**, not the shortest possible period.

Separately enumerate all integral T carrying z in the second window to w in the first, retaining only transverse intersections of the complete axes inside both windows. For entries a,b,c,d, write y_z,y_w for positive imaginary parts. From the height transformation,

    |c z + d|² = y_z/y_w,    |a − c w|² = y_w/y_z,
    c² ≤ 1/(y_z y_w).

The lesser endpoint height and the radius bound the heights. Thus c≥0 up to sign has a finite exact bound, and d and a lie in the intervals about −c Re z and c Re w with radii at most the square roots of the corresponding height ratios. For c>0 the determinant gives b. For c=0 take d=1 and enumerate the translations and reflections from the two abscissa intervals. All axes here have irrational endpoints, so no integral change takes an endpoint to infinity. Subtraction of the two circle equations gives a rational abscissa with positive squared height required. Coincident axes are not transverse.

The two computations agree **entry by entry**, including the normalized matrix modulo sign and both axis points, with two raw representatives per projective placement on the tested pairs. This factor reflects simultaneous phase exchange. The program compares full multisets, rather than inferring that factor from the total. No universal claim about other quotient conventions.

## 4. The example that has to break

    G = [3 1; 1 0]       H = [9 4; 7 3]        H' = [10 7; 3 2]

These are (3), (1,3,2), (3,2,1). For Q = [1 1; 1 0], H' = Q inverse H Q. The fixed rows mod 3 of G,H span (1,1), those of H' span (2,1). Inserting identity at the two starts changes two shared nonzero rows to zero. The trace test changes from 40² < 1924 to 44² > 1924. **The second bare start is a miss.** Carrying T from identity to Q restores the very same crossing and the two rows. This is also checked at all rotations of the second list on all occurrences.

For the original pair there are 40 raw starts, **scalar weight 10**, **20 projective placements**, **18 pairs of path positions**. Six placements have two shared nonzero fixed rows modulo three and fourteen have none. No sum of these counts identifies a particular meeting.

**The deciding counterexample within a single pair of positions.** In the windows of FIRST, the two points written as (x,y²) are (5/2,9/4) and (−1/5,9/25). The following two transverse placements send the second point to the first.

| T | signed trace test n | (1,1) T mod 3 | shared nonzero rows |
|---|---:|---|---:|
| [2 −1; 1 0] | −32 | (0,2) | 0 |
| [3 1; 1 0] | 40 | (1,1) | 2 |

The first point's projective stabilizer has order two by the same exhaustive height bounds. Its reflection K=[−1 5; 0 1] exchanges these placements on the left. On the right the reflection D=[1 0; −1 −1] exchanges them. They differ even in squared angle cosine, 1024/1924 and 1600/1924. Thus these are different resolved occurrences above the same coarse observation. A change of both coordinate frames carrying the records and actions along cannot turn the zero answer into the two answer. At the other doubled position both answers are zero.

If one forgets the branches and demands independent invariance just under the two point reflections, K T=T=T D leaves at most a one-dimensional image. Over F3 the program finds 3 solutions, including zero. With independent central signs only zero survives. On symmetric squares each reflection fixes a two-dimensional space, giving 81 solutions (dimension four) for the two independent point stabilizers. This last count concerns linear maps, not 81 geometric matches. The marked crossing has smaller stabilizers. Nothing here prevents adding a rule to choose an angle. Such a rule is extra.

## 5. Reversal and further adverse cases

- **Reversing a traversal with its lift** uses H inverse, then the indicated coordinate change S. The positive product of the reversed digit list is H transpose since digit matrices are symmetric. But S inverse H inverse S equals det(H) times H transpose. With odd parity, using the positive product alone swaps the two eigenlines. The transported inverse preserves the 6/14 split on every matched occurrence. The fresh positive reverse gives 4/16. This is a different signed return on the same projective geometry. The planted loss of this sign fails. Turning around the second path to align the common segment while retaining its original return does not change that original fixed-line test.
- **No row.** The return (1) fixes no nonzero row modulo three. Its meetings with (2) and (1,2) cannot give shared ones. Doubling either traversal and tripling the first were checked by reducing every placement back into the base windows. Multiplicities multiply. Retest the actual return on powers before claiming its fixed space is unchanged.
- **Equal totals.** (1) against (3) and (1) against (1,1) both have scalar 2. The first has four raw empty and four length-two middles. All eight are empty in the second. The scalar loses the occurrence list.
- **Three comparisons.** On (3), (1,3,2), (2), back to (3), three actual window representatives [0 1; −1 0], [0 1; −1 −1], [1 −5; 0 −1] multiply to [−1 6; 0 1], projectively nonidentity. Rows on the same path at different meetings are compared via its common origin in these windows, with no additional winding. Reversal inverts and changing the three bases conjugates the product at the first. Changing the connecting arcs by full turns can also change it. This is path dependence for that specified loop, not a derived curvature or evolution.

**Boundary of the result.** The record of a resolved meeting supports a projective comparison without an externally synchronized beginning. The relative placement is part of what the meeting means. Without that occurrence, the same two histories, even the same two instants, need not tell us which comparison to use. A common start has not been replaced by a law choosing an encounter. No part of step 5 is undertaken.
