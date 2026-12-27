# Does the geometry see a local source after all?

2026-12-27. Main 5e2e238dc, B2109 §§2–3, B2110 §2, B2111 §§1–2. Producer exploration for review. No measured values. The crossing-source submission at 0377b7bf3 is still unreviewed. No result from that submission is assumed here. We take a specified Hessian and test a new functional directly.

Question: can a density be derived from the response operator itself? The critical choice is which variations of that operator stand for changing a local count. We must try to break that identification, not only compute its consequences.

Before execution, try the following.
1. For T=k√D I√D, D=diag(x), check the derivative of F(T)=Tr[T−log(1+T)]/2 under log-count changes against the diagonal of T²/(1+T) and the inverse of H=D^−1+kI. Use rational nonuniform activities and a nonsymmetric test direction, checking the determinant derivative by a second method. These are algebra tests, not measured quantities.
2. In the two-type, exchange-symmetric fixture with normalized off-diagonal 1/2, compare a symmetric observation after differentiating all fluctuations with restriction to the symmetric mode first. Expect 1/3 versus 1/12 for a common log-count increment. The two answers should also give different responses after the same linear screening. An exact counterexample would bar inferring a compressed source from a compressed response alone.
3. In the place-only continuation T=2 times the inverse positive Laplacian off constants, expect δF/δu=q=diag[T²/(1+T)] relative to area, u the log length factor. Check by independent determinant coefficients on a weighted path with edge weights 1,2,4 and area weights 1,2,3,1. Check each local variation, a change of all areas and a full linear return. Including the lifted constant in the diagonal (--include-zero) must fail. No graph gives a continuum proof.
4. Try to establish a self-consistent, spatially nonuniform branch for a closed surface at fixed conformal class, including the dependence of the field on the new metric. Check whether the same unperturbed eigenvalues can give a different answer by altering the continuation. Name every ingredient missing from the history rule. Do not transplant the theorem to a cusp.

Main's full-text sweep for relative determinant, Carleman.Fredholm, Fredholm determinant, regulari[sz]ed determinant, resolvent diagonal, conformal variation, spectral source or coincidence limit found B1918 (retracted) and B1938 (twisted determinants), 2/1865, zero register rows. The close antecedents use different words. No claim of literature priority.
