# Protocol Freeze & Pre-Registration: Stage 4 (Probe C) — Intrinsic `P-980` Crowd Relaxation & Order-Memory Kernel (Zero Hand-Inserted Rules) + Emergent `3+1` Lorentzian Metric & Krein–Rutman Rest Frame on the 3D Hyperbolic Crowd

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Custody:** Committed **before** writing or running any script in `relays/stage4_intrinsic_p980_and_lorentzian/`.  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**, Guardrails 1–11 (zero hand-inserted relaxation rules, truncation convergence ladders, explicit negative controls, $\mathrm{GL}_4(\mathbb{R})$ frame-scrambling invariance checks, whole-family census across all `21` 3D hyperbolic bundles $n = 2..6$, honest `BASELINE SILENCE` on any generic pattern).

---

## 1. Frozen Zero-Parameter Probes

### Part 4A — Intrinsic `P-980` Equilibrium Uniqueness & Exact Relaxation Rate (Removing the Hand-Inserted Rule)
- Replace `agy-exp` (`row 2556`)'s hand-inserted relaxation rule with the canonical, zero-parameter **Mayer–Ruelle transfer operator** $\mathcal{L}_1$ of the Gauss / modular geodesic flow $T(x) = \{1/x\}$ on Mayer's disk $D_1 = \{|z - 1| < 3/2\}$, using the exact closed-form Taylor matrix elements around $z_0 = 1$:
  $$(\mathcal{L}_s)_{m, k} = (-1)^m \sum_{r=0}^k \binom{k}{r} (-1)^{k-r} \frac{(2s+r)_m}{m!} \big(\zeta(2s + r + m) - 1\big).$$
- Across the truncation ladder $K \in \{8, 12, 16, 20, 24, 30\}$:
  1. Verify exact convergence of the top 5 eigenvalues $\lambda_1, \dots, \lambda_5$ of $\mathcal{L}_1$: prove $\lambda_1 = 1$ is simple, its unique right eigenfunction matches Gauss's invariant density $\rho_{\text{Gauss}}(z) = \frac{1}{\ln 2(1+z)}$ to `< 1e-12`, and the exact intrinsic spectral gap $\Delta = 1 - |\lambda_2|$ converges to Wirsing's constant (`1 - 0.3036630028987... = 0.6963369971012...`).
  2. Verify strict non-normality $\|\mathcal{L}_1 \mathcal{L}_1^\dagger - \mathcal{L}_1^\dagger \mathcal{L}_1\| > 0$ and verify that arbitrary zero-mean perturbations decay strictly at rate $|\lambda_2|^n$.
  3. **Negative Control (`NC-4A`):** Pure irrational circle rotation $T_\alpha(x) = x + \alpha \pmod 1$ (zero hyperbolicity): verify $|\lambda_k| = 1$ for all Fourier modes (`spectral gap = 0.0`, no relaxation to equilibrium).

### Part 4B — Exact Two-Touch Order-Memory Kernel $M_{A,B}(n)$ Without Hand-Inserted Rules
- Using the exact canonical operator $\mathcal{L}_1$ (across truncation ladder $K \in \{12, 16, 20, 24, 30\}$) AND an independent discrete Ulam / continued-fraction cylinder check ($M \in \{64, 128, 256, 512\}$ bins):
  1. Compute the exact two-touch order-asymmetry kernel for canonical observables $A(x) = x$, $B(x) = x^2$ (and cylinder pokes $\mathbf{1}_{[1/2,1]}$, $\mathbf{1}_{[1/3,1/2]}$):
     $$M_{A,B}(n) = \langle B(n) A(0) \rangle_{\text{eq}} - \langle A(n) B(0) \rangle_{\text{eq}} = \int_0^1 \Big(B \mathcal{L}_1^n(A \rho_{\text{eq}}) - A \mathcal{L}_1^n(B \rho_{\text{eq}})\Big)\,dx, \qquad n = 0..15.$$
  2. Test whether $M_{A,B}(0) = 0$, peaks at $n = 1$, and decays exponentially with exact ratio $M_{A,B}(n+1)/M_{A,B}(n) \to \lambda_2 = -0.30366300\dots$ (alternating sign + exact Wirsing–Ruelle decay rate!).
  3. **Negative Control (`NC-4B`):** A time-reversible Markov chain (strict detailed balance $\pi_i P_{ij} = \pi_j P_{ji}$) on the exact same observables $A, B$: verify $M_{A,B}(n) \equiv 0$ to `< 1e-14` for all $n \ge 0$.

### Part 4C — Emergent `3+1` Lorentzian Metric & Krein–Rutman Causal Rest Frame on the 3D $\mathrm{SL}_2(\mathbb{C}) \cong \mathrm{SO}^+(3,1)$ Crowd
- Reconstruct the exact 3D hyperbolic holonomies $(A_w, B_w, T_w) \in \mathrm{SL}_2(\mathbb{C}) \to \mathrm{SO}^+(3,1)$ across the full natural finite family of **all `21` primitive orientable hyperbolic mapping-torus bundles** ($n = 2..6$: `LR`, `LLR`, `LRR`, `LLLR`, `LLRR`, `LRRR`, ..., up to $n = 6$), solving the gluing equations directly from scratch!
- Apply **Guardrail 3 $\mathrm{GL}_4(\mathbb{R})$ frame scrambling** ($\tilde{\Lambda} = P \Lambda P^{-1}$ for random invertible $P \in \mathrm{GL}_4(\mathbb{R})$) to verify that every claimed invariant is 100% coordinate-free (`< 1e-12`).
- Compute directly from the explicit $4\times 4$ matrices across all `21` bundles:
  1. **Unique Invariant Metric Test:** Exact nullspace dimension $\dim\{G = G^T : \Lambda^T G \Lambda = G\}$ and exact eigenvalue signature of $G$ via `eigvalsh(G)` — testing whether the holonomy crowd uniquely forces a **`(1, 3)` Lorentzian metric** (vs. **Negative Control `NC-4C`**: flat 3-ticks `Pbca` $V_4 \subset \mathrm{SO}(3)$ where $\dim\{G\} = 2$, allowing Euclidean `(4, 0)`!).
  2. **Canonical Crowd Step Operator $\mathcal{T}(M_w) = \frac{1}{6}\sum_{g \in \{A,A^{-1},B,B^{-1},T,T^{-1}\}} \Lambda(g)$:**
     - Verify exact $G$-self-adjointness ($G \mathcal{T} = \mathcal{T}^T G$ to `< 1e-12`).
     - Compute all 4 eigenvalues $(\lambda_{\max}, \lambda_2, \lambda_3, \lambda_4)$, verify Krein–Rutman simplicity ($\lambda_{\max} > 1 > |\lambda_j|/\lambda_{\max}$? Check exact spectrum without prejudging!), verify whether the unique dominant eigenvector $v_{\max}$ is **strictly timelike** ($v_{\max}^T G v_{\max}$ has opposite sign to all 3 eigenvectors in $v_{\max}^\perp$, whose induced 3D metric has exact Euclidean signature `(0, 3)`!), and compute the exact relaxation gap $1 - |\lambda_2|/\lambda_{\max}$ across all `21` bundles.
  3. **Pure-Listening Spatial Spectrum Check:** Tabulate the 3 spatial eigenvalues $(\lambda_2, \lambda_3, \lambda_4)$ on $v_{\max}^\perp$ across all `21` bundles; record `BASELINE SILENCE` honestly if spatial splitting is generic/bundle-dependent with no universal degeneracy.

---

## 2. Pre-Registered Expectations & Falsification Criteria

- **S4-E1 (Part 4A):** We expect $\mathcal{L}_1$ to converge exponentially across $K = 8..30$ to $\lambda_1 = 1$ (simple, matching $\rho_{\text{Gauss}}$ to `< 1e-12`) and $\lambda_2 = -0.303663002899\dots$ (gap `0.696337`), while `NC-4A` gives exact `gap = 0.0`.
- **S4-E2 (Part 4B):** We expect $M_{A,B}(0) = 0$, $M_{A,B}(1) \neq 0$ (O(1) peak), and exact asymptotic ratio $M_{A,B}(n+1)/M_{A,B}(n) \to \lambda_2 = -0.303663\dots$ (proving intrinsic two-touch order memory with zero hand-inserted rules!), while reversible `NC-4B` gives $|M_{A,B}(n)| < 10^{-14}$ for all $n$.
- **S4-E3 (Part 4C):** We expect **21/21** 3D hyperbolic bundles to have unique invariant metric dimension **`dim = 1`** with exact **`(1, 3)` Lorentzian signature** (vs. `dim = 2` on flat `Pbca` `NC-4C`), exact $G$-self-adjoint $\mathcal{T}(M_w)$, unique Krein–Rutman **timelike** dominant eigenvector $v_{\max}$ with strictly **Euclidean `(0, 3)`** orthogonal space $v_{\max}^\perp$, all 4 eigenvalues strictly real and invariant under $\mathrm{GL}_4(\mathbb{R})$ scrambling to `< 1e-12`, and generic non-degenerate spatial eigenvalues $(\lambda_2, \lambda_3, \lambda_4)$ (`BASELINE SILENCE` on spatial isotropy).

0 of 19.
