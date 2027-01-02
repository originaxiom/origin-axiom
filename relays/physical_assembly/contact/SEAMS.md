# Crossing is locally visible. Exact coincidence can require an unbounded record.

Physical · M75 local information control · author argument for scrutiny · 0 of 19

[VISITS](VISITS.md) used an entire closed word to manufacture its list. How much of the word is really needed? These questions have different answers even for the same two paths.

- Given the alignment, do the paths cross? In the family below the same short letter certificates work throughout.
- Do the two alignments meet G at the same marked mirror point? No bounded neighbourhood of turns suffices, even when both candidate visits belong to one primitive ring.
- Can the existing full return answer? Yes. One linear exact test on its integer entries does it. A fixed finite-state scan of the turns cannot do it for all lengths.

No other history is needed for this test besides G and one opponent. Marks indicate the question being asked. No assertion that the grammar selects one mark, supplies a clock, carries a counter, or physically tests equality.

## 1. Same ring, different visits

Use the original G = (3), and as building blocks H = (1,3,2) and D = (1,1,2) of [UNFOLD](UNFOLD.md). Use the same letters for their digit matrices. Write

    H = [9 4; 7 3],     D = [5 2; 3 1].
    p = 5/2 + 3i/2,     q = −1/5 + 3i/5.
    T0 = [2 −1; 1 0],   T1 = [3 1; 1 0].

Both T maps take q to p. The question at a specified seam (the cut before the first digit) is whether its return axis passes q. Equivalently, do both images pass p? It does not ask whether the ring ever passes the point elsewhere.

For j ≥ 3 take two readings

    W = H^j D H^j,       V = H^(j+2) D H^(j−2).

These are one ring read twelve turns apart. It is primitive since the counts of 2 and 3 are 2j+1 and 2j. Its odd digit count gives 12j+4 turns per single traversal. Both readings start in the same phase. They agree for at least 6(j−2) turns to either side of their seam. They are conjugate by H², which is identity modulo three, so the trace and full return matrix modulo three also agree.

**Fixed crossing certificates.** The two short B2106 patterns, at the horizontal position of G's third L, are

    G     L L R          G     L L L R R
    back  R L L          ahead R L L R L

The middle words are L and LLR. Both have opposite forks, hence give transverse crossings. The backward reading begins by reversing and exchanging the opponent's turns at the seam. In the forward reading take the last turn of its first half. Both patterns follow from the adjacent H blocks. With S and J of [ANSWER](ANSWER.md), the edge frame on G at its third L is L². The corresponding opponent frames are S and M J L⁻¹ for a return M. Thus the comparisons are projectively T0 and T1 M⁻¹. The latter uses the same image axis as T1. This proves existence for a specified alignment. It does not infer an alignment from an unmarked substring.

## 2. The exact distinction

For M = [a b; c d] write f(M,z)=c|z|²+(d−a) Re z−b. The marked test is particularly small:

    5 f(M,q) = 2c + a − d − 5b = 0.

Both H and D pass through q. Their centres 3/7 and 1/3 are different. For every matrix X and integer n ≥ 0,

    f(H^n X H^n,q) = (−1)^n f(X,q).

Indeed H^n is a linear combination of H and identity. Apply the linear f to R X R = tr(R X) R − det(R) adj X with R=H^n, as in [APPROACH](APPROACH.md). Now W gives zero. For V take X=H² D H⁻² = [3149 −4078; 2427 −3143]. It gives 5 f(V,q) = (−1)^j 31536. The two crossings on G split. In fact if both images went through the same point on G off the mirror then the image and its reflection would intersect there. Distinct reflected semicircles meet only on the mirror. An invariant semicircle would need centre 5/2. For T0 M T0⁻¹ the centre is 2 + tr(M)/(2b). Both readings end in H, whose first column dominates its second entrywise, so a>b>0 and the centre is strictly greater than 5/2. The finite checks also test separation directly.

In the chart S taking q to 1/2 + 3i/2 the intersection of the transformed axis with x=1/2 has squared height

    h = 9/4 + 5 f(M,q)/(2b).

This follows by inserting S M S⁻¹ = [d −c; −b a] in the circle equation. It yields an offset of (−1)^j 15768/b for V. As j increases, H^j X H^j here equals the positive product H^(j+2) D H^(j−2). Its upper right entry grows without bound. The expanding component on either side of D dominates, so normalized axes tend to that of H for both W and V. The limiting image centres 11/4 and 9/4 differ from 5/2. Thus the two nearby crossings can be made as close as desired while one exact equality stays false.

**Frame control.** The original mark on W becomes H² q on V. That transported question still gives zero. Asking about q on V instead is deliberately asking about another passage twelve turns away. Treating a mere renaming as a new event would be an error.

## 3. A finite scan cannot decide the marked equality at every length

More generally, for integers r,s ≥ 1 with **r+s even**, the marked word H^r D H^s passes q exactly when r=s. Set n=(r+s)/2, k=(r−s)/2. Then

    H^r D H^s = H^n (H^k D H^(−k)) H^n.

By the preceding identity, the condition is that H^(−k)q lies on D's axis. It lies on H's axis, whose only intersection with D in the upper half-plane is q. No nonzero power of H fixes q, since its square translates along the axis by a nonzero distance. Thus k=0 is necessary and sufficient.

Restrict to r=2a, s=2b with a,b positive. In the turn alphabet the first traversal is U^a Z Y^b, with U the fixed turns of H², Z the fixed turns of D, and Y the complement of U since D switches phase. This is a family of primitive odd words. The desired answer is exactly a=b.

A deterministic reader given one forward traversal and an end marker, without an external length or counter, must have distinct states after U^a for a=1 through N if it is to succeed on all a,b≤N. Otherwise append Z Y^a to two prefixes with the same state. One answer must be yes and the other no. At least N states are needed. On this promised family a signed counter suffices on a block stream. At the digit level the triples H and D differ and have equal length, so a fixed parser plus that counter suffices. The run boundaries of the turn stream give the digits when starting at this seam.

Even the doubled traversal does not give a fixed finite-state reader an escape. For each prefix U^a record the two transition functions on all reader states induced by U^a and by its complement. Only finitely many such pairs exist for a fixed machine. Pick unequal a and a' giving identical function pairs. Append the same suffix Z Y^a, then the complemented traversal appropriate to each word. Both doubled inputs act identically on all reader states yet require opposite answers. This argument also applies to any fixed finite set of modular accumulators represented in that state. It does not exclude full integers, random access, or a continuous geometric measurement. No lower bound on physical memory follows.

## 4. Evidence and scope

[Expectations](SEAMS_BEFORE.md) and [source](seams.py) committed first at 81add11db. [First run](SEAMS_FIRST.txt) at 1ae3e825c. Computed once, j=3 through 32. The last ring has 388 turns per pass. The two marked visits agree on 180 earlier and 180 later turns, though the exact encounter differs. All three planted errors failed. The code reuses M75 routines. It checks the two marked readings, the transported mark, signed residual, two crossings and visit heights. The finite-state statement is a proof, not a statistical inference from those checks. Not independently checked.

The lesson for the pending proposal is that a common finite turn pattern can certify a crossing while failing to identify a common mirror event. A rule using the whole path's return and one using only a bounded record must be distinguished. Neither says that a later move uses the comparison.
