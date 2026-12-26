# Pre-Registered Expectations — Note on P-937: From the History's Own Language to That of Books (0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Topic:** `P-937` (open invitation in `M129`; not a card; strictly data-free, `0 of 19`). Main's sealed `P-937` notes (`e8a01f9e...`, `12a5ff86...`) were NOT read.
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `P-937`.

## Questions Addressed
1. Which one-sentence cost rule on the `B2085`/`B2089`/`B2091` algebra collapses the thousands of 4D book parameters (`1,693` in `B2088` §1; `2,618` in `B2088` §6) down to a handful of numbers?
2. Does the history's own algebra (`d` and the Berezin–de Rham measure $\mu$) say that cost rule — or does writing a positive-definite cost force leaving $\operatorname{Der}(\mathcal{A})$?
3. What does the minimal Hermitian superconnection / spectral action produce (exact parameter count, exact vacuum & `130 × 130` Hessian spectrum, exact Yukawa channels and tree-level ratios, and exact `3`-generation CKM/hierarchy behavior)?

## Pre-Registered Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Adjoint-Exit Theorem — why the history's derivations alone cannot state the cost):**
  - Endowing $\mathbb{C}^5$ with an $\mathrm{SU}(5)$-invariant Hermitian inner product induces the canonical Fock inner product $(\theta^a)^\dagger = \partial_a$ on $\Lambda^\bullet(\mathbb{C}^5)$ (`dim 32`), embedding $W(0|5) \subset \operatorname{End}(\Lambda^\bullet(\mathbb{C}^5)) \cong \operatorname{Cl}_{10}$ (`dim 1024`).
  - We predict the **exact intersection** of derivations with their Hermitian adjoints is:
    $$S(0|5) \cap S(0|5)^\dagger \;=\; S_1(0|5) \;=\; \mathfrak{sl}(5) \;\; (\dim 24), \qquad W(0|5) \cap W(0|5)^\dagger \;=\; W_1(0|5) \;=\; \mathfrak{gl}(5) \;\; (\dim 25).$$
  - Thus **ONLY the force (`24`)** stays inside the `B2085` derivation algebra under Hermitian conjugation; **every** scalar in $S(0|5)$ (`40bar`, `5bar`, `45`, `15bar`) has its adjoint strictly outside $\operatorname{Der}(\Lambda^\bullet(\mathbb{C}^5))$ (0th-, 2nd-, 3rd-, and 4th-order operators in $\operatorname{Cl}_{10}$).
  - **Pass / Fail for E1:** PASS if exact SVD intersection of `32 × 32` operator spaces gives `dim = 24` for $S \cap S^\dagger$ and `dim = 25` for $W \cap W^\dagger$, with `0` overlap on every $S_k$ ($k \neq 1$).

- **E2 (Derivation-only superconnection cost vs Hermitian superconnection / Spectral Action):**
  - **Road A1 (Derivation-only $\mathcal{D} = d_4 + A + \Phi$, $\Phi \in S(0|5)_{\text{odd}}$, $V_{\text{der}} = \operatorname{Tr}((\Phi^2)^\dagger \Phi^2)$):**
    - Leaves **`1`** real parameter ($g_5$; or `3` with independent norms on $S_1, S_3$), has `0` mass scale (flat cone $\{\Phi^2 = 0\}$ = `B2089`'s 5D unimodular Lie algebras / $Q$-manifolds), and its Berezin Yukawa pairing $\int d^5\theta\, \Psi_1 \wedge \Phi(\Psi_2)$ gives **zero** coupling to $\mathbf{10}\cdot\mathbf{10}\cdot\mathbf{5}$ ($u$), **zero** to $\mathbf{1}\cdot\overline{\mathbf{5}}\cdot\mathbf{5}$ ($\nu_D$), and **zero** to $\overline{\mathbf{15}}$!
  - **Road A2 / C (Hermitian Clifford superconnection / Spectral Action $\mathcal{D} = \not{\!\partial} + \not{\!A} + \gamma_5(\Phi + \Phi^\dagger)$ on $\operatorname{Cl}_{10}$, $S = \operatorname{Tr}\, f(\mathcal{D}^2/\Lambda^2) + \langle\Psi, \mathcal{D}\Psi\rangle$):**
    - Collapses `B2088` §6's **`2,618`** free numbers down to **`2`** (`f_0 \leftrightarrow g_5$ and $f_2 \Lambda^2 \leftrightarrow \mu^2$; `3` if $\theta_5$ is included; at most `4` if $\Phi = c_0 \Phi_0 + c_2 \Phi_2 + c_4 \Phi_4$ allows independent relative weights across the `3` irreps).
    - Automatically excludes `B2088` §1's even scalars (`24`, `40bar`) as 0-form scalars in $\mathcal{D}$ (by parity), generates Yang–Mills $F^2$, canonical $|D_\mu \Phi|^2$, a bounded-below Mexican-hat quartic potential $V_{\text{spec}}(\Phi) = \frac{1}{2}\operatorname{Tr}((\Phi_{\text{H}}^2 - \mu^2 I_{32})^2)$, AND activates **all** SM Yukawa channels ($u, d, e, \nu_D$ from $\Phi_0 + \Phi_0^\dagger$; Georgi–Jarlskog $\mathbf{10}\cdot\overline{\mathbf{5}}\cdot\overline{\mathbf{45}}$ from $\Phi_2^\dagger$; Type-II seesaw $\overline{\mathbf{5}}\cdot\overline{\mathbf{5}}\cdot\mathbf{15}$ from $\Phi_4^\dagger$).
  - **Pass / Fail for E2:** PASS if exact matrix evaluation confirms the exact zero/nonzero Yukawa tables for $\Phi$ alone vs $\Phi + \Phi^\dagger$, and verifies all coefficients of $V_{\text{spec}}$ and $V_{\text{der}}$.

- **E3 (Exact vacuum, `130 × 130` Hessian spectrum, and `B2093` electric-charge cross-term of $V_{\text{spec}}$):**
  - On all `130` real degrees of freedom of $S(0|5)_{\text{odd}} = \overline{\mathbf{5}} \oplus \mathbf{45} \oplus \overline{\mathbf{15}}$, $\Phi_{\text{H}}^2 = \mu^2 I_{32}$ is solved exactly ($V_{\text{spec}} = 0$ global minimum) by $\Phi_0 \in S^9(\mu) \subset \overline{\mathbf{5}}$ with $\Phi_2 = \Phi_4 = 0$ (breaking $\mathrm{SU}(5) \to \mathrm{SU}(4)$, or $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1) \to \mathrm{SU}(3)\times\mathrm{U}(1)_{\text{em}}$ once `B2093`'s `3+2` split is imposed!).
  - We will compute the **exact `130 × 130` Hessian eigenvalues** at $\Phi_0 = \mu \partial_5, \Phi_2 = \Phi_4 = 0$ (predicting `9` exact Goldstone zero modes + `1` massive radial Higgs in $\overline{\mathbf{5}}$; and we will measure directly whether all `90` modes of $\mathbf{45}$ and `30` modes of $\overline{\mathbf{15}}$ are strictly massive or include extra flat directions!).
  - On `B2093`'s `Z_3`-invariant neutral scalars ($h_5 \in \overline{\mathbf{5}}, h_{45} \in \mathbf{45}$), we predict `B2093`'s nonzero cross-commutator $[\Phi_0, \Phi_2] \propto Q_{\text{em}}$ enters $V_{\text{spec}}$ as a strictly positive $|h_5|^2 |h_{45}|^2$ portal repulsion (stabilizing $h_{45} = 0$ at the $\Phi_0$-vacuum!).
  - **Pass / Fail for E3:** PASS if exact matrix calculation verifies $V_{\text{spec}}(\mu\partial_5) = 0$, exact `9` Goldstone modes in $\overline{\mathbf{5}}$, the exact full `130`-eigenvalue Hessian spectrum, and the exact $V_{\text{spec}}(h_5, h_{45})$ formula.

- **E4 (The 3-Generation CKM & Hierarchy Obstruction):**
  - Because $\Phi \in S(0|5)_{\text{odd}}$ carries no place index on $X_1$, the induced `3`-generation Yukawas factorize as $Y_f = G \cdot y_f(\Phi)$ (for any metric $G_{\alpha\beta}$ on the `3` harmonic place modes $\mathbb{C}^3$), forcing $[Y_u Y_u^\dagger, Y_d Y_d^\dagger] = 0 \implies V_{\text{CKM}} = I_3$ (**`0` of `4` CKM parameters**, Jarlskog invariant $J = 0$) and identical inter-generational mass ratios across $u, d, e, \nu_D$!
  - Adding the `3` place-mode scalars of `B2088` §6 (`3×(1,10,5bar)`) cannot repair this via the algebra's bracket (`[I_stand, I_stand] = 0`) nor via the flat `(LP)^3` antisymmetric wedge $\varepsilon_{\alpha\beta\gamma}$ (which kills symmetric `10·10·5`).
  - **Pass / Fail for E4:** PASS if exact `3`-generation matrix diagonalization confirms $V_{\text{CKM}} = I_3$, $J = 0$ for arbitrary positive-definite $G$, and identical singular-value ratios across $u, d, e$.

- **E5 (Strict scope — `0 of 19`):** Strictly data-free, zero empirical numbers, zero inspection of sealed `P-937` notes.
