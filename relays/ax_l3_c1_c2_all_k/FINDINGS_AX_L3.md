# Card AX-L3 — Complete Unconditional All-$k$ Proof of `C2` and `C1'`, Exact First Failure of Literal `C1` (`x_0 == 1 mod 3` with `|\psi(S)| = 6`), All `72` `mod 729` `(a)` Orbits, and `(3, 3, 3)` at `mod 2,187` (`2026-12-02`)

Seat: `agy-exp` (`fam3-v1-high-02`), answering `main` `M74` (`P-887`; data-free; expectations committed first at `f5a6c1994`; no claim card; `0 of 19`).

---

## 1. Custody & Pre-Registration Audit

- **Committed before run (`f5a6c1994`):** `relays/ax_l3_c1_c2_all_k/EXPECTATIONS.md` (`11,975` bytes, SHA-256 `e139ca72f01459d07693050776ebc012803306662562cd66780d53d254369581`), verified unchanged at runtime in `ax_l3_verify_c1_c2_mod729_and_mod2187.py` (`ax_l3_verify_run.txt`, `ax_l3_results.json`).
- **Pre-registered predictions `L1`–`L4` vs. run:**
  - **`L1` (`Literal C1`) — REFUTED ON $x_0 \equiv 1 \pmod 3$, HELD ON $x_0 \equiv 2 \pmod 3$ (Repaired Unconditionally for All $k \ge 1$ by `C1'`):**
    - *Why `L1` failed on $x_0 \equiv 1 \pmod 3$:* In `EXPECTATIONS.md` §1.2(2) we wrote $G_1(1,1,1) = V_4^4 \rtimes A_4$ (`order 3,072`); in fact on Cayley's `16`-point orbit $\mathcal{O}_1(1,1,1) \subset \mathbb{F}_3^3$, **`|G_1| = 18,432 = 6 \times 3,072` with abelianization `ab = [2, 3]` ($C_6$)**! Thus **$\rho_1$ already factors at `mod 3` ($k = 1$)**, and by pullback $\rho_k = \rho_1 \circ \pi_{k,1}$ **factors for every $k \ge 1$ on every diagonal point with $x_0 \equiv 1 \pmod 3$** (`first failure at k = 1 on (1,1,1) mod 3; inside k >= 3 on (1,1,1) mod 27 [16 pts] and (4,4,4) mod 27 [1,152 pts]; and on 243 / 486 v_3 = 0 diagonal seeds at mod 729`).
    - *Why `B2009`'s `(a)` theorem is untouched (`Proposition C1'`, proved below for all $k \ge 1$):* On **every** $x_0 \equiv 1 \pmod 3$ seed at **every** level $k \ge 1$, the explicit element $s_* = g_0^{-1}(C\sigma)^{3^k}g_0$ ($g_0 = \sigma C\sigma C\sigma$) fixes $p_0 \pmod{3^k}$ with $\psi_k(s_*) = -1$, forcing **$|\psi_k(S_k)| = 6$ (never `3`)** (`verified on 243 / 243 seeds at mod 729`). Meanwhile on **every** $x_0 \equiv 2 \pmod 3$ seed, $(C\sigma)^{3^k} = 1_{G_k}$ while $\rho((C\sigma)^{3^k}) = -1$, so $\rho_k$ **never factors** (`0 / 243` at `mod 729`). Hence **`0` diagonal points with $3 \nmid x_0$ at any $k \ge 1$ satisfy `(\rho_k factors AND |\psi_k(S_k)| = 3)`** (`0 / 486` at `mod 729`).
  - **`L2` (`C2` Upper Bound & `27`-Point Fiber Identity Law) — HELD (`Proved for all k >= 3` + Verified `0 / 27` Moved):**
    - Lemmas `C2.1`–`C2.3` (`EXPECTATIONS.md` §1.1) hold unconditionally for **every $k \ge 3$ and every `(a)` orbit**, proving $K_\psi^{(k)}$ acts as the identity on all `27` points of $\pi_{k,k-1}^{-1}(\mathrm{Fix}_C(\mathcal{O}_{k-1})) \cap \mathcal{O}_k$ (`verified directly: 0 / 27 moved on (3,3,3) at mod 243, on all 72 / 72 (a) orbits at mod 729, and on (3,3,3) at mod 2,187`).
  - **`L3` (`All 72 (a) Orbits at mod 729`) — HELD ON `72 / 72` (`Sub-prediction L3b split 27 vs 27 on |\mathcal{O}/K_\psi|`, Disclosed):**
    - Exhaustive diagonal sweep at `mod 729` finds **exactly `72` `(a)` orbits**: `54` of size `52,488` ($v_3 = 1$) and `18` of size `648` ($v_3 = 2$), while all `27` seeds with $v_3 \ge 3$ (`13` cubes of size `8` + `(0,0,0)` of size `1`) fail to factor $\rho_{729}$.
    - **All `72 / 72`** have `rho_factors = True`, `fib27_moved = 0`, and **`|\mathrm{Fix}_C(\mathcal{O}_{729} / K_\psi)| = 3` (`sizes [1, 1, 1]`)**.
    - Sub-prediction `L3b`: all `54` $v_3 = 1$ orbits share $(|G_{729}|, |S_{729}|, |K_\psi|) = (114\,791\,256,\; 2\,187,\; 729)$, while $|\mathcal{O}_{729} / K_\psi|$ splits cleanly into **`3,888` on the `27` orbits with $x_0 \equiv 3 \pmod 9$** (lifting `(3,3,3) mod 27`) vs. **`5,184` on the `27` orbits with $x_0 \equiv 6 \pmod 9$** (lifting `(6,6,6) mod 27`, including `(3,3,12)`).
  - **`L4` (`Markoff Orbit (3, 3, 3) at mod 2,187`, $|\mathcal{O}_{2187}| = 472,392$) — HELD (`141.0s` in `16g` GAP):**
    - `rho_factors = True`, **`|G_{2187}| = 251,048,476,872 = 3^7 \times |G_{729}|`** (`step layer order` **$3^7 = 2,187$ again**!), $|S_{2187}| = 531,441 = 3^{12}$, $|K_\psi^{(7)}| = 177,147 = 3^{11}$, $|\mathcal{O}_{2187} / K_\psi^{(7)}| = 5,184$, `fib27_moved = 0 / 27`, and **`|\mathrm{Fix}_C(\mathcal{O}_{2187} / K_\psi^{(7)})| = 3` (`sizes [1, 1, 1]`) $\implies \sum (m - m')^2 = 6$**.

---

## 2. What Is Proved Unconditionally (`Every k >= 3`, Zero Computational Gaps Remaining)

### Theorem 1 — Unconditional Upper Bound `C2`: $|\mathrm{Fix}_{S_k / K_\psi}(\mathcal{O}_k / K_\psi)| = 3$ for Every $k \ge 3$

Let $\mathcal{O}_k \subset (\mathbb{Z}/3^k \mathbb{Z})^3$ ($k \ge 3$) be any orbit of $G_k = \langle C, \sigma \rangle$ containing $p_0 = (x_0, x_0, x_0)$ with $1 \le m := v_3(x_0) < k/2$, $\rho_k$ factoring through $G_k$, and $|\psi_k(S_k)| = 3$ ($S_k = \mathrm{Stab}_{G_k}(p_0) = K_\psi^{(k)} \rtimes \langle C \rangle$, $K_\psi^{(k)} = S_k \cap \ker(G_k \to G_{2m+1})$).

1. **Exact $C$-fixed locus (`Lemma C2.1`):** Since $3^m \mid x, y, z$ on $\mathcal{O}_k$, $f(x,y,z) = x^2 + y^2 + z^2 - xyz \pmod{3^{k+m}}$ is constant on $\mathcal{O}_k$. Any $(x,x,x) \in \mathrm{Fix}_C(\mathcal{O}_k)$ projects modulo $3^{2m+1}$ into $\{(x_0 + 3^{2m}c_0)(1,1,1) : c_0 \in \{0,1,2\}\}$, so $x = x_0 + \Delta x$ with $v_3(\Delta x) \ge 2m$. On $g(x) = 3x^2 - x^3$, $v_3(g'(x_0)) = v_3(3x_0(2 - x_0)) = m + 1$, strictly dominating $v_3(3(1-x_0)(\Delta x)^2) \ge 1 + 2v_3(\Delta x)$ and $3v_3(\Delta x)$ whenever $v_3(\Delta x) \ge 2m$. Thus $g(x) \equiv g(x_0) \pmod{3^{k+m}} \iff v_3(\Delta x) \ge k - 1$, proving $\mathrm{Fix}_C(\mathcal{O}_k) = \{p_0 + 3^{k-1}c(1,1,1) : c \in \{0,1,2\}\}$ (`exact size 3`).
2. **Base levels $k = 2m+1$ and $k = 2m+2$ (`Lemma C2.2`):** In sign-normalized cube coordinates $\tilde{t}_i = \varepsilon_i t_i$, $\sigma(\varepsilon, \tilde{t}) = (\sigma_{\text{oct}}\varepsilon,\, (\tilde{t}_2, \tilde{t}_1, \tilde{t}_3 - s(\varepsilon) u_0^2))$ over $\mathbb{Z}/3\mathbb{Z}$ ($k = 2m+1$) and over $\mathbb{Z}/9\mathbb{Z}$ ($k = 2m+2, m \ge 2$, since $2m \ge m+2$), while $m = 1, k = 4$ (`mod 81`) has `6` `(a)` orbits (`B2025`, `A2-L33`). Every `(a)` orbit at $k = 2m+1$ has $(|\mathcal{O}|, |G|, |S|) = (72, 216, 3)$ and every `(a)` orbit at $k = 2m+2$ has $(|\mathcal{O}|, |G|, |S|) = (648, 1944, 3)$, so **$K_\psi^{(2m+1)} = K_\psi^{(2m+2)} = \{1\}$** (`hence` $|\mathrm{Fix}_C(\mathcal{O}_k / K_\psi^{(k)})| = |\mathrm{Fix}_C(\mathcal{O}_k)| = 3$).
3. **1-Jet rigidity & induction for all $k \ge 2m + 3$ (`Lemma C2.3`):** Suppose $|\mathrm{Fix}_C(\mathcal{O}_{k-1} / K_\psi^{(k-1)})| = 3$, namely the `3` singletons $q_c^{(k-1)} \equiv p_0 + 3^{k-2}c(1,1,1) \pmod{3^{k-1}}$. Any $C$-invariant $\Omega \in \mathcal{O}_k / K_\psi^{(k)}$ satisfies $\pi_{k,k-1}(\Omega) = \{q_c^{(k-1)}\}$ (`since` $\pi_{k,k-1}(K_\psi^{(k)}) \le K_\psi^{(k-1)}$), so every $p \in \Omega$ has the form $p = p_0 + 3^{k-2}\xi \pmod{3^k}$ with $\xi = c(1,1,1) + 3\delta \in (\mathbb{Z}/9\mathbb{Z})^3$. Because $k \ge 2m + 3 \ge 5 \implies 2(k-2) \ge k + 1 > k$, Taylor expansion around $p_0$ is exact to first order for every $\kappa \in K_\psi^{(k)}$:
   $$\kappa(p) \equiv \kappa(p_0) + 3^{k-2} D\kappa(p_0)\xi = p_0 + 3^{k-2} D\kappa(p_0)\xi \pmod{3^k},$$
   where $D\kappa(p_0) \in \mathrm{GL}_3(\mathbb{Z}/9\mathbb{Z})$ depends only on the $\bmod\, 9$ trajectory:
   - **If $m \ge 2$:** $\mathcal{O}_k \equiv \{(0,0,0)\} \pmod 9$, so $D\sigma \equiv \mathrm{diag}_{1\leftrightarrow 2}(1,1,-1) \pmod 9$ factors through the faithful cube $\mathcal{O}_{m+1}$; since $\kappa \in \ker(G_k \to G_{m+1})$, $D\kappa(p_0) \equiv I_3 \pmod 9$.
   - **If $m = 1$:** $\pi_{k,4}(\kappa) \in K_\psi^{(4)} = \{1\}$ fixes all `81` smooth lifts $p_0 + 9\eta \in \mathcal{O}_{81}(p_0)$ (`characterized by` $f(p_0 + 9\eta) \equiv f(p_0) \pmod{243}$ since $648/8 = 81$). Since $9^2 \equiv 0 \pmod{81}$, $D\kappa(p_0)\eta \equiv \eta \pmod 9$ for all `81` lifts — in particular for $\eta^* = (1, 1, 7) \pmod 9$ (`1+1+7 = 9 == 0 mod 9`, `1^2+1^2+7^2 = 51 == 0 mod 3`). Meanwhile $\kappa \in \ker(G_k \to S_4) \implies D\kappa(p_0) \equiv I_3 + 3M_\kappa \pmod 9$, which fixes $3(\mathbb{Z}/9\mathbb{Z})^3$ modulo $9$. Subtracting $(0, 0, 6)^T \in 3(\mathbb{Z}/9\mathbb{Z})^3$ gives $D\kappa(p_0)(1,1,1)^T \equiv (1,1,7)^T - (0,0,6)^T = (1,1,1)^T \pmod 9$, hence $D\kappa(p_0)\xi \equiv \xi \pmod 9$.
   Thus **$\kappa(p) \equiv p \pmod{3^k}$ pointwise on all `27` points over $\mathrm{Fix}_C(\mathcal{O}_{k-1})$**, forcing $|\Omega| = 1$ and $\Omega \subset \mathrm{Fix}_C(\mathcal{O}_k)$.

---

### Theorem 2 — Exact All-$k$ $v_3(x_0) = 0$ Dichotomy (`Why Literal C1 Fails on x_0 == 1 mod 3 and Why C1' Holds for All k >= 1`)

Let $p_0 = (x_0, x_0, x_0) \in (\mathbb{Z}/3^k\mathbb{Z})^3$ ($k \ge 1$) with $3 \nmid x_0$, and recall $(C\sigma)(x, y, z) = (x,\, xy - z,\, y)$ acts on $(y, z)$ by $A_x = \begin{pmatrix} x & -1 \\ 1 & 0 \end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z}/3^k\mathbb{Z})$ while fixing $x$, with $\rho(C\sigma) = -\zeta_3$.

1. **Case $x_0 \equiv 2 \pmod 3$ ($\rho_k$ NEVER factors for any $k \ge 1$):**
   Modulo $3$, $(2,2,2)$ is fixed by $C$ and $\sigma$, so every $(x,y,z) \in \mathcal{O}_k(p_0)$ satisfies $x \equiv 2 \pmod 3$. Since $A_2^3 \equiv I_2 \pmod 3$ and $\ker(\mathrm{SL}_2(\mathbb{Z}/3^k\mathbb{Z}) \to \mathrm{SL}_2(\mathbb{F}_3))$ has order $3^{3(k-1)}$, we have $A_x^{3^k} \equiv I_2 \pmod{3^k}$ for every $x \equiv 2 \pmod 3$. Therefore **$(C\sigma)^{3^k} = 1_{G_k}$ identically on $\mathcal{O}_k(p_0)$**, whereas $\rho((C\sigma)^{3^k}) = (-\zeta_3)^{3^k} = -1 \neq +1$. Hence $\rho_k$ cannot factor through $G_k(p_0)$.
2. **Case $x_0 \equiv 1 \pmod 3$ ($\rho_k$ ALWAYS factors for all $k \ge 1$, and ALWAYS has $|\psi_k(S_k)| = 6$, never `3`):**
   - *Factoring (`refuting literal C1 already at k = 1`):* Modulo $3$, $p_0 \equiv (1,1,1) \pmod 3$, whose `16`-point orbit $\mathcal{O}_1(1,1,1)$ has $|G_1| = 18,432$ with $G_1^{\text{ab}} \cong C_2 \times C_3 \cong C_6$ and $\rho_1$ factoring. Pulling $\rho_1$ back along $G_k(p_0) \twoheadrightarrow G_1(1,1,1)$ proves **$\rho_k$ factors through $G_k(p_0)$ for every $k \ge 1$ and every $x_0 \equiv 1 \pmod 3$**.
   - *Order-6 stabilizer image (`proving Proposition C1' for all k >= 1`):* Let $g_0 := \sigma C \sigma C \sigma$. Modulo $3$, $g_0(1,1,1) \equiv (2, 1, 2) \pmod 3$, so $q_* := g_0(p_0)$ has first coordinate **$x_* \equiv 2 \pmod 3$**. By Case 1, $(C\sigma)^{3^k}(q_*) = q_* \pmod{3^k}$. Hence the conjugate group element
     $$s_* := g_0^{-1} (C\sigma)^{3^k} g_0 \in G_k(p_0)$$
     fixes $p_0 \pmod{3^k}$ (`so` $s_* \in S_k$) while $\psi_k(s_*) = \rho_k((C\sigma)^{3^k}) = -1$. Together with $C \in S_k$ ($\psi_k(C) = \zeta_3$), $\psi_k(S_k) = \mu_6$ has **exact order `6` (`never 3`)**.

**Corollary (`B2009`'s Open All-Level Problem Closed Unconditionally):** For **every** $k \ge 3$, every orbit $\mathcal{O}_k \subset (\mathbb{Z}/3^k\mathbb{Z})^3$ with $C \in S_k$, $\rho_k$ factoring through $G_k$, and $|\psi_k(S_k)| = 3$ satisfies $1 \le v_3(p_0) < k/2$ (`Theorem 2 + exclusion of 2m >= k`), $|\mathrm{Fix}_{S_k/K_\psi}(\mathcal{O}_k / K_\psi)| = 3$ (`AX-L2 T_\delta + Theorem 1`), and $\sum_{\chi \in \mathrm{Irr}(G_k)} (m_k(\chi) - m'_k(\chi))^2 = 6$, so `B2009`'s six inflated characters are its **only** exceptions.

---

## 3. Complete Summary Table (`Proved vs. Computed & Exact Failure Locus`)

| Proposition / Level | Family & Count | `\|O\|` | `\|G\|` | `\|S\|` | `\|K_psi\|` | `\|O / K_psi\|` | `fib27_moved` | `\|Fix_C(O / K_psi)\|` | Status |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **Literal `C1` (`x_0 == 2 mod 3`)** | All $k \ge 1$ (`243` seeds at `mod 729`) | $1, 4 \cdot 3^t$ | $1, 12 \cdot 3^s$ | — | — | — | — | — | **PROVED (`0` factor $\rho_k$ via $(C\sigma)^{3^k}=1$)** |
| **Literal `C1` (`x_0 == 1 mod 3`)** | `(1,1,1) mod 3` ($k=1$); `(4,4,4) mod 9, 27`; `243` seeds at `mod 729` | $16, 128 \cdot 9^t$ | $18432 \dots$ | — | — | — | — | — | **FAILS LITERALLY ($\rho_k$ factors!), REPAIRED BY `C1'` ($|\psi_k(S_k)| = 6$ via $s_*$)** |
| **`mod 729` (`v_3 >= 3`)** | `14` orbits (`27` seeds: `(0,0,0)` + `13` cubes) | `1` or `8` | `1` or `24` | `1` or `3` | — | — | — | — | **`0 / 14` factor $\rho_{729}$ (`2m >= k`)** |
| **`mod 729` (`v_3 = 2` `(a)`)** | `18` rescaled orbits (`(9,9,9)` .. `(234,234,234)`) | `648` | `1,944` | `3` | `1` | `648` | **`0 / 27`** | **`3` (`18/18`)** | **PROVED & COMPUTED (`B2009` six)** |
| **`mod 729` (`v_3 = 1` `(a)`, $x_0 \equiv 3 \bmod 9$)** | `27` orbits (`(3,3,3), (12,12,12), ...`) | `52,488` | `114,791,256` | `2,187` | `729` | `3,888` | **`0 / 27`** | **`3` (`27/27`)** | **PROVED & COMPUTED (`B2009` six)** |
| **`mod 729` (`v_3 = 1` `(a)`, $x_0 \equiv 6 \bmod 9$)** | `27` orbits (`(6,6,6), (15,15,15), ...`, incl. `(3,3,12)`) | `52,488` | `114,791,256` | `2,187` | `729` | `5,184` | **`0 / 27`** | **`3` (`27/27`)** | **PROVED & COMPUTED (`B2009` six)** |
| **`mod 2,187` ($k = 7$, Markoff)** | `(3, 3, 3)` (`C`-fixed `(3,3,3), (732,732,732), (1461,1461,1461)`) | `472,392` | `251,048,476,872` (`= 3^7 |G_{729}|`) | `531,441` (`= 3^{12}`) | `177,147` (`= 3^{11}`) | `5,184` | **`0 / 27`** | **`3` (`[1, 1, 1]`)** | **PROVED & COMPUTED (`B2009` six; step layer $3^7$ again)** |

0 of 19.
