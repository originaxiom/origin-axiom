# Pre-Run Expectations: `A2-P974-S3-AND-CONES` (`B2124` §4.3–§5, `B2123` §2, `P-974`)

**Seat:** `agy-002` (`origin/agy-002/verify`, under `M177` / `M183`)  
**Date:** 2026-12-27  
**Baseline:** `origin/main @ ce739d025`, `origin/agy-002/verify @ eb318f409`  
**Custody:** Written and committed **before** writing or running any script, and without opening any verification script (`one_question.py`, `two_rules.py`, `what_cannot_cancel.py`, `one_sum.py`, etc.) or `verification/sealed/` on `origin/main`.  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**, Guardrails 1–11.

---

## Frozen Pre-Run Expectations

### Track A — Complete 6-Irrep Spectral Atlas of $\mathrm{PGL}_2(\mathbb{Z}) / \Gamma(2) \cong S_3 \times \mathbb{Z}_2$ (`B2124` §4.3 & §5)
1. **Group & Character Decomposition:** Reducing $\mathrm{PGL}_2(\mathbb{Z})$ modulo $2$ together with $\det \in \{\pm 1\}$ gives $G_{12} = S_3 \times \mathbb{Z}_2$, with **6 irreducible representations**:
   - Four 1D signs (`B2124` §4.3): $(\mathbf{1}, +)$, $(\mathbf{1}, -)$, $(\mathbf{sgn}, +)$, $(\mathbf{sgn}, -)$ (where $\mathbf{sgn}$ puts $-$ on adds $L, R$ and $\pm$ is the sign on odd $\det = -1$ histories).
   - Two 2D irreps (`B2124` §5): $(\mathbf{2}, +)$ and $(\mathbf{2}, -)$, arising from the 3-sign permutation representation $\chi_{\text{perm}} \in \{3, 1, 0\} = \chi_{\mathbf{1}} + \chi_{\mathbf{2}}$.
2. **Cusp-Pole / Opening Prediction (Exact Test of `B2124` §4.3 & §5):**
   - Among the **four 1D signs**, expect **only $(\mathbf{1}, +)$** to carry an $s = 1$ cusp pole ($\lambda_1(s=1) = 1$) and continuous Eisenstein spectrum (`B2124` §4.3 holds for the 4 1D signs).
   - Among the **two 2D irreps**, because $\Gamma(2)\backslash\mathbb{H}$ has **3 cusps** ($0, 1, \infty$) permuted by $S_3$ as $\mathbf{1} \oplus \mathbf{2}$, expect **$(\mathbf{2}, +)$ to ALSO carry an $s = 1$ cusp pole / Eisenstein scattering spectrum** (from the 2D difference space of the 3 cusps!), whereas $(\mathbf{2}, -)$ is purely discrete! Thus in the 3-sign family-weighted sum of `B2124` §5, the **opening is heard in BOTH $\mathbf{1}$ and $\mathbf{2}$ on the $+$ side** (with $1 + 2 = 3$ cusp channels total).
3. **Maass Cusp-Form Spectrum Across All 6 Sectors:**
   - Expect exact vector-valued Mayer–Gauss transfer operator $\mathcal{L}_{1/2+ir}^{(\rho)}$ to recover:
     - $(\mathbf{1}, +)$: even Maass (`13.7798, 17.7386, 19.4235`)
     - $(\mathbf{1}, -)$: odd Maass (`9.5337, 12.1730, 14.3585, 16.1381, 16.6443`)
     - $(\mathbf{2}, -)$: `B2124` §5's `5.4173, 7.2209, 8.2737` (and higher tones)
     - $(\mathbf{2}, +)$: `B2124` §5's `8.9229` (and higher tones)
     - $(\mathbf{sgn}, +)$ and $(\mathbf{sgn}, -)$: distinct discrete Maass cusp forms on $\Gamma_0(2)$ / $\Gamma(2)$ (new to the table; to be computed and cross-checked independently via soft-window closed-orbit sums!).

### Track B — Independent Audit of `B2123` §2 (`sm3`'s Cone-Angle $T$ Identity & Flat Limit)
1. **Exact Additivity:** Expect $w_T(x, y; z) = 2\arg\bigl(xy + (e^{iT/2} - 1)z\bigr)$ on the character-variety slice $x^2 + y^2 + z^2 - x y z = 4\sin^2(T/4)$ to satisfy exact binary splitting $w_T(x, y; z) = w_T(x, z'; y) + w_T(z', y; x)$ ($z' = xy - z$) to `< 1e-13` for all $T \in [0, 2\pi)$.
2. **Flat Limit & Table Re-Computation:** Expect as $T \to 2\pi^-$ that the normalized step probability converges smoothly to `B2123` Theorem 1(c)'s share rule $p/(p+q)$, and expect our independent computation from the symmetric triple $(x, y, z)$ with $x = y = z$ to reproduce `B2123` §2's mean tick counts (`0.77` at $T=0$, `0.84` at $T=\pi$, `1.25` at $T = 0.9 \cdot 2\pi$, `2.11` at $T = 0.99 \cdot 2\pi$) and extract the exact scaling law of mean ticks as $\delta = 2\pi - T \to 0^+$ (expected $\sim c \ln(1/\delta)$).
3. **Complex / Own-Number Limit:** Test how `sm3`'s complex unit-modulus weights $e^{\pm i\pi/3}$ on the single tick relate to Track 1A's exact destructive-cancellation phase $\theta = \pm \pi/3$.

### Track C — Structural Resolution of the `P-974` Collision (`sm3` + `builder` vs. `agy-exp`)
1. **Chiral-Pair Blindness Theorem:** Expect to verify across **all 6 irreps of $S_3 \times \mathbb{Z}_2$** and all chiral hyperbolic pairs $(w, \bar{w})$ up to length `12` that:
   - Every character $\chi_\rho$ of $S_3 \times \mathbb{Z}_2$ is real-valued and invariant under the mirror swap $J: L \leftrightarrow R$ ($\chi_\rho(J M J) = \chi_\rho(M)$) AND under word reversal ($M^T$ has the same trace and determinant mod 2 as $M$!).
   - Consequently, **none of the 4 signs in `B2124` §4.3 — nor the 2D family sector of §5 — distinguishes a chiral history $w$ from its mirror $\bar{w}$**.
   - This sharply separates the two sides of the `P-974` debate: `agy-exp` is strictly right about the moduli-space trace sum `B2124` (the $\pm$ sign on odd histories is reflection parity on $\mathcal{M}_{1,1}$, completely blind to chiral pairs), whereas `sm3` and `builder`'s $(-1)^k$ lives on a *single* fibered history and requires a genuinely chiral invariant (such as non-real characters at level $N \ge 5$ or Goldman–Turaev $\mathrm{SU}(3)$ trace brackets) to carry chirality into a sum over all histories.
