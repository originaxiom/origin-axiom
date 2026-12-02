# Card AX-L2 — Pre-Registered Proof Steps & Expectations Before Computation (2026-12-02)

Seat: `agy-exp` (`fam3-v1-high-02`), answering `main` `M73` (`card AX-L2`, data-free, expectations committed first, no claim card, `0 of 19`).
Written and committed **before** running any new `mod 243` or `mod 729` verification script.

---

## 1. Unconditional Algebraic Reduction Written Before the Run

Let $\mathcal{O}$ be any orbit of $G = \langle C, \sigma \rangle$ on $(\mathbb{Z}/3^k\mathbb{Z})^3$ ($k \ge 3$) whose stabilizer
$S = \mathrm{Stab}_G(p_0)$ contains $C$ (so $p_0 = (x_0, x_0, x_0)$ is $C$-fixed), with $\rho$ ($C \mapsto \zeta_3, \sigma \mapsto -1$)
factoring through $G$ and $\psi = \rho|_S$ of order `3`. Let $K_\psi = \ker(\psi) \triangleleft S$, so $[S : K_\psi] = 3$ and $S = K_\psi \rtimes \langle C \rangle$.

### Theorem A (Exact Burnside–Mackey Sum-of-Squares Identity — Unconditional)
Let $\Pi = \mathrm{Ind}_S^G(1_S)$ be the permutation character $\Pi(g) = |\mathrm{Fix}_{\mathcal{O}}(g)|$. Because $\psi = \rho|_S$ is the
restriction of a global 1-dimensional character $\rho: G \to \mu_6$, the push-pull identity gives $\mathrm{Ind}_S^G(\psi) = \rho \otimes \Pi$, so
$\Delta := \mathrm{Ind}_S^G(1_S - \psi) = (1 - \rho)\Pi$. By Frobenius reciprocity, character orthogonality, and Burnside's lemma on $S$ and $K_\psi$:

$$\sum_{\chi \in \mathrm{Irr}(G)} \big(m(\chi) - m'(\chi)\big)^2
  = \langle \Delta, \Delta \rangle_G
  = \langle 1_S - \psi,\, \Delta|_S \rangle_S
  = \frac{1}{|S|} \sum_{s \in S} |1 - \psi(s)|^2 \, |\mathrm{Fix}_{\mathcal{O}}(s)|
  = \frac{3}{|S|} \sum_{s \in S \setminus K_\psi} |\mathrm{Fix}_{\mathcal{O}}(s)|.$$

Since $\sum_{s \in S} |\mathrm{Fix}_{\mathcal{O}}(s)| = |S| \cdot |\mathcal{O}/S|$ and $\sum_{s \in K_\psi} |\mathrm{Fix}_{\mathcal{O}}(s)| = |K_\psi| \cdot |\mathcal{O}/K_\psi|$ with $|S| = 3|K_\psi|$, subtracting $\frac{1}{|S|}\sum_{s \in K_\psi}$ yields:

$$\sum_{\chi \in \mathrm{Irr}(G)} \big(m(\chi) - m'(\chi)\big)^2
  = 3\Big(|\mathcal{O}/S| - \tfrac{1}{3}|\mathcal{O}/K_\psi|\Big)
  = 2 \times \big|\mathrm{Fix}_{S / K_\psi}\!\big(\mathcal{O} / K_\psi\big)\big|,$$

because $S / K_\psi = \langle \overline{C} \rangle \cong C_3$ has prime order `3`, so each $C$-fixed $K_\psi$-orbit contributes $3(1 - 1/3) = 2$ and each free $C$-3-cycle of $K_\psi$-orbits contributes $3(1 - 3/3) = 0$.

### Theorem B (Base-Level Inflation & Exact Necessary-and-Sufficient Condition)
1. **Refinement of `B2010` on rescaled orbits:** Let $m = v_3(x_0)$ for $p_0 = (x_0, x_0, x_0)$. When $m \ge 2$ and $k \ge 2m + 1$
   (first occurring at $k = 5$, `mod 243`, on $p_0 = (9, 9, 9)$ where $m = 2$), reduction to **literal `mod 27`** maps $\mathcal{O}$ onto the
   `8`-point cube $\{(\pm 9, \pm 9, \pm 9)\} \pmod{27}$ with group $S_4$ of order `24`, where $\rho$ does **not** factor! Instead, writing
   $x_i = 3^m u_i$, $\sigma(3^m u_1, 3^m u_2, 3^m u_3) = 3^m(u_2, u_1, 3^m u_1 u_2 - u_3 \bmod 3^{k-m})$ shows that the intrinsic `72`-point
   base level is **$\bmod\, 3^{2m+1}$** (`= mod 27` when $m = 1$, `= mod 243` when $m = 2$).
2. **Inflation of `B2009`'s six:** Whenever $\mathcal{O}$ reduces at $\bmod\, 3^{2m+1}$ to one of the two `72`-point base `(a)` orbits
   (`isomorphic to (3,3,3) or (3,3,12) mod 27`, with $|G_{\text{base}}| = 216$, $|S_{\text{base}}| = 3$, and quotient $C_3 \times S_3$ of order `18`),
   the uniqueness of $\rho$ on the generators $(C, \sigma)$ forces $\rho = \rho_{\text{base}} \circ \pi$, so $N = \ker(G \to G_{\text{base}}) \le \ker(\rho)$
   and $K_\psi = S \cap N$. Every $\chi_0 \in \mathrm{Irr}(G_{\text{base}})$ inflates to $\tilde{\chi} = \chi_0 \circ \pi \in \mathrm{Irr}(G)$ with
   $m_G(\tilde{\chi}) = m_{\text{base}}(\chi_0)$, $m'_G(\tilde{\chi}) = m'_{\text{base}}(\chi_0)$, and unchanged $\dim_0$. Thus `B2009`'s six characters
   from $C_3 \times S_3$ always appear in $\mathrm{Irr}(G)$ and already contribute $1^2 + 1^2 + (-1)^2 + (-1)^2 + 1^2 + (-1)^2 = 6$ to $\langle \Delta, \Delta \rangle_G$.
3. **Exact gap isolated:** Combining Theorems A and B, **the irreducibles of $G$ with $m \neq m'$ are `B2009`'s six IF AND ONLY IF**

   $$\big|\mathrm{Fix}_{S / K_\psi}\!\big(\mathcal{O} / K_\psi\big)\big| = 3
     \quad\Longleftrightarrow\quad
     \frac{1}{|S|} \sum_{s \in S \setminus K_\psi} |\mathrm{Fix}_{\mathcal{O}}(s)| = 2.$$

   Note that our `AX-L1` $K_\psi$-projector alone only forces exceptions to satisfy $V_\chi^{K_\psi} \neq 0$ (which at `mod 81`, where $K_\psi = \{1\}$,
   still leaves `85` irreps); it does **not** by itself eliminate non-inflated irreps with $V_\chi^{K_\psi} \neq 0$ (`nor prove |\mathrm{Fix}_{S/K_\psi}(\mathcal{O}/K_\psi)| = 3`
   when $|K_\psi| > 1$).

---

## 2. Pre-Registered Predictions (`L1`–`L4`) to Test Against `mod 243` and `mod 729`

- **`L1` (Literal `mod 27` step in `B2010` fails on rescaled `(a)` orbits at `mod 243`, cured by $\bmod\, 3^{2m+1}$):**
  At `mod 243`, `(9, 9, 9)` (`and its 9-scaled partner`) has $C \in S$, $\rho$ factoring, and $|\psi(S)| = 3$, and has `B2009`'s six exceptions,
  **yet** its reduction `mod 27` has `8` points and $|G_{27}| = 24$ ($S_4$), so `B2010`'s literal `"reduction to mod 27"` does **not** carry the six there;
  replacing `mod 27` by the valuation-indexed base $\bmod\, 3^{2m+1}$ ($m = v_3(p_0) \ge 1$) holds across **all `24` `(a)` orbits at `mod 243`**
  (`0` `(a)` orbits have $v_3(p_0) = 0$).

- **`L2` (All `6` remaining smaller `(a)` orbits at `mod 243` also have `B2009`'s six):**
  Together with `AX-L1`'s `18` `5,832`-point orbits, the `6` smaller orbits at `mod 243` with $C \in S$, $\rho$ factoring, and $|\psi(S)| = 3$
  (`sizes 72 and 648`) all satisfy $|\mathrm{Fix}_{S/K_\psi}(\mathcal{O}/K_\psi)| = 3$ and GAP `CharacterTable` exceptions equal to `B2009`'s six (`24 / 24` total at `mod 243`).

- **`L3` (Elementwise conjugacy and fixed-point test on $S \setminus K_\psi$ across all `18` `5,832`-pt `mod 243` orbits):**
  On each of the `18` `5,832`-point `(a)` orbits at `mod 243` (`|S| = 9`, $|S \setminus K_\psi| = 6$), we will test whether **every** $s \in S \setminus K_\psi$
  fixes exactly `3` points of $\mathcal{O}_{243}$ (and whether $s$ is conjugate in $G_{243}$ to $C$ or $C^2$). We predict $|\mathrm{Fix}_{\mathcal{O}_{243}}(s)| = 3$
  for all `6` elements of $S \setminus K_\psi$ on all `18` orbits.

- **`L4` (Smallest level where $|S| > 9$ and non-abelian layer could break $|\mathrm{Fix}_{S/K_\psi}(\mathcal{O}/K_\psi)| = 3$: `mod 729`):**
  On `(3, 3, 3) mod 729` (`k = 6`, $|\mathcal{O}_{729}| = 52,488$, $|G_{729}| = 114,791,256$, $|S_{729}| = 2,187$, $|K_\psi| = 729$),
  Theorem A + B lets us test whether `B2009`'s six are the **only** exceptions across all `~17,500` modes **exactly** (without building a $10^8$-element
  character table) by computing $|\mathrm{Fix}_{S_{729}/K_\psi}(\mathcal{O}_{729}/K_\psi)|$ in GAP/SymPy permutation groups! We predict
  $|\mathrm{Fix}_{S_{729}/K_\psi}(\mathcal{O}_{729}/K_\psi)| = 3$ (`deriving exact all-mode (a) halving on omega's orbit at mod 729`), while isolating
  **$|\mathrm{Fix}_{S_k/K_\psi}(\mathcal{O}_k/K_\psi)| = 3$ for all $k \ge 5$** as the exact remaining proposition needed to close every $3^k$ without computation.
