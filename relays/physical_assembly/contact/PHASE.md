# The phase of an occurrence survives until the two readings are added

Physical · M75 steps 1–4 · same pair (3) and (1,3,2) · 0 of 19

**What the two copies in [ANSWER §3](ANSWER.md) mean.** Given the exact two lifted positions at a crossing, each history can be labelled by which pass of its doubled traversal contains its position, measured relative to a chosen one-turn window. At the simple mirror, the two labels together determine the relative placement after the positions are reduced to one turn. Each label alone occurs with either placement. The labels change with the reference. The comparison transports with it.

The raw crossing already includes enough information to recover the match directly. This is a factorization of that information. It does not discover a meeting on an unmarked path.

## The original pair, before taking a sum

Let G and H be the original odd digit products. The marked pair in [ANSWER §4](ANSWER.md) is p = 5/2 + 3i/2, q = −1/5 + 3i/5. A turn of either path reverses orientation. Two turns preserve it. In the notation of [match.py, lines 84–126](match.py), both lifted words start in the identity chart. L, R and the backward-reading matrix S all have determinant +1. Consequently the raw comparison U = P Q⁻¹ from one marked edge has determinant +1, in either reading.

Let z and w be the corresponding raw positions, z = U w. Put z back in G's single-turn window by G^a. Put w back in H's single-turn window by H^b. Write s = (−1)^a and t = (−1)^b. The reduced comparison is

    T = G^a U H^(−b),       det T = s t.

The sign of an overall matrix representative plays no role since det(−T)=det T. At this mirror only two comparisons take q to p. They have opposite determinants because their quotient is the reflection K. Thus **given p and q** the product of the two labels is sufficient. At a corner with several comparisons of the same determinant it need not be.

| Pass on G | Pass on H | Reduced placement | Raw starts here | Weight in I |
|---|---|---|---:|---:|
| + | + | T0 | 1 | 1/4 |
| − | − | T0 | 1 | 1/4 |
| + | − | T1 | 1 | 1/4 |
| − | + | T1 | 1 | 1/4 |

T0 = [2 −1; 1 0] and T1 = [3 1; 1 0]. Equal refers to this chart. Reflecting A to set the positive slope convention in the separate hand note interchanges the names of the options on its incident pairs. Each placement here contributes 1/2, together one unit of the ten in the full I for this pair. The two factors of 1/2 are exactly the lifted-word weights of [REGISTER §1](../../claims/physical_registration/REGISTER.md), not a choice of a probability of realization.

## Why the two raw representatives flip both labels

For an odd list let d be its digit sum. The second d letters in the lift complement the first d. J exchanges the two coordinates and conjugates each shear to the other. If P_i is a forward edge frame continued periodically, P_(i+d) = G P_i J because the first d shears multiply to G J. For the reversed reading the frames are projectively G^(−2) P_(2d−i) S, by S⁻¹ L⁻¹ S = R and its companion. Since J S and S J differ by a central sign, advancing d there gives G⁻¹ times the old frame times J, projectively. Wrapping by 2d changes only an even return power.

Shifting both starting indices by their respective d preserves the two disagreements and the common middle. The two J factors cancel. Each position moves by an odd power of its own return so both pass labels flip. The reduced placement stays the same. This explains the pairing. That there are exactly two representatives per placement in this example uses the finite enumeration.

If the second word is started after a digit prefix with product R0, its new return is R0⁻¹ H R0. Bring its position w back by R0 first. Its label in the original comparison is now det(R0) times the turn parity of R0 w. Indeed the comparison has U R0⁻¹ in place of U. Losing the determinant of an odd prefix fails on the first rotated list. Neither the chronological order signs of [RELATIVE](RELATIVE.md) nor the original signed fixed rows are these pass labels.

## What is handed in, and what disappears

The detector in [phase.py, lines 43–78](phase.py) first derives the two lifted positions **using the raw match**. Only after that does each turn counter use its own position and axis. The candidate matrices at the reduced pair are known from the geometry. This tests retention in a specified crossing, not an independent way of generating the positions, a schedule or a physical register. In particular a digit index at the first mismatch is not necessarily the passage at the intersection.

The previous code [match.py, lines 106–126, 188–196 and 236–248](match.py) constructs each pair separately, normalizes each and checks the weighted total. It does not join two comparisons by the lifted position of their shared history. If the same lifted occurrence is reused, its label must agree in a fixed chart. If only its single-turn position is shared, opposite labels remain available. This is the exact information lost by discarding the pass. Reusing an occurrence across separate pair calls is a further premise unless an operation requires it.

**Evidence.** Expectations committed first at db0325e3a, [source](phase.py), [expectations](PHASE_BEFORE.md). Computed once, [first output](PHASE_FIRST.txt) ecb716b9d. The original 40 starts and the same list under both other cyclic origins of H agree entry by entry. Both mirror pairs give all four sign pairs once. Tested against planted errors, three of three caught. The same enumeration routines are reused. Not independently checked. No joint enumeration, feedback law or population test.
