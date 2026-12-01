# Pre-Declared Expectations for Card AGY-C94 (Pure-Listening Stage 4 Forward-Remediation: Fix(C) Bulk-Eliminated Schur Complement & Collar Scaling, 0 of 19)

Committed prior to authoring or running any `AGY-C94` script in the branch (`identifications: none`, `imports: none`, zero Standard
Model nouns, strictly `0 of 19`; forward-remediating unpushed `AGY-C92` `1936082e8..da66dba93`). Targets `P-630` and `P-882` purely in discrete boundary-to-bulk potential theory (`answering Step 3
of the consensus draft on invertible bulk elimination`) and hyperbolic `SL(2, Z)` collar transfer algebra.

## Mathematical Objects & Hypotheses Tested

1. **E1 (Universal `3`-Point Anchor `|Fix(C)| = 3`, Geodesic Shells Across `k = 3..6`, & Neumann-Path Resolvent Bound):**
   - Across `O_{3^k}` for `k = 3, 4, 5, 6` (`72, 648, 5832, 52488` sites), proves `Fix_{O_{3^k}}(C) = {(3 + m * 3^(k-1), 3 + m * 3^(k-1),
     3 + m * 3^(k-1)) : m in {0, 1, 2}}` has exact cardinality `3` at every rung, measures the exact `6`-move geodesic diameters and
     shell histograms `S_d` from `Fix(C)` (`plus curved Q_216 = O_243 / K_27`), and verifies the exact Neumann-series exponential decay
     inequality `0 < (7 I - W_6)^(-1)_{x, p_0} <= (6/7)^dist(x, p_0)` across all `933` off-diagonal rational pairs on `O_27`, `O_81`, and
     `Q_216`.

2. **E2 (Zero-Parameter Canonical `3 x 3` Bulk-Eliminated Schur Complement onto `Fix(C)` — Flat Symmetric vs Curved `Q_216` Chiral Split):**
   - Partitioning `X = Fix(C) (+) B` (`zero chosen walk length K`, invertible bulk `L_BB` by discrete Dirichlet maximum principle):
     * Undirected valence-`6` Dirichlet-to-Neumann capacity `Sigma_DN(6 I - W_6)` is a `Z / 3 Z`-circulant with row sum `0` (`off-diagonal
       conductances 32/33 on O_27, 6988510688/10378932597 on O_81, 177497/223284 on Q_216`), decaying only slowly across rungs because
       `6 I - W_6` is gapless, whereas screened `Sigma_eff(7 I - W_6)` tunnels exponentially with shell distance.
     * Directed valence-`6` chiral cusp Schur complement `Sigma_DN(6 I - Y_1)` (`Y_1 = W_+^(C) + K_cusp^(C)`) is strictly symmetric on
       flat `O_27` (`-28743/19391`) and flat `O_81` (`chiral vorticity c_1 - c_2 == 0`, degenerate real non-zero modes), whereas on
       curved `Q_216` it is an asymmetric `Z / 3 Z`-circulant with exact non-zero chiral vorticity `|c_1 - c_2| =
       1093042274919803276 / 11143813408942530379` (`splitting lambda_1 != lambda_2 in C at zero free parameters`) and `> 20`-fold
       clockwise/counterclockwise off-diagonal tunneling asymmetry in screened `Sigma_eff(10 I - Y_1)`.

3. **E3 (Multiplicative Collar Products vs Bidirectional Additive Cesaro Washout):**
   - Proves symbolically over `Q(sqrt(5))` on `3`-dim `Sym^2(R^2)` along the hyperbolic systole `U_1 = L R = [[1, 1], [1, 2]]` that
     `n`-step multiplicative transfer `Sym^2((L R)^n)` has eigenvalues `(phi^(4n), 1, phi^(-4n))` (`condition number phi^(8n) =
     (47 + 21 sqrt(5))/2` at `n = 1` and `sigma_2 / sigma_3 = phi^(-4n)`), whereas bidirectional additive Cesaro averaging
     `(1 / (2 N + 1)) sum_{k=-N}^N Sym^2((L R)^k)` forces its top two eigenvalues strictly equal for every `N >= 1`, locking
     `sigma_2 / sigma_3 == 1` identically.

4. **E4 (Independent Boundary `U(3)` x Bulk `U(|B|)` Box-Muller Mezzadri Haar Scrambling & Exit-`1` Control):**
   - Verifies `< 10^(-60)` invariance of the zero-mode square `sigma_1^2 == 0`, both positive singular values `sigma_2, sigma_3`, and trace
     moments of `Sigma_DN(6 I - Y_1)` under `L -> (U_F (+) U_B) L (U_F (+) U_B)^dag` across `12` unitary pairs (`6` on `O_27` `[3 x 69]` and
     `6` on `Q_216` `[3 x 213]`, asserting `||U U^dag - I|| < 10^(-65)` and all `15` pairwise distances `> 1/10` per `6`-unitary family), while standalone `c94_control.py`
     verifies flat `O_27` vorticity vanishes (`c_1 == c_2`) and boundary-bulk vertex swapping breaks `3 x 3` Schur trace invariance, exiting `1`.
