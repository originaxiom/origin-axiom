# Pre-Registered Expectations — Card M116: Which Closed Histories Can Still Change Their Shape? (Blind, P-922, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M116` (blind, `P-922`, data-free, `0 of 19`; main's sealed answer `4e6b3c71...` NOT inspected)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M116`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — Exhaustive list of non-hyperbolic closed odd histories at $T^2 = 1$ up to $N = 9$ adds, and beyond):**
  - Every `1`-run history $L^m P$ ($m \ge 1$) is non-hyperbolic:
    - `LP` ($m = 1$, $N = 1$): $\widetilde{X}_1 = S^3$ (**spherical $S^3$**, in one piece), $X_1 = \Sigma\mathbb{R}P^2$.
    - `L^2 P` ($m = 2$, $N = 2$): $\widetilde{X}_1 = \mathbb{R}P^3 \# \mathbb{R}P^3$ (**reducible**, splits along $S^2$ into two $\mathbb{R}P^3$'s, AND is the unique reducible 3-manifold also admitting a Thurston geometry, **$S^2 \times \mathbb{R}$**; $X_1 = \mathbb{R}P^3 \# \Sigma\mathbb{R}P^2$).
    - `L^m P` ($m \ge 3$, $N = 3, \dots, 9$): $\widetilde{X}_1 = L(m, 1) \# \overline{L(m, 1)}$, $X_1 = L(m, 1) \# \Sigma\mathbb{R}P^2$ (**reducible**, splits along a 2-sphere into two lens spaces; no single Thurston geometry).
  - Every `3`-run history in the family $L^m P L P L P$ ($m \ge 1$, $N = m + 2 = 3, 4, \dots, 9$) is **in one piece (irreducible)** and non-hyperbolic:
    - `(LP)^3` ($m = 1$, $N = 3$): **Hantzsche–Wendt flat 3-manifold** ($\operatorname{Seifert}(\mathbb{R}P^2; (2,1),(2,-1))$, $e = 0$, **flat $\mathbb{E}^3$**).
    - `L^m P L P L P` ($m \ge 2$, $N = m + 2 \ge 4$): **$\operatorname{Seifert}(\mathbb{R}P^2; (m+1, 1), (m+1, -1))$, $e = 0$**, Thurston geometry **$\mathbb{H}^2 \times \mathbb{R}$**.
  - We will scan ALL closed odd histories up to $N = 9$ adds (and further if cheap, e.g. $N = 10$ or $11$) in SnapPy (`b++H^2` filled at $(0, 1)$) to catch **any** additional non-hyperbolic histories (such as toroidal / JSJ-decomposable spaces, e.g. checking `(L^2 P)^3` at $N = 6$, `(2, 2, 1)` at $N = 5$, etc., or other Seifert / Nil / Sol / $\widetilde{\mathrm{SL}}_2(\mathbb{R})$ spaces).
  - **Pass / Fail for E1:** PASS if all $L^m P$ ($m \ge 1$) and $L^m P L P L P$ ($m \ge 1$) are verified with these exact geometries/pieces and every single non-hyperbolic closed odd history up to $N \ge 9$ adds is rigorously classified. FAIL if any stated geometry is wrong.

- **E2 (Question 2 — Free lengths with $T$ kept, size counted in, on each in-one-piece geometric non-hyperbolic space):**
  - **`LP` (spherical $S^3$):** **`1`** free length (overall radius $R$ of round $S^3$; rigid shape).
  - **`(LP)^3` (Hantzsche–Wendt flat $\mathbb{E}^3$):** **`3`** free lengths (the three orthogonal rectangular/screw-axis lengths $L_x, L_y, L_z$; size + `2` shape ratios; $T = -I_3$ preserves all three).
  - **`L^m P L P L P` ($m \ge 2$, $\mathbb{H}^2 \times \mathbb{R}$ over $\mathbb{R}P^2(m+1, m+1)$):** **`3`** free lengths: (1) overall hyperbolic base scale $R_{\text{base}}$, (2) regular fiber length $L_{\text{fib}}$, and (3) the single Teichmüller shape length $d = \operatorname{dist}(z_1, z_2)$ of $\mathbb{R}P^2(m+1, m+1)$ ($\dim \mathcal{T}(\mathbb{R}P^2(p, p)) = 3(1) - 6 + 2(2) = 1$, $H^1(\mathbb{R}P^2(p, p); \mathbb{R}_w) = 0$; $T$ swaps $z_1 \leftrightarrow z_2$ and flips the fiber, preserving all `3`).
  - *(For `L^2 P` = $\mathbb{R}P^3 \# \mathbb{R}P^3$ in $S^2 \times \mathbb{R}$: reducible, not in one piece, though as an $S^2 \times \mathbb{R}$ structure it has `2` lengths: sphere radius $R_{S^2}$ and $\mathbb{R}$-circle length $L_{\mathbb{R}}$.)*
  - *(Any additional in-one-piece geometric histories discovered up to $N \ge 9$ will have their exact $T$-invariant moduli computed directly.)*
  - **Pass / Fail for E2:** PASS if explicit $T$-equivariant metric/isometry calculations confirm these exact counts (`1`, `3`, `3` on `LP`, `(LP)^3`, `L^m P L P L P`) and any additional families.

- **E3 (Question 3 — Infinite family & all-$m$ proof):**
  - **YES — two infinite families**, proved for ALL $m \ge 1$ directly from $\pi_1(\widetilde{X}_1) = \langle A, B \mid H^2(A) = A, H^2(B) = B \rangle$:
    1. **Reducible infinite family:** $L^m P$ ($m \ge 2$), $\widetilde{X}_1 = L(m, 1) \# \overline{L(m, 1)}$ ($\pi_1 = \mathbb{Z}_m * \mathbb{Z}_m$), $X_1 = L(m, 1) \# \Sigma\mathbb{R}P^2$.
    2. **In-one-piece geometric infinite family:** $L^m P L P L P$ ($m \ge 1$), proved for ALL $m \ge 1$ via $X = H(A) = A^{-1} Y^2$ and $H^2(A) = X^{-1} B^2 = A \implies X = B^2 A^{-1} \implies B^{-1} A^{m+1} B = A^{-(m+1)}$ and $(B^2 A^{-1})^{m+1} = A^{-(m+1)}$, identifying $\widetilde{X}_1(L^m P L P L P) \cong \operatorname{Seifert}(\mathbb{R}P^2; (m+1, 1), (m+1, -1))$ with $e = 0$ (flat $\mathbb{E}^3$ at $m = 1$, and **$\mathbb{H}^2 \times \mathbb{R}$ for every $m \ge 2$**).
  - Plus check in code whether any further infinite families appear in the $N \ge 9$ scan.
  - **Pass / Fail for E3:** PASS if the all-$m$ algebraic proof holds identically and matches SnapPy covers across all $m$ scanned.

- **E4 (Question 4 — What the half-turn $h$ does to these lengths):**
  - We predict that on **`LP` ($S^3$)**, **`(LP)^3` (flat $\mathbb{E}^3$)**, and **`L^m P L P L P` ($m \ge 2$, $\mathbb{H}^2 \times \mathbb{R}$)**, the half-turn $h$ ($A \mapsto A^{-1}, B \mapsto B^{-1}$) acts as an isometry of **EVERY** $T$-invariant metric without imposing any additional equality among the free lengths — leaving **`1`, `3`, and `3` lengths free** respectively (`0` lengths killed by $h$ on these families)! We will check explicitly via affine / $\mathrm{PGL}_2(\mathbb{R})$ isometry equations whether $h$ constrains any length on these OR on any additional non-hyperbolic histories found up to $N \ge 9$.
  - **Pass / Fail for E4:** PASS if explicit $h$-isometry checks confirm the exact number of lengths left free by $h$ on every in-one-piece geometric space found.

- **E5 (Question 5 — The `24`-component field $TX_1 \otimes \Omega^\bullet$ (`B2076` Section 6) with the Levi-Civita connection: exact `(n_L, n_R)` wave counts, wave identities, and unwelcome consequences):**
  - Net hand is fixed to **`n_L - n_R = -3`** on every $X_1(H)$ at $n = 1$ (`B2076` Section 6).
  - **On `(LP)^3` (flat $\mathbb{E}^3$):** Levi-Civita is flat; exact cohomology gives **`(0 Left, 3 Right)`** (`b = (0, 3, 0, 0)`), and the `3` Right-handed waves are literally the **`3` flat-box length deformations** $dx \otimes \partial_x$, $dy \otimes \partial_y$, $dz \otimes \partial_z$.
  - **On `L^m P L P L P` ($m \ge 2$, $\mathbb{H}^2 \times \mathbb{R}$):** Parallel splitting $T(\mathbb{H}^2 \times \mathbb{R}) = T\mathbb{H}^2 \oplus T\mathbb{R}$ gives **`3` Right-handed waves** matching the `3` free lengths: $d\theta \otimes \partial_\theta$ ($\delta L_{\text{fib}}$), $I_{\mathbb{H}^2}$ ($\delta R_{\text{base}}$), and $\operatorname{Re}(\Phi dz^2)^\sharp$ ($\delta d$, Teichmüller deformation). We will compute directly whether `(n_L, n_R) = (0, 3)` or whether an extra paired `(L, R)` mode (e.g. from $\operatorname{Im}(\Phi) \wedge d\theta$ or $\Omega^0 \oplus \Omega^2$) arises!
  - **On `LP` (round $S^3$, $X_1 = \Sigma\mathbb{R}P^2$):** Curved Levi-Civita connection mixes degrees (`0 <-> 2`, `1 <-> 3`); $I \in \Omega^1(S^3; TS^3)$ gives `1` Right-handed wave (size $\delta R$), and we will compute the exact $\mathrm{SO}(4)$ Peter–Weyl spectrum of $D = d^{\nabla} + (d^{\nabla})^*$ on $S^3$ to find the exact `(n_L, n_R)` counts and identify all waves!
  - **Unwelcome aspects to highlight:** On `(LP)^3` and `L^m P L P L P`, the `3` waves are *not* three symmetric copies of one matter multiplet — they correspond to distinct geometric deformations (and in `L^m P L P L P` to three completely different geometric roles: fiber length, base curvature scale, and Teichmüller cone separation!), while on `LP` ($S^3$) there is only `1` free length yet net hand `-3` (so at least `2` waves cannot be metric deformations at all — or if extra Left modes appear, exact zero-pair purity is also broken!). Furthermore, an infinite family of non-rigid spaces (`3` continuous free parameters untouched by $T$ or $h$) undercuts shape rigidity (`B2073`).
  - **Pass / Fail for E5:** PASS if exact spectral/cohomological calculations establish exact `(n_L, n_R)` and explicit wave identities on every in-one-piece geometric space found.

- **E6 (Strict scope — `0 of 19`):** Blind, strictly data-free, no empirical numbers touched.
