# Protocol Freeze: `A2-ALL-ALLOWED-BREAKTHROUGH` Pure-Listening Campaign (Round 2)

**Seat:** `agy-002` (`origin/agy-002/verify`)  
**Date:** 2026-12-29  
**Custody:** Committed **before** writing or executing any script in `relays/a2_all_allowed_breakthrough/`.  
**Policy:** Strictly **`0 of 19`** (zero empirical constants; `verification/sealed/` untouched), **`ZERO_NON_RELAY_DIFFS`**, Guardrails 7–11 (claim-free pure-listening, pure-math vocabulary only, whole-family baselines, zero knob-tweaking, honest `BASELINE SILENCE` vs. proved `EARNED SILENCE`).

---

## Frozen Zero-Parameter Definitions (Stage 1)

### Probe 1 — Exact 3D Reidemeister / Fox Twisted Torsion Over the Crowd of Mapping Tori ($N \in \{2, 3, 4, 5, 6, 7\}$)
- **Part 1A (Exact Abelian & $\mathbb{Z}_2$-Twisted Fiber Torsion Across `PGL_2(Z)` Orbits & All $(N; p, q)$):**
  - For every primitive hyperbolic monodromy $M_\gamma \in \mathrm{PGL}_2(\mathbb{Z})$ up to trace `T_max = 600` and every $M_\gamma$-invariant non-trivial character $\sigma: F_2 \to \{\pm 1\}$ (counted by $k_2(\gamma) \in \{0, 1, 3\}$), compute from exact Fox calculus:
    - Untwisted fiber torsion factor $T_{\mathbf{1}}(\gamma) = |\det(I - M_\gamma)|$ (and anti-periodic $T_{\mathbf{1},-}(\gamma) = |\det(I + M_\gamma)|/2$).
    - Twisted 1-dimensional cohomology eigenvalue $\mu_\sigma(\gamma)$ on $H^1(F_2; \mathbb{C}_\sigma)$ and exact acyclic Reidemeister torsion $T_\sigma(\gamma) = |1 - \mu_\sigma(\gamma)|$.
  - Across all ranks $N \in \{2, 3, 4, 5, 6, 7\}$ and all reflection partitions $(p, q)$ ($p + q = N, p \ge q \ge 0$), tabulate exact $\mathfrak{su}(N)$ adjoint counts $(n_+^{\text{adj}}, n_-^{\text{adj}}) = (p^2+q^2-1, 2pq)$, exact exterior-algebra $\Lambda^{\text{even}}(\mathbb{C}^N)$ counts $(n_+^{\Lambda}, n_-^{\Lambda})$, and the resulting exact asymptotic growth/convergence exponent $\alpha(N, p, q)$ of the combined torsion crowd sum $\sum_\gamma T_{\mathbf{1}}(\gamma)^{c_1} T_\sigma(\gamma)^{c_\sigma}$.
- **Part 1B (Exact Non-Abelian $\mathrm{SU}(N)$ Twisted Reidemeister Torsion Across $N \in \{2, 3, 4, 5, 6, 7\}$):**
  - Across primitive hyperbolic bundles $M_w$ ($w \in \{L, R\}^n, n = 2..8$) and Haar-random flat $\mathrm{SU}(N)$ representations $\rho$ of $F_2$ extended by the monodromy pullback, compute the exact Fox-calculus twisted torsion determinant $\Delta_{w, \rho}(1) = |\det(I - M_w^{\text{Fox}}(\rho))|$ across $N = 2..7$: tabulate its scaling vs. $\ell_w$, rank-$N$ scaling, and chiral pair asymmetry $|\Delta_{w,\rho}(1) - \Delta_{\operatorname{rev}(w),\rho}(1)|$.

### Probe 2 — Exact 3D/4D $\mathrm{SL}_2(\mathbb{C}) \cong \mathrm{SO}^+(3,1)$ Complex Volume ($\operatorname{Vol} + i\,\operatorname{CS}$) Over the Crowd of Hyperbolic Bundles
- Enumerate all primitive orientable hyperbolic words $w \in \{L, R\}^n$ for $n \in \{2, 3, 4, 5, 6, 7\}$ (plus benchmark non-orientable `F`, `LF`).
- Solve exact geometric Markoff holonomies $(A, B) \in \mathrm{SL}_2(\mathbb{C})$ (verified positively oriented across all $n$ ideal tetrahedra), extract exact ideal tetrahedron shape parameters $z_1, \dots, z_n$, and compute:
  1. Exact hyperbolic volume $\operatorname{Vol}(M_w) = \sum_{j=1}^n D(z_j)$ (benchmarking `LR`: $2.02988321$, `LLR`: $2.66674478$, `LLRR`: $3.66386238 = 4G$).
  2. Exact complex volume / Chern–Simons invariant $\operatorname{CS}(M_w) \pmod{\pi^2}$ via Neumann's flattened Rogers dilogarithm (verified $\operatorname{CS}(M_{\bar{w}}) = -\operatorname{CS}(M_w)$ on mirror pairs $L \leftrightarrow R$ and $\operatorname{CS} = 0$ on amphichiral bundles like `LR`, `LLRR`).
  3. Exact 4D Minkowski holonomy invariants (complex translation lengths & boost/twist spectra of $A, B, M_w$).
  4. Tabulate the exact 3D complex-volume all-history crowd amplitude $Z_{\text{3D}}(k, r) = \sum_w e^{-\operatorname{Vol}(M_w)/2} e^{i(r\operatorname{Vol}(M_w) + k\,\operatorname{CS}(M_w))}$ and its $\mathrm{SU}(N)/\mathrm{SO}(N)$ holonomy-weighted chiral component across $N = 2..7$ (testing whether intrinsic 3D Chern–Simons phase breaks chiral cancellation with zero external orientation weight!).

### Probe 3 — The $\Delta(2, 3, N)$ Double-Pincer Map Across $N \in \{2, 3, 4, 5, 6, 7, 8\}$
- Construct the exact triangle groups / quotients $\Delta(2, 3, N) = \langle S, U \mid S^2 = U^3 = (SU)^N = 1 \rangle$:
  - Finite spherical ($N = 2, 3, 4, 5$): exact groups $S_3, A_4, S_4, A_5$ (`|G| = 6, 12, 24, 60`) and **all** of their irreducible representations (explicit matrices constructed from scratch, orthogonality verified).
  - Euclidean ($N = 6$): exact finite quotients $(\mathbb{Z}/m\mathbb{Z})^2 \rtimes C_6$ ($m = 2, 3, 4, 5, 7$) and all irreps.
  - Hyperbolic ($N = 7, 8$): exact simple/congruence quotients $\mathrm{PSL}_2(\mathbb{F}_7)$ (`|G| = 168`, Hurwitz quotient of $\Delta(2, 3, 7)$!), $\mathrm{PSL}_2(\mathbb{F}_8)$ (`|G| = 504`), $\mathrm{PGL}_2(\mathbb{F}_7)$ (`|G| = 336`, quotient of $\Delta(2, 3, 8)$!), and all irreps.
- Tabulate across **every** group and **every** irreducible representation $\rho$:
  1. Finiteness of $\Delta(2, 3, N)$ and exact Halmos all-allowed operator $T_0 = \frac{1}{2}(L + R)$ spectral gap $1 - \rho_{\text{nt}}(T_0)$ (tracking gap collapse at $N = 6$).
  2. Exact chiral word reversal asymmetry $\max_{w \in \{L,R\}^{\le 10}} |\operatorname{tr}\rho(w) - \operatorname{tr}\rho(\operatorname{rev}(w))|$ and mirror asymmetry $\max |\operatorname{tr}\rho(w) - \operatorname{tr}\rho(JwJ)|$.
  3. Exact co-emergent Turaev-paired chiral survivor $S_{\text{chiral}}(\rho) = \sum_{w} \sigma_T(w)\operatorname{tr}\rho(w) e^{-\ell_w/2}\cos(r\ell_w)$ across all `224` primitive orbits (`len 2..10`).
  4. Exact check of all **real** vs. **complex** irreps and their Frobenuis–Schur indicators $\nu_2(\rho) \in \{+1, 0, -1\}$.

---

## Stage 2 Deepening Rule & Stage 3 Verification
- Record **`BASELINE SILENCE`** honestly wherever a probe matches generic/trivial baselines (zero knob-tweaking).
- Trigger Stage 2 autonomous deepening (`stage2_breakthrough_proofs.py`) on every sharp departure until an exact theorem is proved (**`EARNED SILENCE`**).
- Verify all findings with a completely disjoint Cold-Room Zero-Trust Referee subagent (`referee_breakthrough.py`, zero imports from producer scripts, `0` violations).

0 of 19.
