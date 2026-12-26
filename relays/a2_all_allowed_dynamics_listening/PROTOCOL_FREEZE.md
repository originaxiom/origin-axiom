# Protocol Freeze (Claim-Free Pure Listening): `A2-ALL-ALLOWED-DYNAMICS`

**Seat:** `agy-002` (`agy-002/verify`, under `M177`)  
**Date:** 2026-12-27  
**Baseline:** `origin/agy-002/verify @ 508648a16`, `origin/main @ 0f6a0ef4b`  
**Policy:** Strictly **`0 of 19`** and Guardrails 7–11 (claim-free scratch room; pure mathematical vocabulary only; whole-family ensemble baselines; zero knob-tweaking; record `BASELINE SILENCE` wherever raw tables match generic/random-matrix/symmetry baselines, and pursue only sharp un-tweaked departures to exact theorem proof = `EARNED SILENCE`).

All operators, index sets, and baseline comparators below are frozen **before** executing any listening script.

---

## Track 1 — All-Allowed Word Path Sums & Metaplectic Quantum Walks on `(L, R)`
- **Generators:** $L = \begin{pmatrix}1 & 1\\ 0 & 1\end{pmatrix}$, $R = \begin{pmatrix}1 & 0\\ 1 & 1\end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z})$.
- **1A (Finite-Quotient Cayley Transfer Operators):**
  - Index set: all primes $p \in \{2, 3, 5, 7, 11, 13, 17, 19\}$ on $\mathrm{SL}_2(\mathbb{F}_p)$.
  - Canonical zero-knob operators: $T_\theta = \frac{1}{2}(L + e^{i\theta} R)$ and symmetric reversible $W_\theta = \frac{1}{4}(L + L^{-1} + e^{i\theta} R + e^{-i\theta} R^{-1})$ across uniform grid $\theta \in \{0, \pi/6, \pi/4, \pi/3, \pi/2, 2\pi/3, 3\pi/4, 5\pi/6, \pi\}$.
  - Map tabulated: spectral radius $\rho$ on the non-trivial subspace (perpendicular to the trivial constant vector), exact kernel $\dim \ker(T_\theta)$ and $\dim \ker(W_\theta)$, and singular-value persistence under $T_\theta^n$.
- **1B (Canonical Weil / Metaplectic Quantization on Finite Phase Space $T^2_N$):**
  - Index set: all odd $N \in \{3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 29\}$.
  - Canonical unitary matrices: $(U_S)_{jk} = N^{-1/2} \omega_N^{jk}$ ($\omega_N = e^{2\pi i/N}$), $(U_T)_{jk} = \delta_{jk} \omega_N^{2^{-1} j^2}$ (where $2 \cdot 2^{-1} \equiv 1 \pmod N$), $U_L = U_T$, $U_R = U_S^\dagger U_T^\dagger U_S$.
  - Three frozen zero-knob operators:
    1. Equal-weight path-sum operator $A(\alpha) = \frac{1}{2}(e^{i\alpha} U_L + e^{-i\alpha} U_R)$: tabulate spectral radius $\rho(A(\alpha))$, count of unit-modulus eigenvalues ($|\lambda| = 1$), and exact kernel across all odd $N \le 29$ and $\alpha \in [0, \pi]$.
    2. Strictly unitary coin quantum walk $Q_\phi = (C_\phi \otimes I_N) \cdot \operatorname{diag}(U_L, U_R) \in \mathrm{U}(2N)$ with Hadamard coin $C_0 = \frac{1}{\sqrt{2}}\begin{pmatrix}1 & 1\\ 1 & -1\end{pmatrix}$ and symmetric phase coin $C_{\pi/2} = \frac{1}{\sqrt{2}}\begin{pmatrix}1 & i\\ i & 1\end{pmatrix}$: tabulate full eigenangle multiplicities, adjacent level-spacing ratio $\langle r \rangle$ vs. CUE (`0.5996`), COE (`0.5307`), Poisson (`0.3863`), and inverse participation ratio (IPR) vs. Haar-random $2/2N$ baseline.
    3. Exact commutator $[U_L, U_R]$: tabulate singular-value spectrum and exact $\dim \ker([U_L, U_R])$ across all odd $N \le 29$.

---

## Track 2 — Reversible Unitary Goldman–Turaev Cut-and-Join Dynamics on $\Sigma_{1,1}$
- **Index set:** Non-trivial free homotopy classes (cyclic reduced words in $F_2 = \langle a, b \rangle$) on the open punctured torus $\Sigma_{1,1}$, up to single-loop word length $L_{\max} = 6$ and multi-loop symmetric Fock space $\mathcal{F}_{\le M}$ (total word length $\le M$, $M \in \{4, 6, 8\}$).
- **Canonical zero-knob operators:**
  - Exact topological Goldman Lie bracket $[u, v]$ (sum over all transverse intersections with exact cyclic-order sign $\pm 1$ on $\Sigma_{1,1}$, verified by antisymmetry and Jacobi identity).
  - Canonical Hermitian cut-and-join generator $H_{\text{GT}} = i (J - J^\dagger)$ where $J: \mathrm{Sym}^k \to \mathrm{Sym}^{k-1}$ applies the exact Goldman bracket to every pair of loops in a multi-loop state (keeping output words of length $\le M$), yielding strictly unitary evolution $U(t) = \exp(-i t H_{\text{GT}})$.
- **Map tabulated:**
  - Exact $\dim \ker(H_{\text{GT}})$ and reversal-parity ($\iota: u \mapsto u^{-1}$) block decomposition across $M = 4, 6, 8$.
  - Time evolution ($t \in [0, 50]$) of $\langle L(t) \rangle$, $\langle N_{\text{loops}}(t) \rangle$, and return probability $|\langle \psi(0) | \psi(t) \rangle|^2$ from simple initial loops (`a`, `ab`, `aab`, `aabb`, `aababb`, and 2-loop pairs `(a, b)`, `(ab, ba)`).
  - Non-zero eigenvalue level-spacing ratio $\langle r \rangle$ vs. GOE (`0.5307`), GUE (`0.5996`), Poisson (`0.3863`).

---

## Track 3 — Unit-Modulus Critical-Line & Rademacher-Phase Mayer–Gauss Transfer Operator
- **Index set:**
  - **3A:** Analytic functions on the disk $|z - 1| < 3/2$ discretized at polynomial truncation orders $K \in \{24, 36, 48\}$, with phase-twisted Gauss–Mayer transfer operator
    $$(\mathcal{L}_{s,\alpha} f)(z) = \sum_{n=1}^{\infty} e^{i\alpha n} (z + n)^{-2s} f\!\left(\frac{1}{z + n}\right)$$
    scanned uniformly across $\alpha \in [0, \pi]$ at $s = 1$ (cusp edge) and along the critical oscillatory line $s = \frac{1}{2} + i t$ ($t \in [0, 20]$).
  - **3B:** All primitive hyperbolic closed orbits (cyclic words in $\{l, r\}$) up to word length $m \le 14$, evaluating the unit-modulus (undamped) interference sum $Z_m(\alpha, t) = \sum_{|w| \le m} e^{i\alpha \Phi(w)} e^{-i t L(w)}$ ($\Phi(w) = \#l - \#r$) across $(\alpha, t)$ vs. random-phase $\sqrt{N_{\text{orbits}}}$ baseline.
