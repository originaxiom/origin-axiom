# Gauge covariance narrows the geometric zero-mode domain

Step 3, P-887. This producer argument starts from the Q0008 flat
connections and Q0180 complex two-component boundary-flux prescription.
Assume that admissible domains respect every globally parallel gauge
transformation of the selected connection. This is the boundary condition
being tested. A boundary theory that breaks the symmetry or has extra
transforming data is a different model.

## The geometric trace representation

The geometric image is the marked G = SL(2,25) in the Spin(13) block of
the semispin subgroup of compact E8. Its commuting Spin(3) embeds in E8
and is the full centralizer in this construction (Q0008, the hand proof
`THE_TWO_REGISTERS_IN_ONE_E8_CONNECTION.md`). The 128 odd coefficients are
S13 tensor S3. The geometric peripheral pair acts entirely on S13 and
each torus spin sign is scalar. Therefore the internal harmonic trace
space for periodic meridian and bounding longitude is V = K tensor C²,
where K is the compensated simultaneous eigenspace of the geometric
meridian and longitude on S13. The verified Q0008 count gives dim V = 8,
so dim K = 4. The globally parallel Spin(3) acts trivially on K and in
its defining doublet on C². The remaining geometric meridian sign and
both jointly lifted signs have no zero modes in Q0180. The argument does
not require choosing a basis of K.

## The covariant zero-mode boundary conditions

For Q0180 the Green form on the zero trace of the two-component Dirac
field is proportional to the J-form, with J = sigma_2 on the two Dirac
components. Thus the trace is V_+ direct sum V_-, two copies of V with
opposite signs. The gauge action is internal and commutes with J. For a
maximal isotropic subspace, projection to V_+ is injective because a
nonzero vector in V_- alone has strictly negative J-norm. Both spaces
have dimension 8, so the projection is onto by maximality in signature
(8,8). The subspace is the graph of a uniquely determined unitary
U: V_+ -> V_-. Isotropy of the graph is exactly U*U = I.

The graph is Spin(3)-invariant if and only if U (I tensor g) =
(I tensor g) U for every g in Spin(3): apply g to both entries of each
graph vector and use uniqueness of the second entry. In a basis of K,
every 2-by-2 block intertwines the defining Spin(3) doublet. Commutation
with sigma_3 makes each block diagonal, and commutation with sigma_1
forces its two diagonal entries to coincide. The exact family is
therefore U = A tensor I_2 with A in U(K). Every such graph satisfies
the same complex boundary flux law and the required covariance.

The real domain dimension drops from 64 to 16 in this sector. The
unbroken diagonal gauge rotations act identically on both trace spaces
and fix each of these graphs. For example A = I and A = -I give distinct
graphs in the same trace framing. This restriction leaves a continuous
domain choice. It concerns zero modes only and entails no chiral index,
source state, change to the unconditional input count, or measured
parameter. The other three cases still have no zero-mode graph to
choose. If covariance is imposed only under the diagonal torus, the
two doublet weights may carry different U(4) maps and the dimension
is 32. This is a control on the claimed role of the full gauge group.

The exact author check is predeclared to report the 64/32/16 dimensions
of the unconstrained, torus-covariant and Spin(3)-covariant unitary
families. It obtains the dimensions by computing the Lie algebra of
the unitary commutant with rational row operations. The planted
omission of the off-diagonal generator must fail the full-group test.
