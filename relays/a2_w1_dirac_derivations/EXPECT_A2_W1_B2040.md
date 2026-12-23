# Pre-Registration — Card `A2-W1` Part 3: `B2040` Closed-Form Second Wave (`EXPECT_A2_W1_B2040.md`)

- **Seat / Directive:** `agy-002` (`P-885`), Directive **`M100`** Item 3 (`origin/main:docs/seats/agy-002.md` @ `ed4d6cbe0`) — independent second derivation / closed-form automorphy & numerical eigenmode check (`B2040/FINDINGS.md`), strictly **data-free (`0 of 19`)**, zero `main` scripts read.
- **Pre-registered before writing or running `a2_w1_b2040.py`.**

---

## Independent Construction & Checks

1. **Number Field $L = K(i) = \mathbb{Q}(\zeta_{12})$ (`K = \mathbb{Q}(\sqrt{-3})`) & Ideal / Unit Enumeration:**
   - Represent $\mathcal{O}_L = \mathbb{Z}[\zeta_{12}] = \mathbb{Z}[\omega][i]$ explicitly as integer 4-tuples `(c0, c1, c2, c3)` in basis `{1, w, i, i*w}` (where `w^2 + w + 1 = 0`, `i^2 = -1`), with exact relative norm $N_{L/K}(a + b i) = a^2 + b^2 \in \mathbb{Z}[\omega]$ and exact unit group $\mathcal{O}_L^\times$ torsion $\langle \zeta_{12} \rangle$ and fundamental unit $u_0 = 2 + \sqrt{3} = 2 - i(1+2\omega) \in \mathcal{O}_L^\times$ ($N_{L/K}(u_0) = +1$).
   - Enumerate all $\kappa \in \mathbb{Z}[\sqrt{-3}]$ with $\kappa \equiv \pm 1 \pmod{2\sqrt{-3}}$ up to absolute-norm / $|\kappa|$-cutoff `K_max` (including $\ge 244$ terms), and enumerate all factorizations $\lambda = a + b i$ ($a, b \in \mathbb{Z}[\omega]$) with $a^2 + b^2 = \kappa$ modulo the unit subgroup $\langle i,\; 2+\sqrt{3} \rangle$ (verifying well-definedness of each summand under the unit generators!).

2. **Exact Finite-Ray Character `chi` on $(\mathcal{O}_L / \sqrt{-3}\mathcal{O}_L)^\times \times (\mathcal{O}_L / 2\mathcal{O}_L)^\times$:**
   - Determine the unique order-8 finite character $\chi$ factoring through $\mathbb{F}_9^\times \times \{\pm 1\}$ (`(O_L / sqrt(-3))^* = F_9^*`, cyclic of order `8`, times sign mod `2` or unit consistency $\chi(i) = i$, $\chi(2+\sqrt{3}) = 1$) directly from first-principles unit-invariance + `a`- and `b_0`-equivariance requirements (with zero reliance on `main` scripts).

3. **Targeted Predictions (Can Fail Cleanly!):**
   - **P1 (Exact `H^3` Dirac PDE & `a, l` equivariance):** The resulting spinor series $\Psi_{\text{closed}}(z, t)$ in the `2'' x sign(lvl2)` bundle solves $D_{\mathbb{H}^3}\Psi = 0$ identically and matches `a` and `l` equivariance to `< 1e-13`.
   - **P2 (Second-generator `b_0` automorphy on `H^3`):** Evaluating $\ge 244$ terms across generic `H^3` test points $(z, t)$ (with $\min(t, t_{\text{img}}) \ge 0.70$), the normalized automorphy residual
     `||\Psi(b_0 p) - (U_D(b_0, p) \otimes \rho(b_0)) \Psi(p)|| / ||\Psi(p)||`
     is **`<= 1e-9`** (against wrong-spin/conjugate-character controls **`>= 1e-1`**).
   - **P3 (Cross-check against `B2041` numerical eigenvector):** Normalized leading Fourier coefficients of $\Psi_{\text{closed}}$ agree with the independent `B2041` numerical null vector for bundle `2'' x sign(lvl2)` up to overall global phase to **`< 1e-6`**.
