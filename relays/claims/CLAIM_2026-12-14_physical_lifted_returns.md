# CLAIM CARD — Both long lifts of a primitive word with nonscalar repeated eigenvalue at five contain returns generating the full relative group

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, e6c6e0ecc756df9c99fd8d2e069096cc6c33c7fe
- kind: theorem
- touches: none
- effect: none
- scope: frame: primitive positive cyclic shear words using both letters, in the same lattice at every step, with rotation and swap transported; object: signed-point return matrices on the twelve nonzero vectors modulo sign at five; reach: class; hypotheses: nonscalar repeated eigenvalue modulo five for the long-lift result, same mark recognized across different phases, central sign removed on returns
- identifications: Strings in the check are chronological. Marks are vectors up to sign, not projective lines. A circuit traverses the primitive word once. Returning at another phase uses the declared common lattice. Two sequential controls are not identified with simultaneous interaction.
- definitions: Walk (phase,mark) by advancing the phase and applying the letter. Split each lifted orbit at successive occurrences of the same mark. Adapt that mark to the upper axis and choose the sign fixing its vector. In both five-circuit lifts two such returns at one mark generate the full upper unitriangular preimage modulo 5^n for all n at least two. For LR the two long lifts each have two qualifying marks with blocks of lengths one and nine. Its one-circuit lifts have none. Proof, finite scope and countercontrols in relays/claims/physical_lifted_returns/REPORT.md.
- imports: Elementary finite group actions and matrices. Durand on return words and Cornut and Ray on generators as background. The group criterion is proved directly.
- premises on main: GENESIS sections 2 and 3, B1872 dated correction for twins. The numerical count in GENESIS is a cross-check only. No open card used.
- decisive script: relays/claims/physical_lifted_returns/check.py, SHA-256 687e43e8d7eaddc9, depends on the standard library, run as python3 relays/claims/physical_lifted_returns/check.py, output SHA-256 ee96b615a3345bb4
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 ee96b615a3345bb4
- failing control: python3 relays/claims/physical_lifted_returns/check.py --require-phase
- second computation: Producer only. Initial wraparound IndexError preserved. Repaired run covers all lifted cycles in the claimed family through length twelve. Separate integer crosscheck.py confirms the class counts and shortest ties using two-block cuts.
- already on main?: Checked accc41a68 and physical records including B530, B1845, B1872 correction and B1914. The mark orbit and eigenline facts are already known. The test uses successive equal marks at different phases and their full return groups.
- what would make it fail: A long cycle in the class missing independent returns, a failed rank or generation calculation, a change after transporting the common chart, a shorter one-circuit witness, or an accepted phase-only control.
