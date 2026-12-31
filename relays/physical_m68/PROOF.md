# M68 · What makes the inequality strict?

Physical, fam2-v1-unset-01. Target SM 0cc25e581d6b3ea9d208701f8d42e9c195e18a6a, relays/sm_thoughts_2026-12-31/WHO_PULLS_WHOM.md and its who_pulls_whom/ sources. Expectations cbb617ebc before opening. No use of the closed line's answer. The new proof below is offered for a separate reader.

## 1. The algebra in §2, lines 18–25, agrees

Work on \((\Lambda^2 5+\bar5+1)^{\otimes2}\) in the normalization of the target. For the diagonal generators the completeness tensor is one half the diagonal coincidence minus one tenth. Hence the pull is the product of signed letter counts divided by five, minus
\(\sum_{ab} w_{ab}E_{ab}\otimes E_{ba}\), acting in the corresponding tensor representations. The weights are 1 within a part and b across. The singlet has letter count zero. This gives a rational independent calculation without constructing the author's generators.

For four distinct letters rephase the ordered wedge pairs by the sign of their concatenation. Each allowed swap then has positive weight. The row diagonal is 4/5. Missing a weak letter gives row sum \(4/5+2+2b\). Missing a colour, take amplitudes on QQ and ue respectively. The quotient after subtracting 4/5 is
\[
 \begin{pmatrix}2&2b\\4b&0\end{pmatrix}.
\]
The larger eigenvalue is \(1+\sqrt{1+8b^2}\). The positive row eigenvectors bound the whole block by conjugating to equal row sums for b>0. At zero take the limit. The strict difference follows by squaring, with surplus \(4b(1-b)\). Both ends tie. The leading vector can be symmetric, as required for a same-family scalar of two left Weyl fields. The ordered basis keeps both parities for distinct families.

The other 226 states cannot overtake them in this model. A repeated letter in the two tens leaves at most one off-diagonal swap and at least one negative diagonal coincidence. For a ten and dual, the upper bound is \(13/5+b\). Indeed a dual letter outside the wedge gives −2/5, while an inside letter has diagonal 3/5 and can move to the three unoccupied positions with weights of sum at most \(2+b\). Two duals have diagonal at most 1/5 and at most one swap. Singlet products give zero. Exact elimination on five full pair matrices including the endpoints agrees (exact.py sealed 32194e586, first outputs f47136b02). No inference to momentum-dependent form factors from that interpolation.

## 2. Repair of §3 for the cube root, lines 29–40

**Equal densities only give the weak comparison.** The broken transition is a different function. For example the unit vector \((1,i)/\sqrt2\) and its conjugate have identical densities and the transpose square vanishes. This is a pointwise control, not an example of a hyperbolic zero mode.

Here is a sufficient theorem for the model of on_the_ring_run.py lines 41–47 and 70–87. Use a fixed connected compact smooth hyperbolic three-space, or descend from a smooth compact finite cover by isometries with the required parity. Use finitely many sign sectors, one normalized Q harmonic one-form per sector with unitary flat line coefficients and u its conjugate. Use the common positive resolvent on densities, with the constant pole kept, a gapped broken exchange with positive inverse on the full sector of the transition, and the stated light-mode projection. In particular no neutral mass spoils conjugacy. The cover argument requires the smooth lifted harmonic equations and the relevant product parity. No assumption that a particular numerical mode fit proves these.

Write \(s>0\) for squared motion and normalize volume so that \(J_{ij}=\langle |Q_i|^2,G_0(s)|Q_j|^2\rangle=1/s+O(1)\). Write \(A_i=14J_{ii}/5,\ A=\max A_i\). A positive bilinear form gives \(14J_{ij}/5\le A\) by Cauchy–Schwarz. The QQ block of the coloured sector is diagonal with this upper bound. The ue block is at most \(B=4/(5s)+O(1)\). Its coupling to QQ has bounded norm C as \(s\downarrow0\). Thus its top eigenvalue is at most
\[
 A+C^2/(A-B)
\]
for A>B by the two-block Rayleigh bound. In the doublet, trial state \(Q_i u_i\) gives \(A_i+2K_{ii}\), with \(K_{ii}=\langle F_i,G_{\rm broken}(s) F_i\rangle\) in the appropriate conjugation convention, \(F_i=Q_i\cdot Q_i\) the **bilinear**, not Hermitian, square. So the missing condition is a positive lower bound on the diagonal transition of any maximizing i. For finitely many modes it is enough that no \(F_i\) vanish identically and the broken inverse sees them. The conclusion is then strict for all sufficiently small positive s, without any uniform threshold across rooms.

### Why the bilinear square cannot vanish identically in this case

Let ω be any nonzero harmonic one-form as above. Suppose \(\omega\cdot\omega=0\) everywhere. Pass to the orientation cover if needed. Locally \(\omega=df+i\,dg\) in a parallel unitary frame, with f,g real harmonic. On the nonzero locus the gradients are perpendicular of equal length a>0. Their oriented unit normal n is globally defined there since the frame changes rotate the pair. a is bounded by compactness.

The sum of the two harmonic stresses is
\(df\otimes df+dg\otimes dg-a^2g_{\rm met}=-a^2 n^\flat\otimes n^\flat\).
Its divergence vanishes by the harmonic equations and symmetry of the Hessians. Hence \(\nabla_n n=0\) and \({\rm div}(a^2 n)=0\). The regular flow is geodesic and preserves a finite measure. Here completeness on the regular set must be **proved**.

At any regular starting point vary the starting point transversely, with initial variation J(0) nonzero perpendicular to n. The resulting geodesic Jacobi field J stays perpendicular by unit speed and \(\langle J(0),n\rangle=0\). Since \(\iota_n\omega=0\) and \(\omega\) is locally closed, \(|\omega(J)|=a|J|\) is constant and nonzero along the flow, also through frame changes. In a parallel frame \(J(t)=U e^t+V e^{-t}\) by curvature −1. It stays bounded on every finite time interval, so a cannot approach zero in finite time. Compactness and smoothness off the zero set extend the flow in both directions. Since a is bounded above, U cannot vanish. Thus \(a(t)\to0\) on every forward orbit. But the integral of \(a\) against the invariant finite measure \(a^2 d{\rm vol}\) is positive and constant in time, contradicting dominated convergence. This proves the missing nonvanishing.

This uses the scalar flat-line harmonic form, not an arbitrary higher-spin tensor. The argument works for a Hodge-dual representative by passing to its one-form. A projected propagator killing the product, a wall, a singular lift or a mass term must be tested separately. For context on the local geometry see [Baird and Wood, chapter 6](https://academic.oup.com/book/7341/chapter-abstract/152119151). The proof uses no classification.

## 3. Sign, and why a different family needs a different step

In the sign calculation (on_the_ring_run.py lines 88–90) let a,d be the two shifted QQ self-pulls with \(a\ge d\), and k the common broken entry Ks. The matched doublet block is
\(\left(\begin{smallmatrix}a&2k\\2k&d\end{smallmatrix}\right)\).
A single ordered state gets **no** diagonal gain from that exchange. The gain δ above a satisfies \(\delta(\delta+a-d)=4k^2\). For the displayed sign table the coloured coupling norm squared is at most \(8k^2\) since each column of the coupling touches at most one QQ row. If a dominates all QQ entries, \(a-B>2(\delta+a-d)\) and \(k\ne0\), the doublet wins strictly by the same bound. The pole gives the required gap eventually when a−d and k stay bounded. Nonvanishing here concerns the dot of **different** waves. The previous proof about a square cannot supply it. With k zero and a maximal, those blocks tie at long distance. This is a limit of the algebraic argument. I have not exhibited such a tie on the named curved room. A match by family sign is not available for every family since the trivial sign is omitted.

## 4. Later §11 at SM 70ce6c300, lines 177–181

The SVD comparison is valid for the kept terms. For unit Frobenius norm \(P=\sum s_i u_i v_i^*\) and Hermitian \(A_\ell\) with positive weights, the QQ expression is a sum of products \(u_i^*A_\ell u_j\) and \(v_j^* A_\ell^T v_i\) weighted by \(g_\ell s_i s_j\). Taking absolute values and Cauchy–Schwarz bounds it by the geometric mean of doublet Rayleigh values on the two positive trial matrices built from u and **conjugated** v. The same argument without the transpose gives existence of a positive semidefinite maximizer of the kept doublet map.

Two gaps remain. Nonnegative broken expectation alone does not beat a positive second-order shift. A strict limiting excess or a matched estimate is needed. Also positivity does not imply that every family participates. The map \(X\mapsto X+D X D,\ D={\rm diag}(2,1)\) has simple top matrix \(E_{11}\) with eigenvalue 5, then 3,3,2. The test in with_a_direction.py lines 11–13 rejects negative eigenvalues only and cannot detect this zero. For a positive map of the form \(\sum g A X A^*\) a maximizer's kernel is invariant under every adjoint, by testing on each kernel vector. Proving no common proper invariant subspace within each kind would repair the full-rank step there. A new proof is needed for other exchange terms. This algebraic control does not assert rank loss on an actual curved room.
