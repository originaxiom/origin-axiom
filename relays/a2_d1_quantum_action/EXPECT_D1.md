# Option D Stage 1 (`A2-D1-QUANTUM-ACTION`, `0 of 19`) — Pre-Registered Expectations

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-07`
- **Protocol:** Committed **prior** to running `a2_d1_quantum_action.py`. Strictly **`0 of 19`**, **zero Frame C**, **zero SM values**, **zero target-embedded potentials (Guardrail #1)**, **unitary basis-scrambling invariant `< 1e-12` (Guardrail #3)**. Applied identically across all 10 Step 4 comparator manifolds (`m004`, `m015`, `m016`, `s447`, `m003`, `m207`, `m266`, `s136`, `s560`, `s850`) built solely from [`a2_frozen_census_1199_proj.json`](../a2_m81_frozen_census_refiles/a2_frozen_census_1199_proj.json).

---

## 1. Module D1 — Full $t$-Dependent Twisted `2T < SU(2)` Alexander / Reidemeister Torsion $\Delta_{M,\rho}(t)$

- **Motivation:** In `A2-STEP4-COMPARATOR`, evaluating $\tau_{2T}$ at $t = 1$ showed `m004` (`[0, 0, 4, 4]`) and `s136` (`[0, 4, 4, 0]`) uniquely dropping to `0.0` on half their `2T` classes, whereas `s447` gave `[12, 4, 12, 4]` and `s560` gave `[2, 2, 2, 2]`.
- **Pre-registered questions (all `2T`-carrying manifolds `{m004, s447, m003, m207, m266, s136, s560, s850}`):**
  1. Compute the exact Wada twisted Alexander function $\Delta_{M,\rho}(t) = \det \Phi_\rho^{\text{red}}(t) / \det(t^{\alpha(g_k)}\rho(g_k) - I)$ across all `H_1 = Z` (`alpha: F_r -> Z`) `2T` classes (and abelianized $H_1 / \text{Tor}$ projection for `m003, m207`), extracting exact normalized polynomial coefficients, degree, leading-coefficient monicity, exact $t=1$ multiplicity (zero-mode order), unit-circle Mahler measure $M(\Delta_{M,\rho}) = \exp(\frac{1}{2\pi}\int_0^{2\pi} \ln |\Delta_{M,\rho}(e^{i\theta})|\, d\theta)$, and palindrome / chirality symmetry ($|\Delta_{M,\rho}(e^{i\theta})|$ vs $t^k \overline{\Delta(t^{-1})}$).
  2. Enforce **Guardrail #3 & Column-Deletion Check**: test random $U(2)$ Haar scrambling $\rho \mapsto U \rho U^\dagger$ AND different deleted generator columns `del_k`, requiring $|\Delta_{M,\rho}(e^{i\theta})|$ invariance to `< 1e-12`.
  3. **Open question:** Does twisted `2T` torsion sharply separate `{m004, s447, s560, s136}` (fibredness, $t=1$ zero-modes, Mahler measure), and do chiral manifolds (`s447`, `s560`, `s136`) preserve or break palindromic symmetry of $\Delta_{M,\rho}(t)$?

## 2. Module D2 — Intrinsic Cusp Holonomy $\tau_{\text{cusp}}(M)$ & Mirror-Wall Breaking + Genuine Step 3 Variational Action

- **Motivation:** `Q0147` showed that $\tau_{\text{cusp}}(m004)$ sits on $\operatorname{Re} \tau = 0$, creating the mirror wall ($B = 0$ without an extra hand-inserted mirror bit), while Step 3 asks for a single stationary boundary action over two coupled registers with positive second variation ($\delta^2 S > 0$).
- **Pre-registered questions (all 10 manifolds):**
  1. Compute each manifold's **exact intrinsic cusp shape $\tau_{\text{cusp}}(M) = H(l) / H(m)$** directly from its canonical peripheral triangle equations in `census_le6` (or `PSL(2, C)` holonomy matrices built directly from `z_j` on the cusp triangulation / SnapPy gluing equations — note: check how `gluing_rect` rows relate to `meridian`/`longitude` cusp shears without any hand-tuning!). Wait: `a2_frozen_census_1199_proj.json` has `gluing_rect` (last 2 rows = meridian & longitude? Let's verify directly from row structure!) AND exact `relators`, `meridian`, `longitude` so we compute the `PSL(2, C)` faithful discrete representation $\rho_{\text{geom}}: \pi_1(M) \to \mathrm{SL}(2,\mathbb{C})$ from the presentation + gluing shapes and read $\tau_{\text{cusp}}(M) = \ell_{\text{hol}} / m_{\text{hol}}$ directly!
  2. Check which manifolds break the **$\operatorname{Re} \tau \in \frac{1}{2}\mathbb{Z}$ mirror wall** intrinsically (`0` extra mirror bits!).
  3. Build an **unbiased two-register variational boundary functional** (coupling the `Q0008` Weil/finite-group register and cusp-Laplacian mode with zero target-embedded constants, Guardrail #1) and test across $y > 0$ whether $\partial_y S_{\text{eff}}(y) = 0, \partial_y^2 S_{\text{eff}}(y) > 0$ produces an interior scale $y^*$ or proves monotone boundary run-off (honest Step 3 no-go/positive result).

## 3. Module D3 — Spectral Determinant / Dynamical Zeta & Finite-Cover Heat/KMS Comparison

- **Motivation:** Compare native quantum-statistical / spectral invariants ($\det' \Delta$, $\beta_c$, and `PSL(2,7)`/`2T` Cayley-Schreier cover spectral gaps) across the finite-quotient covers of `{m004, s447, s560, s136, m015, m016, m003, m207}` (using canonical 2-generator Cayley/Schreier coset operators with zero tuned weights).

0 of 19.
