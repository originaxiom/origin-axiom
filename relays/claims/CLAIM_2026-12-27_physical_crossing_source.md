# CLAIM CARD — Shared crossing counts change relative sizes and their correction fails the scalar period test even on primitive histories

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, 5e87276f6c9c331760cd10403d71562fc2b20762
- kind: theorem
- touches: P-960, P-963
- effect: conditions — P-960, P-963. The integer equilibrium produces a source on exposures. Its first covariance correction cannot be used as the counting push of B2110 by matching all primitive weights. This does not exclude a projection, a different state or a different dynamics.
- scope: frame: equilibrium crossing counts and scalar periods; object: finitely many types with symmetric nonnegative crossing matrix I and primitive probes on a closed hyperbolic surface; reach: class; hypotheses: k,N positive, distinct-copy energy and factorial weights, one shared environment, fixed list, unique nondegenerate global rest point for the large N formula, continuous scalar and all primitive probes for the period test
- identifications: The k times mean crossing count per N is the induced size. Equality of the residual log weight with the orbit integral of one point function is being tested. No metric existence, physical matter, time, infinite gas or cusp identification.
- definitions: With d the diagonal of I use probability proportional to product N^n_i/n_i! times exp[-k(n^T I n-d.n)/(2N)]. Set X_a=k a.n/N, W(a)=E exp(-X_a), R(a)=log W(a)+E X_a for row a. Then m=E n/N obeys log m_i=−k(Im)_i+R(I_i). R(2a)−2R(a)=log(1+Var(exp(-X_a))/W(a)^2). For simple slopes (1,0),(0,1),(1,2), m exceeds the rest branch x=exp(−kIx) to leading order by (5,2,5)k²/(2N) and the sizes shift by (12,10,12)k³/(2N). At fixed k, NR(a) tends to k² a H^−1 a^T/2 with H=diag(1/x)+kI. Neither a nonzero such coefficient nor the exact nonzero R matches continuous scalar periods on every primitive c for a_j=i(c,c_j). See relays/claims/physical_crossing_source/PROOF.md §§1–6. Code checks finite identities and coefficients only. The saddle estimate and primitive limit require analytic review.
- imports: Factorial statistics and scaling, Gibbs insertion identity derived by summation, Stirling and Gaussian convergence, density of weighted single closed curves, geodesic currents, continuity of intersection and flow measure correspondence (Bonahon §4.3, Erlandsson–Mondello arXiv:1807.02144). The earlier three-ring gas at 44640452b §5.1 of m147_hostile_b2111 supplied motivation.
- premises on main: B2111 §1 for the rest functional, B2110 §2 for the counting convention and B2107 for sizes. The coefficient and period proofs do not assume the crowd convergence or its linear response on a cusp.
- decisive script: relays/claims/physical_crossing_source/verify.py, SHA-256 1e4336313cc81593, depends on the standard library, run as python3 relays/claims/physical_crossing_source/verify.py, output SHA-256 87c29758bdd63086
- decisive lines: 5 lines marked "DECISIVE:", SHA-256 87c29758bdd63086
- failing control: python3 relays/claims/physical_crossing_source/verify.py --erase
- second computation: none
- already on main?: topic_sweep.py --full at 5e2e238dc for Papangelou, Widom insertion, Gibbs (gas|crowd|law), annealed, Laplace functional, fluctuating (crowd|crossing), geodesic current or additive source returned zero of 1865 and zero register rows. Closest B2110 and B2111, found by title. No priority claimed.
- what would make it fail: A wrong copy factor, gap bound, erased-state product or feedback coefficient falsifies a finite step. A degenerate saddle outside the stated hypotheses is not a test. Check independently the first coefficient in 1/N and the primitive approximation, since finite checks alone do not imply them.
