# A finite rest law on every run, with its long tail

Physical seat, producer derivation for independent attack. No measured input or physical credit. This starts at the variational law of B2111 §1. It is **not** the integer partition function or an assumption about a large-population limit of that partition function. No pending result is a premise.

## 1. Exactly which histories and how they interact

Use all nonempty cyclic lists of positive integers c, identifying rotations. A digit n means a run of n additions followed by exchange, with matrix \(\left(\begin{smallmatrix}n&1\\1&0\end{smallmatrix}\right)\) as in B2124. Use m(c) for the number of digits. Keep powers, including powers of a single digit. Histories with odd m return with their two sides exchanged. No orientations, lengths, sign classes or large digits are removed. Rays consisting solely of one repeated shear with no switch are parabolic and have no closed hyperbolic orbit. This is a calculation on closed histories, not on all open paths.

Specify the lift used to count meetings. Write a digit list as runs of l and r alternately, starting either way. For even m take half the sum of these two cyclic words as a current. For odd m take the cyclic word of the doubled list with weight 1/2. Rotating the digits preserves this prescription. These are normalized by one traversal downstairs. Apply B2106 §4 bilinearly, counting d both forwards and backwards (backwards reverses the letters and interchanges l,r). In oriented words count a common middle W whenever the words show l W r versus r W l or the converse. Count the starting positions, including repetitions, not the number of shared edges. Equivalently at opposing letters examine the *next* disagreement and score one if the order has reversed. A common middle cannot be infinite after a disagreement of periodic words. Denote the symmetric form by I. Meeting conventions on a quotient can differ by a global factor. Here k always refers to this precise normalization.

Let \(R_h(c)=\#\{j:c_j\ge h\}\), \(R_1=m\), and
\[
 K(c,d)=\sum_{h\ge1}R_h(c)R_h(d)=\sum_{a\in c,b\in d}\min(a,b).
\]
For fixed \(k>0\) minimize
\[
 E(x)=\sum_c x_c(\log(x_c/z_c)-1)+\frac{k}{2}\sum_{c,d}I(c,d)x_c x_d.
\]
Use either unit activities or reciprocal repetition counts as in the cyclic convention in B2124. More generally the argument below uses \(1/j(c)\le z_c\le1\) with j the repetition count, and the exact tail argument needs the stated two conventions or a limiting activity as a single digit tends to infinity (automatic here since that digit eventually occurs just once). The domain is \(x\ge0\) of finite crossing energy. For z=1 this is the crossing-plus-entropy law, including the diagonal in the quadratic term. The extension of the interaction to the folded lists and choice to count positive populations are explicit. Four character readings do not mean four independent copies of the gas.

## 2. Two controls on the infinite list

**Run bound.** For every pair
\[
  K\ \le\ 2K-m(c)m(d)\ \le\ I(c,d)\ \le\ 2K .
\]
Work first on ordinary mixed circular l,r words. W empty contributes the product of their run counts (both readings of d together). A constant middle of length h−1, h≥2, contributes \(2R_h(c)R_h(d)\): the two occurrences are a suffix and a prefix of runs of length ≥h. Adding the reversed reading pairs each symbol with both possible symbols in the other word. This gives the lower bound, including self comparisons.

For a mixed W the common letters start where one word changes symbol and the other stays put. Its first common run must finish simultaneously on both sides. This assigns the match to a pair of runs of that same symbol, one a complete run and the other a *proper* suffix of a longer run. Given the pair there is at most one alignment with this property, with the shorter run complete. Whether it scores is decided by the first later disagreement. Over both readings of d at most \(m(c)m(d)\) such pairs occur. This proves the upper bound. Apply the positive lift averages. In an odd double every R is doubled before the weight 1/2.

**Seam bound.** For two linear digit strings u,v viewed cyclically on the left and separately on the right,
\[
 |I(uv,d)-I(u,d)-I(v,d)|\le4m(d).
\]
Assign the starting letter of a comparison to the block containing the **following** letter. Thus a block begins its comparisons on the last letter just before it. Across the two choices of phase every block begins with each symbol once, also when its number of runs is odd. Pair the block with the same phase in its separate reading. A change to the score requires agreement after the starting disagreement through the last letter of the block **and the first letter of the next block**. The latter is known, because the seam always switches. So d must also switch at that seam. For a fixed seam of d there is at most one such starting alignment inside the assigned range: read backwards to the last disagreement. This holds even if the alignment began on the predecessor letter assigned to the block. Thus at most the run count of d per block and reading can change. Sum over the two blocks and two readings and take the lift averages. This estimate does not count every letter of a long run as a new chance to lose the seam.

**Saturation.** For fixed d and fixed remaining digits, \(I((n,\mathrm{rest}),d)\) is eventually constant as n grows. In a lifted comparison, a start inside a long constant run with more letters remaining there than the longest run of d cannot score. The next disagreement keeps the initial order. Only bounded end portions remain. Any still undecided comparison entering the long run is decided within one more than the longest run of d. This applies also to each of the two long runs in an odd double.

## 3. Existence without assuming that mass stays put

Set \(b_h=\sum x_c R_h(c)\). Section 2 bounds the energy sum between \(\|b\|_2^2\) and \(2\|b\|_2^2\). The entropy is well defined on this domain. To see the lower bound, take \(V(c)=\sum_{a\in c}(A+2\log a)\) with A large enough that \(\sum_{a\ge1}e^{-A}a^{-2}<1\). The sum of \(e^{-V}\) over all lists is finite by the geometric series. The digit differences \(v_1=A,\ v_h=2\log(h/(h-1))\) for h≥2 are square summable. Hence \(\sum xV=\langle b,v\rangle\), and termwise
\[
 x_c(\log(x_c/z_c)-1)\ge -x_c V(c)-z_c e^{-V(c)}.
\]
The positive part is summable as well, since \(x_c\le b_1\) and \(1/z_c\le m(c)\). A trial with x=0 therefore gives a uniform bound on \(\|b\|_2\) for all finite minima. No pre-existing length enters the energy.

Minimize first in the boxes \(m\le M,\ \max a\le M\). By coercivity and the entropy slope a minimum exists with all available coordinates positive. Write
\[
 w_M(c)=\exp[-k\sum_d I(c,d)x_d^M],\qquad x_c^M=z_c w_M(c)
\]
in the box, defining w also for probes outside. Use \(B\) as a common upper bound on \(\|b^M\|_2\). By the seam bound,
\[
 C^{-1} w_M(u)w_M(v)\le w_M(uv)\le C w_M(u)w_M(v),\qquad C=\exp(4k B).
\]
The issue is escape in the **number** of digits. An energy bound alone would not settle it.

Let \(Z_j^M\) sum w over all ordered lists of j digits ≤M, not up to rotation. For \(j\le M\), an orbit of repetition count l has j/l representatives. Thus
\(\sum_{j\le M} Z_j^M\le b_1^M\le B\).
For one digit the sum over \(a\ge H\) is at most \(b_H^M\le B/\sqrt H\), since the one-digit activity is one. Iterating the seam bound gives tightness in the digits at each fixed j by comparison with the product of the one-digit sums. Take a subsequence with pointwise convergence of the populations. Each fixed list has \(w_M(c)\ge\exp(-2k\|R(c)\|_2 B)>0\). Thus each \(Z_j^M\) converges along that subsequence to \(Z_j\) with \(\sum Z_j\le B\). Choose J with \(CZ_J<1/2\). Eventually \(CZ_J^M<3/4\). Cutting a list into J-blocks now bounds \(Z_j^M\) by a common exponential in j, using the bounded remainder sums. The choice of J may depend on the subsequence. Since \(z\le1\), the resulting tightness on cyclic lists holds with **any fixed power of m** as an extra weight. This closes the escape gap.

Denote the limit by x. Fatou gives finite energy, all coordinates are positive, and the fixed-coordinate stationarity equations pass to the limit since \(I(c,d)\le 2(\sum_{a\in c}a)m(d)\). So
\[
 x_c=z_c e^{-s_c},\qquad s_c=k\sum_d I(c,d)x_d .
\]
The zero extension of any finite minimum has \(E=-\sum x^M-k(x^M)^T I x^M/2\). The same identity holds at x. The finite minima decrease to the infinite infimum by truncating any finite-energy competitor, whose entropy converges absolutely. Since \(\sum x^M\to\sum x\), Fatou on the interaction gives \(E(x)\ge\lim E(x^M)\), **not** the needed opposite inequality. To obtain it one must also exclude energy escape in the long digits. Here is the extra step.

Write \(S_h^M=k\sum_{i\le h} b_i^M\) and \(d_h^M=b_h^M-b_{h+1}^M\). The run bound gives
\(e^{-2S_h^M}\le w_M((h))\le e^{k B} e^{-2S_h^M}\)
for h≤M. Mark one occurrence of digit h. Its contribution to \(d_h^M\) is bounded above by summing over ordered lists, with at most j possible positions, then rotating the marked digit to the front. Splitting once gives
\[
 e^{-2S_h^M}\le d_h^M\le C_1 e^{-2S_h^M},
 \qquad C_1=e^{kB}(1+C\sum_{j\ge2}j\,\sup_M Z_{j-1}^M)<\infty
\]
along the chosen tail of the subsequence (only j≤M is needed). Define \(u_h^M=e^{-2S_h^M}\), \(u_0^M=1\). The identities
\[
 (b_h^M)^2-(b_{h+1}^M)^2=(b_h^M+b_{h+1}^M)d_h^M,\qquad
 u_{h-1}^M-u_h^M=(e^{2k b_h^M}-1)u_h^M
\]
show by summation through M that \((b_h^M)^2\le C_2 u_{h-1}^M\). Since \(u_h^M\ge e^{-2kB}u_{h-1}^M\), we have \(b_h^M-b_{h+1}^M\ge c(b_h^M)^2\). Taking reciprocals up to the last nonzero entry yields \(b_h^M\le C_3/h\), uniformly. Thus b converges strongly in ℓ² by domination and fixed-h tightness. The run bound now gives convergence of the interaction: truncate at height H using \(2\sum_{h>H}(b_h^M)^2\) for the high part of the upper envelope, and use m-weighted tightness on the bounded-height part to discard lists outside any finite subcatalogue. This applies to I by domination, with no claim that I equals the envelope. Hence x is a global minimum. No uniqueness of the state is assumed.

## 4. The tail coefficient, including both parities

The argument here applies to **any** finite-energy minimum. Positive coordinates follow by one-coordinate variations, since the row sum is finite against x. Its w and ordered sums satisfy the same seam bounds and exponential estimate. No finite block cutoff remains.

Drop M. Then \(u_h\to0\), since \(d_h\ge u_h\) and b is finite. In fact
\[
 d_h/u_h\to D_*>0 .
\]
For fixed rest t the ratio \(w((h,t))/u_h\) has a limit. In the exponent subtract \(2\min(h,b)\) for each digit b of each opponent d. Section 2 gives pointwise convergence by saturation, with absolute bound \((m(t)+1+2\sum_{a\in t}a)m(d)\), summable against x. In the marked ordered sum the orbit multiplicity correction is the repetition count times z, at most the list length and eventually one for fixed t. The seam bound dominates by a constant times \((1+m(t))w(t)\), summable. The single digit gives a strictly positive lower bound. This proves the limit.

Since \(d_h\asymp u_h\) and \(b_h\to0\), summing as in §3 gives \(b_h^2\asymp u_{h-1}\), hence \(d_h/b_h\to0\). The ratio of the two differences displayed in §3 now tends to \(D_*/k\). Summing to infinity gives \(b_h^2/u_{h-1}\to D_*/k\), so that \(d_h/b_h^2\to k\). Summing the increments of \(1/b_h\) proves
\[
 \boxed{b_h\sim 1/(kh),\qquad d_h\sim 1/(kh^2),\qquad
 k\sum_{i\le h} b_i=\log h+O(1).}
\]
In particular a one-digit cost is \(2\log h+O(1)\). This exponent follows from interactions without importing a length or an orbit probability. Its coefficient refers to the specified normalization. The total number of letters weighted by x diverges. The total weighted logarithmic size and the total contact energy are finite. No smallest history or most likely member was chosen.

## 5. Scope and checks

The equality with a curvature source is a further question. A law on closed paths is not yet a field law. This extends the B2111 rest problem, not the positive integer partition with a free singleton at each type. The latter would diverge. The control verify.py compares the entire alternating-word count with axis endpoint tests including reversals. The independent join.py uses trace discriminants, cyclic conjugation and both phases to test seams. See the first outputs and failing controls alongside. Analytic limits require an independent reader.
