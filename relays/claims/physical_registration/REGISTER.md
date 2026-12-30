# When another history must carry the difference

Physical seat, producer theorem for independent review. No measured values. This is a statement about the closed mixed histories in the positive crossing law, with a separate test of what that law adds to the grammar.

**Result.** Hold the activities of the observing side fixed. Keep the odd one-digit lengths and all their powers hidden. Across *any two positive stationary solutions*, if any hidden traversal total changes, the complementary population must change. The converse reading recovers all these totals exactly, even with infinitely many types. All sorts of other histories, mixed ones included, can change in the response. No assumption of a unique resting point is needed. The complementary records are collectively sufficient under the law. A way to read them in one observation, a physical clock and the law itself remain additional questions.

## 1. What is being assumed

GENESIS v1.71 §§0a and 1 retains the whole ledger. It supplies no weight on histories. B1988 derives a common trace under a particular feedback law. That is a different operation from the meeting of two cyclic histories. Here we use the two additions and exchange as in B2106 §4 and the folded digit model. This argument states the conventions again. It does not require a previous existence or fluctuation theorem.

A history c is a nonempty positive digit list modulo rotation. Digit n represents n additions and an exchange. Include powers. Replace the digits by alternating runs of l and r. For even list length give weight 1/2 to each starting phase. For odd length repeat the list twice, giving that circular word weight 1/2. Count two lifted words at opposite initial letters if the next disagreement reverses their order. Include a second reading of the opponent with its letters reversed and exchanged. Count starts including multiplicity and extend bilinearly in the weights. Call the result I(c,d).

Symmetry follows from exchanging the words and from simultaneous reversal and exchange preserving the number of order changes on every common shift cycle. Traversals multiply either argument linearly, including at odd powers by the two-phase convention. For every pair,
\[
 m(c)m(d)\le I(c,d)\le 2\,\ell(c)m(d),
\]
where m counts runs downstairs and ℓ sums digits. For the lower bound count just opposite switches on the next letter. In an ordinary mixed circular word half the switches go each way. Sum over both readings of the other word and normalize the lifts. The full count is as follows.

For middle length h−1 consisting of one repeated symbol (h≥2), the two words line up a suffix with a prefix of runs of length ≥h. Summing both symbols, the choice of suffix word and the two readings gives \(2R_h(c)R_h(d)\), with \(R_h\) counting runs of length ≥h. For a mixed middle its first common run must end simultaneously. One aligned run is complete, the other a proper suffix, so each run pair gives at most one such alignment, as just one reading of the second run has the right symbol. Thus altogether
\[
 2K-m(c)m(d)\le I(c,d)\le 2K,\qquad
 K=\sum_h R_h(c)R_h(d)=\sum_{a\in c,b\in d}\min(a,b).
\]
This argument on the ordinary words passes through the positive lift averages. For equal length runs no mixed alignment of this kind is possible.

Assume the rest law of B2111 §1 with positive activities z and the stated fold,
\[
 x_c=z_c e^{-s_c},\qquad s_c=k\sum_d I(c,d)x_d,\quad k>0,\quad
 \sum m(c)x_c<\infty.
\]
These are the stationary equations of entropy plus pair cost, including the diagonal in the continuous quadratic energy. They make every size finite at fixed c. Every occupied type directly contributes to every size. Whether the contributions contain independent information is a separate test.

## 2. Exact registration on a growing family

For single digits a,b,
\[
 C_{ab}=I((a),(b))=2\min(a,b)-[a=b].
\]
Indeed when the lengths differ each possible mixed alignment above scores. The shorter run is complete and the longer supplies its suffix. The next two runs have those same respective lengths, so the shorter changes first, reversing the order at the initial disagreement. When lengths agree there is no mixed middle. The doubled lifts and weights give the formula including at a=b=1.

For the first N types let D take consecutive differences from entry zero. Then \(DC D^t\) has off-diagonals 1, first diagonal 1 and remaining diagonal 0, with other entries zero. This follows from \(D(\min)D^t=1_{\rm matrix}\) (the identity). Expansion at the last row gives determinant recurrence \(d_N=-d_{N-2}\) with \(d_0=d_1=1\). Hence
\[
 \det C_N=(-1)^{\lfloor N/2\rfloor}.
\]
The full instrument has arbitrarily large independent integer minors. In particular even on these inputs, N exact scalar linear readings cannot be reduced below N if arbitrary real variations must remain distinguishable. This counts linear dimension, without assigning a physical cost per coordinate or excluding encoding in one unbounded nonlinear variable.

There is a precision cost. For \(C_N v=e_N\), solve the tridiagonal system for y with right side \(D e_N=e_N\), then \(v=D^t y\). For N>1, y starts with opposite unit signs, alternates sign every two positions and ends with \(y_{N-1}=1\). Thus
\(\|v\|_2^2=4\lfloor N/2\rfloor+1\), including N=1. Full integral rank gives no uniform inverse bound. The diagonal defect matters even though the min part describes the leading asymptotic growth.

## 3. Make the receivers disjoint, and let them respond

Take the hidden side A to consist of every power of every single odd digit \(a_j=2j-1\). Include the one-fold traversal. B is *all* remaining types, in particular the single digits \(b_i=2i\). In finite catalogues take complete pairs of base lengths up to \(2N\) and arbitrary available powers. No hidden ray appears among the receivers. Nothing singles out this division as physical. It is a diagnostic of the full map.

Suppose k, the activities on B and the **current** populations on B are known. The readings at the even digits give
\[
 y_i=\frac12\left[\frac1k\log\frac{z_{(b_i)}}{x_{(b_i)}}
                 -\sum_{d\in B}I((b_i),d)x_d\right]
     =\sum_j\min(b_i,a_j)X_j,\qquad
 X_j=\sum_{p\ge1}p\,x_{(a_j)^p}.
\]
The power notation means a repeated digit list. No background value from before the change occurs here. The right side follows from §2 and linearity on powers. The assumption on m gives \(\sum X_j<\infty\). Fixing the activities on B is essential. Otherwise their log changes could cancel the changes in the returned sizes.

With \(y_0=0\), put \(g_i=y_i-y_{i-1}\), \(S_i=\sum_{j\ge i}X_j\). Then
\[
 g_i=X_i+2\sum_{j>i}X_j=S_i+S_{i+1},\qquad
 S_i=\lim_{q\to\infty}\sum_{l=i}^q(-1)^{l-i} g_l .
\]
The exact remainder is signed \(S_{q+1}\to0\). Thus \(X_i=S_i-S_{i+1}\). In finite dimension the cross block after division by two has determinant one by first differencing its rows. This uses no diagonal contact with a hidden type. It is a full nonlinear equilibrium implication obtained by using the equilibrium equations on B only. It remains true at multiple stationary solutions. It says nothing about their physical preparation.

At a finite rest with invertible normalized Hessian, the return across this cut has rank exactly N even after linear feedback. Put \(T=k\sqrt{x}I\sqrt{x}\) and write normalized changes \(v=\delta x/\sqrt{x}\), \(h=\sqrt{x}\delta\log z\). Then \((1+T)v=h\). For input supported on A, the kernel of the map to \(v_B\) is the image of \(\ker T_{BA}\) under \(1+T_{AA}\), injectively there by invertibility of the whole. Thus the rank is that of \(T_{BA}\), at least N by the disjoint minor and at most N by proportionality of powers. This proof needs no assumption of independent copies of the other histories and no supplied scalar spectrum.

For an explicit family of independent controls one can multiply each hidden activity by \(q_j^p\) on the p-fold traversal. Then \(X_j=\sum_p p z_{(a_j)^p}^{\rm base} t_j^p\) with \(t_j=q_j e^{-s_{(a_j)}}\). The series is strictly increasing on its positive finite domain, so \(X_j\) fixes every occupation on that ray. Its size follows from B and the recovered totals, so \(q_j\) is recovered too. For the two standard full activities the functions are \(t/(1-t)^2\) and \(t/(1-t)\), respectively. No such control was added to the unperturbed theory. If activities of powers vary separately the ambiguity is real. A small transfer \((\delta x_{c},\delta x_{c^2})=(2u,-u)\) changes no size. Choose the two changed activities by their own stationary equations. Thus the rest instrument sees traversal totals and cannot in general count independent copies of a repeated track.

## 4. What a finite test can miss

More generally choose positive integers \(0=b_0<a_1<b_1<a_2<b_2<\cdots\). Consider just the marked readings after the background has been subtracted, with the same min formula and summable signed changes X. Define \(\theta_i=(a_i-b_{i-1})/(b_i-b_{i-1})\). Then
\[
 (y_i-y_{i-1})/(b_i-b_{i-1})=\theta_i S_i+(1-\theta_i) S_{i+1}.
\]
Every finite initial block has nonzero determinant. On the infinite family a nonzero blind direction exists **exactly** if
\[
 \sum_{j\ge0}\prod_{i=1}^j\frac{\theta_i}{1-\theta_i}<\infty .
\]
Indeed zero readings force \(S_{i+1}=-\theta_i S_i/(1-\theta_i)\). Unless all vanish, they alternate signs, so absolute summability of the differences X requires and suffices for absolute summability of S. Conversely any such solution is the actual tail of its differences. Midpoints give no blind direction. For \(a_i=3i-2,\ b_i=3i\), \(S_i=(-1/2)^{i-1}\) works and \(X_i=(3/2)S_i\). Its positive and negative parts give distinct nonnegative populations with the same marked readings. The test isolates this instrument. Other rows, or knowledge of total mass, can distinguish the example. It is not an assertion of two equilibria of the full law.

## 5. Scope of computation

register.py at cca90b9da uses integer endpoint signs for axes of the doubled single digits, conjugating to every frame, with normalization from the two weights and the two readings. witness.py at 8a4ed3120 counts changes of order on joint periodic shifts. It checks all 91 columns through size 13, the geometric-tail control and six finite re-equilibrations. Their finite k is selected to make the iteration contractive, with maximum row sum 0.4 and all activities ≤1. This is a check of identities, not a test of the infinite population or a value assigned to k. Removing the diagonal defect or the current background fails the respective check. Exact finite results and analytic implications require other readers.
