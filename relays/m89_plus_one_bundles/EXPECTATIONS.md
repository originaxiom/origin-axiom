# Pre-Registered Expectations — Card M89: The Bundles With the Sign +1 (P-892, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M89` (`P-892`, data-free, `0 of 19`)
- **Pre-registration rule:** Committed and pushed **before** reading `B2051`, inspecting any level-`2`/`4`/`8` irrep outside the `24` protected waves of `M87`–`M88`, or running any code for `M89`.

## Expectations (Testable Predictions Before Computation)

- **E1 (Exact $R$–$T$ cocycle selection rule on $V_+$ and $V_-$):**
  For any irreducible unitary representation $E$ of $\Gamma_0 = \pi_1(M)$ invariant under both $T$ ($T^2 = a$, $T L T^{-1} = L^{-1}$) and $R$ ($R^2 = L^{-1}$, $R L R^{-1} = L$, $R T = L^{-1} T R$), the normalized intertwiners $U_R$ ($U_R^2 = E(L)^{-1}$) and $X_T$ ($X_T^2 = E(a)$) satisfy the gauge-invariant relation
  $$U_R X_T = c(E)\, E(L)^{-1} X_T U_R, \qquad c(E) \in \{+1, -1\}, \qquad (U_R X_T)^2 = c(E)\, E(a).$$
  - On $V_+(E) = \ker(E(L) - I)$: $U_R X_T = c(E)\, X_T U_R$. When **$c(E) = -1$**, $U_R$ and $X_T$ anticommute on $V_+(E)$, so $X_T$'s eigenvalues pair as $\pm e^{i\alpha}$ at every meridian angle and the leftover mirror sign sum $S_+(\theta)$ vanishes identically at every angle $\theta$.
  - On $V_-(E) = \ker(E(L) + I)$: $U_R X_T = -c(E)\, X_T U_R$. When **$c(E) = +1$**, $U_R$ and $X_T$ anticommute on $V_-(E)$, forcing **$S(E) = 0$ identically** at every meridian angle.
  - Under tensor products, $c(E \otimes \bar F) = c(E)\, c(F)$ whenever both factors are $(T, R)$-invariant. Hence two $c = -1$ bundles always have $c(E_1 \otimes \bar E_2) = +1$ and zero net hand between them, whereas a $c = -1$ protected wave $E$ paired with a $c = +1$ bundle $F$ has $c(E \otimes \bar F) = -1$, so only $V_-(E) \otimes V_+(\bar F)$ can contribute to the net hand between $E$ and $F$.

- **E2 (Is the trivial bundle the only $c = +1$ partner that sees the waves' hands, or the first of many?):**
  - Because $2T = \mathrm{SL}_2(\mathbb{F}_3)$ already contains $(T, R)$-invariant irreps with $c(1) = +1$ and $c(3) = +1$ (and $c(2) = -1$), and the level-`2` quotient already has both the trivial character and the 1D sign character `s = 0` ($c = +1$), the trivial bundle is **NOT** the only $(T, R)$-kept bundle with $c = +1$: we expect **many** $c = +1$ irreps across levels `2, 4, 8` (starting with at least `4` at level `2`: `1 x triv`, `1 x 0`, `3 x triv`, `3 x 0`, and growing substantially at levels `4` and `8` from `1 x s`, `3 x s` with $c(s) = +1$ and `2 x s` with $c(s) = -1$).
  - We predict the trivial bundle is the **first of many** $c = +1$ partners that see a nonzero net hand against the `24` protected waves: every $c = +1$ bundle whose $V_+(F)$ carries a nonzero leftover mirror sign at one or more meridian angles will pair nontrivially with at least some (and for 1D characters at $\theta = 0$ or $\pi$, all) of the `24` protected waves, while bundles whose $V_+(F)$ signs cancel across angles (or sit symmetrically on walls relative to a wave's $V_-(E)$ angles) will have zero net hand against those waves.
  - We will test explicitly whether any non-trivial $c = +1$ bundle sees **all `24`** protected waves with the same uniform magnitude $|H| = 1$ (like the trivial bundle) or whether higher-rank / non-trivial $c = +1$ bundles have varying net-hand magnitudes ($0, \pm 1, \pm 2, \dots$) across the `24` protected waves and `8` turn circles.

- **E3 (Strict scope — `0 of 19`):**
  No Standard Model gauge group, matter multiplet, or empirical parameter is read or matched. Every statement is pure finite-group representation theory and hyperbolic 3-manifold cusp geometry.
