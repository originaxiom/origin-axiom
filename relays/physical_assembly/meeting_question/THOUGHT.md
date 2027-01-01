# Preserving every relationship need not preserve every combination

Physical · P-899 thought for M79 · hand argument, not independently checked · 0 of 19

[Question alone](QUESTION.md) at 87ac8ea95. This page explains why the proposed test might be worth doing. No run, campaign, or new law of events. The premises about a common lift and the counting unit below are explicit and conditional.

## The same position, three ways through it

Take the same two examples as [UNFOLD §§2–3](../contact/UNFOLD.md) together. Denote the three marked axes by A, B, C. Use the coordinates and digit matrices on the question page.

    A = [3 1; 1 0],   B = [9 4; 7 3],   C = [5 2; 3 1].
    T = [2 −1; 1 0],  K = [−1 5; 0 1].

T sends q to p. The only projective integral isometries fixing p are the identity and K. Indeed |cp+d|=1 requires c=0 since Im p > 1, and d=±1. The real part then gives the identity or x ↦ 5−x. Transport B and C by T. Their conjugate matrices are [−5 21; −4 17] and [−3 13; −2 9]. The three centres in this chart are 3/2, 11/4 and 3. Their slopes at p are −2/3, 1/6 and 1/3. The absolute slopes are distinct and nonzero. All pair options are transverse. Each pair permits exactly two projective identifications of the marked points.

## The exact price of asking for one arrangement

For the calculation choose the positive slope version of each axis as its reference by reflecting A. Give each lifted axis a bit x_i indicating reflection from its reference. A single joint arrangement means that each of A, B, C uses the same lift in both comparisons in which it participates. It supplies relative bits e_ij = x_i + x_j modulo two.

| AB | BC | CA | representative (A,B,C) |
|---|---|---|---|
| 0 | 0 | 0 | 000 |
| 0 | 1 | 1 | 001 |
| 1 | 0 | 1 | 011 |
| 1 | 1 | 0 | 010 |

The three relative bits sum to zero modulo two, and this is sufficient. Set x_A=0 and recover x_B and x_C from the incident pairs. Complementing all three is the common reflection. Changing one reference toggles two incident labels, preserving the test. Equivalently compose the three comparisons around the triangle, taking inverses as needed. The product fixes p. Its two possible values are the identity and the reflection, up to a change of frame.

Every single option occurs, and any two edge choices extend uniquely. Of eight formal triples, four admit a joint lift. **No history has been excluded.** An odd combination remains a perfectly good list of three independently made comparisons. A demand for one common lift is doing the work. A choice of the same incoming side for all three gives a consistent arrangement by construction. Nothing here forces that convention.

## An independent way to see an obstruction, by hand

Even retaining only acute angles distinguishes the two options per pair here. Take tangent representatives (3,2), (6,1), (3,1) after the reference choices. Absolute dot numerators for equal and unequal placements are respectively AB (20,16), BC (19,17), CA (11,7), with squared norms 13, 37, 10. Reflection preserves those norms. In the coherent choices all three representatives can point to increasing x and all dot products are positive.

For example, ask for 20,19,7. The determinant of the putative Gram matrix is

    13·37·10 + 2·20·19·7 − 13·19² − 37·7² − 10·20² = −376.

Even the most favourable signs fail. Making the product negative decreases the determinant. Three real vectors cannot realize those three absolute dot products. Changing 7 to 11 gives determinant zero and the displayed vectors realize it. This is a check on one example, not an equivalence between all angle problems and a binary rule. A right angle to the wall or a larger stabilizer requires separate analysis.

## A stricter question about how often each option occurs

Suppose we only ask to preserve every pair possibility. Taking all four rows does it. If instead each pair list contains a single copy of each option and the joint list must reproduce the lists exactly by forgetting a member, that is impossible with whole copies. There would have to be two rows, the second the bitwise complement of the first. Complementing three bits reverses parity.

Allow a nonnegative weight for each row, used unchanged for all its projections. Write w0,w1,w2,w3 for the four possibly different weights in the order shown. Let each of the two entries on each edge have weight m. Then

    w0+w1 = w0+w2 = w0+w3 = m,     w0+w1+w2+w3 = 2m.

So each row weighs m/2. With unit pair weights this is half a copy per joint arrangement. With integer multiplicities the least positive common m is two, one copy per row. With normalized equal pair marginals each row weighs a quarter. These are different conventions for the same linear constraint. No probability interpretation follows. No independent pair sampling is used. The elementary obstruction concerns counting once per *distinct projective option*. B2106 raw starts, repeated traversals, phase weights and actual event multiplicities cannot silently be identified with those units.

An alternative with no joint sample space at all is to keep three separate pair lists. Those lists are unchanged. Hence their existence by itself does not select between independent accounting and a common event. Likewise nothing here establishes a time sequence or a record modified by an encounter.

## Why this is an open question for the programme

The parity calculation is the familiar composition of relative frames. The question is whether the actual rule for encounters ever **requires** a joint description with a common counting convention. SM3 M149 §6 already warns that moving between different occurrences can change the loop. The three comparisons in [ANSWER §5](../contact/ANSWER.md) use specified connecting arcs. The argument here concerns one marked shape with no such arcs. B2106 §5 concerns traceless products and B2121 §5 the signs of overlaps. Neither sign should be equated to K without a map. Chat1 A225 starts with actual relative elements, for which the composition identity already holds.

The common-frame requirement would be an input if the original law merely sums over pairs. Any follow-up should try to break that premise before computing a larger example. A physical update and a lasting record are additional questions.
