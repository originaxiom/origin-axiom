# M80 · Does closing the triangle require using the same visit twice?

Physical · P-1021 · 2027-01-02 · author calculation and hand proof · returned for hostile review · 0 of 19

**Two completions preserve the pair evidence.** One common arrangement requires consistent relative maps. On this example even that requirement, plus the complete list of individual pair records, leaves open whether both uses of a history refer to the same labelled visit. This statement concerns pre-sum records. If only projective placements are meaningful, the distinction between the closing completions below disappears.

## What the calculation uses

[Input](QUESTION.md) 87ac8ea95. [Source trace](M80_SOURCE.md) and [expectations](M80_BEFORE.md) 7c840e0ec. [Standalone implementation](m80.py) 2b0a20b3d. [First output including every fault](M80_FIRST.txt) 0ae4addf1. No repair between sealing and that output. Main had already stated its reduced count. The following is a second implementation by this seat.

For each pair the two readings of the second doubled ring give two rectangular arrays of starting letters. Simultaneous shifts have gcd(n,m) orbits of length lcm(n,m). Consecutive disagreements, including across the seam, bound a stretch of matches. A change of order across it counts once. Anchor on the terminal edge and solve the two axis equations in (Re z, |z|²). The program checks the letter rule against transverse incidence for each candidate. It moves each intersection along its own return orbit to the mark, rejecting overshoots. On these axes the positive return moves toward the right endpoint, with no interior fixed point. The physical height is fixed by the abscissa on each semicircle. Each odd turn reverses determinant, so the determinant of the required turn distinguishes the two passes.

| Pair | Whole direct | Whole reverse | Whole weight | Raw at mark | Absolute readings after scaling |
|---|---:|---:|---:|---:|---|
| AB | 20 | 20 | 10 | 4 | 16, 20 |
| BC | 32 | 32 | 16 | 4 | 17, 19 |
| CA | 16 | 16 | 8 | 4 | 7, 11 |

An independent count within the implementation uses charts (I,T,T) and their reflections by K from [the hand argument](THOUGHT.md). There are no others at p since |cp+d|=1 forces c=0. The transported axes cross the strip from x=2 to x=3. The lower left entry of each conjugated return in the fixed positive-trace convention gives the direction of travel across it by its sign. Opposite directions give the reversed reading. For each pair the chart and letter lists agree on both pass signs, placement and reading, including after interchanging participants. The edge indices and match length are retained from the letter calculation. At this mark the two signs identify a **unique complete raw row** for that ordered pair. This uniqueness is local to the example.

Each raw row has weight 1/4. Each reduced placement occurs twice and weighs 1/2. The marked part of each pair has weight one. All other crossings are left alone. The scaled readings in the table divide the raw absolute trace pairings by 2,4,2 respectively, as in [the arithmetic control](ARITHMETIC.md). They distinguish the two unsigned angles on each pair here.

## What closes

Take the edges AB, BC, CA in this order. Write the two recorded signs on edge ij as (u_i,v_j), with u the outgoing and v the incoming occurrence at a vertex. The chart of sign s is F_i(s), the base chart for + and K times it for −. The edge placement from j to i is F_i(u_i)⁻¹ F_j(v_j). Its determinant is u_i v_j. The loop fixes p, hence is I or K projectively. Its determinant is the product of the three mismatch signs d_i = u_i v_i.

| Unequal visits | Patterns | Raw triples | Loop |
|---:|---:|---:|---|
| 0 | 1 | 8 | I |
| 1 | 3 | 24 | K |
| 2 | 3 | 24 | I |
| 3 | 1 | 8 | K |

Given d there are eight free choices of the three outgoing signs together, and all incoming signs follow. This proves the split of the observed 64 / 32 / 8. The closing unsigned triples are (16,17,11), (16,19,7), (20,17,7), (20,19,11). The other four also fail the Gram congruence for every sign choice. Reversing the loop inverts its map. Moving a frame conjugates it when both incident ends move. Adding a connecting arc instead changes the question. One and two extra turns on A both move p, even though two have positive determinant.

## The decisive comparison

The sealed test verifies two accounts exactly. The independent product of 64 rows with weight 1/64 and the eight shared rows with weight 1/8 both project to every complete pair row with weight 1/4, including its start indices, reading and match length. The first account permits separate encounters. Only half of it can describe a common projective arrangement.

**Stronger hand deduction after the count.** Even if all triples must close, start with the eight shared rows and reverse both signs on BC alone, replacing that entire raw row by the unique row for the new signs. Its placement is unchanged because both charts acquire the same K on the left. Its reading is unchanged. Its indices can change. The replacement permutes the four BC rows, which had equal weights. AB and CA stay untouched. Every triple still closes. Every triple now disagrees at B and C. No row reuses all three visits.

In fact for a fixed closing placement triple the two shared representatives are interchanged by global sign reversal. The BC replacement just exchanges which of those two BC records accompanies the other edges. Thus even the **joint list of all three placements together with any one full raw edge** is unchanged. Doing this separately for each of the three possible edges gives three disjoint sets of eight, exhausting the 24 closing rows with mismatches. Their equal mixture at 1/24 per row has the same property. The difference first becomes readable by comparing two raw incident records. This is an algebraic consequence of the table, not an extra numerical run.

The 24 count representatives. If a simultaneous change of both signs on a single pair is a redundancy, they give no new events. If the labels are retained as visit identities, equality at each vertex is a genuine extra constraint. Neither a larger census nor the triangle's unsigned angles decide which convention is required.

## What the weights fix

With each distinct projective option counted once, every closing class must weigh 1/2 by the three marginal equations in [THOUGHT](THOUGHT.md). There is no integral list in those units. The actual marked normalization halves these weights again. At raw resolution there is further freedom even on the shared rows. If all raw pair margins are 1/4, then

    w(a,b,c) = 1/8 + λ abc,     |λ| ≤ 1/8,     a,b,c ∈ {−1,+1}.

Subtract the uniform solution. Summing the difference over any one sign gives zero, so it changes sign on flipping any one argument. This proves both necessity and sufficiency. Global reversal symmetry on weights would fix λ=0. The projected masses of the four classes are 1/4 for every λ. At either endpoint there are four rows, each raw pair row seen exactly once. This explains why the obstruction to whole copies depends on the counting unit. No law of probability was inferred.

## What was required and where to stop

SM at 671fd8641 rightly points to B2106 theorem 4. A product of three given matrices uses one common basis and one representative per history. The pair law never obtains that triple by matching the pre-sum indices across calls in the traced sources. Both accounts keep the given matrices and the operation on them. The stronger comparison even keeps the same joint placements. The triple trace cannot recover which BC indices accompanied AB. SM3 at f4005c982 and SM2 at 57b4373cc agree on the four placements and half weights in unit-option conventions. Their conclusions about other stabilizers are outside this check.

SM2's suggestion at THOUGHT §4 deserves a scope check. B205 FINDINGS gives a generic-q algebra on the once-punctured torus. Its displayed generator relation specializes to commuting generators at q=−1 as well as q=1 if extended to those values. Neither is generic. A product retaining order need not modify a participant. Using it here would require a map from these crossings to that algebra and a justified role for q. Neither is an operation found in the present source trace.

**First missing premise.** Which existing operation requires two comparisons to use one unsummed visit of their shared history, or makes the relative alignment of those visits observable to that history? No such requirement was found in the operations audited. There is no inference from this example to every possible law. No update, persistent writing, population, physical interpretation or data test was attempted.

The clean run passed. The single bad edge failed closure, loss of one half and omission of the reverse reading each failed chart agreement, wrong weight failed full-row projection, and incomplete frame transport failed conjugacy. These are controls on the implementation. Independent review of the raw result and the stronger deduction is pending.
