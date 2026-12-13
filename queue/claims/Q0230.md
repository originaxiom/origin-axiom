# CLAIM CARD — A composable covariant relative move is unique inside a common level-five parent and transfers a difference reversibly to a third register

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, a284b4beb1176c063b47a318fba741e7e134cbb2
- kind: theorem
- touches: none
- effect: none
- scope: frame: G=SL(2,Z/5^n) for n at least two acting by conjugation, common change of all registers; object: G-valued endpoint transporter of quaternion supports and a conditional three-register update; reach: class; hypotheses: arrival, exact composition and covariance, with ordered roles and a memory initialized equal to the reference for the transfer
- identifications: Supports are the conjugates of the indicated subgroup. Parent means reduction modulo five. The action is on supports. The gate schedule is supplied.
- definitions: With t^2=-1, t=2 mod 5, i=diag(t,-t), j=LR^(-1)L, o={±I,±i,±j,±ij}, let X=G.o, K the kernel to level five. D(x,y).x=y, D(y,z)D(x,y)=D(x,z), D(g.x,g.y)=gD(x,y)g^(-1). For pairs in one parent these force the unique K move carrying x to y. No such law on all X pairs. T(x,y,z)=D(x,y).z permits the reversible sequence (x,y,x) to (x,y,y) to (x,x,y) with a later recovery. Full proof in relays/claims/physical_relative_transport/REPORT.md.
- imports: Finite matrix groups and elementary group actions. Standard ternary operation compared with Breaz et al. section 2.1. Retraction criterion proved directly.
- premises on main: GENESIS sections 2 and 3 for the integral shear grammar. No pending card used.
- decisive script: relays/claims/physical_relative_transport/check.py, SHA-256 d8734ee85c7aee87, depends on the standard library, run as python3 relays/claims/physical_relative_transport/check.py, output SHA-256 fa892aa2a2670313
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 fa892aa2a2670313
- failing control: python3 relays/claims/physical_relative_transport/check.py --reverse-product
- second computation: Producer proof and finite verification only. The reversed order first separates beyond modulus 25 for the displayed pair.
- already on main?: Searched accc41a68 and the physical records for relative transporters, affine torsors and ternary operations. The general finite lift work does not decide this retraction criterion on supports.
- what would make it fail: A nontrivial homomorphism from the kernel to the stabilizer, a global retraction, another law satisfying all three conditions, a failed transfer or acceptance of reversed multiplication at 125.
