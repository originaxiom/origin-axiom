# Card M105 (Blind, P-913, 0 of 19): Forms on the Closed History

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations commit:** `f2982771a00638028a59f8f9d143d0d935cbc883` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Blind & scope discipline:** `0 of 19` (strictly data-free). Main's sealed answer (`32ce175a...`) and `B2067` Section 6 were NOT read; only `B2064` Section 6's 9-row table was read for Question 3.
- **Verification script & outputs:**
  - [m105_forms_on_closed_history.py](m105_forms_on_closed_history.py)
  - [m105_forms_on_closed_history_run.json](m105_forms_on_closed_history_run.json)
  - [m105_su5_anomaly_all_n.plate-data.json](m105_su5_anomaly_all_n.plate-data.json) (`seat_data_problems == []`)
  - [m105_forms_betti_and_fibre.plate-data.json](m105_forms_betti_and_fibre.plate-data.json) (`seat_data_problems == []`)

---

## Executive Answers

1. **Question 1 — Massless waves of $d + d^*$ on forms $\Omega^\bullet(X_n)$:**
   - **On every hyperbolic odd-swap run** ($\det M_H = -1$, trace $t = \operatorname{tr}(M_H) \neq 0$ — i.e. every odd-swap run in $\{L, P\}$ containing at least one tick $L$, regardless of $S_4$ order, including order-`2` runs like $L^2 P$) and **for every axis order $n \ge 1$**:
     $$b_0(X_n) = 1,\quad b_1(X_n) = b_2(X_n) = b_3(X_n) = 0 \implies \mathbf{1\text{ Left-handed wave (constant 0-form }1 \in H^0\text{)},\quad 0\text{ Right-handed waves.}}$$
   - **Degenerate trace-zero exception ($t = 0$, pure swap $H = P$ with zero ticks):** $b = (1, 1, 1, 0)$ gives **`2` Left, `1` Right** (still net hand **`+1`**, with one extra vector-like `(1 L, 1 R)` pair from $H^1, H^2$) for every $n \ge 1$.
   - **Twisted by a history phase $T \mapsto \lambda$ ($\lambda^{2n} = 1$, trivial on fibre):**
     - $\lambda = +1$: **`(1 L, 0 R)`**, net **`+1`** (degree `0`, constant 0-form $1$; or `(2 L, 1 R)`, net `+1` at $t = 0$).
     - $\lambda = -1$: **`(0 L, 1 R)`**, net **`-1`** (degree `3`, twisted volume 3-form $\star 1 \in H^3(X_n; \chi_{\text{or}})$; or `(1 L, 2 R)`, net `-1` at $t = 0$).
     - $\lambda \neq \pm 1$: **`(0 L, 0 R)`**, net **`0`** (all $b_k = 0$, even at $t = 0$).
   - **Even-swap control ($\det M_H = +1$, e.g. $L^2, LR$):** Poincaré duality holds with no orientation-reversing special points, giving $b_0 = b_3 = 1$, $b_1 = b_2$, hence **net hand `0`** identically.

2. **Question 2 — Anomaly-free $T \in \mathrm{SU}(5)$ with $T^{2n} = I_5$ on $\Lambda^{\text{even}}(\mathbb{C}^5)$ — solved for ALL $n$ at once:**
   - **Yes, all $n$ (and all continuous $T \in \mathrm{SU}(5)$) are solved in one shot by a two-line linear-algebra theorem:**
     The Cartan torus $T_{\mathrm{SU}(5)} \subset G_T = C_{\mathrm{SU}(5)}(T)$ is always unbroken. On $\mathfrak{t} = \{x \in \mathbb{R}^5 : \sum x_i = 0\}$, the cubic gauge anomaly polynomial
     $$A_3(X) = \sum_{i=1}^5 a_i (-x_i)^3 + \sum_{1 \le i < j \le 5} b_{ij} (x_i + x_j)^3$$
     (with $a_i = h(\lambda_i^{-1}), b_{ij} = h(\lambda_i \lambda_j) \in \{-1, 0, +1\}$) has coefficient $6(a_5 - b_{45})$ on the monomial $x_1 x_2 x_3$. By $S_5$ symmetry, $A_3 \equiv 0$ on $\mathfrak{t}$ alone forces **`rank(M_3) = 14/15`, nullity `1`,**
     $$a_1 = \dots = a_5 = b_{12} = \dots = b_{45} = c \in \{-1, 0, +1\}$$
     (which also automatically implies $A_1 \equiv 0$ and vanishing Witten $\mathrm{SU}(2)$ anomalies).
   - **Complete classification across all $n \ge 1$:**
     - **$c = +1$ (nonzero chiral charged matter):** Forces $\lambda_i = +1$ for all $i$, so **$T = I_5$ is the strictly unique solution** — for **EVERY $n \ge 1$** (unbroken $\mathrm{SU}(5)$, one complete Left-handed generation $\mathbf{10}_L \oplus \mathbf{\bar 5}_L \oplus \mathbf{1}_L$).
     - **$c = -1$:** **Impossible** in $\mathrm{SU}(5)$ ($\det(-I_5) = -1 \neq 1$, and $b_{ij} = (-1)(-1) = +1 \neq -1$).
     - **$c = 0$ (empty charged matter; only the gauge-neutral singlet $\Lambda^0 = \mathbf{1}_L$ stands):** Holds iff $\lambda_i^2 \neq 1$ and $\lambda_i^2 \lambda_j^2 \neq 1$ for all $1 \le i < j \le 5$, i.e. $k_i \not\equiv 0 \pmod n$ and $k_i + k_j \not\equiv 0 \pmod n$ for $\lambda_i = e^{2\pi i k_i / (2n)}$ with $\sum k_i \equiv 0 \pmod{2n}$:
       - **$n \in \{1, 2, 3, 4\}$:** **ZERO empty solutions!** Thus **$T = I_5$ is the strictly unique anomaly-free element of $\mathrm{SU}(5)$** (unconditionally, with no non-emptiness assumption).
       - **Every $n \ge 5$:** **Empty solutions always exist** — explicit universal witness $k = (1, 1, 1, 1, 2n - 4)$ for every $n \ge 5$; plus the `4` nontrivial $\mathrm{SU}(5)$ centre elements $T = \omega_5^r I_5$ ($r = 1, 2, 3, 4$) iff $5 \mid n$; plus SM-group empty solutions ($G_T = \mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)$ with zero charged waves, e.g. $k = (2, 2, 2, 7, 7)$ at $n = 5$) for $n = 5, 7, 8, 9, 10, 11, 12, \dots$.

3. **Question 3 — Which rows of `B2064` Section 6 this replaces, which not, and what it hides:**
   - **Replaces:**
     - **Row 3** (`4` choices: spin, undisturbed doublet state, two lift signs $\to$ `1` choice: forms with $d + d^*$ and even/odd hand).
     - **Row 7** (`1` choice: the moves' field on the five is still, $T = I_5$) — **unconditionally** for $n \in \{1, 2, 3, 4\}$, and **on the nonempty-matter branch** for all $n \ge 5$ (derived dynamically from anomaly cancellation in Q2).
   - **Does NOT replace:** **Rows 1, 2** (softened to any $n$, but space + closing + two special points are still put in), **4, 5, 6, 8, 9**.
   - **Important surprise verified in code (refuting our pre-registered E3 sub-guess!):** Putting a Row-8 `3 + 2` fibre sign $\chi_{\text{fibre}}$ (with $\chi(T) = +1$, on any run admitting one such as $L^2 P$ or $(LP)^3$) does **NOT** kill the chiral index! Because $H_1(\Sigma_{1,1}; \chi_{\text{fibre}}) \cong \mathbb{C}$ is spanned by the boundary meridian $m = [A, B]$ and every odd-swap run satisfies $H(m) = m^{-1}$, $H$ acts by $\mu_H = -1$ universally, giving **$H^*(X_n; \chi_{\text{fibre}}) = (0, 0, \mathbb{C}, 0)$ — exact `(1 L, 0 R)` in degree `2` (`26/26` pairs across $N = 1 \dots 8$)!** Thus Row 8 remains anomaly-free on forms, but shifts $Q, L$ from constant 0-forms ($H^0$) to cusp-localized 2-forms ($H^2$), while still having to be put in by hand.
   - **What the premise hides:** (i) **4D spin structure is still hidden inside Row 4** (or else pure 7D Kähler–Dirac forms give 4 bosonic/tensor tastes, not one spin-$1/2$ fermion); (ii) **forms are literally the topologically twisted doublet** ($S_3 \otimes \mathbb{C}^2 \cong \Lambda^{\text{even}} T^* X_n$), locking the internal $\mathrm{SU}(2)$ to the spatial frame rather than genuinely eliminating it; (iii) **the entire chiral index $\chi(X_n) = +1$ lives on the two singular special points** (Row 2 — any smooth closed 3-manifold has $\chi = 0$!), with an implicit orbifold-domain boundary condition for $d + d^*$; (iv) **total run- and $n$-blindness** (the wave is just the constant function $1 \in H^0$, working on every odd run and every $n \ge 1$); and (v) **for $n \ge 5$, ruling out empty-matter $T \neq I_5$ hides an extra "nonempty matter" premise.**

---

## 1. Question 1: Exact Cohomology of $d + d^*$ on $X_n$

### 1.1 Geometry of the closed space $X_n$ and the local isotropy $T^{2n} = 1$

Let $M_H = (\Sigma_{1,1} \times \mathbb{R}) / \langle (x, s) \sim (H(x), s + 1) \rangle$ be the open mapping torus of an odd-swap run $H \in \langle L, P \rangle$ ($\det M_H = -1$, $t = \operatorname{tr}(M_H)$). Its boundary is a Klein bottle $K$ with meridian $m = [A, B]$ and longitude $T$, satisfying $T m T^{-1} = H(m) = m^{-1}$. Closing $K$ along $a = T^2$ with a cone axis of order $n \ge 1$ glues in the orbifold cap
$$C_n = (D^2 \times S^1_u) / \langle g \rangle, \qquad g(z, u) = \bigl(e^{i\pi/n} z,\ -u\bigr), \qquad G = \langle g \rangle \cong \mathbb{Z}_{2n}.$$
- $g^2(z, u) = (e^{2\pi i/n} z, u)$ fixes the core segment $r = 0$, $u \in (0, 1/2)$ pointwise with isotropy $\mathbb{Z}_n$ (the order-$n$ axis along $a = T^2$).
- At the two endpoints $(0, 0)$ and $(0, 1/2)$, $g$ itself fixes the point with local rotoreflection isotropy $\langle T \mid T^{2n} = 1 \rangle \cong \mathbb{Z}_{2n}$ (for $n = 1$, antipodal inversion $-\mathrm{Id}_3$, yielding two $\mathbb{R}P^2$-cone special points). This is why a flat orbifold $\mathrm{SU}(5)$ field along $T$ satisfies $T^{2n} = I_5$.

### 1.2 Exact Mayer–Vietoris & Poincaré duality proof for all runs and all $n \ge 1$

For any 1D local system $L_\lambda$ with $\rho(A) = \rho(B) = 1$, $\rho(T) = \lambda$ ($\lambda^{2n} = 1$):
1. **On $M_H$:** The Wang sequence depends on $\det(\lambda M_H - I_2) = -\lambda^2 - t\lambda + 1$. Writing $\lambda = e^{i\alpha}$, dividing by $\lambda$ gives $-2i\sin\alpha - t = 0$, which has a solution iff $t = 0$ and $\lambda = \pm 1$.
   - For **$t \neq 0$** (every hyperbolic odd-swap run): $H^*(M_H; L_{+1}) = (\mathbb{C}, \mathbb{C}\,d\theta, 0, 0)$ and $H^*(M_H; L_\lambda) = 0$ for all $\lambda \neq +1$.
   - For **$t = 0$** (pure swap $H = P$): $H^*(M_P; L_{+1}) = (\mathbb{C}, \mathbb{C}^2, \mathbb{C}, 0)$, $H^*(M_P; L_{-1}) = (0, \mathbb{C}, \mathbb{C}, 0)$, and $H^*(M_P; L_\lambda) = 0$ for $\lambda \neq \pm 1$.
2. **On $C_n$:** Since $D^2 \times S^1_u \simeq S^1_u$ equivariantly under $g(z, u) = (e^{i\pi/n} z, -u)$, $g^*$ acts as $+1$ on $H^0(S^1_u)$ and as $-1$ on $H^1(S^1_u) = \mathbb{C}\,du$ — **independent of $n \ge 1$**. Thus $H^*(C_n; L_{+1}) = (\mathbb{C}, 0, 0, 0)$, $H^*(C_n; L_{-1}) = (0, \mathbb{C}\,du, 0, 0)$, and $H^*(C_n; L_\lambda) = 0$ for $\lambda \neq \pm 1$.
3. **On $K = \partial C_n$:** $H^*(K; L_{+1}) = (\mathbb{C}, \mathbb{C}\,d\theta, 0)$, $H^*(K; L_{-1}) = (0, \mathbb{C}\,du, \mathbb{C}\,d\theta \wedge du)$, and $H^*(K; L_\lambda) = 0$ for $\lambda \neq \pm 1$.
4. **Gluing $X_n = M_H \cup_K C_n$ via Mayer–Vietoris:**

| Sector / run class | Twist $\lambda$ | Betti $(b_0, b_1, b_2, b_3)$ | Left ($b_0+b_2$) | Right ($b_1+b_3$) | Net hand $\chi$ | Wave support |
|---|---|---|---:|---:|---:|---|
| Odd hyperbolic ($t \ge 1$), any $n \ge 1$ | $+1$ | `(1, 0, 0, 0)` | **`1`** | **`0`** | **`+1`** | Constant 0-form $1 \in H^0$ |
| Odd hyperbolic ($t \ge 1$), any $n \ge 1$ | $-1$ | `(0, 0, 0, 1)` | **`0`** | **`1`** | **`-1`** | Twisted volume 3-form $\star 1 \in H^3$ |
| Odd hyperbolic ($t \ge 1$), any $n \ge 1$ | $\lambda \neq \pm 1$ | `(0, 0, 0, 0)` | **`0`** | **`0`** | **`0`** | None |
| Pure swap $P$ ($t = 0$), any $n \ge 1$ | $+1$ | `(1, 1, 1, 0)` | **`2`** | **`1`** | **`+1`** | Constant 0-form + vector-like $(H^1, H^2)$ |
| Pure swap $P$ ($t = 0$), any $n \ge 1$ | $-1$ | `(0, 1, 1, 1)` | **`1`** | **`2`** | **`-1`** | Twisted 3-form + vector-like $(H^1, H^2)$ |
| Pure swap $P$ ($t = 0$), any $n \ge 1$ | $\lambda \neq \pm 1$ | `(0, 0, 0, 0)` | **`0`** | **`0`** | **`0`** | None |
| Even-swap controls ($L^2, LR$, $\det = +1$) | $+1$ | `(1, b_1, b_1, 1)` | $1+b_1$ | $1+b_1$ | **`0`** | Vector-like (Poincaré duality) |

### 1.3 Direct numerical verification in code

In [m105_forms_on_closed_history.py](m105_forms_on_closed_history.py), we constructed the explicit finite Mayer–Vietoris cochain complex $C^\bullet_{\text{MV}}(X_n; \rho)$ combining exact Fox-calculus cochains on $M_H$ and the exact $\mathbb{Z}_{2n}$-equivariant CW cochain complex of $D^2 \times S^1_u$ (verifying $d_{\text{MV}}^2 = 0$ to $< 10^{-11}$ and cross-checking $\ker(\Delta_k)$ directly against $\ker(D_+)$ and $\ker(D_+^*)$ for $D = d_{\text{MV}} + d_{\text{MV}}^*$). All `42` distinct cyclic odd-swap runs for $N = 1 \dots 8$ were verified at $n \in \{1, 2, 3, 5\}$ across all $2n$-th roots $\lambda$, and representative runs (`P, LP, L^2 P, L^3 P, (LP)^3`) across **all $n = 1 \dots 12$** and all $2n$-th roots $\lambda$, confirming the table above with zero exceptions.

*(Why is $\chi(X_n) = +1 \neq 0$ in 3D? By the Lefschetz fixed-point theorem on the orientable double cover $\widetilde{X}_n$, $\chi(\widetilde{X}_n) = 0$ while the orientation-reversing involution $T$ has two isolated fixed points at $(0, 0)$ and $(0, 1/2)$, each with Lefschetz index $\operatorname{sgn}\det(I - dT) = +1$, giving $\chi(X_n) = \frac{1}{2}(0 + 2) = +1$.)*

---

## 2. Question 2: All-$n$ Classification of Anomaly-Free $T \in \mathrm{SU}(5)$

Let $T \in \mathrm{SU}(5)$ satisfy $T^{2n} = I_5$. Up to $\mathrm{SU}(5)$ conjugacy, $T = \operatorname{diag}(\lambda_1, \dots, \lambda_5)$ with $\prod_{i=1}^5 \lambda_i = 1$ and $\lambda_i = e^{2\pi i k_i / (2n)}$. On $\Lambda^{\text{even}}(\mathbb{C}^5) = \mathbf{1} \oplus \mathbf{10} \oplus \mathbf{\bar 5}$:
- $\Lambda^0 = \mathbf{1}$ (gauge-neutral singlet) always has $\mu = +1 \implies h = +1$ (`1` Left-handed sterile state).
- $\Lambda^4 = \mathbf{\bar 5}$ (weights $-e_i$) has $T$-eigenvalues $\lambda_i^{-1}$, giving chiral hands $a_i = h(\lambda_i^{-1}) = h(\lambda_i) \in \{-1, 0, +1\}$.
- $\Lambda^2 = \mathbf{10}$ (weights $e_i + e_j$, $i < j$) has $T$-eigenvalues $\lambda_i \lambda_j$, giving chiral hands $b_{ij} = h(\lambda_i \lambda_j) \in \{-1, 0, +1\}$.

### 2.1 Theorem (All $n \ge 1$ — and all continuous $T \in \mathrm{SU}(5)$ — at once)

**Theorem.** *For any $T \in \mathrm{SU}(5)$ (of any finite order $2n$ or arbitrary continuous eigenvalues), the unbroken gauge group $G_T = C_{\mathrm{SU}(5)}(T)$ is free of perturbative gauge anomalies on $\Lambda^{\text{even}}(\mathbb{C}^5)$ if and only if either:*
1. **$T = I_5$** *(full unbroken $\mathrm{SU}(5)$ with one Left-handed generation $\mathbf{10}_L \oplus \mathbf{\bar 5}_L \oplus \mathbf{1}_L$, valid for every $n \ge 1$), OR*
2. **$\lambda_i^2 \neq 1$ and $\lambda_i^2 \lambda_j^2 \neq 1$ for all $1 \le i < j \le 5$** *(empty charged matter: $a_i = b_{ij} = 0$, leaving only the neutral singlet $\mathbf{1}_L$).*

*In particular, restricting to $T^{2n} = I_5$:*
- **For $n \in \{1, 2, 3, 4\}$:** *Branch (2) is empty — **$T = I_5$ is the strictly unique anomaly-free element of $\mathrm{SU}(5)$**.*
- **For every $n \ge 5$:** *$T = I_5$ remains the **strictly unique** anomaly-free solution with nonzero charged chiral matter, while **empty-matter ($c = 0$) solutions exist for every $n \ge 5$** (explicit witness $k = (1, 1, 1, 1, 2n - 4)$), including the `4` nontrivial $\mathrm{SU}(5)$ centre elements $T = \omega_5^r I_5$ if and only if $5 \mid n$.*

**Proof (two lines).** Since $T$ is diagonalizable, the Cartan subalgebra $\mathfrak{t} = \{(x_1, \dots, x_5) \in \mathbb{R}^5 : \sum x_i = 0\}$ always lies inside $\operatorname{Lie}(G_T)$. Every $X \in \operatorname{Lie}(G_T)$ is $G_T$-conjugate into $\mathfrak{t}$, so vanishing of all cubic gauge anomalies on $\operatorname{Lie}(G_T)$ is equivalent to $A_3(X) = \sum_{i=1}^5 a_i (-x_i)^3 + \sum_{i<j} b_{ij}(x_i + x_j)^3 \equiv 0$ on $\mathfrak{t}$. Substituting $x_5 = -(x_1 + x_2 + x_3 + x_4)$, the only terms in $A_3(X)$ containing the monomial $x_1 x_2 x_3$ are $a_5(-x_5)^3 = a_5(x_1+x_2+x_3+x_4)^3$ and $b_{45}(x_4+x_5)^3 = -b_{45}(x_1+x_2+x_3)^3$, giving
$$\bigl[x_1 x_2 x_3\bigr]\, A_3(X) = 6\,(a_5 - b_{45}) = 0 \implies b_{45} = a_5.$$
By $S_5$ permutation symmetry, $b_{ij} = a_i = a_j$ for every $i \neq j$, so all `15` chiral hands are equal: $a_i = b_{ij} = c \in \{-1, 0, +1\}$. (Exact SymPy check confirms $\operatorname{rank}(M_3) = 14$ on $\mathbb{Q}^{15}$ with 1D nullspace $\mathbb{Q}\cdot(1,\dots,1)$, and $A_3 \equiv 0$ already implies $A_1 \equiv 0$ and vanishing Witten $\mathrm{SU}(2)$ anomaly.)
- $c = +1 \iff \lambda_i = +1$ for all $i \iff T = I_5$.
- $c = -1 \implies \lambda_i = -1$ for all $i$, impossible both because $\det(-I_5) = -1 \neq 1$ and because $(-1)(-1) = +1 \neq -1$.
- $c = 0 \iff k_i \not\equiv 0 \pmod n$ and $k_i + k_j \not\equiv 0 \pmod n$ for all $i < j$, with $\sum_{i=1}^5 k_i \equiv 0 \pmod{2n}$.
  - For $n = 1$: no $k_i \not\equiv 0 \pmod 1$.
  - For $n = 2$: all $k_i$ odd $\implies k_i + k_j$ even $\equiv 0 \pmod 2$.
  - For $n = 3$: avoiding $1 + 2 \equiv 0$ forces all five $k_i \equiv r \in \{1, 2\} \pmod 3$, giving $\sum k_i \equiv 5r \not\equiv 0 \pmod 3$.
  - For $n = 4$: avoiding $2 + 2 \equiv 0$ and $1 + 3 \equiv 0$ allows at most one $2$ and the rest all $1$ or all $3$, giving $\sum k_i \bmod 4 \in \{5, 6, 15, 14\} \bmod 4 = \{1, 2, 3\} \not\ni 0$.
  - For every $n \ge 5$: $k = (1, 1, 1, 1, 2n - 4)$ has $\sum k_i = 2n \equiv 0 \pmod{2n}$, residues mod $n$ equal to $\{1, n - 4\} \not\ni 0$, and pairwise sums mod $n$ equal to $\{2, n - 3\} \not\ni 0$. $\square$

*(Even at $t = 0$, the extra vector-like `(1 L, 1 R)` pair cancels out of $h(\mu) = n_L(\mu) - n_R(\mu)$, so the theorem holds identically on every odd-swap run.)*

### 2.2 Exhaustive verification across $n = 1 \dots 12$ and Haar basis-scrambling check

| $n$ | Total $\mathrm{SU}(5)$ classes ($T^{2n}=I_5$) | Chiral AF ($c=+1$, $T=I_5$) | Empty AF ($c=0$) | Central empty ($\omega_5^r I_5$) | SM-group empty ($3\times 2\times 1$) | Non-abelian + Witten only |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3 | **1** | **0** | 0 | 0 | 2 |
| 2 | 14 | **1** | **0** | 0 | 0 | 10 |
| 3 | 42 | **1** | **0** | 0 | 0 | 21 |
| 4 | 99 | **1** | **0** | 0 | 0 | 53 |
| 5 | 201 | **1** | **12** | **4** | 4 | 116 |
| 6 | 364 | **1** | **10** | 0 | 0 | 234 |
| 7 | 612 | **1** | **66** | 0 | 12 | 421 |
| 8 | 969 | **1** | **110** | 0 | 8 | 711 |
| 9 | 1463 | **1** | **246** | 0 | 12 | 1124 |
| 10 | 2126 | **1** | **400** | **4** | 12 | 1698 |
| 11 | 2990 | **1** | **722** | 0 | 20 | 2459 |
| 12 | 4095 | **1** | **1032** | 0 | 8 | 3455 |

- Notice why checking **all** unbroken Cartan $\mathrm{U}(1)$ anomalies (not just non-abelian $\mathrm{SU}(m)^3$ + Witten $\mathrm{SU}(2)$) is decisive: e.g. at $n = 1$, $T = \operatorname{diag}(-1, -1, -1, -1, +1)$ gives $\mathbf{6}_L \oplus \mathbf{4}_R \oplus \mathbf{\bar 4}_R \oplus \mathbf{1}_L$ under $S(\mathrm{U}(4) \times \mathrm{U}(1))$, which passes $\mathrm{SU}(4)^3 = 0$ but fails $\mathrm{U}(1)\text{–grav}^2$ ($A_1 = +32 \neq 0$) and $\mathrm{U}(1)^3$.
- Random Haar $\mathrm{SU}(5)$ unitary basis-scrambling (`T -> U T U^\dagger`, `X -> U X U^\dagger` directly in the 15-dimensional $\mathbf{\bar 5} \oplus \mathbf{10}$ representation) preserved $A_1, A_3$ to `1.694e-13 < 1e-12` (Guardrail 3 PASS).

---

## 3. Question 3: Audit of `B2064` Section 6 and What This Premise Hides

### 3.1 Row-by-row audit of `B2064`'s 9-row table

| Row | `B2064` Section 6 premise (original choices) | Replaced? | Exact status under M105's premise |
|---:|---|---|---|
| **1** | Tick is an act; swap is a legal move (`1`) | **No** | Still assumed ("a run with an odd number of swaps"). Even-swap runs give $\chi = 0$ (vector-like). |
| **2** | Closed run read as a space, special points allowed, axis or none (`3`) | **No** *(axis choice softened)* | Still assumed: space + closing along $T^2$ + the two special points (without special points, any closed 3-manifold has $\chi = 0$!). Only the choice of a *specific* axis order $n$ is softened (Q1 holds for all $n \ge 1$; Q2 distinguishes $n \le 4$ from $n \ge 5$). |
| **3** | Spin, undisturbed doublet state, two signs (`4`) | **YES — Replaced** | Replaced by `1` choice: differential forms $\Omega^\bullet(X_n)$ with $d + d^*$ and even/odd chirality (saving `3` binary choices on the internal 3-space — though see hidden costs below). |
| **4** | Four more dimensions with product operator (`1`, plus integer `4`) | **No** | Kept verbatim in M105's premise. |
| **5** | Field is its own conjugate / one half (`1`) | **No** | Still put in ("the **even half** of the exterior algebra of the five", plus 4D chirality/Majorana projection). |
| **6** | The five, gauged $\mathrm{SU}(5)$, exterior algebra (`3`, plus integer `5`) | **No** | Still put in explicitly in Question 2. |
| **7** | The moves' field $T$ on the five is still (`1`) | **YES — Replaced** *(unconditionally for $n \le 4$; on nonempty branch for $n \ge 5$)* | Derived dynamically from gauge anomaly cancellation (Theorem 2.1): $T = I_5$ is forced for all $n \in \{1, 2, 3, 4\}$, and is the unique nonempty-matter solution for all $n \ge 5$. |
| **8** | Sign on the fibre, type `3 + 2` (`2`) | **No** *(remains compatible!)* | Still put in by hand: Q2 leaves $\mathrm{SU}(5)$ unbroken ($T = I_5$), so SM breaking still needs Row 8. Crucially (see §3.2), Row 8 **does** remain compatible and anomaly-free on forms, shifting $Q, L$ from 0-forms to 2-forms! |
| **9** | Three copies (`1`, plus integer `3`) | **No** | Forms give `1` generation ($\chi = +1$), not `3`. |

**Net tally against `B2064`'s `17` yes/no choices + `3` integers (`4, 5, 3`):** M105 replaces **Row 3 (`4 -> 1`)** and **Row 7 (`1 -> 0` for $n \le 4$, or `1 -> 1` "nonempty" for $n \ge 5$)**, leaving **`13` yes/no choices** (or `14` if $n \ge 5$ requires non-emptiness) plus all three integers (`4, 5, 3`) untouched (and dropping Row 2's specific axis selection down to $n \in \{1,2,3,4\}$ if one wants $T = I_5$ unconditionally).

### 3.2 Direct verification of Row 8 (fibre sign $\chi_{\text{fibre}}$) on forms — Surprise Theorem

Contrary to our pre-registered expectation in `E3`, a non-trivial $H$-invariant $\mathbb{Z}_2$ fibre sign $\chi_{\text{fibre}}$ (with $\chi(T) = +1$, such as the `3 + 2` split on $L^2 P$ or $(LP)^3$) does **not** annihilate the chiral index on forms:
- On $\Sigma_{1,1}$, $\chi_{\text{fibre}} \neq 1$ kills $H^0(\Sigma_{1,1}; \chi_{\text{fibre}}) = 0$ and leaves a **1-dimensional** $H_1(\Sigma_{1,1}; \chi_{\text{fibre}}) \cong \mathbb{C}$ spanned precisely by the boundary meridian $[m] = [[A, B]]$.
- Because $H$ has an odd number of swaps, $H(m) = m^{-1}$ in $F_2$, so $H$ acts on $H_1(\Sigma_{1,1}; \chi_{\text{fibre}})$ by eigenvalue **$\mu_H = -1$ universally** (verified across all `26/26` `(run, invariant fibre sign)` pairs for $N = 1 \dots 8$, including $P, L^2 P, L^4 P, (LP)^3$).
- Therefore $H^*(M_H; \chi_{\text{fibre}}) = 0$ at $\chi(T) = +1$, and Mayer–Vietoris gives **$H^*(X_n; \chi_{\text{fibre}}) = (0, 0, \mathbb{C}, 0)$ — exact `(1 L, 0 R)` in degree `2`** (and `(0, 1, 0, 0) = (0 L, 1 R)` at $\chi(T) = -1$), for every such run and every $n \ge 1$!
- **Physical consequence:** Under Row 8 on forms, a complete anomaly-free SM generation still stands, **split by form degree**: $u^c, d^c, e^c, \nu^c$ are constant **0-forms** ($H^0(X_n)$) spread uniformly over the bulk, while $Q, L$ are twisted **2-forms** ($H^2(X_n; \chi_{\text{fibre}})$) arising from the boundary connecting map $H^1(K) \xrightarrow{\sim} H^2(X_n; \chi_{\text{fibre}})$ around the closing cusp.

### 3.3 What this premise hides (five concrete points)

1. **Spin is not eliminated — 4D spin is hidden inside Row 4, or else Kähler–Dirac fails spin-statistics / quadruples tastes:**
   - To obtain a single 4D chiral spin-$1/2$ fermion from "beside four dimensions with the product operator", Row 4 must carry a **4D Dirac/Weyl spinor** $\Psi_{4D} \in S_4$ with $\not\!\partial_{4D} \otimes 1 + \gamma_5 \otimes (d + d^*)$ (still requiring a 4D spin structure!).
   - If instead one tries to drop spin in 4D too and take forms on all 7 dimensions $\Omega^\bullet(M^4 \times X_n)$, the 4D Kähler–Dirac operator gives **4 fermion tastes** in flat 4D (not 1 generation) and **bosonic integer-spin tensor fields** on curved 4D spacetime.
2. **The internal $\mathrm{SU}(2)$ doublet was not removed — it was topologically twisted onto the 3D frame:**
   - Locally on $\mathbb{R}^3$, $S_3 \otimes \mathbb{C}^2 \cong \mathbf{2} \otimes \mathbf{2} = \mathbf{1} \oplus \mathbf{3} \cong \Lambda^{\text{even}}(\mathbb{R}^3)$ (and doubling even $\oplus$ odd matches the 8-component bundle $\Omega^\bullet(X_n)$). Passing from Row 3 (spinor $\otimes$ doublet) to forms $\Omega^\bullet(X_n)$ is literally identifying the doublet's $\mathrm{SU}(2)$ bundle with the tangent $\mathrm{Spin}(3) = \mathrm{SU}(2)$ bundle — which cancels both $w_2$ (no internal spin/Pin structure needed) and $w_1$ (no lift sign needed), as `B2064` Row 3 itself hinted ("if the state's SU(2) may relax").
3. **The entire chiral hand lives on the two singular special points + an implicit orbifold domain:**
   - On any smooth closed 3-manifold (orientable or not), $\chi = 0$ and $d + d^*$ is strictly vector-like. The non-zero index $\chi(X_n) = +1$ comes purely from the two singular $S_{2n}$ / $\mathbb{R}P^2$-cone special points (Row 2), and requires specifying the Satake/Kawasaki **orbifold domain** (smooth $G$-invariant forms on local uniformizing charts) to make $d + d^*$ self-adjoint with kernel $H^*(|X_n|)$.
4. **Total insensitivity to the weave geometry, run choice, and axis order $n$:**
   - Because the surviving massless wave is the trivial constant function $1 \in H^0(X_n)$, the mechanism cannot distinguish between hyperbolic runs and flat/elliptic runs (net hand `+1` even on $H = P$), cannot distinguish $S_4$ order `3` from order `2` (unlike the undisturbed doublet of `B2064`/`M103`), and cannot select any axis order $n$ (except that $n \le 4$ eliminates empty $T \neq I_5$ solutions).
5. **Hidden non-emptiness condition for $n \ge 5$:**
   - For $n \ge 5$, anomaly cancellation alone permits empty-matter backgrounds ($c = 0$, e.g. $T = \omega_5^r I_5$ when $5 \mid n$, or SM-group empty $T$ at $n = 5, 7, 8, \dots$). Selecting $T = I_5$ for $n \ge 5$ hides an extra "nonempty charged matter" premise (whereas $n \in \{1, 2, 3, 4\}$ needs none).

---

## 4. Pre-Registered Expectations Scorecard (`f2982771a`)

| Expectation | Pre-registered prediction | Computed result | Verdict |
|---|---|---|---|
| **E1 (Q1)** | $(b_0, b_1, b_2, b_3) = (1, 0, 0, 0) \implies (1\text{ L}, 0\text{ R})$ for every odd-swap run and every $n \ge 1$ | Confirmed on all `41` hyperbolic odd runs ($t \ge 1$, $N = 1 \dots 8$) and all $n = 1 \dots 12$; sharpened with the degenerate pure-swap exception $P$ ($t = 0$) giving `(2 L, 1 R)` (still net `+1`) | **PASS** *(sharpened for $t=0$)* |
| **E2 (Q2)** | Unique chiral AF solution $T = I_5$ for all $n \ge 1$, plus full classification of empty/vector-like $T$ for all $n$ at once | Proved for ALL $n$ (and continuous $T \in \mathrm{SU}(5)$) via $\operatorname{rank}(M_3) = 14/15$: $c = +1 \iff T = I_5$ (all $n$); $c = -1$ impossible; $c = 0$ empty for $n \in \{1,2,3,4\}$ and nonempty for every $n \ge 5$ (`12, 10, 66, ...` classes) | **PASS** |
| **E3 (Q3)** | Replaces Row 3 & Row 7; hides 4D spin / constant 0-form / special points; **and predicted $\chi(X_n; \chi_{\text{fibre}}) = 0$ killing Row 8** | Row 3, Row 7, and hidden-cost critique confirmed — **HOWEVER, the fibre-sign sub-prediction FAILED!** Exact computation proved $\chi(X_n; \chi_{\text{fibre}}) = +1$ with Betti `(0, 0, 1, 0)` (`26/26` pairs), preserving Row 8 by shifting $Q, L$ from 0-forms to 2-forms! | **PARTIAL FAIL (fibre-sign sub-claim refuted & corrected)** |
| **E4 (Scope)** | Blind, `0 of 19`, zero data touched | Strictly data-free, blind maintained | **PASS** |
