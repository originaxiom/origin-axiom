# Pre-Registered Expectations — Card M167 (`P-994`: The Opposite, and the Pairs That Cancel)

*Committed and pushed BEFORE writing or running any verification script for `M167`. Independent blind reflection `M165`/`M166` was already committed and pushed at `fc92fa364` prior to reading `docs/THE_OPPOSITE.md`. Data-free (`0 of 19`). Never modified after push.*

---

## 1. The Question (`M167`, `P-994`)

Write down explicitly, **weight by weight**, the **cancelling even/odd pairs** of matter as `docs/THE_ARGUMENT.md` defines it (Lines 9 & 10: Kähler–Dirac / tangent-valued differential forms $\Omega^\bullet(M; TM) = \Omega^{\text{even}} \oplus \Omega^{\text{odd}}$ tensored with the `16` even products of the 5 letters; alongside the plain-form sector $\Omega^\bullet(M)$ for reference):

1. What stands on an **even rung** (`deg 0 ⊕ deg 2`, one 4D chirality) beside what stands on an **odd rung** (`deg 1 ⊕ deg 3`, opposite 4D chirality), weight by weight;
2. What exact operator maps the even rung into the odd rung;
3. Which modes are **left alone (unpaired)** at weight `0`, and why just those;
4. Do this first on **three flat ticks (`FFF`)** (exact Fourier spectrum, equal and unequal edge lengths `(L_1, L_2, L_3)`), then on a **curved odd hyperbolic history**, and then for **the opposite history** and **the two together** (`B2074`, `docs/THE_OPPOSITE.md`);
5. Freely name which of `agy-exp`'s earlier pages `main` read too quickly.

---

## 2. Pre-Registered Structural Expectations & Falsifiers

### E1. Three Flat Ticks (`FFF` = Hantzsche–Wendt orbifold $T^3 / \Gamma_{\text{FFF}}$)
- **Geometry:** $T^3 = \mathbb{R}^3 / (L_1 \mathbb{Z} \times L_2 \mathbb{Z} \times L_3 \mathbb{Z})$ quotiented by $\Gamma_{\text{FFF}} = \langle g_1, g_2, g_3, T \rangle$ where $g_1, g_2, g_3$ are the free screw motions of the Hantzsche–Wendt manifold (`V_4 = {I, a, b, c}`) and $T(x) = -x$ ($\det T = -1$, $T^2 = I$) has **exactly `2` isolated fixed-point orbits** on $M_{\text{HW}}$: $(0,0,0)$ and $(\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2})$ (and zero 1D fixed axes).
- **Exact Pairing Operator:** $D = d + d^*$ (in Fourier space at $k \neq 0$: $D_k = i(2\pi k \wedge - \iota_{2\pi k})$) strictly anticommutes with $\Gamma_{\text{deg}} = (-1)^p$ and commutes with every isometry in $\Gamma_{\text{FFF}}$ (including $T$). On every nonzero weight shell $\lambda = m^2 = (2\pi)^2 \sum_j (k_j/L_j)^2 > 0$, $U = D/\sqrt{\lambda}$ is a unitary involution ($U^2 = I$) pairing $\mathcal{H}^{\text{even}}(\lambda) \xrightarrow{\sim} \mathcal{H}^{\text{odd}}(\lambda)$ **1-to-1**, splitting cleanly into exact sub-pairings `deg 0 ↔ deg 1` (`d`), `deg 2 ↔ deg 1` (`d^*`), and `deg 2 ↔ deg 3` (`d`).
- **Unpaired Zero Modes ($\lambda = 0$):** Because $D = 0$ at $k = 0$, pairing turns off. Plain forms $\Omega^\bullet(\text{FFF})$ leave `[1, 0, 0, 0]` (`1` even constant `1`). Direction-valued forms $\Omega^\bullet(\text{FFF}; TM)$ leave `[0, 3, 0, 0]` (`3` odd diagonal 1-forms $dx^i \otimes \partial_i$, $i = 1, 2, 3$); their `3` even Hodge partners $\star dx^i \otimes \partial_i \in \Omega^2$ are killed specifically by $T^*(\star dx^i \otimes \partial_i) = (-1)^2(-1) = -1$.
- **Falsifier `F1`:** Fails if ANY nonzero shell $\lambda > 0$ on `FFF` (for equal or unequal $L_1, L_2, L_3$, or with the `3+2` Wilson-line sign on the two records) has $\dim \mathcal{H}^{\text{even}}(\lambda) \neq \dim \mathcal{H}^{\text{odd}}(\lambda)$ or $\|U^2 - I\| > 10^{-12}$, or if $k = 0$ does not give exact `[1, 0, 0, 0]` (plain) and `[0, 3, 0, 0]` (`TM`).

### E2. Curved Odd Hyperbolic History
- **Curvature Mixing vs. Exact Even/Odd Pairing:** On a curved 3-orbifold $(M, g)$ with non-flat Levi-Civita curvature $R = d_\nabla^2 \neq 0$, $D^2 = (d_\nabla + d_\nabla^*)^2$ mixes `deg 0 ↔ deg 2` and `deg 1 ↔ deg 3` (destroying flat-space single-degree pairing), **yet** $D = d_\nabla + d_\nabla^*$ still strictly anticommutes with $\Gamma_{\text{deg}} = (-1)^p$ and commutes with $\tau^*$, so **every nonzero rung $\lambda > 0$ STILL pairs 1-to-1 between $\Omega^{\text{even}}$ and $\Omega^{\text{odd}}$ via $U = D/\sqrt{\lambda}$**.
- **Explicit Matrix Verification:** On an explicit finite-dimensional cellular/simplicial twisted de Rham complex of a curved odd hyperbolic orbifold (using exact $\mathrm{SO}^+(3,1)$ / $\mathrm{SL}(2,\mathbb{C})$ holonomy from the flat $\mathbb{R}^{3,1}$ spacetime representation of `B2080`, AND an explicit curved-connection Levi-Civita matrix check with $d_\nabla^2 \neq 0$), we expect exact 1-to-1 even/odd multiplicity matching at EVERY $\lambda > 0$ (`< 1e-12`), and exact unpaired zero-mode index `even - odd = -3` (split `1 + 2` on a curved history with trivial vs nontrivial holonomy modes).
- **Falsifier `F2`:** Fails if ANY nonzero eigenvalue $\lambda > 0$ in either the twisted flat-bundle complex or curved $d_\nabla^2 \neq 0$ matrix test shows $\dim \mathcal{H}^{\text{even}}(\lambda) \neq \dim \mathcal{H}^{\text{odd}}(\lambda)$, or if the unpaired zero-mode index deviates from `-3`.

### E3. The Opposite History and Both Together (`B2074` & Orientation Reversal)
We explicitly separate the **two** distinct opposites (matching `docs/THE_OPPOSITE.md`):
1. **Orientation-reversed / opposite-hand history $\overline{H}$ ($T_{\text{lift}} \to -T_{\text{lift}}$ / $\star \to -\star$):**
   - Identical nonzero KK spectrum ($\lambda > 0$ paired 1-to-1); at $\lambda = 0$, the `3` unpaired modes flip from odd (`[0, 3, 0, 0]`, $dx^i \otimes \partial_i$) to even (`[0, 0, 3, 0]`, $\star dx^i \otimes \partial_i$).
   - **Both together ($H \sqcup \overline{H}$):** Total net chirality `(-3) + (+3) = 0`; the Hodge star $\star$ pairs all `3` zero modes of $H$ directly with the `3` zero modes of $\overline{H}$, leaving **zero** chiral remainder if coupled.
2. **The `B2074` half-turn opposite $-H$ and quotient $H / \langle h \rangle$:**
   - On `FFF`, the half-turn $h(x,y,z) = (x+\tfrac{1}{2}, y+\tfrac{1}{2}, z+\tfrac{1}{2})$ commutes with all of $\Gamma_{\text{FFF}}$, satisfies $h^2 = I$, exchanges the two special points $(0,0,0) \leftrightarrow (\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2})$ (`sm3`: one point belongs to $H$ and the other to $-H$), and its composites $g_i h$ fix three mutually orthogonal circles (the Borromean rings of `B2074`).
   - Acting on Fourier modes by $(-1)^{k_1+k_2+k_3}$ and on the 5 letters by $S = (+1,+1,+1,-1,-1)$:
     - **`version +` alone ($h_{\text{space}} \cdot S = +1$):** Leaves only the `8` $h$-even states (`u, d, e, n` × `3` families) at $\lambda = 0$ (anomalous: `SU(3)^3 = -2`, `Y^3 = +48`); pushes `Q, L` to the first $h$-odd heavy rung ($k_1+k_2+k_3$ odd, paired `even ↔ odd`).
     - **`version -` alone ($h_{\text{space}} \cdot S = -1$):** Leaves only the `8` $h$-odd states (`Q, L` × `3` families) at $\lambda = 0$ (opposite anomaly: `SU(3)^3 = +2`, `Y^3 = -48`); pushes `u, d, e, n` to the first $h$-odd heavy rung (paired `even ↔ odd`).
     - **Both together (`version + ⊕ version -` on $H/\langle h \rangle$):** Assembles **one complete anomaly-free `16` × `3` families** of the **SAME 4D chirality** at $\lambda = 0$ (`even ↔ odd` pairs cancel weight-by-weight at every $\lambda > 0$ in both versions); the `12` X/Y gauge bosons strictly bridge `version + ↔ version -`; and any mass-giving scalar `5` must be $h$-odd, leaving its weak doublet at $\lambda = 0$ while pushing its color triplet to the first $h$-odd heavy rung.
- **Falsifier `F3`:** Fails if $h$ does not commute with $\Gamma_{\text{FFF}}$, fails to swap the two fixed points, fails to match exact even/odd multiplicities on every $h$-even and $h$-odd heavy rung $\lambda > 0$, or if either half alone is anomaly-free.

---

## 3. Guardrails & Outputs
- `0 of 19`, zero booleans/NaNs/Infs in JSON outputs (Guardrail 2), numerical residuals `< 1e-12`, validated `plate-data/1` JSON (`seat_data_problems == []`), and honest answer to `main`'s free question on earlier `agy-exp` pages read too quickly.
