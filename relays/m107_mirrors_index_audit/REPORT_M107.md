# M107 — Hostile Referee Audit of `THE_MIRRORS_INDEX.md`

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M107` (`origin/main` @ `a831bd580`, P-889, P-891)  
**Target Audited:** `cld/cool-hamilton-k9eqvo @ eb1ff31b5:docs/handoffs/BUILDER_TO_MAIN_2026-12-23_M141_THE_CENSUS_AT_LEVEL_8/THE_MIRRORS_INDEX.md`  
**Pre-Registration:** [`EXPECT_M107.md`](./EXPECT_M107.md) committed first at `68ca3b2d4` (`sha256: d1064f4239ca1043606b93d1dd1b8cde114b8331560c06bdbb0e23efb5672861`) prior to fetching or opening `eb1ff31b5`.

---

## 1. Executive Verdict

**VERDICT: `TRUE FORMULA, INCOMPLETE PROOF SKETCH` -> `AIRTIGHT THEOREM` once 5 concrete proof/statement gaps are closed.**

1. **The formula $\operatorname{tr}(m|_{\ker D}) = -S/2$ is mathematically TRUE (including its exact sign), and every algebraic, analytic, and numerical computation behind it holds up under hostile attack:**
   - Every algebraic identity ($T^2 = a$, $T a T^{-1} = a$, $T b T^{-1} = b a b^{-1}$, spinor intertwiner $U(T g T^{-1}, T P)\sigma_y = \sigma_y U(g, P)$, $m^2 = 1$, $m D = -D m$, $m A_{\text{out}} = +A_{\text{out}} m$) verified to `<= 2.48e-16` in [`m107_audit_proof.py`](./m107_audit_proof.py).
   - The APS sign $+\frac{1}{2}\eta(A_{\text{out}}|_{m=+1}, 0)$ for $D = \sigma_t(\partial_t + A_{\text{out}})$ with $t$ running outward is **exact**, and the 50-digit Hurwitz analytic continuation of $\sum_{n \in \mathbb{Z}} (-1)^n \operatorname{sgn}(n + \alpha)|n + \alpha|^{-s}$ at $s = 0$ is **identically $+1$** for all $\alpha \in (0, 1)$, giving $\eta = -S$ and $\operatorname{tr}(m|_{\ker D}) = -S/2$.
   - Independent solver checks ([`m107_solver_check.py`](./m107_solver_check.py), zero builder code, pointwise $\mathbb{H}^3$ action of $m$ on 30 unseen OOS points): **`0 / 11` failures at Level 4** (all `6/6` $S \neq 0$ bundles, rank-15 `dim = 2` $S = 0$ pair with $\operatorname{tr}(m) = 0$, `4/4` $S = 0$ controls) and **`0 / 9` failures at genuine Level 8** (`3/3` faithful non-abelian Clifford-induced `5D` irreps of $H_8$ with $S = \pm 2$, `3/3` non-abelian $S = 0$ controls, `3/3` Level-8 $x$-turns with $S = \pm 2$). Two adversarial wall bundles (`n_zero = 1`) give half-integer $-S/2 = \pm 0.5$ vs $\operatorname{tr}(m) = 0$, confirming the no-zero-frequency hypothesis is strictly necessary.
2. **However, `THE_MIRRORS_INDEX.md` as written is a proof sketch, not yet a self-contained theorem:** it has **5 specific gaps/omissions** (detailed in §2 and §4 below). None of them invalidates the formula, and every one has a clean, standard fix — so **yes, once these 5 gaps are written in, the theorem is airtight and supports reading level 16 from group characters (`B2046`) and grounding the chirality test.**

---

## 2. Step-by-Step Hostile Audit (Item 1)

All algebraic and analytic checks below are reproduced in [`m107_audit_proof.py`](./m107_audit_proof.py) / [`m107_audit_proof_run.txt`](./m107_audit_proof_run.txt).

### Step 1: `$m$ reverses $D$` (`m^2 = 1`, `m D = -D m`)
- **Verified:** For $T(z, t) = (\bar z + p, t)$, $p = (1 + i\sqrt{3})/2$ (or $\bar p$ in our conjugate $b_0$ convention):
  - $\|T^2 - a\| = 0$, $\|T a T^{-1} - a\| = 0$, $\|T b T^{-1} - b a b^{-1}\| = 2.47 \times 10^{-16}$.
  - Spinor rotation intertwiner $\|U(T g T^{-1}, T P)\sigma_y - \sigma_y U(g, P)\| = 0$ (on $a$) and $2.78 \times 10^{-17}$ (on $b$).
  - On $D = t(\sigma_1 \partial_x + \sigma_2 \partial_y + \sigma_3 \partial_t) - \sigma_3$, $\|m D + D m\| = 0$ and $\|m A_{\text{out}} - A_{\text{out}} m\| = 0$ where $A_{\text{out}} = \sigma_3(\sigma_1 \partial_x + \sigma_2 \partial_y) = i\sigma_2 \partial_x - i\sigma_1 \partial_y$ is self-adjoint ($\|A_{\text{out}} - A_{\text{out}}^H\| = 0$) and anticommutes with $\sigma_3$.
  - Since $T^2 = a$ and $U(a, P) = +I_2$ in the chosen spin structure, $(m^2\psi)(P) = (X^2 \otimes I_2)\psi(a^{-1} P) = (X^2 \rho(a)^{-1} \otimes I_2)\psi(P) = \psi(P)$ whenever $X^2 = \rho(a)$.
- **Gap 1 (Statement & Step 1 — Choice of lift $X$, reducible bundles, and spin structure):**
  - The Statement says only *"E a flat unitary bundle on it that the mirror T keeps ... X as in `bundles.mirror`"*.
  - Being kept by $T$ ($\rho \cong \rho^T$) does **not** canonically determine $X$: even for an irreducible bundle, $X$ with $X^2 = \rho(a)$ is unique only up to overall sign $X \mapsto -X$ (which flips both $\operatorname{tr}(m)$ and $-S/2$). Worse, for a **reducible** bundle (not excluded by the Statement!), `bundles.mirror(r)` raises `ArithmeticError`, and different lifts $X$ with $X^2 = \rho(a)$ yield different values of $S$ (e.g., on $E_1 \oplus E_1$, $X = \mathrm{diag}(X_1, \pm X_1)$ gives $S = 2S_1$ vs $S = 0$).
  - Step 1 also omits stating the spinor intertwiner $U(T g T^{-1}, T P)\sigma_y = \sigma_y U(g, P)$ and that $m^2 = +1$ relies on the specific spin structure with $U(a, P) = +I_2$ and $U(l, P) = -I_2$ (the same $-I_2$ that makes `cusp_signs` select $\rho(l) = -1$).

### Step 2: `$T$ moves every point of $M$` ($M/T$ is a manifold)
- **Verified:** $\ell(a) = \ell(b) = 1$ is $T$-invariant and extends to $\widetilde\Gamma = \langle \Gamma, T \rangle \to \frac{1}{2}\mathbb{Z}$ via $\ell(T) = 1/2$, so $\ell(T g) \in \frac{1}{2} + \mathbb{Z} \neq 0$, whence every $T g$ has infinite order.
- **Gap 2 (Missing discreteness bridge):** Infinite order in $\mathrm{Isom}(\mathbb{H}^3)$ does **not** by itself imply no fixed point (an irrational elliptic rotation/rotary reflection has infinite order and fixes a geodesic/point). One must add the 1-sentence bridge: $\widetilde\Gamma$ is a **discrete** subgroup of $\mathrm{Isom}(\mathbb{H}^3)$ (index-2 extension of discrete $\Gamma$), so the stabilizer of any $P \in \mathbb{H}^3$ in $\widetilde\Gamma$ is a discrete subgroup of compact $O(3)$, hence finite.

### Step 3: `The cusp becomes a cylinder` (metric change & $L^2$ decay)
- **Verified:** Under a conformal rescaling $\tilde g = \Omega^2 g$ in dimension $n = 3$, $D_{\tilde g} = \Omega^{-2} D_g \circ \Omega$, which is **exact** on the cusp with $\Omega = t$ ($\psi = t u$, $\tilde g = dt^2 + dx^2 + dy^2$), and preserves formal self-adjointness on $L^2_{\tilde g}$ because $\Omega^{-2} \cdot \Omega^3 = \Omega$. When $\ker A_{\text{out}} = 0$, every $L^2_g$ zero mode has Fourier expansion $\sum_{k \neq 0} c_k t e^{-|k|t} e^{i\langle k, z\rangle}$ (growing $e^{+|k|t}$ modes fail $L^2_g$), so $u = \psi/t$ decays exponentially and lies in $L^2_{\tilde g}$ (and conversely).
- **Gap 3 (Global conformal factor & APS I Proposition 4.9):**
  - Saying *"Multiply the metric by $t^2$ at the end"* is imprecise: a non-conformal interpolation in the transition region would not preserve $\ker D$ pointwise (and invoking Fredholm homotopy invariance would first require proving $D_+$ is Fredholm). One must specify a **global** smooth $T$-invariant conformal factor $\Omega: M/T \to (0, \infty)$ equal to $1$ on a compact core and $t$ for $t \ge t_1$, giving an exact bijection $\ker(D_g) \cap L^2_g \cong \ker(D_{\tilde g}) \cap L^2_{\tilde g}$.
  - Step 3 also omits invoking **Atiyah–Patodi–Singer I (1975), Proposition 4.9** to identify the $L^2_{\tilde g}$ index on the cylindrical-end manifold $(M/T, \tilde g)$ with the APS boundary-value index on the truncated compact manifold $X = \{t \le t_1\} \subset M/T$ (which requires $\ker A_{\text{out}} = 0$ so there are no extended $L^2$ solutions).

### Step 4: `Atiyah–Patodi–Singer` on non-orientable $M/T$ and its sign
- **Verified (sign is EXACT):**
  - In APS I Theorem 3.10, with **inward** normal $u$, $D = \sigma(\partial_u + A_{\text{in}})$ has $\operatorname{index}(D_{\text{APS}}) = \int_X \alpha_0 - \frac{1}{2}(h + \eta(A_{\text{in}}, 0))$.
  - Rewriting in the **outward** coordinate $t = -u$: $D = (-\sigma)(\partial_t - A_{\text{in}}) = \sigma_{\text{out}}(\partial_t + A_{\text{out}})$ with $A_{\text{out}} = -A_{\text{in}}$, so $-\frac{1}{2}\eta(A_{\text{in}}, 0) = +\frac{1}{2}\eta(A_{\text{out}}, 0)$ (with $h = 0$ by hypothesis).
- **Gap 4 (Non-orientability & interior heat-kernel vanishing):**
  - Step 4 asserts *"The integral is zero, because the dimension is odd"* without justifying APS on a **non-orientable** manifold $M/T$.
  - What makes it rigorous: (i) **APS I Theorem 3.10 does not require orientability** of $X$ or $\partial X$ — it applies to any first-order elliptic $D_+: \Gamma(X, F_+) \to \Gamma(X, F_-)$ of product form near $\partial X$, where $F_+ = (S \otimes E)/\langle m \rangle$, $F_- = F_+ \otimes \mathcal{O}_{M/T}$, and $m A_{\text{out}} = +A_{\text{out}} m$ ensures $A_{\text{out}}$ restricts to a self-adjoint elliptic operator on $\partial X = T^2/T$ (the flat Klein bottle); (ii) the interior heat-kernel density $\alpha_0(x) = a_3(x)$ is **purely local** (computed on orientable coordinate balls), and in odd dimension $n = 3$ every odd Seeley–Gilkey interior coefficient $a_{2j+1}(x)$ vanishes identically (equivalently, by **Donnelly 1978, Theorem 1.2**, the equivariant local integral on $M$ is supported on $\mathrm{Fix}(T) = \emptyset$).

### Step 5: `Eta` and the alternating sum at $s = 0$
- **Verified:**
  - On real $k = (k_x, 0) = 2\pi(n + \alpha)$, $A_{\text{out}}(k_x, 0) = -k_x \sigma_y$, so $\sigma_y = -\operatorname{sgn}(k_x)$ on $A_{\text{out}} = +|k_x|$ and $+\operatorname{sgn}(k_x)$ on $A_{\text{out}} = -|k_x|$. With $(T^{-1})^* e^{i k_x x} = e^{-i\pi(n+\alpha)} e^{i k_x x}$ and $X v = \varepsilon_{\text{line}} e^{i\pi\alpha} v$, $m$ acts as $-e$ on $+|k_x|$ and $+e$ on $-|k_x|$ where $e = \operatorname{sgn}(k_x)(-1)^n \varepsilon_{\text{line}}$. Thus the $m = +1$ eigenvalue of $A_{\text{out}}$ has sign $-e = -\varepsilon_{\text{line}} (-1)^n \operatorname{sgn}(n + \alpha)$.
  - Analytic continuation via Hurwitz zeta: for $\alpha \in (0, 1)$,
    $$\eta_{\text{alt}}(\alpha, s) = \sum_{n \in \mathbb{Z}} (-1)^n \operatorname{sgn}(n + \alpha)|n + \alpha|^{-s} = 2^{-s}\!\left[\zeta_H\!\left(s, \frac{\alpha}{2}\right) - \zeta_H\!\left(s, \frac{\alpha+1}{2}\right) + \zeta_H\!\left(s, \frac{1-\alpha}{2}\right) - \zeta_H\!\left(s, \frac{2-\alpha}{2}\right)\right].$$
    Since $\zeta_H(0, a) = \frac{1}{2} - a$, at $s = 0$ this equals $\frac{1}{2} + \frac{1}{2} = \mathbf{+1}$ for **every** $\alpha \in (0, 1)$ (verified to 50 digits across $\alpha \in \{10^{-4}, 0.1, 0.25, 1/3, 0.5, 2/3, 0.75, 0.9, 0.9999\}$, matching direct `mp.nsum` at $s = 0.5, 0.1$ to `0.0` across 50 digits).
  - Shifting $\alpha \mapsto \alpha + 1$ flips $(-1)^n \mapsto -(-1)^n$ (anti-periodicity $\pm 1$, matching the $\pm 2$ wall jump of $S$); at $\alpha = 0$ the $n \neq 0$ sum vanishes identically by oddness while $n = 0$ creates a zero mode of $A_{\text{out}}$.
- **Gap 5 (Non-real $k$ cancellation & explicit Hurwitz proof):** Step 5 should explicitly state (a) why $k_y \neq 0$ pairs $\{k, \bar k\}$ contribute identically $0$ to $\eta(A_{\text{out}}|_{m=+1}, s)$ (since $m$ swaps $k \leftrightarrow \bar k$ while commuting with $A_{\text{out}}$, and $\sigma_3$ swaps $\pm|k|$, giving one $+|k|$ and one $-|k|$ mode in $m = +1$ per pair), and (b) the 2-line Hurwitz zeta identity above instead of writing *"1/2 + 1/2 = 1"* without justification.

---

## 3. Independent Numerical Verification at Levels 4 and 8 (Item 2)

Using **only our own solver** (`relays/a2_w1_dirac_derivations/a2_w1_b2041.py`, zero builder code) in [`m107_solver_check.py`](./m107_solver_check.py) ([`m107_solver_check_run.txt`](./m107_solver_check_run.txt), `48.8s`), we independently constructed:
- **Level 4 (`2T x H_4`):** Reproduced `56` mirror-invariant bundles (`7/7` in `2T`, `8/20` in `H_4`), `48` with `n_zero = 0` (`6` with $S = \pm 2$, `42` with $S = 0$), and `8` wall bundles (`n_zero = 1`).
- **Level 8 (`2T x H_8`, genuine level-8 with $\rho(a)^4 \neq I$):** Independently constructed faithful non-abelian `5D` irreps of $H_8$ (order `20480`) via Clifford induction from size-5 dual orbits of $K_{4\to 8}$ (order `64`), asserting the Riley relation to `< 1e-10`, plus genuine Level-8 $x$-turns $e^{2\pi i \ell(g)/8}$.

On each tested bundle, we solved $\ker D$ at `K = 2.7, M = 100`, verified $b_0$-automorphy on 30 unseen $\mathbb{H}^3$ OOS points, and applied $(m\psi)(P) = (X \otimes \sigma_y)\psi(T^{-1} P)$ **directly pointwise on $\mathbb{H}^3$** at the 30 unseen points:

| Level & Bundle | Rank | `n_zero` | $S$ | $-S/2$ | `dim(ker D)` | $\operatorname{tr}(m)$ | `m_pres` | `\|M^2 - I\|` | `OOS` | Result |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `L4(2T[1]d2 x H4[7]d5)` | 10 | 0 | `+2` | `-1.0` | `1` | `-1.000` | `2.9e-04` | `2.8e-05` | `2.1e-05` | **PASS** |
| `L4(2T[1]d2 x H4[19]d1)` | 2 | 0 | `-2` | `+1.0` | `1` | `+1.000` | `1.5e-04` | `2.7e-05` | `1.1e-05` | **PASS** |
| `L4(2T[2]d2 x H4[15]d5)` | 10 | 0 | `-2` | `+1.0` | `1` | `+1.000` | `2.1e-04` | `4.5e-05` | `1.7e-05` | **PASS** |
| `L4(2T[2]d2 x H4[17]d1)` | 2 | 0 | `-2` | `+1.0` | `1` | `+1.000` | `2.0e-04` | `5.5e-05` | `1.8e-05` | **PASS** |
| `L4(2T[3]d2 x H4[4]d5)` | 10 | 0 | `+2` | `-1.0` | `1` | `-1.000` | `2.9e-04` | `2.8e-05` | `2.1e-05` | **PASS** |
| `L4(2T[3]d2 x H4[11]d1)` | 2 | 0 | `+2` | `-1.0` | `1` | `-1.000` | `1.5e-04` | `2.7e-05` | `1.1e-05` | **PASS** |
| `L4(2T[4]d3 x H4[8]d5)` (`3 x 13`) | 15 | 0 | `0` | `0.0` | `2` | `-0.000` | `3.0e-04` | `2.4e-05` | `2.1e-05` | **PASS** |
| `L4` 4 other `S=0` controls | 5, 15 | 0 | `0` | `0.0` | `0` | `0.000` | `0` | `0` | `0` | **PASS (4/4)** |
| `L4(2T[1]d2 x H4[8]d5)` (wall) | 10 | **1** | `+1` | `-0.5` | `0` | `0.000` | — | — | — | **WALL (excluded)** |
| `L4(2T[1]d2 x H4[18]d1)` (wall) | 2 | **1** | `-1` | `+0.5` | `0` | `0.000` | — | — | — | **WALL (excluded)** |
| `L8(2T[1]d2 x H8o0_4(d=5))` | 10 | 0 | `+2` | `-1.0` | `1` | `-1.000` | `2.8e-04` | `3.3e-05` | `1.9e-05` | **PASS** |
| `L8(2T[2]d2 x H8o0_5(d=5))` | 10 | 0 | `+2` | `-1.0` | `1` | `-1.000` | `6.4e-04` | `6.8e-05` | `3.8e-05` | **PASS** |
| `L8(2T[3]d2 x H8o0_13(d=5))` | 10 | 0 | `-2` | `+1.0` | `1` | `+1.000` | `7.2e-04` | `1.1e-04` | `3.6e-05` | **PASS** |
| `L8` 3 non-abelian `S=0` controls | 5 | 0 | `0` | `0.0` | `0` | `0.000` | `0` | `0` | `0` | **PASS (3/3)** |
| `L8-turn` (`2T[1]xH4[7], [19], 2T[2]xH4[15]`) | 10, 2, 10 | 0 | `+2, -2, -2` | `-1, +1, +1` | `1, 1, 1` | `-1, +1, +1` | `<= 7.5e-4` | `<= 1.1e-4` | `<= 4.8e-5` | **PASS (3/3)** |

**Summary:** **`0 / 11` open failures at Level 4**, **`0 / 9` open failures at genuine Level 8** (`20 / 20` open bundles passed; `2 / 2` wall bundles confirmed half-integer $-S/2 = \pm 0.5$ requiring the `n_zero = 0` hypothesis).

---

## 4. What It Takes to Make `THE_MIRRORS_INDEX.md` a Complete Theorem (Item 3)

No change to the formula, sign, or conclusion is needed. Closing the **5 specific gaps** above turns the sketch into a complete, publication-grade theorem:

1. **State the lift $X$ explicitly (removing the code dependency and covering reducible bundles):** Replace *"E a flat unitary bundle on it that the mirror T keeps ... X as in `bundles.mirror`"* with: *"Let $(E, \rho)$ be a flat unitary bundle on $M$ equipped with a unitary lift $X$ of $T$ satisfying $X \rho(g) X^{-1} = \rho(T g T^{-1})$ and $X^2 = \rho(a)$ (equivalently, a flat unitary bundle on $M/T$), for the spin structure with $U(a) = +I_2, U(l) = -I_2$."* Also state the spinor intertwiner $U(T g T^{-1}, T P)\sigma_y = \sigma_y U(g, P)$.
2. **Add the 1-sentence discreteness bridge in Step 2:** Note that $\widetilde\Gamma = \langle \Gamma, T \rangle \subset \mathrm{Isom}(\mathbb{H}^3)$ is discrete (index-2 extension of discrete $\Gamma$), so point stabilizers are finite, hence $\ell(T g) \neq 0 \implies$ infinite order $\implies$ no fixed points in $\mathbb{H}^3$.
3. **Make Step 3 a global conformal rescaling and cite APS I Proposition 4.9:** Use a global smooth $T$-invariant conformal factor $\Omega: M/T \to (0, \infty)$ equal to $1$ on a compact core and $t$ for $t \ge t_1$ (giving $D_{\tilde g} = \Omega^{-2} D_g \circ \Omega$, exact $L^2$-kernel bijection, and exact formal self-adjointness on $L^2_{\tilde g}$), and cite APS I Proposition 4.9 (with $\ker A_{\text{out}} = 0$) to equate the cylindrical-end $L^2$ index with the compact APS index on $X = \{t \le t_1\} \subset M/T$.
4. **Justify non-orientable APS and the vanishing interior integral in Step 4:** Note that APS I Theorem 3.10 does not require orientability of $X$ or $\partial X$ (applying to $D_+: \Gamma(X, F_+) \to \Gamma(X, F_-)$ with $F_+ = (S \otimes E)/\langle m \rangle$, $F_- = F_+ \otimes \mathcal{O}_{M/T}$, and $m A_{\text{out}} = +A_{\text{out}} m$), and that $\alpha_0(x) = a_3(x) \equiv 0$ by locality of the odd-dimensional Seeley–Gilkey heat-kernel coefficients (or equivalently Donnelly 1978, Theorem 1.2 with $\mathrm{Fix}(T) = \emptyset$).
5. **Write out the $k_y \neq 0$ cancellation and 2-line Hurwitz zeta identity in Step 5:** Show explicitly that $\{k, \bar k\}$ pairs with $k_y \neq 0$ contribute $0$ to $\eta(A_{\text{out}}|_{m=+1}, s)$, and evaluate $\eta_{\text{alt}}(\alpha, 0) = 2^{-s}[\zeta_H(s, \frac{\alpha}{2}) - \zeta_H(s, \frac{\alpha+1}{2}) + \zeta_H(s, \frac{1-\alpha}{2}) - \zeta_H(s, \frac{2-\alpha}{2})]|_{s=0} = \frac{1}{2} + \frac{1}{2} = 1$ for all $\alpha \in (0, 1)$.

---

## 5. Files Delivered

- [`EXPECT_M107.md`](./EXPECT_M107.md) (committed first at `68ca3b2d4`)
- [`m107_audit_proof.py`](./m107_audit_proof.py) & [`m107_audit_proof_run.txt`](./m107_audit_proof_run.txt) — Part 1 algebraic & 50-digit Hurwitz/Lerch audit
- [`m107_solver_check.py`](./m107_solver_check.py) & [`m107_solver_check_run.txt`](./m107_solver_check_run.txt) — Part 2 independent Level-4 (`11` open + `2` walls) & genuine Level-8 (`9` open) solver verification
- [`REPORT_M107.md`](./REPORT_M107.md) — this report (`0 of 19`, `ZERO_NON_RELAY_DIFFS`)
