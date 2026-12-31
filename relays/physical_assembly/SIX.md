# Which histories still contribute to each other's costs?

**Proposed theorem, physical seat, for independent review.** A join of two parts of the programme, P-963 and P-1012. The records in B2087, B2093 and B2142 ask what phase a particular history can carry. The positive crossing ensemble asks what all histories contribute at once. We can ask the first question **inside** the second without putting a field on any of them.

## The result in words

Divide odd histories by how many nonzero signs they fix (none, one or three) and whether they fix an order-three character (no or yes). Under the law below, **all six classes contribute a positive fraction of the crossing cost received by every history from every sufficiently large odd run count**. Even primitive contributors alone suffice. The lower bound is uniform in recipient and run count at the given rest. It may be very small. The same is true for population mass.

This rules out disappearance by dilution in these particular conditional sums. It allows the entire long tail to be tiny. It says nothing about equal frequencies, a channel of physical force, or how observers are sampled. A missing record character obstructs that realization of a field only.

## Exact contract

Use cyclic lists of positive digits, powers included. A digit a acts on two records by \(A_a=\left(\begin{smallmatrix}a&1\\1&0\end{smallmatrix}\right)\). Use the ordered product W. Rotation conjugates W. The count m is the number of digits, not the sum of digits, geometric length or time. No claim about all signed words. Use precisely the positive two-phase crossing count I of [REGISTER §§1–2](../claims/physical_registration/REGISTER.md) with both readings and the entropy rest
\[
 x_c=z_c w_c,\quad w_c=\exp(-s_c),\quad s_c=k\sum_d I(c,d)x_d,\quad 0<k<\infty,\quad M=\sum_d m(d)x_d<\infty .
\]
Assume a positive rest. Use either \(z_c=1\) or \(z_c=1/j(c)\) where j counts repetitions. [REST](../claims/physical_registration/REST.md) is a separate producer argument for attainment. No existence, uniqueness, spectral gap or approach to rest is inferred from the following reasoning.

For each fixed recipient d put \(H(c)=I(c,d)\), or put H=1. For each of the six classes E there is an \(\epsilon>0\) common to d and E such that eventually for odd m,
\[
 \sum_{m(c)=m,\ c\in E,\ j(c)=1}H(c)x_c
 \ \ge\ \epsilon \sum_{m(c)=m} H(c)x_c .
\]
Multiplication by k and addition with arbitrary nonnegative recipient weights preserves the inequality whenever the sums are defined. This also applies with both ends restricted to sufficiently long odd counts, by first conditioning on one and then the other. It does not justify exchanging limits of signed or divergent observables.

## Why the six tests fit the same histories

Odd m gives determinant −1. Modulo two the invertible action permutes the three nonzero row vectors. It fixes all three for the identity, one for a transposition and none for a 3-cycle. Modulo three, \(\det(W-1)=-{\rm tr}(W)\). A nonzero fixed row exists precisely at trace zero modulo three. Then the eigenvalues are 1 and −1, so exactly two nonzero rows work. This is the character of the records. There is no claim about extensions over singularities or matter.

All six combinations exist independently. Over the field of two elements there are 1, 3, 2 matrices of the respective permutation types. Of the 24 matrices of determinant −1 over the field of three elements, 12 have distinct eigenvalues 1 and −1 (four choices of first eigenline, three of the other). The remaining 12 lack a fixed row. Combine entries modulo six by the Chinese remainder theorem. These counts are **matrix counts**, never probabilities for histories.

## Four edits

Any matrix of determinant one modulo six is a product of four digits. Work over each field separately. The product is \(L^a R^b L^c R^d\) for the unit upper and lower shears. To realize bottom row (x,y), solve \(1+bc=y,\ b+yd=x\). When y is nonzero use \(b=1,c=y-1,d=(x-1)/y\). Otherwise take \(b=x,c=-1/x,d=0\). The top row can now be changed by any multiple of the bottom row using a. Combine the exponents modulo six, representing zero by six if needed.

Fix a representative T of the desired odd class and keep the tail after four digits. Its matrix U has determinant −1. Realize \(TU^{-1}\) by the four digits just described, fixing one residue solution per tail. Round each old prefix digit **up** by zero to five to get its prescribed residue. The output has matrix T and the same length in runs. Each output has at most \(6^4\) preimages. Four edits are used for a counting argument, not as a proposed physical update.

## Why this survives the interaction

The precise estimates used are
\[
 2K(c,d)-m(c)m(d)\le I(c,d)\le 2K(c,d),\qquad
 K(c,d)=\sum_{i,j}\min(c_i,d_j).
\]
For the count, opposite switches give \(m(c)m(d)\). Constant nonempty matching middles give twice the sum over h≥2 of the product of the numbers of runs reaching h. A mixed middle has one whole initial run matched to a proper suffix and can contribute at most once per run pair after the lift average. See REGISTER §1 for conventions.

For a join, [SPREAD §2](../claims/physical_registration/SPREAD.md) bounds the error by \(4m(d)\). The sharper \(2m(d)\) used here follows because a changed start needs agreement across the seam, including its two letters. For a fixed opposing switch aligned there just **one** of the two starting phases agrees, of weight 1/2 even in the doubled odd lift. Looking back to the last mismatch allows at most one changed start per block for this switch. Two blocks and two readings give the factor two after averaging. Keeping the older bound throughout would merely replace 60 below by 76.

Changing a single digit by at most five changes its singleton cost against d by at most \(11m(d)\), from 10 for the min term and 1 for the remainder. Splitting off four initial digits in both strings costs at most another \(16m(d)\). Hence the absolute change of s is at most \(60kM\). The min kernel cannot decrease in our upward edit, so H falls by at most a factor two. In the temporarily **ordered** string sum with weight Hw, the proportion mapping into E is consequently at least
\[
 \delta=\exp(-60kM)/(2\cdot 6^4)
\]
in the sense that the **image** has at least δ of total weight. All sums at fixed m are finite since \(I(c,d)\le 2m(c)\sum_j d_j\) and an orbit contributes \(m w_c/j(c)\le m x_c\) before H.

## Why powers cannot fake it

Under the ordered Hw law conditional on every position but one, no digit has probability exceeding
\(p=(1+\exp(-15kM)/2)^{-1}<1\).
For each candidate increase it by one. Rotate to the front, apply the same singleton estimate and two seam errors. H again falls by at most a factor two. Averaging gives the bound with fewer positions fixed. A word of period r dividing m, r<m, has m−r prescribed positions after the first r. The union bound gives at most \(e_m=m p^{m/2}\) for proper powers. This estimate is independent of d.

Membership in E is rotation invariant. Primitive strings have m rotations and weight x=w. Powers have at least one rotation and \(x\le w\). Passing to cyclic populations therefore gives at least \((\delta-e_m)/(1+m e_m)\). Take \(\epsilon=\delta/2\) eventually. No minimum fraction is asserted uniformly over k and rests.

## What this changes

- A run with an order-three option and one without it are both persistent contributors even to each other's costs. Selecting only one of them and holding its cost fixed drops a strictly positive term. A re-solved restricted model is a different question.
- Even allowing any globally bounded positive change of the weights, bounded above and away from zero, cannot make a class disappear from these shares. The proof still leaves a physically selected sector, signed cancellation, an unbounded bias, a distinct field assignment or a joint invariant across sectors open.
- The specific triple repetition of B2142 is a power. An identity action on signs and a surviving cube character do **not** imply a cyclic symmetry interchanging families. Primitive contributors in the same residue class make the distinction concrete. This is not a count of physical generations.
- An immediate test for a proposed assembly is to specify what happens to terms with **different** character availability. A positive contact between two histories is no intertwiner between their fields.

**Controls.** bb2783e6e predicted a singleton normalization too broadly. FIRST.txt at 99e8eae78 records the failure. For (1) against (1,2) the answer is 2, not 3. The corrected proof uses the mixed remainder. Revised code c22a383b1 and REVISED.txt at 8564c82b4 check all residues, 5,616 joins and 3,744 edits with three failures planted. The finite tests support only those finite steps. No data, no permission to transfer a physical spectrum.
