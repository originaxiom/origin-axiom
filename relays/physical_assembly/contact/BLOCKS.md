# A marked meeting can test the order of an entire block sequence

Physical · M75 information audit after [SEAMS](SEAMS.md) · hand proof and finite checks for review · 0 of 19

**Result.** The original opponent (1,3,2) and the control (1,1,2) sit in a family (1,t,2). Every individual block passes the same point. A sequence of the blocks passes it at the specified cut exactly when its middle labels read the same backwards and forwards. Thus any two different prefixes of equal block count can be separated by a later continuation. One ordered pair of unbounded integers, started at (1,1), retains enough information for the test.

Here “passes” means that the axis of the return in the marked chart contains the point. The question concerns one opponent at a time. It does not say the two histories act on each other, or that the point is hit at any prescribed time. The previous three-history proposal remains separate.

## 1. From the two old examples to the whole family

Write A(t)=[t 1; 1 0], G=A(3), and

    F(t) = A(1) A(t) A(2) = [2t+3  t+1;  2t+1  t].

For M=[a b; c d], the axis contains q=(−1+3i)/5 exactly when

    a + 2c − 5b − d = 0.

This is linear in the entries. It holds for F(1) and F(3), hence for every F(t) by affinity. Conversely for fixed positive outer digits x,z the residual for A(x) A(t) A(z) is

    t [(x+2)z − 5x − 1] + x + z − 3.

If two distinct values of t work at this q then x+z=3 and only (1,2) makes the coefficient zero. This uniqueness is conditional on the three-digit form with a varying middle digit and this marked point.

The same residual says that P M is symmetric, where

    P = [5 1; 1 2].

P is positive definite, with determinant 9. It can also be obtained without specifying q. For [r s; s u] making both old blocks self-adjoint, symmetry gives 4r−6s−7u=0 and 2r−4s−3u=0. Thus (r,s,u) is proportional to (5,1,2). A positive scale is left. The two blocks have already been selected. This is a form on the two record coordinates, with no spacetime interpretation.

### A check against accidental selection of the digit 3

Additional hand generalization after the run. Let x,z be *any* positive outer digits. For the entire family A(x) A(t) A(z) the common form and point are

    P_xz = [z²+1  z−x;  z−x  x²+1],
    q_xz = (x−z + i(xz+1))/(z²+1).

Indeed the block is [xtz+x+z  xt+1; tz+1  t]. Equating the constant and linear parts of the symmetry equation gives r=(x+z)s+u and (x²+1)s=(z−x)u. The displayed form has determinant (xz+1)² and determines |q|²=u/r, Re q=−s/r. Hence two distinct blocks suffice. The axis equation for a single digit A(n), evaluated at this point, is

    |q_xz|² − n Re q_xz − 1 = (x−z)(x+z−n)/(z²+1).

**For unequal outer digits, the only single digit whose axis passes this common point is their sum.** For x=z the point is i, shared by every single digit. These axes are transverse to the individual blocks at n=x+z since their centres differ by (z²+1)t/(2(tz+1)). In our example (1,2) gives q and (2,1) gives 1/2 + 3i/2, the other position on G seen in FIRST. This general identity concerns points in the given chart. It does not say every such point is on an integral mirror or that the grammar prefers these blocks.

## 2. Why reversal decides the marked meeting

For a nonempty list w of positive integer middle labels, let M(w) multiply the blocks in that order. Define the adjoint X* = P⁻¹ Xᵀ P. It reverses products and fixes every F(t). So

    M(w)* = M(reverse w).

The product passes q if and only if the two matrices agree. Distinct digit strings have distinct products by the decoding argument below. Since the cut fixes the grouping into triples, this is equivalent to w being a palindrome. The same proof applies to P_xz. It tests reversal of the **block labels**, not reversal of the raw digits or agreement after rotating the cut.

In the original chart the two maps T0,T1 in [APPROACH](APPROACH.md) carry q to p. For a hit both images cross G transversely. The T0 image has centre 2+(a−d)/(2b)>5/2 by the [corrected conjugation and bound](CENTRE.md). The T1 image is its reflection and T1 itself equals G. The original product axis differs from G since its attracting endpoint is between 1 and 2 (first digit 1) while G's is above 3. Thus neither image coincides with G. Conversely either image containing p forces the original axis through q.

For example, labels (3,1,3) pass. The rotation (3,3,1) fails at this same coordinate. Transporting the question along with the mark preserves a hit. Asking at a new cut is a change of question.

## 3. Exactly what one ordered pair retains

For the specified row seed (1,1), right multiplication by A(t) gives

    (x,y) ↦ (X,Y) = (tx+y,x).

Because 1 ≤ y ≤ x, the last digit is floor((X−1)/Y) and the previous row is (Y,X−tY). Iterate to (1,1). The subtraction of one matters at the initial equality. Thus the terminal row uniquely determines the full marked positive digit string. Even unordered terminal coordinates sort uniquely by X>Y for a nonempty word in this convention. If both seed and length are unknown, (1,1) F(1) F(3) and (8,3) F(3) give the same row but different marked answers. A supplied block count removes this ambiguity for seeds with x≥y≥1 by peeling exactly that many triples. See the [review and correction](CENTRE.md).

This shows sufficiency of two exact integers under the stated convention. It is not a proof that two registers are minimal, that their precision is free, or that the row after one marked traversal is physically available. Decoding uses a final readout. Ordinary positive-word recovery is background, distinct from the particular geometric equality it decides here.

## 4. A sharper memory bound

Take arbitrary binary prefixes u,v of length n on labels 1 and 3. Use the single middle label 2 as a separator. The marked question on

    u, 2, reverse(v)

answers yes exactly when u=v. These are odd, primitive digit histories. The adjacent digit pair 22 occurs just once around the circle, in the separator block. For any two different prefixes use the continuation matching the first. It must give different answers. A deterministic one-pass reader that sees only its retained state and the subsequent digits therefore needs at least 2^n states after the prefix, or n bits. This concerns an exact answer at a specified cut with no external transcript. It makes no claim about physical storage.

Even a known total turn count cannot settle order. For even n restrict to prefixes with n/2 of each label. There are at least 2^n/(n+1) such prefixes, all with the same length in turns. The continuation test remains valid. With any fixed finite collection of residues supplied for free, one may restrict further to a largest class with identical prefix matrices in those residues. Multiplication by a common suffix then preserves identical full residues. The loss is at most a constant factor in the number of distinguishable prefixes.

For bounded digits the two integer coordinates use O(n) bits in this test since each step increases the larger one by at most a factor of four. Keeping the full matrix also costs O(n) bits. On the smaller repeated-block promise in SEAMS one growing counter suffices. With arbitrary order there is no general compression to a counter of block imbalance. A single final yes/no question can require a long record to remain answerable under all continuations.

## 5. Evidence and limits

[Expectations](BLOCKS_BEFORE.md) and [code](blocks.py) committed first a1cd82df0. [First output](BLOCKS_FIRST.txt) 2b5d15378. Computed once. Both geometric images, the adjoint identity and the row decoder agreed on all 9,840 strings of one through eight labels on 1,2,3. The binary continuation tables through 128 by 128 were identity matrices. Outer digits 1 through 12 were checked for the old point. Four of four planted faults caught. These include losing the seed and mistaking cyclic reversal for marked reversal. Geometry routines are reused. The bound, all-length theorem and general x,z calculation rest on hand arguments. Not independently checked.

Related work at main 6f95ef6b9 includes GENESIS FK12 on lost order, B2102 on palindromic closure of the written words, B2118 §3 on reversal of an entire history, and B2123 §3 on the weight read from two records. [Earlier memory argument](../../claims/physical_return_memory/REPORT.md) §4 uses distinguishable continuations for a different question. No novelty claim. No additional update, law of memory or selection of a partner follows from the equality test.
