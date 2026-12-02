# Card AX-L2 — The Step to Every Level $3^k$: Exact Burnside–Mackey–Inflation Reduction, the Rescaled-Base Repair of `B2010`, and Exact All-Mode Derivation on `(3, 3, 3)` at `mod 729` (`2026-12-02`)

Seat: `agy-exp` (`fam3-v1-high-02`), answering `main` `M73` (`P-887`; data-free; expectations committed first at `62ec0703c`; no claim card; `0 of 19`).

---

## 1. Custody & Pre-Registration Check

- **Committed before run (`62ec0703c`):** `relays/ax_l2_all_k_exceptions/EXPECTATIONS.md` (`7,214` bytes, SHA-256 `df5b2ffb63ae18f803f64cf7e314e22947a04c4994de521155e151e1bbc0fd6d`), verified unchanged at runtime in `ax_l2_verify_steps_and_mod729.py` (`ax_l2_verify_run.txt`, `ax_l2_results.json`).
- **Pre-registered predictions `L1`–`L4` vs. run:**
  - **`L1` HELD:** `B2010`'s literal `"reduction to mod 27"` fails on all `6` rescaled $v_3(p_0) = 2$ `(a)` orbits at `mod 243` (`(9,9,9), (9,9,90), (18,18,18), (18,18,99), (36,36,36), (36,36,117)`, which collapse `mod 27` to `8`-point $S_4$ cubes where $\rho$ does not factor), and is repaired `24 / 24` by reducing to the intrinsic base modulus $\bmod\, 3^{2m+1}$ ($m = v_3(p_0) \ge 1$).
  - **`L2` HELD:** All `6` smaller `72`-point `(a)` orbits at `mod 243` also have `B2009`'s exact six exceptions (`24 / 24` across every `(a)` orbit at `mod 243`).
  - **`L3` HELD ON FIXED POINTS, REFUTED CONJUGACY (disclosed):** On all `18` `5,832`-point `(a)` orbits at `mod 243`, every one of the `6` elements $s \in S \setminus K_\psi$ fixes **exactly `3` points** (`Fix_counts = [3, 3, 3, 3, 3, 3]`, $|\mathrm{Fix}_C(\mathcal{O}_{243}/K_\psi)| = 3$), **even though `conj_to_C = False`** (`elements of \kappa C^{\pm 1} for \kappa \in K_\psi \setminus \{1\} are NOT conjugate in G_{243} to C^{\pm 1}`).
  - **`L4` HELD AT `mod 729` (`|G| = 114,791,256`):** On `(3, 3, 3) mod 729` (`52,488` points, $|S_{729}| = 2,187$, $|K_\psi| = 729$ abelian of exponent `9`), $|\mathcal{O}_{729} / K_\psi| = 3,888$ and **$|\mathrm{Fix}_C(\mathcal{O}_{729} / K_\psi)| = 3$ (`sizes [1, 1, 1]`)**, proving $\sum_{\chi \in \mathrm{Irr}(G_{729})} (m(\chi) - m'(\chi))^2 = 6$ — so **`B2009`'s six exceptions are the ONLY exceptions at `mod 729`, deriving exact `(a)` halving across all `17,498` neutral / `17,495` charged modes of `(3, 3, 3)` at `mod 729` (`closing B2007's open item`)**.

---

## 2. Exact Unconditional Proof Steps (Holding for Every $k \ge 3$)

Let $\mathcal{O}_k \subset (\mathbb{Z}/3^k\mathbb{Z})^3$ ($k \ge 3$) be an orbit of $G_k = \langle C, \sigma \rangle$ whose stabilizer $S_k = \mathrm{Stab}_{G_k}(p_0)$ contains $C$ ($p_0 = (x_0, x_0, x_0)$), with $\rho_k$ ($C \mapsto \zeta_3, \sigma \mapsto -1$) factoring through $G_k$ and $\psi_k = \rho_k|_{S_k}$ of order `3`, kernel $K_\psi = \ker(\psi_k)$ ($S_k = K_\psi \rtimes \langle C \rangle$, $[S_k : K_\psi] = 3$).

### Step 1 — Valuation Scaling & Repair of `B2010` (`Unconditional for $1 \le m < k/2$`)
Let $m = v_3(x_0)$.
- **Why $2m \ge k$ is impossible:** If $2m \ge k$, then $x_i x_j \equiv 0 \pmod{3^k}$ on $\mathcal{O}_k$, so $\sigma(x, y, z) = (y, x, -z \bmod 3^k)$ and $\mathcal{O}_k$ is the `8`-point cube $\{(\pm x_0, \pm x_0, \pm x_0)\}$ with $G_k \cong S_4$. Because $S_4^{\text{ab}} \cong C_2$ has no order-3 quotient, $\rho_k$ cannot factor (`accounting for all 4 excluded 8-point orbits at mod 243: (27,27,27), (54,54,54), (81,81,81), (108,108,108)`).
- **Why `B2010`'s literal `mod 27` must be replaced by $\bmod\, 3^{2m+1}$:** When $1 \le m < k/2$, writing $x_i = 3^m u_i$ gives $\sigma(3^m u_1, 3^m u_2, 3^m u_3) = 3^m(u_2, u_1, 3^m u_1 u_2 - u_3 \bmod 3^{k-m})$. Modulo $3^{m+1}$ (which is `mod 27` when $m = 2$!), $3^{2m} \equiv 0 \pmod{3^{m+1}}$, collapsing $\mathcal{O}_k$ to the `8`-point cube $S_4$ where $\rho$ does not factor. The first non-cube level where the quadratic term $3^{2m} u_1 u_2$ acts is **$\bmod\, 3^{2m+1}$**, where $u_i \pmod{3^{m+1}}$ has fixed middle digits $(b_1, b_2, b_3) = (b_0, b_0, b_0)$ and top digit transforming identically to `(3, 3, 3)` or `(3, 3, 12) mod 27` (`72` points, $|G_{\text{base}}| = 216$, $|S_{\text{base}}| = 3$, quotient $C_3 \times S_3$ of order `18`).
- **Inflation (`E1` for all $k \ge 2m+1$):** Because $\rho$ is uniquely determined on $(C, \sigma)$ and already factors through $G_{\text{base}}$ at $\bmod\, 3^{2m+1}$, $\rho_k = \rho_{\text{base}} \circ \pi$, forcing $N = \ker(G_k \to G_{\text{base}}) \le \ker(\rho_k)$ and $K_\psi = S_k \cap N$. Every $\chi_0 \in \mathrm{Irr}(G_{\text{base}})$ inflates to $\tilde{\chi} = \chi_0 \circ \pi \in \mathrm{Irr}(G_k)$ with $m_k(\tilde{\chi}) = m_{\text{base}}(\chi_0)$, $m'_k(\tilde{\chi}) = m'_{\text{base}}(\chi_0)$, and unchanged $\dim_0$. Hence `B2009`'s six exceptions on $C_3 \times S_3$ appear in $\mathrm{Irr}(G_k)$ for every $k \ge 2m+1$, contributing $1^2 + 1^2 + (-1)^2 + (-1)^2 + 1^2 + (-1)^2 = 6$ to $\sum_{\chi \in \mathrm{Irr}(G_k)} (m_k(\chi) - m'_k(\chi))^2$.

### Step 2 — Exact Burnside–Mackey Sum-of-Squares Identity (`Unconditional for all $k \ge 3$`)
Why did the `AX-L1` $K_\psi$-projector alone stop short? At `mod 81` ($m=1, k=4$), $|S_4| = 3$ so $K_\psi = \{1\}$: all `85` irreps (`including 66 non-trivial on N_{4->3}`) satisfy $V_\chi^{K_\psi} \neq 0$, yet all `66` still pair with $m = m'$. The exact reason is Burnside–Mackey orthogonality:

Let $\Pi = \mathrm{Ind}_{S_k}^{G_k}(1_{S_k})$ ($\Pi(g) = |\mathrm{Fix}_{\mathcal{O}_k}(g)|$). Since $\psi_k = \rho_k|_{S_k}$ is the restriction of global $\rho_k$, $\mathrm{Ind}_{S_k}^{G_k}(\psi_k) = \rho_k \otimes \Pi$, so $\Delta := \mathrm{Ind}_{S_k}^{G_k}(1_{S_k} - \psi_k) = (1 - \rho_k)\Pi$. Using $|1 - \psi_k(s)|^2 = 0$ on $K_\psi$ and $3$ on $S_k \setminus K_\psi$, together with Burnside's lemma on $S_k$ and $K_\psi$ ($|S_k| = 3|K_\psi|$):

$$\sum_{\chi \in \mathrm{Irr}(G_k)} \big(m_k(\chi) - m'_k(\chi)\big)^2
  = \langle \Delta, \Delta \rangle_{G_k}
  = \frac{3}{|S_k|} \sum_{s \in S_k \setminus K_\psi} |\mathrm{Fix}_{\mathcal{O}_k}(s)|
  = 3\Big(|\mathcal{O}_k / S_k| - \tfrac{1}{3}|\mathcal{O}_k / K_\psi|\Big)
  = 2 \times \big|\mathrm{Fix}_{S_k / K_\psi}\!\big(\mathcal{O}_k / K_\psi\big)\big|.$$

### Step 3 — Sign-Weighted Central Translation $T_\delta$ (`Unconditional Proof of $\ge 3$ Singletons for $k \ge 2m+1$`)
For $m = v_3(p_0) \ge 1$ and $k \ge 2m+1$, every $p = (3^m u_1, 3^m u_2, 3^m u_3) \in \mathcal{O}_k$ has well-defined cube signs $\varepsilon_i(p) = (u_i \bmod 3) \in \{\pm 1\}$. Define

$$T_\delta(x, y, z) = \big(x + 3^{k-1}\delta\,\varepsilon_1,\;\; y + 3^{k-1}\delta\,\varepsilon_2,\;\; z + 3^{k-1}\delta\,\varepsilon_3\big) \pmod{3^k}, \qquad \delta \in \{0, 1, 2\}.$$

Because $3 \mid x, y \implies 3^{k-1} x \equiv 3^{k-1} y \equiv 0 \pmod{3^k}$ and $\varepsilon(\sigma(p)) = (\varepsilon_2, \varepsilon_1, -\varepsilon_3)$, $T_\delta$ commutes identically with **both** $C$ and $\sigma$, hence with all of $G_k$! Moreover, $T_0(p_0), T_1(p_0), T_2(p_0)$ are the `3` $C$-fixed points $\{q_0, q_1, q_2\} = \mathrm{Fix}_C(\mathcal{O}_k)$ (`e.g. (3,3,3), (246,246,246), (489,489,489) at mod 729`). Since $T_\delta$ is $G_k$-equivariant, $\mathrm{Stab}_{G_k}(q_0) = \mathrm{Stab}_{G_k}(q_1) = \mathrm{Stab}_{G_k}(q_2) = S_k$: **`{q_0}`, `{q_1}`, `{q_2}` are always `3` singleton $C$-fixed $K_\psi$-orbits (`[1, 1, 1]`), and $|\mathrm{Fix}_{\mathcal{O}_k}(s)|$ is a positive multiple of `3` for every $s \in S_k$.**

---

## 3. Exact Isolation of Steps Where Computation Stands In (`M73` Audit)

Combining Steps 1–3, the all-$k$ claim reduces with zero loss to two explicit propositions whose computational vs. proved status is completely transparent:

| Step | Precise Mathematical Statement | Proved Unconditionally or Standing on Computation? | Tested Against `mod 243` & `mod 729` |
| :--- | :--- | :--- | :--- |
| **Step C1** (`v_3(p_0) \ge 1`) | No orbit $\mathcal{O}_k$ ($k \ge 3$) with $C$-fixed point $p_0 = (x_0, x_0, x_0)$ and $3 \nmid x_0$ ($v_3(p_0) = 0$) has $\rho_k$ factoring through $G_k$. | **Computation above $k = 5$** (exhaustively verified at $k = 3, 4, 5$: `0` orbits with $v_3 = 0$ factor $\rho_k$; `2m >= k` is proved impossible for all $k$). | **`24 / 24`** `(a)` orbits at `mod 243` have $v_3 \in \{1, 2\}$ (`18` at $v_3=1$, `6` at $v_3=2$). |
| **Step C2** (`No extra fixed points on K_\psi C`) | On every $1 \le m < k/2$ `(a)` orbit, $|\mathrm{Fix}_{S_k / K_\psi}(\mathcal{O}_k / K_\psi)| = 3$ — equivalently, **every element $s \in S_k \setminus K_\psi$ fixes only the `3` points $\mathrm{Fix}_C(\mathcal{O}_k)$** (`|\mathrm{Fix}_{\mathcal{O}_k}(s)| = 3`). | **Proved for $|K_\psi| = 1$** (`all mod 27, all mod 81, and all k = 2m+1, 2m+2 rescaled orbits`, where $S_k = \langle C \rangle$!). **Computation for $|K_\psi| \ge 3$ ($k \ge 2m+3$)**, verified through $k = 6$ (`mod 729`) on `(3, 3, 3)`. | **`24 / 24`** at `mod 243` (`Fix_counts = [3,3,3,3,3,3]`) **AND `True` at `mod 729`** on `(3,3,3)` (`|K_\psi|=729`, `3,888` $K_\psi$-orbits, **`3` fixed `[1, 1, 1]`**). |

### Where It Could Fail First & Exactly What to Compute There
- **Smallest untested cases:**
  1. For **Step C2** on `(3, 3, 3)` (`omega's orbit`): **`k = 7` (`mod 2,187`, $|\mathcal{O}_{2187}| = 472,392$)** — or at **`k = 6` (`mod 729`)** on the other `52,488`-point `(a)` orbits (`e.g. (3, 3, 12)`).
  2. For **Step C1** (`ruling out v_3(p_0) = 0`): **`k = 6` (`mod 729`)** on diagonal seeds $(x_0, x_0, x_0)$ with $3 \nmid x_0$.
- **What single number decides Step C2 at any level $3^k$ (without building a character table or diagonalizing matrices):**
  Compute $K_\psi = \mathrm{Stab}_{\ker(G_k \to G_{\text{base}})}(p_0)$ by joint Schreier–Sims on $\mathcal{O}_k \sqcup \mathcal{O}_{\text{base}}$ and count **$|\mathrm{Fix}_C(\mathcal{O}_k / K_\psi)|$**: the exceptions are `B2009`'s six **if and only if** that integer equals **`3`** (any value $> 3$ immediately refutes the claim at that orbit!).

---

## 4. Complete Table (`24` `(a)` Orbits at `mod 243` + `(3, 3, 3)` at `mod 729`)

| Level | Orbits (Count & Seeds) | `\|O\|` | `v_3(p_0)` | Literal `mod 27` (`pts`, `rho`) | Intrinsic Base Mod | `\|G\|` | `\|S\|` | `\|K_psi\|` | `\|O / K_psi\|` | `\|Fix_C(O / K_psi)\|` | `B2009`'s Six Only? |
| :--- | :--- | ---: | ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `mod 243` | `6` rescaled orbits: `(9,9,9), (9,9,90), (18,18,18), (18,18,99), (36,36,36), (36,36,117)` | `72` | `2` | `8`, **`False`** | `243` | `216` | `3` | `1` | `72` | **`3`** | **`True` (`6/6`, GAP)** |
| `mod 243` | `18` `"5832 leaf 0"` orbits (`(3,3,3)` .. `(3,3,120)`) | `5,832` | `1` | `72`, `True` | `27` | `52,488` | `9` | `3` | `2,592` | **`3`** | **`True` (`18/18`, GAP)** |
| `mod 729` | `(3, 3, 3)` (`omega's orbit`, $C$-fixed `(3,3,3), (246,246,246), (489,489,489)`) | `52,488` | `1` | `72`, `True` | `27` | `114,791,256` | `2,187` | `729` (`ab, exp 9`) | `3,888` | **`3`** (`[1, 1, 1]`) | **`True` (exact Burnside–Mackey)** |

0 of 19.
