# Pre-Registered Expectations — Card M87: Hands of the Protected Waves at Levels 2, 4, and 8 (P-891, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M87` (`P-891`, data-free, `0 of 19`)
- **Pre-registration rule:** Committed and pushed before opening `B2046`'s copied census JSONs (`waves.json`, `predicted_signs.json`, `turn_summary.json`) or running any script on the protected waves' hands.

## Expectations (Testable Predictions Before Inspection)

- **E1 (Exact $|S| = 2$ protection match across levels 2, 4, and 8):**
  Every protected wave counted by `B2045` and `B2046` (`1` at level `2`, `6` at level `4`, `24` at level `8`) is kept by the mirror $T$ and has exact cusp sign sum $S \in \{+2, -2\}$, giving net chirality $\operatorname{tr}(m) = \text{right} - \text{left} = -S/2 \in \{-1, +1\}$ (`1` single-handed particle on the Gieseking quotient $M/T$ per protected bundle).

- **E2 (Conjugate-bundle opposite-hand law):**
  Whenever a protected bundle $E = r \otimes s$ is not self-conjugate ($E \not\cong \bar E$), its complex conjugate $\bar E = \bar r \otimes \bar s$ is also a protected bundle in the same turn family (with opposite meridian phase shift relative to the self-conjugate center) and carries the exact opposite sign sum $S(\bar E, \bar X_E) = -S(E, X_E)$, hence the exact opposite hand (`1` Right + `1` Left per conjugate pair). Consequently, every non-self-conjugate pair contributes `0` to $n_R - n_L$.

- **E3 (Self-conjugate centers and parity of $n_R - n_L$):**
  Across the `8` turn families at level `8` (the `2` level-`4` families of `3`, `2` new rank-`10` families of `3`, `2` new families of `5`, and `2` new families of `1`), every odd-sized turn family (`1`, `3`, or `5` members) has at least `1` self-conjugate member (`r \in \{1, 2, 3\}` of $2T$ tensored with a self-conjugate level representation $s$) while the remaining even number of members pair off under complex conjugation. Therefore:
  - At level `2` (`1` wave: `2 x no. 0`, self-conjugate): $(n_R, n_L) \in \{(1, 0), (0, 1)\}$, $|n_R - n_L| = 1$.
  - At level `4` (`6` waves = `2` self-conjugate + `2` conjugate pairs): $(n_R, n_L) \in \{(4, 2), (3, 3), (2, 4)\}$ (even difference $|n_R - n_L| \in \{0, 2\}$).
  - At level `8` (`24` waves): every conjugate pair contributes $(1, 1)$ to $(n_R, n_L)$, so $|n_R - n_L|$ is bounded by the number of self-conjugate protected bundles (predicted to be `8`, one per odd-sized family, so $n_R - n_L$ is even and $|n_R - n_L| \le 8$).

- **E4 (Which counts the group alone fixes vs. sign-choice dependence of $X$):**
  Because the mirror intertwiner $X$ on an irreducible representation $\rho$ is defined by $X \rho(g) X^{-1} = \rho(T g T^{-1})$ and $X^2 = \rho(T^2) = \rho(a)$, replacing $X \mapsto -X$ on any single irreducible factor ($X_r \mapsto -X_r$ on a $2T$-irrep $r$, or $X_s \mapsto -X_s$ on a level-$N$ irrep $s$) leaves the defining equations unchanged while negating $S(r \otimes s) \mapsto -S(r \otimes s)$ (swapping Right $\leftrightarrow$ Left). Therefore:
  - **Fixed by the group alone (invariant under all $\pm$ sign choices on $X_r, X_s$):**
    1. The set of mirror-kept bundles and each bundle's $|S|/2$ (hence the protected count `1, 6, 24`, family sizes `3, 3, 3, 3, 5, 5, 1, 1`, and $2T$-irrep counts `12` doublets, `10` singlets, `2` triplets);
    2. For every non-self-conjugate conjugate pair $\{E, \bar E\}$ (with $\bar X_E = \overline{X_E}$), the exact `(1 Right, 1 Left)` balance ($S(E) + S(\bar E) = 0$);
    3. Any relative sign product $S(r_1 \otimes s) S(r_2 \otimes s)$ or $S(r \otimes s_1) S(r \otimes s_2)$ where a factor's $X$ cancels (and, if $X$ is transported continuously along a turn family without crossing a wall, the relative hands within a single turn family).
  - **NOT fixed by the group alone without a canonical sign choice for $X$ (e.g., an explicit lift of $T$ into the group representation rather than just an intertwiner up to $\pm 1$):**
    1. The absolute Right-vs-Left label of any self-conjugate bundle (e.g., `2 x no. 0` at level `2`), and hence the overall $(n_R, n_L)$ split on self-conjugate bundles when $X_s$ is chosen independently per irrep $s$.
    2. We will explicitly test whether the builder's `predicted_signs.json` / `waves.json` fixes $X_r$ and $X_s$ from a single ambient group lift of $T$ (fixing relative signs across irreps) or per-irrep (leaving $\pm 1$ freedom per self-conjugate irrep).

- **E5 (Strict scope — `0 of 19`):**
  No Standard Model generation, fermion multiplet, hypercharge, or empirical parameter is read or matched. The table records only group-theoretic bundle labels (`2T` irrep, level-$N$ irrep, turn family), cusp sign sum $S$, Gieseking hand $\operatorname{tr}(m) = -S/2$, and meridian character / phase spectrum.
