# A changed return cannot hide in a few histories

Physical, producer proof. A consequence of the closed crossing law, conditional on the specified positive populations. Definitions in REGISTER §§1–2 at this same seal. No use of a limit theorem from another claim.

## 1. Statement across the whole catalogue

Use all nonempty cyclic positive digit lists. Take two finite-run-mass positive stationary populations x and x′ as in REGISTER §1. Allow different positive strengths and activities. At every sufficiently large digit count m suppose both activities equal one on primitive lists and are at most one on powers. This includes either standard counting convention, and arbitrary changes on a fixed finite set of types. A primitive list has no shorter repeated period. Count all rotations just once in the population. The size s of a history is its cost of meeting the entire population, including all powers.

If \(s_c\ne s'_c\) anywhere, then for **every fixed** \(h>0\) there are \(m_0<\infty\) and \(\eta>0\) such that for every \(m\ge m_0\), in **each** population,
\[
 \frac{\sum_{c\ {\rm primitive},\ m(c)=m,\ |\log(x'_c/x_c)|>h} x_c}
 {\sum_{m(c)=m}x_c}\ \ge\ \eta ,
\]
and likewise with x′ weighting both sums. No preferred run, digit cutoff, prescribed second path or repeated traversal supplies this conclusion. The fraction is conditional on digit count. Its lower bound can depend strongly on the two states and on h. In particular the statement gives no positive lower bound on the *absolute* mass at large m.

At fixed positive k, changing the activity of a single type with the others fixed forces different sizes if both stationary states exist. Otherwise only that occupation would change, contradicting any of the unchanged size equations since every entry I is positive. Also two distinct stationary populations with identical activities necessarily have different sizes. Changes in independently weighted powers can preserve all traversal totals, so a general change of activities alone is not enough (REGISTER §3).

## 2. The cost of a join is uniformly bounded

For nonempty strings u,v read the concatenation and the separate strings cyclically. For every opposing history d,
\[
 |I(uv,d)-I(u,d)-I(v,d)|\le4m(d).
\]
For clarity, here is a proof. Assign the start of each letter comparison to the block containing the *next* letter. For each block match its starting phase with the same phase in the separate reading. This is possible with the lift weights since each phase occurs once with weight one half, including the two occurrences of an odd block in its own double. The letter preceding the block is fixed by the switch. In comparing a block the letter one past its last is fixed too. For a changed score the initial disagreement must therefore be followed by agreement up to and including that next letter. The opposing word has to switch there. For a fixed opposing switch aligned at that seam, look back to the last disagreement. At most one start in the block's assigned range is possible. This argument works also for a start assigned from the letter just before the block. Count at most one per opposing switch, two blocks, two readings, then take the lift averages. The same bound applies to powers.

Thus with \(D=4k\sum x_c m(c)\), \(w_c=e^{-s_c}\), one has
\[
 |s_{uv}-s_u-s_v|\le D,\quad
 e^{-D}w_u w_v\le w_{uv}\le e^D w_u w_v,\quad s_{u^l}=l s_u .
\]
Use primes for the second population. In particular \(\Delta=s'-s\) has join defect at most \(D+D'\) and is homogeneous on powers. This bounded error, independent of the length and contents of the joined strings, is the crucial property. It is not zero in general.

## 3. Why powers cannot supply a positive fraction

Let \(Z_m=\sum_{|u|=m}w_u\) over **ordered** strings of m digits. For large enough fixed m the primitive portion of this sum is finite by the mass hypothesis. In particular take m≥2 and words consisting of m−1 ones and one digit a≥2. These are primitive. The lower join bound proves \(\sum_a w_{(a)}<\infty\). The upper join bound then gives \(0<Z_m<\infty\) for all m.

Normalize by \(Z_m\) temporarily. Given all digits but one, the largest possible conditional probability of a single value is at most
\[
 p=\frac{1}{1+e^{-2D}\min(w_{(1)},w_{(2)})}<1 .
\]
Indeed rotate that digit to the front. Its weight is at most \(e^D w_{\rm rest}\). Replacing it by a different value among 1,2 yields weight at least \(e^{-D}\min(w_{(1)},w_{(2)})w_{\rm rest}\). The same probability bound holds given fewer other positions by averaging. Given the first d digits, a word of period d must take prescribed values on the remaining m−d positions. By revealing them successively the chance is at most \(p^{m-d}\). No independence assumption is needed.

Hence the proportion of proper powers is at most \(e_m=m p^{m/2}\) for \(m\ge2\), by summing over proper divisors. A primitive orbit has m distinct rotations. A power has at least one. Consequently the total cyclic x-mass at large m is at most
\[
 (Z_m/m)(1+m e_m).
\]
Any primitive *rotation-invariant* event of ordered w-proportion r therefore has cyclic x-proportion at least \(r/(1+m e_m)\). This holds also for the primed population with its own constants.

## 4. Contrasting prefixes

If \(\Delta\) is constant on strings of each length, homogeneity makes that constant \(m\Delta_{(1)}\), nonzero for every m under the hypothesis. Thus every sufficiently long primitive qualifies.

Otherwise choose two equal-length strings with different Δ. Repeating each the same finite number of times gives fixed distinct P,Q of the same length l with
\[
 |\Delta_P-\Delta_Q|>2(h+D+D').
\]
For **every** nonempty tail u at least one of Pu and Qu has absolute Δ greater than h, by the join estimate. Their ordered strings are distinct across all these choices. For each \(m>l\), the total ordered qualifying weight is at least \(e^{-D}\min(w_P,w_Q)Z_{m-l}\). Meanwhile \(Z_m\le e^D Z_l Z_{m-l}\). Thus the ordered qualifying proportion is at least
\[
 a=\frac{e^{-2D}\min(w_P,w_Q)}{Z_l}>0.
\]
No extension has been selected in the population. The inequality counts a subset to bound the whole. Remove at most \(e_m\) for powers and pass to cyclic proportions. On primitives with unchanged unit activities \(\log(x'_c/x_c)=-\Delta_c\). The result follows from \((a-e_m)/(1+m e_m)\to a\) and the same argument with primes. One can take half the smaller of the two positive bounds eventually.

This is a distribution theorem about **every large digit count**, even on the complete countable alphabet. Merely exhibiting infinitely many paths would have allowed all of them to have negligible relative mass. The proof gives no universal fraction common to all perturbations or thresholds.

## 5. Why this is still a weak physical effect in one important sense

For the standard activities, \(Z_m\) decays exponentially at either state. Indeed a cyclic orbit of repetition count j contributes \(m w_c/j\) to \(Z_m\), at most \(m x_c\) for either activity. Thus \(\sum_m Z_m<\infty\). Choose l with \(e^D Z_l<1\). Splitting off l repeatedly using the upper join bound gives exponential decay. The same proof works for finite activity changes at low m. A large shift in the log of a rare event is compatible with a tiny change in its absolute probability. A positive fraction at every depth does not buy a macroscopic stock of copies for free.

The propagation concerns the actual weights that enter the rest equation again. No observer or second laboratory is put in its right side. To *measure* the change would require access, resolution and a comparison procedure. No real-time evolution between the two stationary states follows. In particular nothing here identifies a limit as physical stress or derives experience.

**Producer controls.** density.py (a6f8e091d) uses periodic letter comparisons to check 5,616 seams, 254 contrasting extensions and ten finite weighted primitive bounds. The test baths of single tracks are checks of the combinatorics and deliberately make no claim of stationarity. Receipts at 9a01f7fb6 include the failed zero-seam control. The infinite statement requires a separate proof review.
