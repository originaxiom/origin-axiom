# Pre-Registered Expectations — Card M88: The Other Mirrors of the Figure-Eight Knot Complement (P-891, P-892, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M88` (`P-891, P-892`, data-free, `0 of 19`)
- **Pre-registration rule:** Committed and pushed before computing the normalizer $N_{\mathrm{Isom}(\mathbb{H}^3)}(\Gamma_0) / \Gamma_0 \cong D_4$, testing freeness of each orientation-reversing symmetry, or computing any mirror intertwiner / hand table on the other mirrors.

## Expectations (Testable Predictions Before Computation)

- **E1 (Structure of $\mathrm{Isom}(M) \cong D_4$ and its `4` orientation-reversing elements):**
  The full hyperbolic isometry group $\mathrm{Isom}(M) = N_{\mathrm{Isom}(\mathbb{H}^3)}(\Gamma_0) / \Gamma_0$ of the figure-eight knot complement $M = \mathbb{H}^3 / \Gamma_0$ has order `8`, isomorphic to $D_4$, with orientation-preserving subgroup $\mathrm{Isom}^+(M) \cong \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ (order `4`). Consequently, the `4` orientation-reversing symmetries in $\mathrm{Isom}(M) \setminus \mathrm{Isom}^+(M)$ consist of:
  - **`2` elements of order `2`** (forming a single conjugacy class in $D_4$, related by the central involution $z \in \mathrm{Isom}^+(M)$), one of which is the builder's mirror $T$ ($T^2 = a$, preserving the meridian $a$ and reversing the longitude $L$);
  - **`2` elements of order `4`** ($\sigma$ and $\sigma^{-1}$, inverse to each other, with $\sigma^2 = z \in \mathrm{Isom}^+(M)$).

- **E2 (Which orientation-reversing symmetries act freely & topological identification of every free quotient):**
  - Neither order-`4` element $\sigma, \sigma^{-1}$ can generate a free $\mathbb{Z}/4\mathbb{Z}$-action on $M$, because a free quotient $M / \langle \sigma \rangle$ would be a non-orientable cusped hyperbolic 3-manifold of volume $2 V_3 / 4 = V_3 / 2$, strictly below Adams's (1987) minimum volume $V_3$ for cusped hyperbolic 3-manifolds. Thus $\langle \sigma \rangle$ has fixed points in $M$ (at least via $\sigma^2$, and we will test directly whether $\sigma$ itself fixes points in $M$).
  - Every orientation-reversing symmetry $\tau \in \mathrm{Isom}(M)$ of order `2` that acts freely on $M$ yields a non-orientable 1-cusped hyperbolic 3-manifold $M / \langle \tau \rangle$ of volume $V_3$, which by Adams's uniqueness theorem (1987) MUST be isometric to the **Gieseking manifold** (even when $\tau \neq T$ in $\mathrm{Isom}(M)$).
  - Specifically, since the `2` order-`2` orientation-reversing elements $\{T, T_2 = z \circ T\}$ are conjugate in $D_4 = \mathrm{Isom}(M)$, **both $T$ and $T_2$ act freely on $M$ and both quotients $M / \langle T \rangle$ and $M / \langle T_2 \rangle$ are isometric to the Gieseking manifold**, while any mirror reversing the meridian ($a \mapsto a^{-1}$, $L \mapsto +L$) either has order `4` (non-free by Adams's bound) or fixes points in $M$ (we will check all `4` orientation-reversing cosets explicitly by searching for fixed points in $\mathbb{H}^3$ of every coset lift $\tilde\tau \gamma$, $\gamma \in \Gamma_0$).

- **E3 (Action of each free mirror on the `24` protected bundles at levels `2`, `4`, and `8`):**
  Let $T_2 = h T h^{-1}$ ($h \in \mathrm{Isom}(M)$) be the second free mirror (conjugate to $T$ in $\mathrm{Isom}(M)$). Because $h$ conjugates $\langle T \rangle$ to $\langle T_2 \rangle$, the pullback $h^*$ maps $T$-kept bundles bijectively onto $T_2$-kept bundles and preserves $|S|/2 = 1$ on all `24` protected bundles (`1` at level `2`, `6` at level `4`, `24` at level `8`).
  - If $h$ acts trivially on the equivalence classes of the `24` protected bundles (or permutes them only within each level/circle), then $T_2$ keeps the exact same `24` protected bundles (or their $h^*$-images) with the exact same conjugation structure (`6` self-conjugate + `9` conjugate pairs at level `8`, `2` + `2` at level `4`, `1` + `0` at level `2`).
  - Under the conjugate lift ($\bar X_E = \overline{X_E}$ on every non-self-conjugate pair $\{E, \bar E\}$), every conjugate pair carries **opposite hands** `(1 R, 1 L)` on $M / \langle T_2 \rangle$ just as on $M / \langle T \rangle$ (which, per `M88`, represents one charge's worth of one hand — the chiral case — while the `6` self-conjugate bundles carry no charge-conjugation chirality asymmetry).
  - We will explicitly test whether $T_2$ differs from $T$ by an inner automorphism of $\Gamma_0$ or by a non-trivial outer automorphism $z \in \mathrm{Isom}^+(M)$, and whether $T_2$'s induced outer automorphism reverses the meridian $a \mapsto a^{-1}$ (turning $E \mapsto \bar E$ or permuting circles!) or preserves $a$ while shifting the cusp by half a longitude.

- **E4 (Strict scope — `0 of 19`):**
  No Standard Model generation, gauge group, or empirical parameter is read or matched. Every statement is pure hyperbolic 3-manifold geometry and finite-group representation theory.
