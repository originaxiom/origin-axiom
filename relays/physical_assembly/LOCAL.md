# Everyone meets. What changes locally?

Physical seat · hand derivation for attack · P-1017 · no physical identification · 0 of 19

[REGISTER §2](../claims/physical_registration/REGISTER.md) already differences the matrix of single digits on both sides and obtains the edges of a chain. Here a source can have arbitrarily many runs, in any order. The direct response is still confined to three positions in a specified family of comparisons. Inside those three positions the context can reverse the sign.

## Which experiment?

Use the exact two-reading, positive cyclic crossing law of REGISTER §1. Write J(a,d) for the cost I((a),d) between a one-run recipient of length a and an arbitrary source d. Keep powers. For the entire population the direct cost at that recipient is s(a) = k sum_d x_d J(a,d). Take the relative reading s(a+1) − s(a). At a stationary point this is also log of the ratio (x_(a)/z_(a))/(x_(a+1)/z_(a+1)). Both standard activities give z=1 on these recipients.

Raise a single run b of d to b+1, obtaining e. Move an amount u of occupation from d to e, holding every other weight fixed. This preserves total occupation and run mass, not the sum of digits. It is a variation of the cost functional, not a proposed time step or a second stationary solution. The direct change in the relative reading divided by ku is

    R(a) = F(a+1) − F(a),     F(a) = J(a,e) − J(a,d).

**Claim.** F(a) = 0 for a < b and F(a) = 2 for a > b+1. At the two intervening sites F is in {0,1,2}. Thus R vanishes outside b−1,b,b+1. For b ≥ 2 the three signed entries sum to two. At b=1 there is no site zero, so the observable sum is 2−F(1). This is exact for a change of any allowed amount u. Arbitrary other histories may already be present.

## Reading mixed words exactly

Compare each digit d_i with a. Mark the non-ties by their strict signs. Go around the cyclic list of marks including the wrap. Let B count consecutive marks with the same sign at odd distance in runs, or opposite signs at even distance. Use a whole circuit for a lone mark and zero bonuses for no marks. For m runs,

    J(a,d) = 2 sum_i min(a,d_i) − m + B.

The opposite switches and constant middles give the first two terms by REGISTER §1. For clarity, immediate switches give m and each additional depth h≥2 up to each minimum gives two. For a mixed middle the first matched run must end simultaneously on both sides. One side starts a complete run, the other uses its proper suffix. For each strict mark this pins down one alignment for each compatible phase and reading. The differing letter immediately before it is on the side of the shorter run, which has just switched into the match. The match continues across any intervening equal runs. At the next strict mark it is again the shorter side that switches first. The order of the two mismatches is reversed precisely when the shorter side is the same and the number of switches in between is odd, or when the shorter side is different and that number is even. The switch count is the distance of the marks. A successful alignment spans a switch, hence has mixed middle. There are no other mixed starts.

For each source run downstairs there are two occurrences across the phase lifts, each with weight one half. For each occurrence exactly one of the two singleton runs has the matching symbol, with weight one half. The reversed and exchanged reading gives the same total because it reverses the circular order of pairs and preserves the distance for the reversed pair. This yields one per successful pair. Repetition in an odd lift counts a wrap with the actual run distance, without resetting the letter. This also explains the earlier failed singleton shortcut at (1) against (1,2).

## Proof and sharpness

Away from b,b+1 the signs and ties stay unchanged. The minimum contributes zero to the change below the edit and two above it. At a=b the edit inserts a mark. At a=b+1 it deletes one. Inserting a mark in a nonempty list splits one gap into two. The old bonus is the exclusive-or of the two new bonuses, because the signed parity factors (product of the endpoint signs times minus one to the gap length) multiply, and a bonus means factor −1. Thus B rises by zero or two. Inserting the first mark gives zero or one. Deletion reverses this calculation. The minimum contributes zero at b and two at b+1. This proves the claim.

Three responses at b=2, in order of recipient comparisons a=1,2,3, for the **same unit edit** of the first digit:

| Source before the edit | R(1), R(2), R(3) |
|---|---|
| (2) | 1, 0, 1 |
| (2,2,4) | 0, 2, 0 |
| (2,3,3,2,3,3) | 2, −2, 2 |

In the last case raw costs for a=1 through 4 go from (12,20,28,32) to (12,22,28,34). Positive contacts permit both signs in a difference. These numbers are responses, not probabilities. A solitary run never changes the contrast at the corresponding site, while a mixed one can achieve either extreme. The context is carried by the spacing of the next unequal runs.

## What follows for the whole

At fixed k a superposition of these edits adds directly. In particular if none of the edited lengths touch the three relevant sites for a given comparison, that comparison is unchanged. For infinitely many transfers this statement holds under absolute summability in run mass by the fixed-recipient bound of REGISTER. The raw costs need not stay unchanged. The infinite background cancels in these differences without deleting any class.

This singles out a candidate for locality of **direct contrasts in run length**. There is no distance in spacetime here, no clock, no demonstration that the system itself uses these differences, and no locality theorem for arbitrary pairs of mixed recipients. The choice of unit edits and this family of comparisons is part of the question. A different linear combination of the same readings can be extended over the entire chain.

The next discriminating calculation is whether locality survives feedback. In a finite truncation with positive stationary x and fixed k, differentiating the actual rest equations gives (diag(1/x)+kI) δx = δ log z, where I denotes the crossing matrix. Define a source drive before inverting. Compare the direct contrast and the relaxed one on held-out recipients with unchanged activities. Test the constraint and zero-mode subspace before inversion. A dense inverse may spread the effect. Test decay versus distance uniformly in the truncation, mixed sectors, choice of rest and conditioning. A finite graph of contrasts is insufficient to infer a causal geometry.

[Sealed expectations](LOCAL_EXPECT.md) at cd94fb538 and 938639fb1. [First checks](LOCAL_FIRST.txt) at 6bb2089c5, [signed case](SIGNED.txt) at 63f6ca634. The 10,920 comparisons include repeats. The 780 ordered edits include rotations and powers. Spacing, fold and diagonal faults all failed. These are author checks against the existing letter method, not independent review of the proof.
