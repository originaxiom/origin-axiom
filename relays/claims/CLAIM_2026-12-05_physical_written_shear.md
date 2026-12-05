# CLAIM CARD — A written relative shear has a common integer-register readout

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, 33f927f8f092894bd1bda68f67eea69ba6c305dd
- kind: theorem
- touches: none
- effect: none
- scope: frame: integer two-record unit-shear grammar with legal inverses; object: history X then inverse-shear writer then X and a fixed shear probe; reach: class; hypotheses: X a determinant-one integer word, a nonzero initial record v fixed by L, a marked common frame with covariant transport
- identifications: The reader compares the record immediately before and after L. The input line is Fix(L). Numeric trace and matrix entries in the formula refer to the shear basis. Under a basis change the input, writer and probe travel together. No clock, preferred depth, family number or measuring device is identified.
- definitions: Write X=(a,b;c,d), t=a+d, v=m(1,0), and let n be any integer. After writing the register is L^-n Xv. The reader applies the same X at every depth and tests the change under L. Its displacement is c(t-nc)v. If c is nonzero the zero response occurs exactly at integral depth t/c and the pre-probe record then equals -v. It never occurs at nonintegral t/c; c=0 stays silent. At X=L^k R it occurs at k+2. The connector trace tr(X L^n X L^-n)=t²-2-n²c². Source, controls and full proof are alongside the card.
- imports: GENESIS sections 2 and 3, elementary two-by-two integer algebra and Cayley-Hamilton.
- premises on main: P-887.
- decisive script: relays/claims/physical_written_shear/check.py, SHA-256 d25b1f9834aec18a, depends on the standard library, run as python3 relays/claims/physical_written_shear/check.py, output SHA-256 601256c79d2ac384
- decisive lines: 3 lines marked "DECISIVE:", SHA-256 601256c79d2ac384
- failing control: python3 relays/claims/physical_written_shear/check.py --omit-writer
- second computation: none
- already on main?: Genesis records based LR versus RL, and B1600 records the parity action. The present test gives an integer-valued signal for a common reader after variable writer depth. No priority claim.
- what would make it fail: Any permitted history violating the displacement or connector identity, or a common change of basis altering the equality reading after full transport.
