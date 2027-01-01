# Two marks can determine the other geodesic

Physical seat · M75 steps 3–4 · qualification of [RELATIVE §3](RELATIVE.md) · derivation for review · 0 of 19

**Correction in scope.** I previously gave 5/3 as the limit along one sequence. In fact every two-branch approach to this same pair of incident geodesics gives that limit, with labels fixed. Even at coincidence the angle data give the value. Two coincident marks alone do not. This distinction matters when asking what one history knows about the other.

## 1. Recovering a local path

Work in a neighbourhood with just one mirror K. Give the two distinct encounter marks z and w in a continuous lift of G, the mirror, and the promise that both encounters are transverse meetings with one and the same local geodesic segment in the quotient. Exclude mirror marks, coincident axes and a second visit from outside the patch. The lifted marks retain their sides relative to the mirror. Two unsigned distances on a list are weaker data.

Only two images of the partner are available, C and KC. If both encounters used a single image, that geodesic would contain z and w. The unique geodesic through those points is G itself, contrary to transversality. Thus one encounter uses each image. It follows that

    the partner is the geodesic through z and K w, up to reflection.

Interchanging z and w reflects the answer. The two points being joined cannot coincide for a transverse pair of distinct quotient marks. Uniqueness can be checked directly in the upper half-plane. Different abscissae determine the centre of a circle on the real axis by subtracting the two circle equations, and equal abscissae require the vertical line. This construction uses neither the partner's matrix nor its direction. It does require the marks, their grouping and the mirror geometry. It gives an unoriented geodesic in the patch. It does not recover a chosen number of traversals, an overall matrix sign, or an internal act of recognition.

## 2. The vanishing distances leave a ratio fixed by the angles

Let P and W be the two passages on the wall, one per path, in a common chart. Reflection fixes W. Let Z_i be the crossing in placement i, and let a_i and b_i be the distances from Z_i along the two geodesics to P and W. Denote the angle at Z_i in triangle P W Z_i by θ_i. We need only its sine, which is unchanged by taking the supplementary angle. For distinct passages and transverse crossings,

    sinh(a1)/sinh(a0) = sinh(b1)/sinh(b0) = sin θ0 / sin θ1.

Indeed, in each triangle the side PW is opposite θ_i. The angle at P has the same sine for both triangles because the two rays on G are equal or opposite. At W the same holds by reflection and possible reversal. The sine law now gives the formula. To see the needed law directly on the unit hyperboloid, take the absolute determinant of the three vertex vectors. In a frame centred at one vertex its value is the product of the hyperbolic sines of the adjacent lengths times the sine of the included angle. This follows by writing the other two vectors as (cosh r, sinh r times a unit direction). Changing the central vertex preserves the absolute determinant. Dividing by the product of all three hyperbolic sines gives the sine law.

When P and W merge, the triangles degenerate. Provided the incident geodesics converge and both limiting placements are transverse, the right side still converges to a positive finite value determined by the incident angles. Both paths can vary. No relative rate of approach enters. Exchanging the two labels reciprocates the ratio, so use farther over nearer for an unordered comparison.

For the pair in [APPROACH](APPROACH.md) the cosines have numerators −32 and 40 with common denominator √1924. Thus the limiting ratio is

    √((1924 − 32²)/(1924 − 40²)) = √(900/324) = 5/3.

This is also visible from the two limiting slopes against the vertical mirror. At p the three circle centres are 3/2, 11/4, 9/4 and the height is 3/2. The graph slopes are −2/3, 1/6 and −1/6. In the ratio of absolute tangent determinants the unit normalizations cancel, leaving (4+1)/(4−1). The ratio compresses the two incidence angles. It does not specify which placement is realized.

## 3. Why one coincident record is insufficient, even in this grammar

Additional hand control after the run. Keep G, p, q, T0 and T1 exactly as before. Replace the second return by the short word (1,1,2) within the original M75 size bound.

    H' = [5 2; 3 1],   T0 H' T0⁻¹ = [−3 13; −2 9],   T1 H' T1⁻¹ = [7 −3; 2 −1].

At q the equation of H' is 3(2/5) − 4(−1/5) − 2 = 0. Both images still pass through p. Their centres are now 3 and 2. The cosine numerators by the same trace calculation are −14 and 22 with denominator √520, both transverse. The angle ratio is now √((520−196)/(520−484)) = 3. The same positions and G's identical local path support different partners and different ratios. This counterexample withholds the second tangent. It does not challenge recovery from both incident geodesics.

## 4. What the test establishes

[Expectations](UNFOLD_BEFORE.md) and [source](unfold.py) at 9f3570c5f, [first run](UNFOLD_FIRST.txt) at 8f534c95c. The code generates the marks from known paths. The recovery function receives only the two points and a reflection. It is scored in both charts, both orders and an exchanged chart for j = 1 through 32. The angle check uses traces independently of the length calculation. Three planted faults fail. This is an author check with known targets. The general statements follow from the proofs above. Neither the checks nor the proofs supply encounter marks to an unmarked word. The next-step proposal in RELATIVE §4 is unchanged.
