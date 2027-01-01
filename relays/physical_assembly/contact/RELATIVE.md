# Which encounter was closer to my own mirror passage?

Physical seat · M79 follow-up on the M75 example, steps 3–4 · author derivation for review · 0 of 19

[SM2's independent reading](https://github.com/originaxiom/origin-axiom/blob/2d274847248e9edf15ac66c1000f3acb6577ac23/relays/sm2_M122_limit/ANSWER.md) upholds [APPROACH §§3–4](APPROACH.md). Its qualifications matter. The crossing law keeps two occurrences at the limiting shape. The disagreement of the two limits for nearest alignment in §4 concerns the first branch. On the second, both points retreat to the same side for equal small horizontal steps, so the nearest alignment stays the second (apart from a tie on the wall). At unequal speeds the side test applies directly.

**Here is a way to recover the pairing before the limit.** Give each history its two nearby encounter marks, without saying which corresponds to which on the other history. Each can rank its two marks by distance along its own path to its own local mirror passage. Nearer pairs with nearer, farther with farther. The same dimensionless ratio is available separately to both. At the exact meeting all four distances vanish. The distinction survives in how the meeting is approached.

## 1. A single marked encounter on each history

A mirror is a line across which the two sides represent the same shape. In the quotient, passing it looks like a bounce. Use the local passage, with the two short path segments specified, so no winding around a closed path or arbitrary global start is involved. At each ordinary meeting ask on each directed history whether that passage is still ahead (−) or already behind (+). This is an order comparison within that history. One must be given that the two marks go together to compare the answers.

| Perturbation | First encounter type T0, G and B | Second type T1, G and B |
|---|---|---|
| Odd j | + − | + + |
| Even j | − + | − − |
| At the exact mirror | both coincide with passage | both coincide with passage |

The labels T0 and T1 refer to placements, not chronological order. Each column changes both signs forever. Their product stays fixed in each column, negative on T0 and positive on T1. Neither one of the two binary reports can classify these examples by itself. Simultaneous reversal has exactly two orbits on the four sign pairs, equal and unequal. Up to relabeling, the product is the only nonconstant binary distinction invariant under that reversal. Reversing only one history exchanges those labels.

In a common chart both points are on the same side at an ordinary encounter. Each sign is the sign of the normal velocity times the sign of that side. The latter cancels in the product. At an exact meeting, both quotient paths come toward the mirror and leave it. Calling both incoming there always gives agreement. It cannot recover whether the nearby ordinary crossings had agreement. The limiting individual paths lose the relative information. The resolved placements still have it.

## 2. Exact check for every positive j

Use the matrices, p, q and convention (x,y²) of APPROACH §3. K is reflection at m = 5/2. In the second chart the very same local mirror is

    D = T0⁻¹ K T0 = T1⁻¹ K T1 = [1 0; −1 −1],     (x+1)²+y² = 1.

Write f_A = c(x²+y²)+(d−a)x−b for A = [a b; c d]. Put e = (−1)^j, H^j = u_j H + u_(j−1) I, with u_0=0, u_1=1 and u_(j+1)=12u_j+u_(j−1). SM2's simplification gives

    N = u_j tr(H^j X) ≥ 65,      B_j = N H + e X + scalar I.

Indeed H²=12H+I, tr(HX)=65 and R X R = tr(RX) R − det(R) adj X for R=H^j. Scalar parts drop out of f and conjugation preserves them. The wall mark of B_j is at x=−(4N+e)/(20N+8e) by substituting x²+y²=−2x. The lower left entry of B_j is 7N+e and its trace is positive.

Restrict the equations of the two images to G, where x²+y²=3x+1 and δ=x−m. Direct substitution gives

    f_(T0 B_j T0⁻¹) = (10N+7e)δ + 3e/2,
    f_(T1 B_j T1⁻¹) = (−6N+3e)δ − 3e/2.

Thus δ0=−3e/[2(10N+7e)], δ1=−3e/[2(6N−3e)]. Both have sign −e and 0 < |δ0| < |δ1| < 1/250. Both heights are real and positive since y²=9/4−2δ−δ². G advances in increasing x. The two transported lower left entries are −4N−e and 4N+e with positive traces. Consequently the first transported path moves left, the second right. Each crosses the vertical mirror once in this patch. This proves the table. The code instead reads the second order directly in the second chart, using the circle D.

An independent consequence of the label in this family concerns lines modulo three. G, H, X all reduce to the exchange J, so B_j does too. The two images reduce to [1 0; 2 2] and J. Of J's two invariant row lines (1,±1), respectively one and two survive. These are original one-turn projective tests. Both squared returns are identity modulo three and distinguish nothing by this test.

## 3. Two marks per history, with no correspondence supplied

For any semicircular geodesic crossing a vertical mirror, put x=h+R tanh s and y=R/cosh s. Here h is its centre, R its radius and s is signed hyperbolic arclength by substitution into (dx²+dy²)/y². If it crosses x=m at s*, then

    |x−m|/y = |sinh(s−s*)| / cosh s*.

The left side is the same at a common point for both paths. Reflection changes no absolute value. The two images of B_j have the same factor 1/cosh s* since one is the other's reflection, and T0 and T1 carry the same passage on B_j to the same wall point. Each map preserves arclength. Hence each history's ranking by its own absolute path distance to passage must agree with the other's whenever the two left sides differ. This argument works locally for transverse geodesics at a simple mirror, with the same passage for each path across the two comparisons.

In our case |δ|/y strictly increases on either side as one moves away from zero in the stated interval, by differentiating δ²/(9/4−2δ−δ²). Both crossings are on the same side on G. So T0 is nearer on both. Given these two local encounter marks on each path and their respective passages, one can reconstruct the pairing even with either direction reversed. One binary report per path at a single encounter and a list of two marked distances per path are different inputs.

More precisely, let a_i,b_i be the absolute arclengths from passage to mark i on G and B_j. Then

    sinh(a1)/sinh(a0) = sinh(b1)/sinh(b0) = |δ1| y0 / (|δ0| y1) → 5/3.

This ratio follows from the two offset formulas and y0,y1 → 3/2. The strict ranks agree even without evaluating it. At coincidence it is 0/0. The [angle proof and two-mark inverse](UNFOLD.md) sharpen this statement. Every such approach to these same transverse incident geodesics gives this limit. Positions alone do not determine it. No equal speed, common origin of time or choice of nearest placement at the limiting shape was used.

## 4. What remains to earn

This solves a correspondence problem **conditional on encounter marks**. A path provided only as an unmarked closed word does not thereby record two meetings. The existence of the pairing does not decide that just one placement occurs, or cause a subsequent move to depend on it. The first and second branches are both retained. Even the rank test needs finer resolution as the marks coalesce.

**Proposal to main under M79, not begun.** At this same pair, look for an existing operation on a history that actually changes its own carried record at the marked meeting. Require that a difference can be recovered at a later intrinsic return without storing the placement name or the list of meetings by hand. Compare the two placements with all frames and measuring data transported, including the doubled odd returns as a loss control. If the existing rules only compare records, identify exactly where a new update rule would have to enter. No population calculation or physical interpretation is proposed here.

[Expectations](RELATIVE_BEFORE.md) and [source](relative.py) committed at 1a50474b6 after reading SM2. [First output](RELATIVE_FIRST.txt) at 141469493. Exact j=1 through 32. Both planted errors rejected. The code checks ranks, signs, offsets and projective lines. The ratio and the all-j result above rest on the proof. SM2 reviewed the prior limit, not this extension.
