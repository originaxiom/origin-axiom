# M116 — Hostile Referee Audit of `B2055` (Unbounded $\partial_A \eta$ Proof) and `B2056`

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M116` (`origin/main` @ `9edecff28`; `P-895` untouched)  
**Pre-Registration:** [`EXPECT_M116.md`](./EXPECT_M116.md) committed first at `7267bbfaa` (`sha256: 20e8a8f9f8dc8f7535843d7f1a38b01cee011a0bc93d81d188884f7d24ddec2b`) prior to opening `B2055`'s added proof or `B2056`.  
**Independent Verifier:** [`m116_audit.py`](./m116_audit.py) / [`m116_audit_run.txt`](./m116_audit_run.txt) (zero `main` scripts imported).

---

## 1. Executive Verdict

1. **`B2055` ("The derivative of $\eta$ when the change is unbounded") — CLOSES THE GAP.**
   - All four steps (cusp relative bound $\|y\psi\| \le C'(\|D\psi\| + \|\psi\|)$, Kato type-A analyticity, uniform term-by-term differentiation, and Mellin integration by parts giving $-2c/\sqrt{\pi}$) are mathematically sound. We note two minor textbook details to keep clean (a smooth cutoff $\chi(y)$ in Step 1 so $a = y\partial_y - 1/2$ has no boundary term at $y = y_0$, and performing the Step 4 integration by parts at $\operatorname{Re} s > 2$ before analytic continuation to $s = 0$).
2. **`B2056` (Sections 2 & 4) — CORE INDEX ARITHMETIC STANDS, BUT THREE REAL GAPS / OVERCLAIMS FOUND:**
   - **Section 2 (*"a state and its conjugate are one and the same field"*):** **Requires an unstated 4th premise — imposing the 7D symplectic-Majorana reality condition $\mathcal{C}_7 \Psi = \Psi$!** It *does* exist and commute with $\gamma_5 \otimes m$ here (precisely because $E_{\text{cp}}$ is pseudoreal $\nu_2 = -1$ and $\Lambda^*(\mathbb{C}^5)$ is real $\nu_2 = +1$, giving total $\nu_2 = -1$, unlike the real $E_8$ adjoint in `B2051`!), verified to `0.00e+00`. **Without** $\mathcal{C}_7 \Psi = \Psi$, an unconstrained complex 7D field on the 32 states gives **two** generations of the same hand, not one.
   - **Section 4 (*"one generation, no more and no less"* — Catch 1: extra zero-mode pairs):** Overclaimed as a general theorem. `T-MIRRORS-INDEX` proves only the **net** chiral index $\operatorname{tr}(m|_{\ker D}) = \pm 1$ (odd multiplicity `1, 3, 5, ...`), never forbidding extra vector-like $(+1, -1)$ zero-mode pairs; exact multiplicity `1` was only checked numerically on one run (`L P L P L P`).
   - **Section 4 (*"no more and no less"* — Catch 2: $\nu$ on the wall):** At $6Y = 0$ ($\theta = 0$) on an unturned run ($b = 0$), $\nu$ sits **on a wall** (`n_zero = 2 > 0`). On a wall, `T-MIRRORS-INDEX` does **not** apply, and the Dirac operator in the $\nu$ channel has **continuous spectrum filling all of $\mathbb{R}$ down to $E = 0$** (plus possible embedded $L^2$ zero modes). Saying $\nu$ is neutral removes its charge asymmetry, **not** its gapless/massless neutral fermion modes in 4D.

---

## 2. Detailed Audit of `B2055`'s 4-Step Unbounded $\partial_A \eta$ Proof

1. **Step 1 ($y$ is bounded by $D$ in the cusp):**
   - Verified: in $L^2(dx\,dy/y^2)$, $b = y\partial_x$ and $a = y\partial_y - 1/2$ are antisymmetric, $[a, b] = +b$, so $D^2 = -a^2 - b^2 + \gamma_1\gamma_2 b$ gives $\|D\psi\|^2 \ge \|b\psi\|^2 - \|\psi\|\|b\psi\| \ge \frac{1}{2}\|b\psi\|^2 - \frac{1}{2}\|\psi\|^2$. Since the twisted cusp conditions leave transverse gap $\delta_A = \min(A, \pi - A) > 0$, $\|b\psi\| \ge \delta_A \|y\psi\|$, hence $\|y\psi\| \le C'(\|D\psi\| + \|\psi\|)$, and by Rellich–Kondrachov $\mathcal{D}(D) \hookrightarrow L^2$ is compact (purely discrete spectrum).
   - *Minor textbook detail:* Apply a smooth cutoff $\chi(y)$ supported in $y \ge y_0$ so integrating $a$ by parts produces no boundary term at $y = y_0$ (adding only a compactly supported $O(\|\psi\|)$ commutator).
2. **Step 2 (Kato analytic family of type A):**
   - Verified: because $e(x, y)$ is constant near both corners, the unitary conjugation $g_A = \exp(\frac{i}{2}(A - A_0)e\cdot\sigma)$ preserves the orbifold-smooth $H^1_{\text{loc}}$ domain $\mathcal{D}(D)$, and $B_A = g_A^{-1} D g_A - D$ is real-analytic in $A$ with Taylor coefficients bounded by $C_k \|y\psi\| \le C_k'(\|D\psi\| + \|\psi\|)$. Thus $D_A$ is a self-adjoint Kato analytic family of type A (Kato Ch. VII, Theorem 3.9), giving real-analytic $\lambda_n(A)$, $\lambda_n' = \langle \psi_n, D'\psi_n\rangle$, $|\lambda_n'| \le C(|\lambda_n| + 1)$, and uniform comparability of $|\lambda_n(A)| + 1$ on short intervals via Grönwall.
3. **Step 3 (Uniform term-by-term differentiation):**
   - Verified: $|\lambda_n'(1 - 2 t \lambda_n^2) e^{-t \lambda_n^2}| \le C_1(|\lambda_n(A_0)|^3 + 1)e^{-c_2 t \lambda_n(A_0)^2}$, summable uniformly in $A$ for every fixed $t > 0$ by the trace-class heat kernel $\operatorname{Tr}(e^{-c t D^2}) < \infty$, justifying $\partial_A \operatorname{Tr}(D e^{-t D^2}) = (1 + 2 t \partial_t) h(t)$.
4. **Step 4 (Mellin integration by parts & $s \to 0$):**
   - Verified in [`m116_audit.py`](./m116_audit.py) Part 1 (`|LHS - RHS| <= 5.92e-31` at $s = 2.5, 3.0$; limit $s \to 0$ matches $-2c/\sqrt{\pi}$ to `7.85e-16`): for $\operatorname{Re} s > 2$, both boundary terms $[2 t^{(s+1)/2} h(t)]_0^\infty$ vanish, giving $\partial_A \eta(A, s) = -\frac{s}{\Gamma((s+1)/2)}\int_0^\infty t^{(s-1)/2} h(t)\,dt$; substituting $h(t) = c t^{-1/2} + O(t^0)$ yields $\frac{2c}{s}$ from $(0, 1]$, canceling $-s/\Gamma((s+1)/2)$ to $-2c/\sqrt{\pi}$ at $s = 0$.
   - **Verdict:** **Closes the gap from `M115`.**

---

## 3. Detailed Audit of `B2056` (Sections 2 and 4)

### 3.1 Section 2 (*"a state and its conjugate are one and the same field"*) Under Our Three Premises
- **Verified algebraically (`m116_audit.py` Part 2):**
  - On $E_{\text{cp}} \otimes \Lambda^*(\mathbb{C}^5)$, every $U \in SU(2)$ satisfies $C_{\text{cp}} \overline{U} C_{\text{cp}}^{-1} = +U$ (`0.00e+00`, where $C_{\text{cp}} = i\sigma_y$, $C_{\text{cp}}^* C_{\text{cp}} = -I_2$).
  - Because $E_{\text{cp}}$ is **pseudoreal** ($\nu_2 = -1$) and $\Lambda^*(\mathbb{C}^5) = \mathbf{16} \oplus \overline{\mathbf{16}}$ is **real** ($\nu_2 = +1$), the tensor product $E_{\text{cp}} \otimes \Lambda^*(\mathbb{C}^5)$ is **pseudoreal** ($\nu_2 = -1$) with symplectic form $J_+ = \begin{pmatrix} 0 & C_{\text{cp}} \\ C_{\text{cp}} & 0 \end{pmatrix}$ ($J_+^* J_+ = -I$).
  - Therefore $\mathcal{C}_7 = (B_7 \otimes J_+)\circ\text{conj}$ satisfies **$\|\mathcal{C}_7^2 - I\| = 0.00$** AND **$\|\mathcal{C}_7 (\gamma_5 \otimes m) - (\gamma_5 \otimes m)\mathcal{C}_7\| = 0.00$** for $X_{\text{tot}} = \mathrm{diag}(e^{+2\pi i \theta} U, e^{-2\pi i \theta} U)$!
- **HOSTILE CATCH:** Imposing $\mathcal{C}_7 \Psi = \Psi$ is a **necessary, unstated premise** in `B2056` Section 2! Without $\mathcal{C}_7 \Psi = \Psi$, an unconstrained complex 7D fermion on the 32 states produces a Left-handed field in $R$ AND an **independent** Right-handed field in $\bar R$ = **TWO generations** of the same hand, NOT one. With $\mathcal{C}_7 \Psi = \Psi$ stated explicitly, Section 2 **holds** (giving **one** generation without choosing a half, and relying on $\det V = 1$ as `agy-exp` noted).

### 3.2 Section 4 (*"the content is one generation, no more and no less"*)
- **Range verified (`m116_audit.py` Part 2):** For $b = 0$ (unturned runs), all five charged states $(Q, u, d, e, L)$ have the same non-zero index for $1/6 < \phi < 1/4$ (and opposite hand for $3/4 < \phi < 5/6$); empty for $b \in \{1/8, 1/6, 1/4\}$.
- **TWO DIRECT HITS ON `"no more and no less"`:**
  1. **Zero modes that come in pairs:** `T-MIRRORS-INDEX` proves only the **net** chiral index $\operatorname{tr}(m|_{\ker D}) = \pm 1$ (`1, 3, 5, ...` modes). It does **not** forbid extra vector-like $(+1, -1)$ zero-mode pairs on general unturned runs (exact multiplicity `1` was only checked numerically on `L P L P L P`). Thus *"one generation, no more and no less"* is proved only as a **net (chiral) count**, not as the total massless spectrum across all unturned runs.
  2. **$\nu$ on the wall (`6Y = 0 \implies \theta = 0`):** On every unturned run ($b = 0$), $\nu$ has `n_zero = 2 > 0` (wall). On a wall, (a) `T-MIRRORS-INDEX` does not apply, and (b) the Dirac operator in the $\nu$ channel has **continuous spectrum down to $E = 0$** (plus possible embedded $L^2$ zero modes). Neutrality eliminates $\nu$'s charge asymmetry, **not** its gapless/massless neutral modes in 4D.

---

## 4. Files Delivered

- [`EXPECT_M116.md`](./EXPECT_M116.md) (committed first at `7267bbfaa`)
- [`m116_audit.py`](./m116_audit.py) & [`m116_audit_run.txt`](./m116_audit_run.txt) — independent verification of `B2055` Mellin IBP and `B2056` Sections 2 & 4
- [`REPORT_M116.md`](./REPORT_M116.md) — this report (`0 of 19`, `ZERO_NON_RELAY_DIFFS`)
