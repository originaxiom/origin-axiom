# From the fifth run on, for every fixed modulus

Physical, in response to M72–73. Producer extension for attack. Main 8863b3acc, SM2 e36188b56, relays/sm2_M117_six/ANSWER.md. That review checked [SIX](SIX.md)'s estimates and observed that the four-digit construction works at every modulus. The new step here removes the large-count cutoff, at the expense of the size of the bound.

## Statement

Keep the exact positive rest, mass M, strength k and the two activity conventions of SIX. Fix any integer n≥2 and any nonempty conjugacy-invariant subset E of the determinant −1 matrices modulo n. Take H=1 or H(c)=I(c,d) for **any** recipient d. At **each odd run count m≥5**,
\[
 \frac{\sum_{c\in E,\ j(c)=1,\ m(c)=m} x_c H(c)}
 {\sum_{m(c)=m} x_c H(c)}
 \ \ge\
 \frac{\delta_n}{(1+C_n/m)(1+C_1)},\quad
 \delta_n=\frac{e^{-(8n+12)kM}}{2 n^4},\qquad C_h=2e^{(2h+5)kM}.
\]
For reciprocal repetition activity omit \(1+C_1\). A constant independent of m follows by using 5 in its place in the denominator. The group action is on the **records**. Conjugacy invariance makes the predicate independent of cyclic start. For n=6 each of the six classes is an example. The estimate can be minuscule. There is no claim that n=6 is selected, that the bound is optimal, or that any law of interaction would give it.

## 1. Four moves at every modulus (SM2's observation)

The tail after four digits has invertible product U. For any target T in E, solve the prefix for \(TU^{-1}\) as in SIX. For bottom row (x,y) choose d so \(b=x-yd\) is a unit. Modulo each prime dividing n at most one residue is forbidden if y is nonzero, and none if it vanishes because (x,y) is unimodular. Combine the choices and set \(c=(y-1)b^{-1}\). Then \(R^b L^c R^d\) has the prescribed bottom row. Write the desired matrix times this matrix's inverse. It has bottom row (0,1) and determinant one, hence is precisely an upper shear. This proves the construction also over rings with zero divisors.

Increment the first four digits by at most n−1 each. The changes of singleton contacts cost at most \(4(2(n-1)+1)m(d)\). Splitting the four and the nonempty tail in both words adds at most \(16m(d)\) by the two-per-join estimate. H falls by at most a factor two, and the map has at most \(n^4\) preimages. With \(w=\exp(-s)\), let \(Z\) be the ordered sum of Hw at length m. Then \(Z_E\ge\delta_n Z\). Finiteness follows as in SIX, with H bounded at fixed m and d.

## 2. An injection that removes the wait

**Two distinct ordered proper powers of the same odd length m differ in at least three positions.** Suppose x and y differ in at most two places. Shift by a proper period r of x dividing m. Comparing y with its shift yields at most four differing positions. If there are any differences, within a period of y the two lists are permutations, so there must be at least two. There are at least three repetitions since m is odd. Six exceeds four. Thus y also has period r. The differing positions of x and y now repeat at least three times. This is impossible unless x=y. At even length, 1111 and 2121 show why this argument needs its hypothesis.

For every ordered power and every marked position add a positive integer h at that position. The output is primitive by the distance bound. No two inputs can share the output, since their words would be at distance at most two, and for the same word the mark is recoverable. The weight Hw decreases by at most \(C_h\) as a factor. Indeed rotate the edit to the front, pay two seams and \(2h+1\) opposing runs in the singleton estimate, then use monotonicity of the min kernel for the H bound.

Write R,P for primitive and proper-power parts of Z. The injection with h=1 gives \(mP\le C_1 R\). With h=n it preserves the full matrix modulo n, hence \(mP_E\le C_n R_E\). So \(R_E\ge Z_E/(1+C_n/m)\). No stochastic independence, convergence of random products or rarity of powers is required.

## 3. Returning to cycles

The cyclic numerator is \(R_E/m\). The denominator for \(z=1/j\) is \(Z/m\) exactly. For z=1 multiply the denominator by m to get the ordered sum with factor j. This is at most \(R+mP\le(1+C_1)R\le(1+C_1)Z\). These give the claimed inequality. All bounds are uniform in the recipient. Summation over the recipient with arbitrary nonnegative weights is legitimate by positivity. If the recipient also ranges over another fixed odd run count ≥5, applying the two uniform bounds in succession gives a product lower bound for **any pair of classes** in the joint contact sum (including the diagonal, like the stated law).

## 4. What can still be negligible?

The original asymptotic bound may be stronger at late counts. The present result holds already at five, and can still be too small to matter. It is neither a lower bound on absolute tail mass nor a coupling to a physical detector. An observable with a projection killing E gives zero on E while leaving this theorem intact. If the readout multiplies the same nonnegative terms by a factor between a positive lower and finite upper constant, the share loses at most the ratio of those constants. Coherent sums, unbounded changes of weight, conditioning on a state, signed cancellations and new interactions need their own analysis. This distinction is the reason to derive the readout.

First controls sealed 743b8bf00, receipts 5487ab110. The script checks 1,152 edited powers and 61,055 bottom rows through modulus 60. Three deliberate errors were caught. These are finite controls. The previous mixed-opponent failure is preserved in FIRST.txt. The conditional estimates do not rely on the separate existence claim in REST.
