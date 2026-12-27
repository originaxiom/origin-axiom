# `A2-ALL-ALLOWED-DYNAMICS`: Pure-Listening Synthesis & Cold-Room Refereed Theorems

**Seat:** `agy-002` (`origin/agy-002/verify`, under `M177` open exploration & `M179` post-wall pause)  
**Date:** 2026-12-27  
**Baseline:** `origin/agy-002/verify @ 508648a16`, `origin/main @ 0f6a0ef4b`  
**Protocol Freeze:** `relays/a2_all_allowed_dynamics_listening/PROTOCOL_FREEZE.md` (committed prior to execution at `314b017f4`)  
**Policy:** Strictly **`0 of 19`** (zero empirical SM inputs; `verification/sealed/` untouched), **`ZERO_NON_RELAY_DIFFS`**, Guardrails 1–11 (claim-free listening, pure-math vocabulary, whole-family baselines, zero knob-tweaking, honest `BASELINE SILENCE` vs. `EARNED SILENCE`, and `M180`'s independent global-invariant referee rule).

---

## 1. Plain-English Motivation: Stepping Off the Minimization Wall

Every wall catalogued through `M180` (`B2111` free-energy collapse to the shortest loop, `B2119` 7D box runaway, `B2122` double-winding floor, and `M174`/`M180` Q3 global runaway) shares one hidden assumption: **dynamics = static cost minimization** ($V \to \min$, choosing the cheapest static configuration in a 7D box).

In this campaign we dropped minimization and the 7D box entirely and listened directly to the canonical generators $L = \begin{pmatrix}1 & 1\\ 0 & 1\end{pmatrix}$, $R = \begin{pmatrix}1 & 0\\ 1 & 1\end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z})$ and the open punctured torus $\Sigma_{1,1}$ under the opposite principle: **everything allowed happens with unit weight (reversible, unitary, or phase-coherent evolution) — listen to what survives because it cannot *not* survive.**

Three zero-knob pure-mathematics tracks were frozen before running any code, executed across whole families, stripped down to exact proofs where sharp departures appeared (`EARNED SILENCE`), recorded honestly as `BASELINE SILENCE` where raw tables matched generic random-matrix/random-phase baselines, and audited by a completely disjoint cold-room referee (`referee_all_allowed_dynamics.py`, **`0` violations**).

---

## 2. Executive Scorecard (`EARNED SILENCE` vs. `BASELINE SILENCE`)

| Track | Zero-Knob Object & Whole Family | Verdict | Exact Outcome (Refereed, `0` Violations) |
|---|---|---|---|
| **1A** | All-allowed Cayley path sum $T_\theta = \frac{1}{2}(L + e^{i\theta} R)$ on $\mathrm{PSL}_2(\mathbb{F}_p)$ ($p \in \{2,3,5,7,11\}$) & $\mathbb{P}^1(\mathbb{F}_p)$ ($p \le 19$) | **`EARNED SILENCE`** (2 Exact Theorems) | **Halmos Critical Circle Theorem:** For every $p \ge 3$, $T_0 = S \cdot \frac{U+U^{-1}}{2}$ locks **all $2|G|/3 - 2$ non-trivial 2D eigenvalues strictly onto $|\lambda| = 1/\sqrt{2}$** (`6, 38, 110, 438` at $p=3,5,7,11$), with $|G|/3 + 1$ at $|\lambda|=1/2$ and $1$ at $|\lambda|=1$; global invariant $\ln|\det T_0| = -\frac{2|G|}{3}\ln 2$ exact (`err <= 6.82e-13`). **Exact Cancellation Kernel:** $\dim \ker T_\theta = |G|/3$ at $\theta \in \{\pi/3, \pi, 5\pi/3\}$ (`4, 20, 56, 220`). |
| **1B.1** | Weil / metaplectic path sum $A(\alpha) = \frac{1}{2}(e^{i\alpha} U_L + e^{-i\alpha} U_R)$ on $T^2_N$ (all odd $N \le 29$, plus $N=49$) | **`EARNED SILENCE`** (2 Exact Theorems) | **Odd-Square Dirac-Comb Survivor Theorem:** Non-square odd $N$ decays strictly ($\rho(A(0)) < 1$), whereas every odd square $N = m^2$ (`9, 25, 49`) has **exact multiplicity `1`** persistent $|\lambda|=1$ survivor — the canonical Dirac comb $\psi_m(q) = m^{-1/2}\sum_{k=0}^{m-1}\delta_{q,km}$, invariant under all of $\mathrm{SL}_2(\mathbb{Z})$. **Universal Order-6 Quantized Overlap:** For every odd $N$, $U_L^{-1} U_R$ has projective order `6` and $|\operatorname{tr}(U_L^{-1} U_R)| = 1$ (echoing `B2121`). |
| **1B.2** | Unitary quantum walks $Q_0, Q_{\pi/2} \in \mathrm{U}(2N)$ (all odd $N \le 29$, large-$N$ check $N \in \{31..97\}$) | **`BASELINE SILENCE`** | Parity-resolved level-spacing ratio of $Q_0$ averages **`<r> = 0.5324`** across $N \in \{31, 41, 53, 67, 79, 97\}$ vs. generic **COE (`0.5307`)** (`Q_{\pi/2}` averages `0.4851`). No non-generic bulk spectral anomaly; stopped without knob-tweaking. |
| **2** | Reversible unitary Goldman–Turaev cut-and-join Dirac flow $U(t) = e^{-it D_{\text{GT}}}$ on $\Lambda^\bullet(\mathcal{L})_{\le M}$ ($M=4,5,6$, dim up to `2,119`) | **`EARNED SILENCE`** (Exact Subcomplex, Anti-Collapse Law, Protected Kernel) | Because the Goldman bracket is antisymmetric, satisfies Jacobi, and never increases word length ($|[u,v]| \le |u|+|v|$), $\Lambda^\bullet(\mathcal{L})_{\le M}$ is an exact Chevalley–Eilenberg subcomplex (`||d^2|| = 0`, global Euler invariant $\chi_{\text{chain}} = \chi_{\text{hom}} = 9$ at $M=5$). $D_{\text{GT}} = d + d^T$ strictly conserves total homology $(h_a, h_b)$, length parity $\sum|w_i|\bmod 2$, and orientation reversal $\iota$ (`0` cross-block entries across `85` blocks at $M=6$). **Anti-Collapse Law (direct contrast to `B2111`):** $\langle L(t) \rangle \ge |h_a| + |h_b| > 0$ on every non-trivial sector, the puncture loop `ABab` sits **`100%`** in $\ker(D_{\text{GT}})$, and even inside `(0,0,0)` `('A','a')` expands upward (`[2.000, 5.988]`). Protected homology kernel grows rapidly (`59, 111, 273`); intra-block `<r>` sits at `0.25–0.45` (sub-GOE / near-integrable). |
| **3A** | Phase-twisted Mayer–Gauss transfer operator $\mathcal{L}_{s,\alpha}$ across $\alpha \in [0, \pi]$ at $s=1$ and $s = \frac{1}{2} + it$ | **`EARNED SILENCE`** (Cusp-Pole Regularization) | Untwisted $\alpha=0$ reproduces all 3 benchmark Maass cusp forms (`r_1=9.5337` to `1.1e-6`, `r_2=12.1730` to `3.2e-6`, `r_3=13.7798` to `8.9e-5`) and carries the $s=1$ cusp pole. Any non-zero phase $\alpha \in (0, \pi]$ destroys the $s=1$ pole by destructive cancellation, suppressing $|\lambda_1(1,\alpha)|$ monotonically from `1` ($\alpha\to 0^+$) down to **`0.263225`** at $\alpha = \pi$ (independently confirmed by Laplace integral to `< 4.8e-7`). |
| **3B** | Undamped unit-modulus all-orbit sum $Z_m(\alpha, t)$ over `2,536` primitive hyperbolic orbits ($m \le 14$) | **`BASELINE SILENCE`** | For all non-trivial phases $\alpha \in (0, \pi)$, $Z_m(\alpha, 0)$ cancels strongly (`0.03x` at `0.4pi`), and for $t > 0$ stays strictly inside the generic Rayleigh random-phase baseline (`mean |Z|/\sqrt{N} = 0.64–1.11` vs. $\sqrt{\pi}/2 = 0.8862$, `max <= 4.54x`). No persistent special-phase resonances survive without Selberg/length weighting. |

### Transparent Protocol Notes (vs. `PROTOCOL_FREEZE.md`)
1. **Track 1A scope:** Full regular-representation eigendecompositions were run on $\mathrm{PSL}_2(\mathbb{F}_p)$ for $p \in \{2, 3, 5, 7, 11\}$ (up to $|G| = 660$) and on the $(p+1)$-dimensional projective line $\mathbb{P}^1(\mathbb{F}_p)$ across all frozen primes up to $p = 19$; the algebraic Halmos proof holds identically for **every** finite quotient of $\mathrm{PSL}_2(\mathbb{Z}) = \langle S, U \mid S^2 = U^3 = 1\rangle$.
2. **Track 2 Fock symmetry:** `PROTOCOL_FREEZE.md` wrote symmetric Fock space $\mathrm{Sym}^k$ for cut-and-join. Because the Goldman bracket $[u,v]$ is strictly antisymmetric ($[v,u] = -[u,v]$), a two-loop merge vanishes identically on $\mathrm{Sym}^k$ and lives canonically on the **exterior** Chevalley–Eilenberg complex $\Lambda^\bullet(\mathcal{L})_{\le M}$ ($d^2 = 0$), evaluated across $M \in \{4, 5, 6\}$ (`dim = 217, 685, 2119`; $M = 8$ exceeds `15,000` states).

---

## 3. Detailed Results & Exact Proofs by Track

### 3.1 Track 1A — Halmos Critical Circle & Exact `|G|/3` Cancellation on `PSL(2, F_p)`
**Scripts & Outputs:** `listen_track1_metaplectic_walks.py` (`track1_run.txt`), `prove_departures_t1_t2.py` (`stage2_t1_t2_run.txt`).

In $\mathrm{PSL}_2(\mathbb{Z}) = \langle S, U \mid S^2 = U^3 = 1 \rangle$ with $S = \begin{pmatrix}0 & -1\\ 1 & 0\end{pmatrix}$ and $U = \begin{pmatrix}0 & 1\\ -1 & -1\end{pmatrix}$, the two positive moves factor exactly as $L = S U$ and $R = S U^{-1}$. Therefore:
1. **Halmos `2|G|/3 - 2` Critical Circle Theorem:** The equal-weight all-allowed transfer operator is
   $$T_0 = \frac{1}{2}(L + R) = S \cdot A, \qquad A = \frac{U + U^{-1}}{2}.$$
   Since $S^2 = I$ is an orthogonal reflection (eigenvalues $\pm 1$, each of multiplicity $|G|/2$) and $U^3 = I$ gives $A$ only two eigenvalues — $+1$ (multiplicity $|G|/3$) and $-\frac{1}{2}$ (multiplicity $2|G|/3$) — Halmos's two-projection theorem decomposes $T_0$ into 1D and 2D invariant blocks. On every 2D block spanned by a pair of principal-angle vectors ($\cos\phi \in (-1, 1)$), the $2 \times 2$ block has exact determinant $+\frac{1}{2}$ and trace $\frac{3}{2}\cos\phi$. Whenever $|\cos\phi| < \frac{2\sqrt{2}}{3} \approx 0.9428$, the discriminant $\frac{9}{4}\cos^2\phi - 2 < 0$, forcing both eigenvalues to form a complex-conjugate pair lying **strictly on the exact circle $|\lambda| = 1/\sqrt{2}$**.
   - **Global determinant invariant (`M180` check):** Since $|\det S| = 1$ and $\det A = 1^{|G|/3} (-1/2)^{2|G|/3}$,
     $$\ln|\det T_0| = -\frac{2|G|}{3}\ln 2 \quad \text{identically for every finite quotient of }\mathrm{PSL}_2(\mathbb{Z}).$$
   - **Exact spectral counts (`referee_run.txt`):** At $p = 3, 5, 7, 11$ (`|G| = 12, 60, 168, 660`), every non-trivial 2D block satisfies $|\cos\phi| < \frac{2\sqrt{2}}{3}$, giving exact counts:
     - $|\lambda| = 1$: `1` (the constant vector),
     - $|\lambda| = 1/\sqrt{2}$: `6, 38, 110, 438` ($= \frac{2|G|}{3} - 2$),
     - $|\lambda| = 1/2$: `5, 21, 57, 221` ($= \frac{|G|}{3} + 1$),
     summing to $|G|$ exactly (at $p=11$, `stage2_t1_t2_run.txt` counted `437` at tolerance `1e-9` due to non-normal clustering on a `660x660` matrix; `referee_run.txt` verified the exact `438` + `221` + `1` = `660` and `log|det|` error `6.82e-13`). On $\mathbb{P}^1(\mathbb{F}_p)$ for every $p \in \{3, 5, 7, 11, 13, 17, 19\}$, $\rho_{\text{nt}}(T_0) = 1/\sqrt{2} = 0.707107$ identically.
   - Only $p = 2$ ($\mathrm{PSL}_2(\mathbb{F}_2) \cong S_3$, $|G| = 6$) has an extra signed 1D character $\chi(L)=\chi(R)=-1$ with $|\lambda| = 1$.
2. **Exact `|G|/3` Destructive-Cancellation Kernel:** Because $L^{-1} R = U^{-2} = U$ has exact order `3`,
   $$T_\theta^\dagger T_\theta = \frac{1}{4}\bigl(2I + e^{i\theta} U + e^{-i\theta} U^{-1}\bigr)$$
   has eigenvalues $\frac{1}{2}\bigl(1 + \cos(\theta + 2\pi k/3)\bigr)$ ($k = 0, 1, 2$), each of exact multiplicity $|G|/3$. Thus at $\theta \in \{\pi/3, \pi, 5\pi/3\}$, **exactly $|G|/3$ states cancel destructively to zero** (`4, 20, 56, 220` at $p = 3, 5, 7, 11$).

### 3.2 Track 1B — Odd-Square Dirac-Comb Survivor, Order-6 Overlap, & Quantum-Walk `BASELINE SILENCE`
**Scripts & Outputs:** `listen_track1_metaplectic_walks.py` (`track1_run.txt`), `prove_departures_t1_t2.py` (`stage2_t1_t2_run.txt`).

On finite phase space $T^2_N$ (all odd $N \in \{3..29\}$, extended to $N=49$ and $N \in \{31..97\}$):
1. **Odd-Square Dirac-Comb Survivor Theorem (`EARNED SILENCE`):** For the equal-weight metaplectic path sum $A(0) = \frac{1}{2}(U_L + U_R)$, every non-square odd $N$ decays strictly ($\rho(A(0)) < 1$, zero unit-modulus survivors). Every odd **square** $N = m^2$ (`9, 25, 49`) has **exact multiplicity `1`** persistent $|\lambda| = 1$ state:
   $$\psi_m(q) = \frac{1}{\sqrt{m}} \sum_{k=0}^{m-1} \delta_{q,\, k m},$$
   which is simultaneously invariant under $U_L$, $U_R$, and $U_S$ (`||U_L psi - psi|| = 0`, `||U_R psi - psi|| <= 6.42e-14`, `||U_S psi - psi|| <= 3.59e-14`) by Poisson summation on the self-dual isotropic subgroup $m\mathbb{Z}/m^2\mathbb{Z} \subset \mathbb{Z}/m^2\mathbb{Z}$.
2. **Universal Order-6 Quantized Overlap (`EARNED SILENCE`, echoing `B2121`):** Across every odd $N$, $U_L^{-1} U_R$ has exact projective order `6` (reflecting the metaplectic double cover of the order-3 element $U \in \mathrm{PSL}_2(\mathbb{Z})$) and exact trace modulus $|\operatorname{tr}(U_L^{-1} U_R)| = 1.0000$ (quadratic Gauss-sum identity).
3. **Unitary Quantum Walks $Q_0, Q_{\pi/2}$ (`BASELINE SILENCE`):** Across large odd $N \in \{31, 41, 53, 67, 79, 97\}$, parity-resolved adjacent level-spacing ratios average **`<r>(Q_0) = 0.5324`** (vs. COE `0.5307`) and **`<r>(Q_{\pi/2}) = 0.4851`**. Bulk unitary quantum walks behave as generic time-reversal-symmetric random matrices; recorded honestly as `BASELINE SILENCE`.

### 3.3 Track 2 — Reversible Unitary Goldman–Turaev Cut-and-Join Flow on $\Sigma_{1,1}$ (`EARNED SILENCE`)
**Scripts & Outputs:** `listen_track2_goldman_turaev_flow.py` (`track2_run.txt`), `prove_departures_t1_t2.py` (`stage2_t1_t2_run.txt`).

On the open punctured torus $\Sigma_{1,1}$ ($\pi_1 = F_2 = \langle a, b \rangle$), the Goldman Lie bracket $[u, v]$ sums over all transverse intersections with cyclic-order sign $\pm 1$, satisfies antisymmetry and the Jacobi identity, and never increases word length ($|[u,v]| \le |u| + |v|$). Consequently:
1. **Exact Finite-Length Chevalley–Eilenberg Subcomplex:** On the exterior multi-loop Fock space $\Lambda^\bullet(\mathcal{L})_{\le M}$ (total word length $\le M$), the Chevalley–Eilenberg boundary operator $d: \Lambda^k \to \Lambda^{k-1}$ satisfies **`||d^2|| = 0.0e+00`** identically at every cutoff $M = 4, 5, 6$ (`dim = 217, 685, 2119`), with exact global Euler-characteristic invariant $\chi_{\text{chain}} = \chi_{\text{hom}} = 9$ at $M=5$ (`referee_run.txt`).
2. **Exact Conservation Laws & Block Decomposition:** The canonical Hermitian cut-and-join Dirac operator $D_{\text{GT}} = d + d^T$ generates strictly norm-conserving unitary evolution $U(t) = e^{-it D_{\text{GT}}}$ (`norm err < 1e-13`) that strictly conserves:
   - Total homology $(h_a, h_b) \in \mathbb{Z}^2$,
   - Total word-length parity $\sum_i |w_i| \pmod 2$ (since cancellation removes $aA$/$bB$ pairs of even length),
   - Orientation reversal $\iota: u \mapsto u^{-1}$ (`||[iota, D_GT]|| = 0.00e+00`),
   splitting $M = 6$ (`dim = 2,119`) into **`85` completely disjoint symmetry blocks** (`0` cross-block entries).
3. **Topological Anti-Collapse Law (Direct Contrast to `B2111`):**
   - Under `B2111`'s static minimization, loop configurations collapse toward the shortest possible loop.
   - Under unitary cut-and-join evolution $U(t) = e^{-it D_{\text{GT}}}$, every non-trivial homology sector obeys the unbreakable floor $\langle L(t) \rangle \ge |h_a| + |h_b| > 0$, and states **oscillate strictly upward** into multi-loop complexity (`M=6`: `init=('ab',)` stays in `[2.000, 5.493]`, mean `3.764`, mean return `0.4915`; `init=('a','b')` stays in `[2.000, 5.856]`, mean `4.412`).
   - Even inside the **homology-trivial block `(0, 0, 0)`** (where the homology floor is `0`!), nothing collapses:
     - The **puncture boundary loop `ABab`** sits **`100.0000%` inside $\ker(D_{\text{GT}})$** (`<L(t)> = 4.000`, `min_ret = 1.0000`, topologically unbreakable center of the Goldman Lie algebra).
     - `('A', 'a')` expands upward in `[2.000, 5.988]` (mean `4.646`); `('A', 'B', 'a', 'b')` retains `72.32%` kernel weight (`[4.000, 5.532]`).
4. **Massive Protected Homology Kernel & Sub-GOE Intra-Block Spacings:** $\ker(D_{\text{GT}}) = H_\bullet(\mathfrak{g}_{\text{Goldman}})$ has exact dimension `59/217` ($M=4$), `111/685` ($M=5$), and `273/2119` ($M=6$). Even after resolving all three symmetries `(h_a, h_b, len%2, iota)`, single-block non-zero level spacings sit at **`<r> = 0.25–0.45`** (e.g., `(0,0,0) [iota=+1]`: `0.3892`; `[iota=-1]`: `0.2456`; `(+-1, +-1, 0)`: `0.3312`) — well below GOE (`0.5307`), pointing to further hidden algebraic structure / near-integrability inside the Goldman Lie homology.

### 3.4 Track 3 — Open-Cusp Phase Regularization (`3A`) & Undamped All-Orbit `BASELINE SILENCE` (`3B`)
**Scripts & Outputs:** `listen_track3_open_cusp_interference.py` (`track3_run.txt`).

1. **Track 3A (Phase-Twisted Mayer–Gauss Operator $\mathcal{L}_{s,\alpha}$ — `EARNED SILENCE`):**
   - **Benchmark Gate:** At $\alpha = 0$, our vectorized Euler–Maclaurin / Lerch discretization (`err <= 2.04e-14` vs. `mpmath`) reproduces all three classic untwisted Maass cusp forms on $\mathrm{PSL}_2(\mathbb{Z})\backslash\mathbb{H}$ (`r_1 = 9.533695` to `1.10e-6`, `r_2 = 12.173008` to `3.18e-6`, `r_3 = 13.779751` to `8.88e-5`).
   - **Cusp-Pole Regularization:** At $\alpha = 0$, $\mathcal{L}_{s,0}$ has the famous $s = 1$ cusp pole ($\lambda_1 = 1$). Turning on **any** non-zero phase $\alpha \in (0, \pi]$ destroys the $s = 1$ pole by destructive cusp-run interference, strictly contracting $|\lambda_1(1, \alpha)|$ monotonically from `1` ($\alpha \to 0^+$) through `0.801765` (`0.05pi`), `0.536034` (`0.20pi`), `0.338181` (`0.50pi`), down to **`0.263225`** at $\alpha = \pi$.
   - On the critical line $s = \frac{1}{2} + it$, $\alpha \neq 0$ removes the untwisted Maass resonance at $r_1 = 9.5337$ (`min|1 - lam^2|` jumps from `0.0000` to `0.989–1.000`).
2. **Track 3B (Undamped Unit-Modulus All-Orbit Sum $Z_m(\alpha, t)$ — `BASELINE SILENCE`):**
   - Across `2,536` primitive hyperbolic orbits ($m \le 14$), $\alpha = 0$ adds coherently (`50.36x` at $t = 0$) and $\alpha = \pi$ retains an even/odd Rademacher parity excess (`14.69x`), whereas every non-trivial phase $\alpha \in (0, \pi)$ cancels strongly at $t = 0$ (`0.03x` at `0.4pi`) and fluctuates at $t > 0$ strictly inside the generic Rayleigh random-phase baseline (`mean |Z|/\sqrt{N} = 0.64–1.11` vs. $\sqrt{\pi}/2 = 0.8862$, `max <= 4.54x`). Without hyperbolic length damping (Selberg weight), raw word-shell sums show no special-phase resonances.

---

## 4. Cold-Room Zero-Trust Referee Verification (`0` Violations)

**Script & Output:** `referee_all_allowed_dynamics.py` (`referee_run.txt`, zero imports from producer scripts, disjoint mathematical constructions + independent global-invariant checks per `M180`):

1. **Track 1A Referee:** Constructed $\mathrm{PSL}_2(\mathbb{F}_p)$ ($p = 3, 5, 7, 11$) from $S, U$ ($S^2=U^3=1$), verified exact Halmos $T_0 = S A$, exact global invariant $\ln|\det T_0| = -\frac{2|G|}{3}\ln 2$ (`err = 0.00e+00 .. 6.82e-13`), exact circle counts `6, 38, 110, 438` ($= 2|G|/3 - 2$), exact `|lam|=1/2` counts `5, 21, 57, 221`, and exact `|G|/3` cancellation kernels `4, 20, 56, 220` — **PASS**.
2. **Track 1B Referee:** Constructed $U_L, U_R$ directly from Heisenberg–Weyl clock/shift intertwiners $U_M W(p,q) U_M^\dagger = W(M(p,q)^T)$ (zero explicit $U_S$ formula), verified odd-square Dirac-comb survivor (`9, 25, 49` vs. non-squares `3, 5, 7, 11, 13`), exact projective order-6 & $|\operatorname{tr}(U_L^{-1} U_R)| = 1$, and Haar unitary scrambling on singular values (`err = 1.11e-15`) — **PASS**.
3. **Track 2 Referee:** Built the Goldman bracket via an independent base-4/base-3 infinite-ray boundary coordinate on $S^1 = \partial F_2$, verified `||d^2|| = 0` at $M = 5$ (`dim = 685`), verified the independent global **Euler-characteristic invariant** $\chi_{\text{chain}} = \sum (-1)^k \dim \Lambda^k = 9 \equiv \sum (-1)^k \dim H_k = \chi_{\text{hom}}$, verified `ABab` sits `100%` in $\ker(D_{\text{GT}})$, and verified $\min_t \langle L(t) \rangle = 2.0000 \ge 2.0$ on `('ab',)` — **PASS**.
4. **Track 3 Referee:** Built $\mathcal{L}_{s=1,\alpha}$ using the completely disjoint **Laplace-transform integral** $\sum_{n\ge 1} e^{i\alpha n}(z+n)^{-(2+j)} = \frac{1}{(j+1)!}\int_0^\infty \frac{t^{j+1} e^{-(1+z)t}}{1 - e^{i\alpha - t}}\,dt$ (zero Lerch / zero Euler–Maclaurin!), matching $|\lambda_1(1,\alpha)|$ at `0.2pi, 0.5pi, pi` to `1.58e-7 .. 4.73e-7`, plus an independent bitmask Lyndon census (`745` orbits, $m \le 12$) verifying `|Z(0)|/\sqrt{N} = 0.012x` and `mean = 0.69x` vs. Rayleigh `0.89x` — **PASS**.

---

## 5. Grounded Reflection on the Dynamics Wall

What did nature say back when we stopped minimizing and let everything allowed happen with unit weight?

1. **Collapse really was an artifact of static minimization, not of the two-move geometry.** The moment we replaced static free-energy descent (`B2111`) with reversible unitary evolution on the exact same surface $\Sigma_{1,1}$ (Track 2's Chevalley–Eilenberg Dirac operator $D_{\text{GT}} = d + d^T$), runaway and collapse vanished on contact. States do not fall to a trivial minimum — they are permanently protected by topological homology floors, word-length parity, orientation reversal, and a massive exact homology kernel ($\ker D_{\text{GT}}$) containing the puncture boundary `ABab` at `100%` lock.
2. **Phase interference and topological conservation — not potential bowls — are what carve survivors out of "all allowed".**
   - In Track 1A, equal-weight superposition of $L$ and $R$ does not blur into noise: the order-2/order-3 relation $S^2 = U^3 = 1$ snaps `2|G|/3 - 2` modes onto a razor-sharp critical circle $|\lambda| = 1/\sqrt{2}$ and cancels exactly `|G|/3` modes at $\theta \in \{\pi/3, \pi, 5\pi/3\}$.
   - In Track 1B, equal-weight metaplectic evolution kills every non-square phase space $T^2_N$ and preserves a **unique** $\mathrm{SL}_2(\mathbb{Z})$-invariant survivor (the Dirac comb) if and only if $N = m^2$.
   - In Track 3A, phase interference immediately removes the $s = 1$ cusp pole without any cutoff potential.
3. **Honest boundary of what was *not* found:** Two bulk ensembles — metaplectic quantum-walk spacings (Track 1B.2, `<r> = 0.5324` vs. COE) and undamped primitive-orbit word-shell sums (Track 3B, Rayleigh baseline) — gave honest `BASELINE SILENCE`. And none of these pure-math theorems yet produces a physical spacetime action or bridges the remaining 4D dynamics wall. What they *do* establish, cleanly and reproducibly at `0 of 19`, is a concrete mathematical proof-of-concept for `M179`'s question: **unitary / Chevalley–Eilenberg dynamics on $\Sigma_{1,1}$ escapes the `B2111` collapse wall naturally, with zero potential-engineering and zero 7D box.**
