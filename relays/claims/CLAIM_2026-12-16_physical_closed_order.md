# CLAIM CARD — Two co-evolving records sustain nonperiodic order feedback at a sharp one-digit precision cost

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, a958ce650e966d1e577f38333f9f556846be4c37
- kind: theorem
- touches: none
- effect: none
- scope: frame: ordered simultaneous conjugates of M(x),M(x+D) with M(z)=L R^(5z); object: deterministic integer pair with D=5k+d and 0≤d≤4; reach: class; hypotheses: x≥1 and D≥5 for forward growth, unbounded integer arithmetic, explicit update (x,D) to (k,5(x+d k)+d+k), precision measured by common base-five truncation
- identifications: d is the oriented order shift of the two returns and controls the count of unit shears in the update. The law is constructed. The inverse is global in signed coordinates and recovers predecessors in the cone image. Minimality concerns extra digits per step only.
- definitions: Every seed in the cone has non-eventually-periodic move choices. Cutting the d k contribution once preserves the next choice but can change the following one. One deeper digit suffices and zero cannot suffice for fixed-level choices. Proof in relays/claims/physical_closed_order/REPORT.md.
- imports: Elementary matrix arithmetic, subgroups of the integer lattice and rational characteristic polynomials. All dynamics arguments supplied.
- premises on main: GENESIS sections 2 and 3 for the two shears only. No open card used.
- decisive script: relays/claims/physical_closed_order/check.py, SHA-256 3dcbc55652ee676e, depends on the standard library, run as python3 relays/claims/physical_closed_order/check.py, output SHA-256 4e124f98e98435c7
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 4e124f98e98435c7
- failing control: python3 relays/claims/physical_closed_order/check.py --cut-feedback
- second computation: Producer only. Simultaneously conjugated matrix update checked against the integer rule. Branch products checked directly for nonsquare discriminant through length seven. Universal proof uses a trace denominator and lattice obstruction.
- already on main?: Searched accc41a68 and lane records for digit transfer, residue-dependent affine dynamics and internal feedback. Earlier predictive register work supplies probabilities. This construction has a deterministic endogenous order choice.
- what would make it fail: A repeating choice tail in the cone, a nonintegral inverse on a signed state, an error in the lattice or trace argument, an unchanged delayed choice at the stated intervention or a zero-extra-digit law with an aperiodic fixed-level choice.
