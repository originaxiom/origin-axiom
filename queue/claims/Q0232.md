# CLAIM CARD — Carrying a direction respects the braid and a prepared comparison reads the same central sign for every direction at full frame return

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, 00a4576d05030687c16cde27860d20692c3a47db
- kind: theorem
- touches: none
- effect: none
- scope: frame: signed integral shear words reduced modulo 5^n with the common action on a vector line at five and three supports; object: two reversible relative updates and equality with the initial source; reach: class; hypotheses: left multiplication gates, direction transported by every letter, source distinct from reference, memory initially equal to reference, first full external frame return, and access to the comparison
- identifications: A direction is a one-dimensional subspace of F5 squared, not one of its two signed point pairs. Each support is a conjugate of the quaternion subgroup below. A common return refers to the action on all supports and directions. The sign depends on a specified matrix lift.
- definitions: Put i=diag(t,-t) with t^2=-1 and t=2 mod 5, j=LR^(-1)L, o={±I,±i,±j,±ij}. The preimage of the pointwise stabilizer of a direction acts regularly on supports. In its coordinates with reference x the two gates send (u,v) to (vu,v) and (u,uv), followed by common transport. Carrying passes the braid. Per-letter reset fails it at five. Let d be the least positive exponent with W^d=sI modulo 5^n. Then s is independent of n and (x,u.x,x) returns as (x,u^s.x,x). Equality with the initial source is independent of the direction. Full proof and prices in relays/claims/physical_carried_direction/REPORT.md.
- imports: Elementary group and matrix calculations, congruence filtration derived in the report with Rapinchuk p. 26 as background.
- premises on main: GENESIS sections 2 and 3 for shear and sign conventions. B1872 and corrected B1922 for the distinction between an eigenline and its twin markings. B1634 for comparison with the inner kernel. No pending card used.
- decisive script: relays/claims/physical_carried_direction/check.py, SHA-256 9165f0a17d647474, depends on the standard library, run as python3 relays/claims/physical_carried_direction/check.py, output SHA-256 8cd9eb2a148782e4
- decisive lines: 6 lines marked "DECISIVE:", SHA-256 8cd9eb2a148782e4
- failing control: python3 relays/claims/physical_carried_direction/check.py --reset-at-letter
- second computation: Producer checks and proof only. The all-matrix extension was sealed after the first run. The earlier receipt is preserved. No independent review yet.
- already on main?: Searched accc41a68 and the physical reports for cyclic periods, projective eigenlines, braid and parity. B376 and B596 treat periods, B1856 a different parity representation, B1914 the twin issue, B1675 a different fixed record. No priority claimed for those facts.
- what would make it fail: A carried braid mismatch, a reset passing on all triples, a sign change through lifting, a prepared direction-dependent equality outcome at full return or a noncommuting control that fails to detect the inner action.
