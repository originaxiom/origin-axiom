# CLAIM CARD — A weak coincidence test leaves the blank either unwritable or governed by left multiplication in a reciprocal braid action

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, 03bad089728665b5aa05f19af9cb687876d78c98
- kind: theorem
- touches: none
- effect: none
- scope: frame: finite displacement group U in coordinates relative to a transported reference; object: group actions a of U by permutations of its own underlying set; reach: class; hypotheses: reciprocal triangular gates, composition in the control labels, braid and for the dichotomy the stated coincidence condition
- identifications: e is the identity of U and indicates equality with the reference. The two unit shears with the lower one inverted correspond to the specified update pair. This correspondence is supplied. The application takes U to be the preimage of the upper unitriangular group at five in the shear image, or a conjugate.
- definitions: A(u,v)=(a_v(u),v), B(u,v)=(u,a_u^(-1)(v)), ABA=BAB=J, C=ABAB. If the blank has full orbit then J squared sends (u,e) to (inverse(u),e). If at least two among e and the two coordinates of C(u,e) coincide for each u, either all controls fix e or a_w(z)=wz throughout. Both cases occur. Full proof in relays/claims/physical_blank_response/REPORT.md.
- imports: Elementary group actions and orbit-stabilizer, with Bump section 1.5 for background. The finite proof and the support group construction are included.
- premises on main: GENESIS section 2 and B1662 for inverse shear conventions, B1634 for the braid comparison. No open card used.
- decisive script: relays/claims/physical_blank_response/check.py, SHA-256 c3d914f255acf65c, depends on the standard library, run as python3 relays/claims/physical_blank_response/check.py, output SHA-256 d6a6d17c5afac598
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 d6a6d17c5afac598
- failing control: python3 relays/claims/physical_blank_response/check.py --accept-inverse
- second computation: Producer only. Exhausted actions on C5 and S3, checked the left action only on the 625-element preimage at 25. General statement by proof.
- already on main?: Searched accc41a68 and lane reports on passive registration, triangular gates, coincidences and the braid. Older braid and fixed-record results concern different representations. No claim of literature priority.
- what would make it fail: A transitive braid action violating the central formula, an intermediate orbit satisfying coincidence, a different surviving nontrivial write or acceptance of the inverse translation control.
