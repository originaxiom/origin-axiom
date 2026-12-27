# CLAIM CARD — Distinct-copy contacts force the subtracted trace and the metric of a finite probe

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, 7a681fc54f1f8155d0765cf28015736e9b6d342f
- kind: theorem
- touches: P-963, P-960
- effect: conditions — P-963, P-960. The first correction to a finite crossing gas log partition function fixes a trace subtraction and a projected source under the stated counting law. No transfer to a surface or strong repulsion.
- scope: frame: weak repulsive finite count equilibrium; object: finitely many labels with positive activities z, symmetric entrywise nonnegative contact matrix A; reach: class; hypotheses: factorial weights, pair costs A_ij/N between distinct copies, exp(1) max A_ij times sum z_i less than one, fixed list and N tending to infinity
- identifications: A finite probe matrix P maps changes of a field to log-activity increments. No equality of this matrix with surface multiplication is assumed. This proof does not rely on the previous submissions.
- definitions: Write Z_N as the sum over nonnegative integer counts n of product (Nz_i)^n_i/n_i! times exp[−(n^T A n−diag(A).n)/(2N)]. For x=z exp(−Ax), D=diag(x), T=√D A√D, H=D^−1+A, log Z_N=N(sum x+x^T A x/2)+Tr[T−log(1+T)]/2+O(1/N), also after one log-activity derivative. Including self costs subtracts Tr T/2 at constant order. The projected source solves (P^T H^−1 P)p=P^T H^−1 r for r=diag(AH^−1 A)/2. See relays/claims/physical_surface_source/CYCLES.md for the convergent tree expansion and derivative. The sealed code independently compares connected graphs through five vertices with the two resummed series.
- imports: Labelled tree count, exponential generating functions and the spanning tree partition argument (compare arXiv:1508.07379 §3). Counting statistics and the scaling are premises.
- premises on main: B2111 §1 for motivation. No unverified premise needed.
- decisive script: relays/claims/physical_surface_source/cycles.py, SHA-256 8bf1fe8d4b357d17, depends on the standard library, run as python3 relays/claims/physical_surface_source/cycles.py, output SHA-256 1fb3209264f048dc
- decisive lines: 5 lines marked "DECISIVE:", SHA-256 1fb3209264f048dc
- failing control: python3 relays/claims/physical_surface_source/cycles.py --self
- second computation: none
- already on main?: topic_sweep.py --full for Mayer expansion, tree.graph bound, unicyclic, Penrose tree, cluster expansion or connected graphs at 5e2e238dc returned zero of 1865 and zero register rows. The closest rest law is B2111. No literature priority claim.
- what would make it fail: A coefficient mismatch, a missing orientation or copy factor or failure of the marked-edge term changes the finite correction. Check independently the uniform connected-series remainder under differentiation. Finite graph enumeration cannot establish it.
