# Pre-Declared Expectations for Card AGY-C90 (Pure-Listening Stage 2 Forward-Remediating AGY-C89: Subspace Overlap & All-r 3x3 Bilinear Pencil Bounds, 0 of 19)

Committed prior to authoring or running any `AGY-C90` script (`identifications: none`, `imports: none`, zero Standard Model nouns or
scaffolding, strictly `0 of 19`). Forward-remediates unpushed `AGY-C89` (`13d935808..119b910d5`, kept unrewritten in git history),
targeting `P-879` and `P-882` purely in native operator and complex spinor-pencil algebra.

## Mathematical Objects & Hypotheses Tested

1. **E1 (Exact `Q`-Irreducible Spectral Projectors, Canonical `3`-Dim Curved Subspace `V_3`, & Closed-Form Bargmann Invariant):**
   - On the `72`-dim active curved block `B_{0, 1}^act` (`C`-sector dims `[26, 23, 23]`) over `Q_216 = O_243 / K_27` with
     `Y_1 = W_+^(C) + K_cusp^(C)`, `Y_2 = W_-^(C) + K_cusp^(C)`, `H_a = Y_a Y_a^dag`, and `K_skew = (2 omega + 1)[H_1, H_2]`:
     * Rational Bezout spectral projectors `Pi_alpha^(a)` give exact subspace overlap tables `Omega^Q(q = 0) = diag(2, 2, 4, 18)`,
       `Omega^Q(q = 1) = [[0, 2, 0, 0], [1, 0, 2, 0], [0, 0, 0, 18]]` (`dims [2, 3, 18] x [1, 2, 2, 18]`), and
       `Omega^Q(q = 2) = diag(1, 4, 18)`.
     * The `18`-dim sextic blocks on `q = 1` and `q = 2` carry opposite cubic traces `-308367 + 308367 = 0`, so `100` percent of the net
       `-3^12 = -531441` cubic skew-commutator trace originates in the unique `3`-dim cubic-irreducible subspace `V_3 = ker(H_1^3 -
       24 H_1^2 + 117 H_1 - 81 I)` of `q = 1`, where `H_2|_{V_3}` has simple spectrum `(x - 9)(x^2 - 15 x + 9) = 0`, `det(K_skew|_{V_3})
       = -3^11`, the global top eigenspaces on `q = 1` are strictly orthogonal (`Pi_{V_3} Pi_{18}^(2) = 0`), and the rephasing-invariant
       Bargmann quartic phase `B(V_3) = Im(V_00 V_11 conj(V_01) conj(V_10))` satisfies `B(V_3)^2 = 243 / 293300` (`B(V_3) = -9 sqrt(3) /
       (10 sqrt(2933))`), with certified `10^9` bistochastic overlap enclosures on `V_3` and `q = 2`.

2. **E2 (Symbolic `B1966` Null-Vector Proof, Universal `r > 17/19` Pencil Floor, & `SU(2)`-Covariant All-`r` Overlap Ceiling):**
   - For `A(h, u, w) = u h^T + h u^T - (u . h) I_3 + w [h]_x` (`(h, u, w) in C^3 x C^3 x C`, `N = sqrt(||u||^2 + |w|^2)`):
     * Symbolically over `Z[h, u, w]`, `det A(h, u, w) = (h . h)(u . h)(u . u + w^2)`, `tr(S_sym^dag (w [h]_x)) = 0`, and at
       `h . h = 0` (`null vector h`), `sigma_2 sigma_3 = (h^dag h)|u . u + w^2|` (`proving B1966 E4 in symbols`).
     * For every unit real `e in R^3` and nonzero `(u, w)`, `N <= sigma_3(A(e, u, w)) <= sqrt(2) N` (`sharp`), yielding for every
       unit `h in C^3` with `r = |h . h| in [0, 1]` the universal channel-free lower bound
       `sigma_2 / sigma_3 >= max(0, (sqrt(1 + r) - 3 sqrt(2) sqrt(1 - r)) / (3(sqrt(1 + r) + sqrt(2) sqrt(1 - r))))`, which is
       strictly positive iff `r > 17/19` and equals `1/3` at `r = 1`.
     * Under the `SU(2)`-covariant Pauli ket-bra isometry `u_k(M) = (1/2) tr(sigma_k M)`, `w(M) = (i/2) tr(M)` (`||u||^2 + |w|^2 =
       (1/2)||M||_F^2`, `u . u + w^2 = -det M`), `A(h_0(xi), M) = (1/sqrt(2)) K_{L, xi} M^T K_{R, xi}^T` with `K_L^dag K_L = diag(1, 2)`
       and `K_R^dag K_R = diag(2, 1)` (`||A(h_0(xi), M)||_op <= sqrt(2) ||M||_op`), proving across **all** `r in [0, 1]` and **all**
       `0 <= rho_a <= 1` (`including rho_a = 3/5 and 4/5 > 1/2`, plus the exact tight `sin(psi_2) = 1` equality witness at `r = 0,
       rho_2 = 3/5`) for `M_a = mu_{a, 1}(eta_a l_a^dag + rho_a eta_{a, perp} l_{a, perp}^dag)` the exact angular bound
       `sin(psi_a) <= min(1, sqrt(2)(c_+ rho_a + c_-) mu_{a, 1} / sigma_3(A_a))` and conjugate-pair overlap ceiling
       `cos(max(0, arccos((1 + s_L)/(3 - s_L)) - psi_1 - psi_2))`.

3. **E3 (Dressed Hyperbolic Systole Pair `Z_1(n)` vs `Z_2(n)` on Flat `O_27` vs Curved `B_{0, 1}^act`):**
   - For `Z_1(n) = (I + W_+^(C)) C_sym((L R)^n)` and `Z_2(n) = (I + W_+^(C)) C_sym((R L)^n)` (`G_a(n) = Z_a(n) Z_a(n)^dag`),
     `||[G_1(n), G_2(n)]||_F^2 = [0, 0, 0]` on flat `m = 0` vs `[9091116, 9091116, 0]` on curved `B_{0, 1}^act` (`n = 1, 2, 3`),
     collapsing to `0` at `n = 3` by `(L R)^3 == I` on `O_9`.

4. **E4 (Common-Left, Independent-Right Box-Muller Mezzadri Haar `U(d_q)^3` Scrambling & Disjoint Levi-Civita Countercheck):**
   - All cross-operator overlaps, `V_3` bistochastic entries, and `B(V_3)^2` hold to `< 10^(-60)` under `Y_a -> U_L Y_a U_{R,a}^dag`
     (`18` triples, `d12, d23, d13 > 1/10`, `||U U^dag - I|| < 10^(-65)`), while independent `U_{L,1} != U_{L,2}` breaks cross-overlaps;
     standalone `c90_control.py` exits `1`; disjoint `c90_countercheck.py` independently verifies `det A`, `tr(S^dag K) == 0`,
     `tr(adj(A A^dag)) == (h^dag h)^2 |u . u + w^2|^2` at `h . h = 0` via explicit `3x3` Levi-Civita / adjugate cofactors over `Z[i]`,
     and unconstrained `0 <= rho_a <= 1` with random singular-vector phases without echoing producer booleans.
