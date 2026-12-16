# CLAIM CARD — The next vector digit realizes the unique nonabelian return quotient admitting generator exchange

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, 3f2d8e32becbbea68f70b390f6d15d8b9a5b8fdb
- kind: theorem
- touches: none
- effect: none
- scope: frame: common two-record lattice with horizontal vector up to sign at five; object: positive-sign returns at m=5^n, n at least two; reach: class; hypotheses: group quotient retaining some order difference and substitution (u,v) to (inverse v, inverse v times u times v) independent of spelling, for u=L and v=R^5
- identifications: Matrix products act rightmost first. The mark lifts to vectors at 25. Substitution on generators, permutation of receiver states and linear transport are separate requirements. Exact operator comparison fixes the B1952 Fourier and diagonal conventions. No physical selection.
- definitions: For matrix entries a,b,c,d the unique such kernel consists of matrices with (b,c/5,(a-1)/5) zero mod five, giving 125 Heisenberg transformations of the 25 lifts. Reversing independent returns changes every vector and preserves its line. Four exact noncommuting Weyl assignments intertwine both specified substitutions. Proof and receiver bounds in relays/claims/physical_order_quotient/REPORT.md.
- imports: Elementary matrix arithmetic, finite group actions, nilpotence of finite prime-power groups and finite Fourier basis changes.
- premises on main: GENESIS sections 2 and 3 for the letters. B1952 part B for operator definitions alone, recalculated here. No pending card required.
- decisive script: relays/claims/physical_order_quotient/check.py, SHA-256 d8311b8f383f45ce, depends on the standard library, run as python3 relays/claims/physical_order_quotient/check.py, output SHA-256 133193abadf2d600
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 133193abadf2d600
- failing control: python3 relays/claims/physical_order_quotient/check.py --keep-full
- second computation: Producer only. In the same directory lifts.py at b213d99ca checks actual vectors, reversed orders, fixed points and Fourier basis maps, with failing control --directions-only. Unreviewed.
- already on main?: Searched accc41a68 and lane reports. B1910, B1952 and B1955 address sectors and operators. Free word area does not check exchange on congruence relations or action on these lifts.
- what would make it fail: A nonabelian exchange-compatible quotient with a different kernel, loss of the displacement on signed vectors, an extra Weyl pair for these same matrices or a smaller faithful permutation action implementing both substitutions.
