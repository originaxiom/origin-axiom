# Pre-Registered Expectations: A2-DUAL-TRACK-GOLDMAN-TURAEV-AND-CURVED-D2

**Seat:** `agy-002` (`agy-002/verify`)  
**Date:** 2026-12-26  
**Baseline:** `origin/main @ ade9abc53` (`S311h`)  
**Leads:** `P-946`, `P-955` (Track 1); `P-953` (Track 2)  
**Data Policy:** Strictly **0 of 19** (pure mathematics only; zero empirical Standard Model data anywhere; no files in `verification/sealed/` opened).

These expectations are committed **before** writing or executing any Track 1 or Track 2 computation scripts.

---

## Track 1 (`P-946` + `P-955`): Goldman–Turaev Lie Bialgebra on $\Sigma_{1,1}$ & Rigidity ("What Cannot Be Bent")

1. **T1.1 — Combinatorial vs. Hyperbolic Goldman Bracket Agreement:**  
   The combinatorial Goldman bracket $[u, v] = \sum_{p \in u \cap v} \epsilon_p (u *_p v)$ defined via the fatgraph $T_4$ cyclic ordering on reduced cyclic words of $F_2 = \langle a, b \rangle$ will agree with `0` mismatches against exact Fuchsian $\mathbb{H}^2$ geodesic crossing points and signs across all tested pairs of primitive cyclic words.
2. **T1.2 — Full Involutive Lie Bialgebra Identities (Exact Cancellation Law):**  
   On $\mathbb{Z}\hat{\pi}/\mathbb{Z}\cdot 1$:
   - Antisymmetry $[u, v] + [v, u] = 0$ and Jacobi identity $[u, [v, w]] + [v, [w, u]] + [w, [u, v]] = 0$ hold identically.
   - Drinfeld 1-cocycle compatibility $\delta([u, v]) = [u, \delta(v)] - [v, \delta(u)]$ holds identically (linking two-loop meetings to single-loop self-crossings).
   - **Involutivity (`P-946` cancellation law):** composing the Goldman bracket with the Turaev cobracket yields $[\cdot, \cdot] \circ \delta(u) \equiv 0$ identically for every tested cyclic word $u$. (Falsifier: any word $u$ with $[\cdot, \cdot](\delta(u)) \neq 0$ in $\mathbb{Z}\hat{\pi}/\mathbb{Z}\cdot 1$.)
3. **T1.3 — $\mathrm{GL}_2(\mathbb{Z})$ Equivariance & Center:**  
   For $\varphi \in \{L, R, P, LP\}$, $[\varphi(u), \varphi(v)] = \det(\varphi)\,\varphi([u, v])$. The center of the Goldman Lie algebra consists solely of trivial and boundary-parallel loops $[a, b]^m$ ($m \in \mathbb{Z}$); every non-boundary primitive word fails to commute with at least one of $\{a, b, ab\}$.
4. **T1.4 — Chiral Self-Meeting $[w, w^{-1}]$ Census (Length $1..10$):**  
   For every reversible cyclic word ($w \sim w^{-1}$), $[w, w^{-1}] = 0$ trivially. For chiral words ($w \not\sim w^{-1}$), $R([w, w^{-1}]) = -[w, w^{-1}]$ (strictly anti-palindromic). We pre-register testing whether $[w, w^{-1}] \neq 0$ for all `49` chiral primitive cyclic words of length $\le 10$ (starting with $w = aababb$), or tabulating any exact cancellations if some chiral words satisfy $[w, w^{-1}] = 0$.
5. **T1.5 — $\mathrm{SL}_2$ vs. $\mathrm{SL}_3 / \mathrm{SU}(3)$ Goldman–Wolpert Poisson Bracket:**  
   Evaluated on random Haar $\mathrm{SU}(N)$ and $\mathrm{SL}_N(\mathbb{C})$ representations (and invariant under simultaneous Haar conjugation to `< 1e-12`):
   - At $N = 2$: $\{\mathrm{tr}(w), \mathrm{tr}(w^{-1})\}_{\mathrm{SL}_2} \equiv 0$ identically (blind to chirality).
   - At $N = 3$ ($\mathrm{SU}(3)$): $\{\mathrm{tr}(aababb), \overline{\mathrm{tr}(aababb)}\}_{\mathrm{SU}(3)} \neq 0$ generically, making $\mathrm{Re}\,\mathrm{tr}(aababb)$ and $\mathrm{Im}\,\mathrm{tr}(aababb)$ non-commuting canonical Poisson observables.
6. **T1.6 — Quantitative Rigidity Separation ($\mathcal{M}$ vs. $\Sigma_{1,1}$ vs. $M_\varphi$):**  
   Across a 2D family of distinct hyperbolic structures $\tau \in \mathcal{T}(\Sigma_{1,1})$ (`square`, `hexagonal`, `sheared`, `asymmetric`):
   - Topological intersection counts $i_{\Sigma_{1,1}}(u, v)$, Goldman brackets $[u, v]$, Turaev cobrackets $\delta(u)$, the Fricke–Wolpert symplectic form $\omega_{\text{WP}}$, and McShane's sum rule $\sum_{\text{simple}} (1 + e^{\ell_\tau})^{-1} = 1/2$ are strictly invariant (`< 1e-12` for $\omega_{\text{WP}}$, exact up to truncation tail for McShane).
   - Hyperbolic lengths $\ell_\tau(w)$ bend continuously across $\mathcal{T}(\Sigma_{1,1})$, and every $\tau \in \mathcal{T}(\Sigma_{1,1})$ satisfies the Bonahon–Otal Liouville self-consistency relation (neutral 2D fixed-point manifold; no unique metric is selected on flexible $\Sigma_{1,1}$).
   - By contrast, the normalized simple-curve map of `B2107` §5 selects the hexagonal point $\tau = e^{i\pi/3}$ as a strictly attracting fixed point (spectral radius $< 1$) and the square point $\tau = i$ as a hyperbolic saddle (one unstable eigenvalue $> 1$).

---

## Track 2 (`P-953`): Where the Law Done Twice Is Not Nothing ($D^2 \neq 0$) — Curved Differentials & Quillen Superconnections

1. **T2.1 — Exact Superalgebra Family $S(0|n)$ ($n = 2, 3, 4, 5, 6$):**  
   Construct $\Lambda^\bullet(\mathbb{C}^n)$ ($\dim 2^n$) and the divergence-free derivation Lie superalgebra $S(0|n) = S(0|n)_{\text{even}} \oplus S(0|n)_{\text{odd}}$ explicitly as matrices, verifying $\dim S(0|n) = (n - 1)2^n + 1$ (giving $5, 17, 49, 129, 321$ for $n = 2..6$) and exact super-Jacobi (`< 1e-14`). Every odd $D \in S(0|n)_{\text{odd}}$ has $F = D^2 \in S(0|n)_{\text{even}}$ obeying the exact algebraic Bianchi identity $[D, F] = 0$ (`< 1e-14`).
2. **T2.2 — Spectral Contracting Homotopy & Centralizer Rule:**  
   For any $D \in S(0|n)_{\text{odd}}$ whose curvature $F = D^2$ is semisimple (diagonalizable), on every non-zero eigenspace $E_\lambda(F)$ ($\lambda \neq 0$) of both $\Lambda^\bullet(\mathbb{C}^n)$ and $S(0|n)$, $D$ (resp. $\operatorname{ad}_D$) is an exact vector-space isomorphism $E_\lambda^{\text{even}} \xrightarrow{\sim} E_\lambda^{\text{odd}}$ with inverse $\lambda^{-1} D$. Ordinary cohomology survives strictly inside $\ker(F)$ (for $\Lambda^\bullet$) and the curvature centralizer $\mathfrak{z}_{S(0|n)}(F)$ (for $S(0|n)$). All invariants are invariant under random Haar unitary changes of basis on $\mathbb{C}^n$ to `< 1e-12`.
3. **T2.3 — Exact Curved Cohomology on the `B2093` Theorem 3 Family ($n = 3, 4, 5, 6$):**  
   For $D = v \partial_n + w \theta_n \big(\sum_{i=1}^{n-2} \theta_i \partial_i - (n - 2)\theta_{n-1}\partial_{n-1}\big) \in S(0|n)_{\text{odd}}$ with $v, w \neq 0$:
   - Curvature is purely degree-0 semisimple: $F = D^2 = vw \big(\sum_{i=1}^{n-2} \theta_i \partial_i - (n - 2)\theta_{n-1}\partial_{n-1}\big) \in \mathfrak{sl}_n$ (eigenvalues $(-1,\dots,-1, n-2, 0)$ up to sign).
   - **Pre-registered prediction on $\Lambda^\bullet(\mathbb{C}^n)$:** $\dim \ker(F|_{\Lambda^\bullet}) = 4$ for every $n \ge 3$ (spanned by $1, \theta_n, \theta_1\cdots\theta_{n-1}, \theta_1\cdots\theta_n$), and $D|_{\ker F}$ is exact, so $H^\bullet_{\text{curv}}(\Lambda^\bullet(\mathbb{C}^n); D) = 0$ (all $2^n$ states pair up completely!). (Falsifier: any $n \ge 3$ where $H^\bullet_{\text{curv}}(\Lambda^\bullet; D) \neq 0$.)
   - **Adjoint curved cohomology on $S(0|n)$:** Tabulate exact $\dim \mathfrak{z}_{\text{even}}(F)$, $\dim \mathfrak{z}_{\text{odd}}(F)$, exact rank of $\operatorname{ad}_D$ on $\mathfrak{z}(F)$ and on $\operatorname{im}(\operatorname{ad}_F)$, and exact surviving curved moduli $\dim H^0_{\text{curv}}(S(0|n); D)$ and $\dim H^1_{\text{curv}}(S(0|n); D)$ across $n = 3, 4, 5, 6$.
4. **T2.4 — Purely Nilpotent Curvature ($F_0 = 0, F_{\ge 2} \neq 0$) & Generic Random Curved $D$:**  
   Test purely degree-$+2$ nilpotent curvature $F = D_{+1}^2 \neq 0$ (where $D_{+1}$ violates Jacobi, so every eigenvalue of $F$ is $0$!) and generic random $D \in S(0|n)_{\text{odd}}$ across $n = 3, 4, 5$: tabulate $\dim \ker(F)$, $\dim \ker(D|_{\ker F}) / \operatorname{im}(D|_{\ker F})$, Jordan block sizes of $F$, and rank of $Q(D) = D^2$.
5. **T2.5 — Quillen Superconnections $\mathcal{A} = d_M + A_1 + \Phi_0 + \Phi_2 + \Phi_3$ over a 3D Base ($b_1 = 3$):**  
   Construct the finite-dimensional exterior model $\Omega^\bullet(T^3) \otimes \Lambda^\bullet(\mathbb{C}^n)$ (and non-constant Fourier modes / flat-holonomy twists on $M$) and compute $\mathcal{F} = \mathcal{A}^2$ across all odd form degrees ($p = 0, 1, 2, 3$):
   - Predict: constant $\Phi_0 \in \Omega^0 \otimes S_{\text{odd}}$ yields zero splitting of the 3 harmonic 1-forms (confirming `B2096` Thm 3); adding a constant 2-form odd term $\Phi_2 \in \Omega^2 \otimes S_{\text{odd}}$ satisfies $\Phi_2 \wedge \Phi_2 = 0$ by the 3D degree ceiling ($\dim M = 3$) and maps $\Omega^1 \to \Omega^3$ with zero diagonal action on $\Omega^1$; splitting the 3 harmonic 1-form modes inside $\mathcal{A}^2$ requires either a non-trivial 1-form component $A_1 \in \Omega^1 \otimes S_{\text{even}}$ with non-zero curvature/holonomy or spatially varying $\Phi_0$ ($d_A \Phi_0 \neq 0$), which leaves the flat/constant-scalar finite-parameter regime (`EARNED SILENCE` if no finite-parameter curved splitting rule survives).
