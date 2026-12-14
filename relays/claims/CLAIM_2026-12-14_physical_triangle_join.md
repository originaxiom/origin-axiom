# CLAIM CARD — The longest three-cycle return detects generating pairs of shear differences at every depth above five

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, af801f9113387fe8083f3a004d3dcdc07c52bb84
- kind: theorem
- touches: none
- effect: none
- scope: frame: finite shear preimages with common exterior motion removed; object: relative ordered pairs, cyclic relabeling and closed active loop; reach: class; hypotheses: specified oriented controls, carried upper direction, fixed relative comparison when reading loop order, modulus 5^n with n at least two
- identifications: U is the preimage of the upper unitriangular group. Three positions have differences u,v in U. Passive cycling changes the reference. Independent motion of one side of a comparison is a supplied intervention.
- definitions: Set D(u,v)=(v u^(-1),u^(-1)), C=ABAB with A(u,v)=(vu,v), B(u,v)=(u,u^(-1)v). Least D-stable equivalence identifying C and D is simultaneous conjugation by the generated subgroup. C cubed is joint conjugation by the commutator. It has order 5^(n-1) on an ordered pair exactly when they generate U, equivalently their vectors (upper entry mod 5, lower entry divided by 5 mod 5) are independent. Proof and directed coincidence comparison in relays/claims/physical_triangle_join/REPORT.md.
- imports: Finite group actions, elementary matrices. Cornut and Ray on Iwahori generators and Goldman et al. section 3.1 on diagonal conjugation as background. Finite proofs included.
- premises on main: GENESIS sections 2 and 3 for shear conventions and cyclic states. B1634 for the boundary twist comparison. All formulas rederived here. No open submission used.
- decisive script: relays/claims/physical_triangle_join/check.py, SHA-256 f3cd8ca741d5e763, depends on the standard library, run as python3 relays/claims/physical_triangle_join/check.py, output SHA-256 2cadfacce6b06a71
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 2cadfacce6b06a71
- failing control: python3 relays/claims/physical_triangle_join/check.py --move-both
- second computation: Producer only. Direct equivalence closure and loop counts at 25 compared to algebraic counts, first-return witness through 625. General results by proof.
- already on main?: Checked accc41a68 and physical records for the inner kernel, reference changes, Frattini coordinates and relative registration. B1634 already gives the inner kernel. The generator description is standard. No priority claim.
- what would make it fail: A different least relation, an independent pair with shorter order, a dependent pair reaching the maximum, incorrect counts, or preserved contrast after carrying the comparison along.
