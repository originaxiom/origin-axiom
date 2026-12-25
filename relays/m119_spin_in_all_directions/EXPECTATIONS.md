# Pre-Registered Expectations — Card M119: Matter With Its Spin in All Directions (Blind, P-924, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M119` (blind, `P-924`, strictly data-free, `0 of 19`; main's sealed answer `1da287bb...` and `agy-002`'s page NOT inspected)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M119`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — What can carry $S_{D+3} \otimes S_3$ over the closing, what is free to choose there, and what each choice changes):**
  - Under $\mathrm{Spin}(1, D-1) \times \mathrm{Spin}(3)$ ($D$ even), the $(D+3)$-dimensional Dirac spinor splits as $S_{D+3} \cong S_D \otimes S_3^{(1)}$, so the field lives in $S_D \otimes (S_3^{(1)} \otimes S_3^{(2)}) \otimes \Lambda^{\text{even}}(\mathbb{C}^5)$.
  - **What carries it over the closing:** Because the two 3D spinors tensor to $S_3^{(1)} \otimes S_3^{(2)} \cong \mathbf{1} \oplus \mathbf{3}$ (integer spin!), **all $\pm I_2$ spin-structure / bounding-disk signs cancel identically** (`(-I_2) ⊗ (-I_2) = +I_4` on both $[A, B]$ and $T^{2n} = 1$, and even on $h$'s cone circles!). Hence the **$\mathrm{O}(3)$ frame bundle of $X_n$ itself** carries the field with **no spin structure, no $\mathrm{Pin}$ structure, and no auxiliary non-abelian bundle needed**.
  - **Uniqueness of the lift on $\not{D}_{D+3}$:** No $\mathrm{Spin}(1, D-1) \times \mathrm{Spin}(3)$-equivariant linear operator on $S_{D+3} \otimes S_3$ can commute with $\not{D}_{D+3}$ (because $\widetilde{u}_T \otimes \widetilde{u}_T$ flips the sign of $\not{D}_3^{\text{tw}}$, including the $*_3 d$ term inside $\mathbf{3} \to \mathbf{3}$). The **unique** lift preserving $\not{D}_{D+3} \Psi = 0$ anti-commutes with $\not{D}_{D+3}$ and takes the form:
    $$U_{\text{tot}}(T) \;=\; \lambda\,\big(\Gamma_*^{(D)} \otimes \widetilde{u}_T \otimes \widetilde{u}_T\big), \qquad \lambda^{2n} = +1.$$
  - **What is free to choose & what each choice changes:**
    - On the closing $T^{2n} = 1$, the **only** free choice (with trivial bundle on the five) is the **$2n$-th root of unity $\lambda \in \mu_{2n}$** (`2` choices $\lambda = \pm 1$ with no axis $n = 1$; `2n` choices $\lambda = e^{i\pi k/n}$ with an axis of order $n \ge 2$; equivalently relative $\mathrm{Pin}$ sign at $n = 1$ plus an axis phase at $n \ge 2$).
    - **$\lambda = +1$** keeps the **Left** hand in $D$ dimensions (`1` L, `0` R); **$\lambda = -1$** keeps the **Right** hand (`0` L, `1` R); and for $n \ge 2$, all **$2n - 2$ non-real choices $\lambda \neq \pm 1$** kill **both** hands (`0` L, `0` R — empty matter!).
  - **Pass / Fail for E1:** PASS if explicit Clifford-algebra matrix computations in $D = 2, 4, 6$ verify uniqueness of $U_{\text{tot}}(T)$ up to $\lambda \in \mu_{2n}$, exact cancellation of $(-I_2) \otimes (-I_2) = +I_4$, and the exact `(+1 -> L, -1 -> R, other -> 0)` effect. FAIL otherwise.

- **E2 (Question 2 — What stands, and of which hand in the $D$ dimensions):**
  - On $\widetilde{X}_n$, $(\not{D}_3^{\text{tw}})^2 = \Delta_0 \oplus \Delta_2$ (exact Hodge–de Rham Laplacian on $\Omega^0 \oplus \Omega^2$), whose unique zero mode on any closed odd history ($b_0 = 1, b_1 = b_2 = 0, b_3 = 1$) is the parallel $\mathrm{SU}(2)$-singlet $I_2 \in \operatorname{End}(S_3)$, on which $\widetilde{u}_T \otimes \widetilde{u}_T$ acts as **$+1$**.
  - Therefore $U_{\text{tot}}(T)$ acts as $+\lambda$ on $S_D^+ \otimes I_2$ and $-\lambda$ on $S_D^- \otimes I_2$:
    - For **$\lambda = +1$:** **exact `1` Left-handed Weyl spinor** $S_D^+ \otimes \Lambda^{\text{even}}(\mathbb{C}^5)$ (`0` Right-handed) stands in $D$ dimensions.
    - For **$\lambda = -1$:** **exact `1` Right-handed Weyl spinor** $S_D^- \otimes \Lambda^{\text{even}}(\mathbb{C}^5)$ (`0` Left-handed) stands in $D$ dimensions.
    - For **$\lambda \neq \pm 1$ ($n \ge 2$):** **nothing stands** (`0` Left, `0` Right).
  - **Pass / Fail for E2:** PASS if exact spectral / cochain verification confirms `(1 L, 0 R)` at $\lambda = +1$, `(0 L, 1 R)` at $\lambda = -1$, and `(0 L, 0 R)` for all $\lambda \neq \pm 1$ across $D = 2, 4, 6$ and $n = 1, 2, 3, 4$.

- **E3 (Question 3 — What is left to put in about the hand, and whether the matter can have a mass of its own in all $D + 3$ dimensions):**
  - **What is left to put in about the hand:**
    - Form parity being locked to $D$-dimensional chirality $\Gamma_*^{(D)}$ is **no longer put in** — it is **forced** by $U_{\text{tot}}(T) = \lambda (\Gamma_*^{(D)} \otimes \widetilde{u}_T \otimes \widetilde{u}_T)$!
    - At **$n = 1$ (no axis):** ONLY the conventional overall Left-vs-Right label $\lambda \in \{+1, -1\}$ remains (zero structural choices about having a single net hand!).
    - At **$n \ge 2$ (axis of order $n$):** One must still choose $\lambda \in \{+1, -1\}$ (trivial holonomy $\lambda^2 = +1$ around the axis) out of the $2n$ roots of unity so matter is not extinguished, plus the conventional $\pm 1$ label.
    - *(Note honestly: the new structural input is adding the history's own spin $S_3$ alongside the $(D+3)$-dimensional spin $S_{D+3}$!)*
  - **Can the matter have a mass of its own in all $D + 3$ dimensions?**
    - **NO — strictly forbidden ($m = 0$)!** Because $U_{\text{tot}}(T)$ anti-commutes with $\Gamma^0$ and $\not{D}_{D+3}$, the kinetic term $\bar\Psi i \not{D}_{D+3} \Psi$ is $T$-even while the unique $\mathrm{Spin}(1, D+2) \times \mathrm{Spin}(3)$-invariant Dirac mass term $m \bar\Psi \Psi$ is **$T$-odd** ($\bar\Psi \Psi \mapsto -\bar\Psi \Psi$), forcing $m = 0$ identically in every even $D$! (We will also check Majorana mass bilinears on the $\mathrm{SU}(5)$-singlet $\mathbf{1} = \nu^c$ across $D \equiv 0, 2, 4, 6 \pmod 8$!)
  - **Pass / Fail for E3:** PASS if explicit Clifford checks verify $\bar\Psi i \not{D}_{D+3} \Psi \mapsto +\bar\Psi i \not{D}_{D+3} \Psi$ and $\bar\Psi \Psi \mapsto -\bar\Psi \Psi$ for all even $D = 2, 4, 6, 8$.

- **E4 (Question 4 — Is it the matter of `B2071`, or another?):**
  - **IT IS LITERALLY THE EXACT MATTER OF `B2071` (the forms $\Omega^\bullet(X_n)$ with $d + d^*$)!**
  - Specifically, under the Dirac–Kähler isomorphism $S_3^{(1)} \otimes S_3^{(2)} \cong \Omega^{\text{even}}(X_n)$ (as $\mathrm{O}(3)$ representations: $I_2 \leftrightarrow \Omega^0 = V_0^+$, $\sigma^a \leftrightarrow \Omega^2 = V_1^+$ because $\widetilde{R}_T = \det(R_T) R_T$!), combining with $\Gamma_*^{(D)}$ (`+1` on $S_D^+$, `-1` on $S_D^-$) yields at $\lambda = +1$:
    $$S_D^+ \otimes \Omega^{\text{even}}(X_n) \;\oplus\; S_D^- \otimes \Omega^{\text{odd}}(X_n)$$
    with internal operator $\not{D}_3^{\text{tw}} \equiv d + d^*$ (exact Betti-number match `(b_0 + b_2)` Left and `(b_1 + b_3)` Right on ANY non-orientable 3-orbifold, plus exact Kaluza–Klein tower match!), at $\lambda = -1$ the opposite-hand forms (twisted by $\det TX_n$), and at $\lambda \neq \pm 1$ the $\lambda$-twisted forms $\Omega^\bullet(X_n; L_\lambda)$.
  - **Pass / Fail for E4:** PASS if explicit matrix construction of the isomorphism $S_D \otimes S_3 \otimes S_3 \xrightarrow{\sim} (S_D^+ \otimes \Omega^{\text{even}}) \oplus (S_D^- \otimes \Omega^{\text{odd}})$ intertwines BOTH $\not{D}_{D+3}$ with $\not{D}_D + (d + d^*)$ AND $U_{\text{tot}}(T)$ with the $\mathrm{O}(3)$ pullback $T^*$ on forms to `< 1e-13`!

- **E5 (Strict scope — `0 of 19`):** Blind, strictly data-free, no empirical numbers touched.
