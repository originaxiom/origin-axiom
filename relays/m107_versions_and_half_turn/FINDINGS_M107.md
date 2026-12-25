# Card M107 (Blind, P-914, 0 of 19): In How Many Versions May Matter Stand?

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations commit:** `45dfe998c37fcd77c28fd136a6544d52e7de3df0` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Blind & scope discipline:** `0 of 19` (strictly data-free). Main's sealed answer (`2d27dc60...`), the SM seat's half-turn page, and `agy-002`'s `M135` were NOT read; only `B2071` was read for Question 4's `14`-choice list.
- **Verification script & outputs:**
  - [m107_versions_and_half_turn.py](m107_versions_and_half_turn.py)
  - [m107_versions_and_half_turn_run.json](m107_versions_and_half_turn_run.json)
  - [m107_standing_fields_vs_n.plate-data.json](m107_standing_fields_vs_n.plate-data.json) (`seat_data_problems == []`)
  - [m107_standing_by_group_n1_to_4.plate-data.json](m107_standing_by_group_n1_to_4.plate-data.json) (`seat_data_problems == []`)

---

## Executive Answers

1. **Question 1 — Exact Rule and Complete Lists for $n = 1 \dots 4$ (with $h$ and without $h$):**
   - **Cohomology of $X_n / \langle h \rangle$:** Because the half-turn $h(x, y, s) = (-x, -y, s)$ is orientation-preserving in 3D, $h^*$ fixes both the constant 0-form $1 \in H^0$ and the twisted volume 3-form $\star 1 \in H^3(X_n; \chi_{\text{or}})$ with $h^* = +1$, while $H^*(X_n; L_{\lambda, h=-1})$ has net hand **`0`** identically (`(0,0,0,0)` for every $t \ge 1$ and every $\lambda$; vector-like `(0,1,1,0)` for pure swap $P$ at $\lambda = \pm 1$).
   - **The Exact Rule (for all $n \ge 1$ at once, chiral standing $c \neq 0$):**
     Let $S, T \in \mathrm{SU}(5)$ commute ($S^2 = I_5$, $T^{2n} = I_5$), simultaneously diagonalized as $S = \operatorname{diag}(s_1, \dots, s_5)$ and $T = \operatorname{diag}(\lambda_1, \dots, \lambda_5)$. Summing over any versions $(\phi_T, \phi_h)$ with non-negative integer copy counts $m(\phi_T, \phi_h)$, the net hand of a state with $(T, S)$-eigenvalue $(\mu, s)$ is $D(\mu, s) = m(\mu^{-1}, s) - m(-\mu^{-1}, s)$, constrained solely by $D(-\mu, s) = -D(\mu, s)$. By `M105`'s rank-`14/15` Cartan cubic-anomaly theorem ($\ker(M_3) = \mathbb{Q} \cdot \mathbf{1}_{15}$), anomaly cancellation forces all 15 charged hands to equal one integer $c \in \mathbb{Z}$ ($c$ whole generations). Therefore, **$(S, T)$ stands with nonzero chiral charged matter if and only if the 15 charged-state eigenvalue pairs**
     $$\mathcal{E}(S, T) = \bigl\{(\lambda_i^{-1}, s_i) : 1 \le i \le 5\bigr\} \cup \bigl\{(\lambda_i \lambda_j, s_i s_j) : 1 \le i < j \le 5\bigr\}$$
     **contain NO antipodal pair $(\zeta, \sigma)$ and $(-\zeta, \sigma)$ (same $S$-sign, opposite $T$-phase).**
     *(Without $h$: set $S = I_5$, requiring no opposite pair $\{z, -z\} \subset E(T)$. Note: if $c = 0$ vector-like charged pairs were counted as "something charged", doubling $(\phi_T, \phi_h)$ and $(-\phi_T, \phi_h)$ trivially passes for every $(S, T)$.)*
   - **Exact counts for $n = 1 \dots 4$** (independent linear-algebra solver matches the rule on `100%` of classes):
     - **Without $h$ (`S = I_5`):** **`1`** ($n=1$), **`1`** ($n=2$), **`8`** ($n=3$; `6` mod $T \leftrightarrow T^{-1}$, including `2` SM-group classes `[0,0,2,2,2]`, `[0,0,4,4,4]` and `1` order-6 class `[0,0,0,1,5]`), **`7`** ($n=4$; `5` mod $T \leftrightarrow T^{-1}$: $I_5$ plus `6` order-8 classes).
     - **With $h$ (commuting $S, T \in \mathrm{SU}(5)$):** **`5`** ($n=1$; `3` mod $T \leftrightarrow S T$), **`9`** ($n=2$; `5` mod $T \leftrightarrow S T$, `4` mod $T \leftrightarrow S T, T^{-1}$), **`94`** ($n=3$; `51` mod $T \leftrightarrow S T$), **`149`** ($n=4$; `78` mod $T \leftrightarrow S T$). Full lists are given in §1.2–§1.3.

2. **Question 2 — What the Run and the Half-Turn Do to the Five:**
   - **What the half-turn does ($j \mapsto -j \pmod 5$):** Matrix $S_h$ has eigenvalues `(+1, +1, +1, -1, -1)` ($\det = +1 \in \mathrm{SU}(5)$, order `2`, unbroken gauge group **$\mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)_Y$**). **YES — IT CAN STAND** as $S$ along $h$ (with $T = I_5$ or $T = S_h$, for **every $n \ge 1$**, in `2` versions $\phi_h = \pm 1$ whose equal multiplicity $m(+1) = m(-1) = c$ is automatically forced by anomaly cancellation). It **cannot** stand as $T$ without $h$.
   - **What the run itself does to the five places modulo own level `5`:**
     - **As the count permutation $j \mapsto \alpha j \pmod 5$** (for every own-level-`5` run $t \equiv \pm 1 \pmod 5$, $\alpha \in \{2, 3\}$ is a 4-cycle on $\{1,2,3,4\}$ fixing $0$, with $P_\alpha^2 = S_h$, $\det = -1$, eigenvalues `(+1, +1, -1, +i, -i)`): **NO — IT CAN NEVER STAND**, for **any** of the `5` $\mathrm{SU}(5)$ scalar lifts $\zeta P_\alpha$ ($\zeta^5 = -1$), for **any $n \ge 1$**, without $h$, with $S = S_h$, or even with **any** commuting $S \in \mathrm{SU}(5)$ ($S^2 = I_5$). Both $\{+\zeta, -\zeta\} \subset \{S_h = +1\}$ and $\{+i\zeta, -i\zeta\} \subset \{S_h = -1\}$ are antipodal pairs inside the same $S_h$-eigenspaces.
     - **As the unitary $\mathrm{Weil}_5(H)$ representation** (checked for completeness across all own-level-`5` runs): it can only close at $5 \mid n$ ($n \ge 5$) and breaks $\mathrm{SU}(5)$ completely down to **$\mathrm{U}(1)^4$** (no non-abelian group left!). On `LP`, `(LP)^3`, `L^6 P` (`ord = 10`, $W^5 \propto S_h$), it fails without $h$ and stands with $S = S_h$; on `L^4 P`, `L^2 P L P L P` (`ord = 5`), it stands both with and without $h$, still breaking all the way to $\mathrm{U}(1)^4$.

3. **Question 3 — Geometry of $X_n / \langle h \rangle$:**
   - **The two old special points** $p_0 = (0, 0)$ and $p_1 = (0, 1/2)$ (both with stabilizer $\langle T \rangle \cong \mathbb{Z}_{2n}$) are swapped by $h(z, u) = (z, u + 1/2)$ and **merge into ONE special point** $[p_0]$ with stabilizer $\langle T \rangle \cong \mathbb{Z}_{2n}$.
   - **Folding the axis segment $[0, 1/2]$ in half** creates a **NEW second special point** at the midpoint $p_{1/4} = (0, 1/4)$ with stabilizer **$\langle T h \rangle \cong \mathbb{Z}_{2n}$** (locally the same $S_{2n}$ rotoreflection singularity $(z, \delta u) \mapsto (e^{i\pi/n} z, -\delta u)$, but seeing $T h$ instead of $T$). That is why the two halves add ($\frac{1}{2} + \frac{1}{2} = +1$) on $h = +1$ and cancel ($\frac{1}{2} - \frac{1}{2} = 0$) on $h = -1$.
   - **What else $h$ leaves in its place:** Inside the bulk $M_H$, the 3 nonzero 2-torsion points of $\Sigma_{1,1}$ trace out **$k \in \{1, 2, 3\}$ closed order-2 cone circles** (orientation-preserving $\pi$-rotation around each circle): `1` circle of period `3` (`22/42` odd runs for $N \le 8$, e.g. $LP$), `2` circles of periods `(1, 2)` (`17/42`, e.g. $P, L^2 P$), or `3` circles of periods `(1, 1, 1)` (`3/42`, e.g. $(LP)^3$). No other fixed points exist in $C_n$ (even at $z \neq 0$).
   - **Can anything with a hand live there by itself?** **NO.** Every order-2 cone circle is a closed $S^1$ with $\chi(S^1; L) = 0$ for every local system $L$ (trivial `(1 L, 1 R)`, normal-orientation twisted `(0 L, 0 R)`, or any phase `(0 L, 0 R)`). And neither special point can hold an integer hand by itself (each contributes $\pm \frac{1}{2}$).

4. **Question 4 — Strict Count Against `B2071`'s `14` Choices:**
   - **Strictly counted, this takes `0` net choices off `B2071`'s `14`** (a trade, not a saving — and `B2071`'s single-version list itself had `15` once its uncounted *"one version"* premise is priced!).
   - **Row 8 (`2` choices: fibre sign + type `3 + 2`) comes OFF**, and moves off the fibre onto the half-turn $h$ (a real structural win: the SM split now works on the tick $LP$ itself, and anomaly cancellation forces $m(+1) = m(-1)$ automatically!).
   - **What comes BACK ON:** (i) `+1` in Row 2 ("read the space up to $h$"), (ii) `+1` to choose $S = S_h$ over $S = I_5$ or `1 + 4` (among the standing $S$'s), and (iii) **Row 7 breaks at $n \ge 3$** once versions are allowed (`94` classes at $n = 3$, `149` at $n = 4$), requiring either restricting the axis to $n \in \{1, 2\}$ (which also removes `B2071` Row 7's non-emptiness choice, trading `1` for `1`) or re-imposing "$T$ is still" by hand! Only under the generous convention that $S = S_h$ is automatic once one divides by $h$ AND restricts to $n \in \{1, 2\}$ does the count drop by **`1`** (from `14` to `13`).

---

## 1. Question 1: Exact Rule and Complete Lists for $n = 1 \dots 4$

### 1.1 Exact $h$-equivariant cohomology and the multi-version rule

In [m107_versions_and_half_turn.py](m107_versions_and_half_turn.py), we subdivided $S^1_u$ into 4 edges ($u = 0, 1/4, 1/2, 3/4$) so that both $g(z, u) = (e^{i\pi/n} z, -u)$ and $h(z, u) = (z, u + 1/2)$ act as commuting cellular automorphisms on $D^2 \times S^1_u$, verified $d^2 = 0$, $g h = h g$, $g^* d = d g^*$, $h^* d = d h^*$, and computed $\ker(\Delta_k)$ directly across `{P, LP, L^2 P, L^3 P, (LP)^3}` for all $n = 1 \dots 4$, all $\lambda^{2n} = 1$, and both $\sigma \in \{+1, -1\}$:
- $\sigma = +1$: `(1, 0, 0, 0)` (`1 L, 0 R`) at $\lambda = +1$, `(0, 0, 0, 1)` (`0 L, 1 R`) at $\lambda = -1$, and `(0, 0, 0, 0)` for $\lambda \neq \pm 1$ — **even for the pure swap $P$ ($t = 0$)**, because $P$'s extra `(1 L, 1 R)` pair in $(H^1, H^2)$ is $h$-odd!
- $\sigma = -1$: `(0, 0, 0, 0)` for all $t \ge 1$ and all $\lambda$ (and vector-like `(0, 1, 1, 0)`, net `0`, for $P$ at $\lambda = \pm 1$).

Therefore, summing over arbitrary version multiplicities $m(\phi_T, \phi_h) \in \mathbb{Z}_{\ge 0}$, the net chiral hand on a state with $(T, S)$-eigenvalues $(\mu, s)$ is
$$H(\mu, s) = D(\mu, s) := m(\mu^{-1}, s) - m(-\mu^{-1}, s) \in \mathbb{Z}, \qquad D(-\mu, s) = -D(\mu, s).$$
Because $S, T \in \mathrm{SU}(5)$ commute, the Cartan subalgebra $\mathfrak{t} \subset \operatorname{Lie}(C_{\mathrm{SU}(5)}(S, T))$ is always unbroken. By `M105`'s theorem ($\operatorname{rank}(M_3) = 14/15$, $\ker(M_3) = \mathbb{Q}\cdot\mathbf{1}_{15}$), $A_3(X) \equiv 0$ on $\mathfrak{t}$ forces $H(w) = c \in \mathbb{Z}$ identically on all 15 charged states of $\mathbf{\bar 5} \oplus \mathbf{10}$ (which automatically implies $A_1 \equiv 0$ and vanishing Witten $\mathrm{SU}(2)$ anomalies, since every generation has `4` doublets).

An odd function $D(-\mu, s) = -D(\mu, s)$ can take a nonzero constant value $c \neq 0$ on $\mathcal{E}(S, T) = \{(\lambda_i^{-1}, s_i)\} \cup \{(\lambda_i \lambda_j, s_i s_j)\}$ **if and only if $\mathcal{E}(S, T)$ contains no antipodal pair $(\zeta, \sigma)$ and $(-\zeta, \sigma)$**. When that holds, taking $c$ copies of one version $(\zeta^{-1}, \sigma)$ for each distinct pair $(\zeta, \sigma) \in \mathcal{E}(S, T)$ produces exactly $c$ complete anomaly-free generations (and the minimum number of versions is $|\mathcal{E}(S, T)|$). Every single class for $n = 1 \dots 6$ was checked both by an independent linear-algebra rank solver (`rk(M_1, M_3, E) > rk(M_1, M_3)`) and by the rule, with `100%` agreement.

### 1.2 Complete list WITHOUT $h$ ($S = I_5$, $T = \operatorname{diag}(e^{2\pi i k_j / (2n)})$, $n = 1 \dots 4$)

| $n$ | Total classes | Standing (raw) | Mod $T \leftrightarrow T^{-1}$ | Complete list of standing $T = [k_1, k_2, k_3, k_4, k_5] \pmod{2n}$ |
|---:|---:|---:|---:|---|
| **1** | 3 | **1** | 1 | `[0,0,0,0,0]` (`ord 1`, $\mathrm{SU}(5)$, `1` ver: `phi_T=[0]`) |
| **2** | 14 | **1** | 1 | `[0,0,0,0,0]` (`ord 1`, $\mathrm{SU}(5)$, `1` ver: `phi_T=[0]`) |
| **3** | 42 | **8** | 6 | `[0,0,0,0,0]` (`ord 1`, $\mathrm{SU}(5)$, `1` ver); `[0,0,0,1,5]` (`ord 6`, $\mathrm{SU}(3)\times\mathrm{U}(1)^2$, `3` ver: `[0,1,5]`); `[0,0,0,2,4]` (`ord 3`, $\mathrm{SU}(3)\times\mathrm{U}(1)^2$, `3` ver); **`[0,0,2,2,2]`, `[0,0,4,4,4]` (`ord 3`, SM group $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$, `3` ver: `[0,2,4]`)**; `[0,2,2,4,4]` (`ord 3`, $\mathrm{SU}(2)^2\times\mathrm{U}(1)^2$, `3` ver); `[2,2,2,2,4]`, `[2,4,4,4,4]` (`ord 3`, $\mathrm{SU}(4)\times\mathrm{U}(1)$, `3` ver) |
| **4** | 99 | **7** | 5 | `[0,0,0,0,0]` (`ord 1`, $\mathrm{SU}(5)$, `1` ver); `[0,0,0,1,7]`, `[0,0,0,3,5]` (`ord 8`, $\mathrm{SU}(3)\times\mathrm{U}(1)^2$, `3` ver); `[1,1,1,1,4]`, `[3,3,3,3,4]`, `[4,5,5,5,5]`, `[4,7,7,7,7]` (`ord 8`, $\mathrm{SU}(4)\times\mathrm{U}(1)$, `4` ver) |

*(For reference beyond $n = 4$: $n = 5$ has `38` standing classes [`1` ord 1, `25` ord 5, `12` ord 10], and $n = 6$ has `32` standing classes [`1` ord 1, `6` ord 3, `1` ord 6, `24` ord 12]. Notice that **every** odd-order $T$ with $T^n = I_5$ stands automatically, because $-1$ is not an $n$-th root of unity for odd $n$ — AND even-order $T$ can also stand starting at $n = 3$ via `[0,0,0,1,5]` and at $n = 4$ via all `6` order-8 classes!)*

### 1.3 Complete summary & lists WITH $h$ (commuting $S, T \in \mathrm{SU}(5)$, $S^2 = I_5$, $T^{2n} = I_5$, $n = 1 \dots 4$)

Note that $(S, T) \mapsto (S, S T)$ is an exact symmetry (swapping the two special points $[p_0]$ and $[p_{1/4}]$ of $X_n / \langle h \rangle$, preserving the unbroken gauge group and standing status). Below we give both the exact raw $\mathrm{SU}(5)$ simultaneous conjugacy-class counts and the orbit counts modulo $T \leftrightarrow S T$ and $T \leftrightarrow T^{-1}$:

| $n$ | Total $(S, T)$ classes | Standing (raw) | Mod $T \leftrightarrow ST$ | Mod $T \leftrightarrow ST, T^{-1}$ | Breakdown by $S$-type (`5+0`, `3+2`, `1+4`) | Standing SM-group ($\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$) classes |
|---:|---:|---:|---:|---:|---|---:|
| **1** | 14 | **5** | 3 | 3 | `1`, `2`, `2` | **2** (`1` mod $T \leftrightarrow ST$: $(S_{3+2}, I_5)$ & $(S_{3+2}, S_{3+2})$) |
| **2** | 99 | **9** | 5 | 4 | `1`, `2`, `6` | **2** (`1` mod $T \leftrightarrow ST$: same two!) |
| **3** | 364 | **94** | 51 | 32 | `8`, `46`, `40` | **8** (`2` from $n=1$ + `2` in `5+0` ord 3 + `4` in `3+2` ord 3, 6) |
| **4** | 969 | **149** | 78 | 44 | `7`, `64`, `78` | **2** (`1` mod $T \leftrightarrow ST$: same two!) |

- **Explicit list for $n = 1$ (all `5` classes, pairs $(s_i, k_i \bmod 2)$):**
  1. `5+0`: `[(+1,0)^5]` — $T = I_5$, $\mathrm{SU}(5)$, `1` version.
  2. `3+2`: `[(+1,0)^3, (-1,0)^2]` — $T = I_5$, **$\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$**, `2` versions: `phi = (0,+1), (0,-1)`.
  3. `3+2`: `[(+1,0)^3, (-1,1)^2]` — $T = S_h$, **$\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$**, `2` versions: `phi = (0,+1), (1,-1)`.
  4. `1+4`: `[(+1,0), (-1,0)^4]` — $T = I_5$, $\mathrm{SU}(4)\times\mathrm{U}(1)$, `2` versions.
  5. `1+4`: `[(+1,0), (-1,1)^4]` — $T = S$, $\mathrm{SU}(4)\times\mathrm{U}(1)$, `2` versions.
- **Explicit list for $n = 2$ (all `9` classes, pairs $(s_i, k_i \bmod 4)$):**
  - The `5` classes above (with `k = 1 mod 2` replaced by `k = 2 mod 4`), PLUS **`4` order-4 classes inside `S = 1 + 4`** (one single orbit under $T \leftrightarrow ST$ and $T \leftrightarrow T^{-1}$!), all with group $\mathrm{SU}(3) \times \mathrm{U}(1)^2$ and `4` versions:
    - `[(+1,1), (-1,0)^3, (-1,3)]`, `[(+1,1), (-1,1), (-1,2)^3]`, `[(+1,3), (-1,0)^3, (-1,1)]`, `[(+1,3), (-1,2)^3, (-1,3)]`.
  - **Key takeaway at $n = 1, 2$:** For `S = 3 + 2`, the **ONLY** standing fields at BOTH $n = 1$ and $n = 2$ are $(S_{3+2}, I_5)$ and its $T \leftrightarrow S T$ twin $(S_{3+2}, S_{3+2})$!
- **For $n = 3$ (`94` classes) and $n = 4$ (`149` classes):** Complete explicit lists of all `94` and `149` simultaneous conjugacy classes (with versions, orders, and unbroken groups) are stored in [m107_versions_and_half_turn_run.json](m107_versions_and_half_turn_run.json). At $n = 3$, the `8` SM-group classes are: $(S_{3+2}, I_5)$, $(S_{3+2}, S_{3+2})$ (`2` ver); the `2` pure-$T$ cube-root classes `[(+1,0)^2, (+1,2)^3]` and `[(+1,0)^2, (+1,4)^3]` (`3` ver); and the `4` mixed classes `[(+1,2)^3, (-1,0)^2]`, `[(+1,2)^3, (-1,3)^2]`, `[(+1,4)^3, (-1,0)^2]`, `[(+1,4)^3, (-1,3)^2]` (`4` ver). At $n = 4$, again ONLY the `2` $n = 1$ SM-group classes $(S_{3+2}, I_5)$ and $(S_{3+2}, S_{3+2})$ give $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$.

---

## 2. Question 2: Can What the Run or the Half-Turn Does to the Five Stand?

The five places of a count modulo `5` are $|j\rangle$ ($j \in \mathbb{Z}/5\mathbb{Z}$).

1. **What the half-turn $h$ does ($j \mapsto -j \pmod 5$): YES — IT CAN STAND (with $h$, for every $n \ge 1$).**
   - Its matrix $S_h$ fixes $|0\rangle$ and swaps $|1\rangle \leftrightarrow |4\rangle$, $|2\rangle \leftrightarrow |3\rangle$, giving eigenvalues **$(+1, +1, +1, -1, -1)$** ($\det(S_h) = +1 \in \mathrm{SU}(5)$, $S_h^2 = I_5$).
   - Its centralizer is the exact Standard Model gauge group **$\mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)_Y$**.
   - With $T = I_5$ (or $T = S_h$), $(S_h, T)$ stands for **every $n \ge 1$** using `2` versions ($\phi_h = +1$ for $u^c, d^c, e^c, \nu^c$ and $\phi_h = -1$ for $Q, L$), with equal multiplicities $m(+1) = m(-1) = c$ forced automatically by anomaly cancellation.
   - Without $h$ (putting $S_h$ along $T$), it **cannot** stand because $+1$ and $-1$ are opposite in $E(S_h)$.

2. **What the run itself does to the five places modulo own level `5`: NO (as the count permutation — NEVER!).**
   - Every odd-swap run of own level `5` ($\operatorname{odd}(t^2 + 4) = 5 \iff t \in \{1, 4, 6\}$, i.e. $t \equiv \pm 1 \pmod 5$) has characteristic polynomial $(\lambda - \alpha)^2 \equiv 0 \pmod 5$ with double eigenvalue $\alpha = 3$ ($t \equiv 1 \pmod 5$, e.g. $LP, L^6 P$) or $\alpha = 2$ ($t \equiv 4 \pmod 5$, e.g. $L^4 P, (LP)^3$).
   - The resulting action on the five places $j \mapsto \alpha j \pmod 5$ is a 4-cycle on $\{1, 2, 3, 4\}$ fixing $0$, with matrix $P_\alpha$ satisfying $P_\alpha^2 = S_h$, $\det(P_\alpha) = -1$, and eigenvalues `(+1, +1, -1, +i, -i)`.
   - Any $\mathrm{SU}(5)$ scalar lift $\zeta P_\alpha$ ($\zeta^5 = -1$, e.g. $-P_\alpha$ of order `4`) has eigenvalues $\zeta \cdot (+1, +1, -1, +i, -i)$ where **both $\{+\zeta, -\zeta\}$ lie in the $S_h = +1$ eigenspace** and **both $\{+i\zeta, -i\zeta\}$ lie in the $S_h = -1$ eigenspace**.
   - Verified across all `5` lifts $\zeta$ for both $\alpha = 2$ and $\alpha = 3$: **fails without $h$, fails with $S = S_h$, and fails even with EVERY possible commuting $S \in \mathrm{SU}(5)$ ($S^2 = I_5$)** — for every $n \ge 1$, any number of versions, and any number of copies!
   - *(Note on non-own-level-5 runs with $t \equiv 0 \pmod 5$: $\alpha = 1$ is $I_5$ [stands trivially], and $\alpha = 4 = -1$ is $S_h$ itself [stands only with $h$, as $T = S_h$].)*

3. **Completeness check — What if "the run moves them" is read as the unitary $\mathrm{Weil}_5(H)$ representation?**
   - We also constructed the exact unitary 5-dimensional $\mathrm{Weil}_5$ representation of $\mathrm{GL}(2, \mathbb{F}_5)$ (verifying $\mathrm{Weil}_5(-I_2) = S_h$ and $(L_w P_w)^5 \propto S_h$) and tested all `5` $\mathrm{SU}(5)$ lifts for all own-level-`5` runs:
     - `LP` ($t=1$), `(LP)^3` ($t=4$), `L^6 P` ($t=6$): $\operatorname{ord}(T) = 10$ (closes only at $5 \mid n$, i.e. $n \ge 5$); **cannot stand without $h$**, **stands with $S = S_h$**, breaking $\mathrm{SU}(5)$ completely to **$\mathrm{U}(1)^4$** (all non-abelian gauge forces broken!).
     - `L^4 P` ($t=4$), `L^2 P L P L P` ($t=6$): $\operatorname{ord}(T) = 5$ (odd order, closes only at $5 \mid n$); stands both without $h$ and with $S = S_h$, also breaking completely to **$\mathrm{U}(1)^4$**.
   - Thus in the count-place reading ($j \mapsto \alpha j \pmod 5$), the run **never** stands; and even in the $\mathrm{Weil}_5$ reading, it requires $5 \mid n$ and destroys every non-abelian gauge group down to $\mathrm{U}(1)^4$.

---

## 3. Question 3: What Becomes of the Special Points and What Else $h$ Leaves

1. **The two old special points merge, and a new second special point takes the other place:**
   - In $X_n$, the closing cap $C_n = (D^2 \times S^1_u)/\langle g \rangle$ ($g(z, u) = (e^{i\pi/n} z, -u)$) has two special points $p_0 = (0, 0)$ and $p_1 = (0, 1/2)$ at the ends of the order-$n$ axis segment $u \in [0, 1/2]$, both with stabilizer $\langle T \rangle \cong \mathbb{Z}_{2n}$.
   - Under $h(z, u) = (z, u + 1/2)$, $h(p_0) = p_1$ and $h(p_1) = p_0$, so **the two old special points merge into ONE special point** $[p_0]$ with stabilizer $\langle T \rangle \cong \mathbb{Z}_{2n}$.
   - Folding the axis segment $[0, 1/2]$ in half around $u = 1/4$ creates a **NEW second special point** $[p_{1/4}]$ with stabilizer **$\langle T h \rangle \cong \mathbb{Z}_{2n}$** (locally the exact same $S_{2n}$ rotoreflection $(z, \delta u) \mapsto (e^{i\pi/n} z, -\delta u)$ — cone over $\mathbb{R}P^2$ at $n = 1$ — but with monodromy $T h$ instead of $T$).
   - Verified explicitly in code for $n = 1 \dots 6$: no element $g^k h$ fixes any point with $z \neq 0$ in $C_n$.

2. **What else $h$ leaves in its place (in the bulk $M_H$):**
   - Because $h(x, y, s) = (-x, -y, s)$ is orientation-preserving in 3D ($\det dh = +1$), its fixed locus in $M_H$ has codimension `2`: the 3 nonzero 2-torsion points $\{(1/2, 0), (0, 1/2), (1/2, 1/2)\}$ of $\Sigma_{1,1}$ sweep out **$k \in \{1, 2, 3\}$ closed 1-dimensional circles of order-2 cone axes** (rotation by $\pi$ in the normal 2-plane):
     - **`1` circle** of period `3` when $M_H \pmod 2$ has order `3` (`22/42` odd runs for $N \le 8$, e.g. $LP, L^3 P$);
     - **`2` circles** of periods `(1, 2)` when $M_H \pmod 2$ has order `2` (`17/42`, e.g. $P, L^2 P, L^4 P, L^6 P$);
     - **`3` circles** of periods `(1, 1, 1)` when $M_H \pmod 2 = I_2$ (`3/42`, e.g. $(LP)^3$).

3. **Can anything with a hand live there by itself? NO:**
   - **On the order-2 cone circles:** Every fixed component of $h$ is a smooth closed circle $S^1$. Direct cohomology check confirms $\chi(S^1; L_\lambda) = b_0 - b_1 = 0$ for every local system — `(1 L, 1 R)` for $\lambda = +1$, `(0 L, 0 R)` for $\lambda = -1$ (including the orientation-reversing normal bundle on odd-period circles!), and `(0 L, 0 R)` for any other phase. Nothing with a net hand can live on them.
   - **At either special point alone:** Each special point contributes only a half-integer $\pm \frac{1}{2}$ to the orbifold Euler number $\chi(X_n / \langle h \rangle; L_{\lambda, \sigma}) = \frac{1}{2}\bigl(h(\lambda) + h(\lambda \sigma)\bigr)$. Neither can hold an integer hand by itself; together they give $\pm 1$ when $\sigma = +1$ ($\lambda = \pm 1$) and cancel to `0` when $\sigma = -1$.

---

## 4. Question 4: Strict Accounting Against `B2071`'s `14` Choices

Using `B2071` Section 3's exact `14`-choice list (and its own rule *"A trade is not a saving"*):

| `B2071` item | `B2071` count (`14`) | Strict change under `M107` (with $h$ & versions) | Notes |
|---|---:|---:|---|
| 1. Tick & swap | `1` | `0` | Unchanged |
| 2. Closed space (`2`: space, special points) | `2` | **`+1`** *(or `+2` if bounding $n \le 2$)* | `+1` to read the space up to the half-turn $h$ ($X_n / \langle h \rangle$) |
| 3. Matter is forms, hand by parity | `2` | **`0` to `+1`** | `B2071` had left *"one version"* uncounted (making single-version `B2071` really **`15`**!). Allowing versions of $h$ drops "one version", while anomalies lock $m(+1) = m(-1)$ automatically once $S = S_h$ is turned on. |
| 4. Four dimensions + product op | `1` (+ `4`) | `0` | Unchanged |
| 5. One half (even half) | `1` | `0` | Unchanged |
| 6. The five (level, SU(5), exterior alg.) | `3` | `0` | Unchanged |
| 7. Field on the five is still (`1`: "something charged stands") | `1` | **`0`** *(or `+1` at $n \ge 3$)* | Allowing versions **breaks** `B2071`'s all-$n$ uniqueness of $T = I_5$ starting at $n = 3$ (`94` classes at $n = 3$, `149` at $n = 4$)! Keeping $T \in \{I_5, S_h\}$ forces either bounding $n \in \{1, 2\}$ (trading Row 7's non-emptiness choice for `$n \le 2$`) or re-putting "$T$ is still" by hand. |
| 8. The split (`2`: sign on fibre, type `3 + 2`) | `2` | **`-2` (replaced by `+1` on $S$)** | Row 8's fibre sign (`2`) comes **off**; choosing $S = S_h$ (`3 + 2`) over $S = I_5$ (`5 + 0`) or `1 + 4` among the `3` standing $S$'s puts **`+1`** back on (unless one declares "the five carry $h$'s own action" for free once $h$ is quotiented). |
| 9. Three copies | `1` (+ `3`) | `0` | Unchanged |

**Strict bottom line:**
- **Strictly counted, `M107` takes `0` net choices off `B2071`'s `14`** (leaving **`14`** at $n \in \{1, 2\}$, or **`15`** if $n$ is left free and both $S = S_h$ and $T = I_5$ are chosen): Row 8's `2` choices go out, and "quotient by $h$" (`+1`) + "turn on $S = S_h$ instead of $S = I_5$" (`+1`) come right back in (while for $n \le 2$, non-emptiness trades for "$n \le 2$").
- **At most `1` choice comes off (to `13`)** *only* if one does not charge separately for setting $S = S_h$ (treating "the five carry the action of $h$ once the space is read up to $h$" as part of the single choice of dividing by $h$) **and** restricts to $n \in \{1, 2\}$ (where for $S = S_h$ only $T \in \{I_5, S_h\}$ stand, and empty backgrounds do not exist).
- **What IS genuinely gained (structurally, not by shaving the count):**
  1. The `3 + 2` Standard Model split **leaves the fibre** and moves onto the space's own half-turn $h$, so it now stands even on the tick $LP$ itself (where Row 8 could not hold).
  2. Anomaly cancellation **automatically forces equal multiplicities** $m(+1) = m(-1)$ for the two $h$-versions — no extra tuning between $(u^c, d^c, e^c, \nu^c)$ and $(Q, L)$.
  3. And it exposes the **hidden fifteenth premise** of `B2071` (*"matter is in one version"*), showing exactly where `B2071` Section 2 breaks down ($n \ge 3$ without $h$; every $n \ge 1$ with $h$).

---

## 5. Pre-Registered Expectations Scorecard (`45dfe998c`)

| Expectation | Pre-registered prediction | Computed result | Verdict |
|---|---|---|---|
| **E1 (Q1)** | $H^*(X_n; L_{\lambda, -1}) = 0$ (net `0`); no-antipodal-pair rule matches exact linear algebra; $n=1,2$ without $h$ only $I_5$; $n=1$ with $h$ gives `5` classes | `100%` agreement between independent linear-algebra solver and rule across all $n = 1 \dots 6$; without $h$: `1, 1, 8, 7`; with $h$: `5, 9, 94, 149`; also found order-6 `[0,0,0,1,5]` at $n=3$ and `4` order-4 classes in `1+4` at $n=2$ with $h$ | **PASS** |
| **E2 (Q2)** | $S_h$ stands (with $h$, SM group, all $n$); eigenline $P_\alpha$ ($\alpha = 2, 3$) fails for all lifts, all $n$, with/without $h$; check $\mathrm{Weil}_5(H)$ | $S_h$ stands (`T = I_5, S_h`); $P_2, P_3$ fail for all `5` lifts, without $h$, with $S_h$, and with EVERY commuting $S$; $\mathrm{Weil}_5(H)$ only closes at $5 \mid n$ and breaks $\mathrm{SU}(5) \to \mathrm{U}(1)^4$ | **PASS** |
| **E3 (Q3)** | Old two special points merge ($\langle T \rangle$), new midpoint special point ($\langle T h \rangle$), $k \in \{1, 2, 3\}$ order-2 cone circles in $M_H$, $\chi = 0$ on circles and on $h = -1$ | Verified explicitly for $n = 1 \dots 6$ and all `42` odd runs ($N = 1 \dots 8$): circle period distribution `{(3,): 22, (1,2): 17, (1,1,1): 3}`, $\chi(S^1; L) = 0$ for all twists | **PASS** |
| **E4 (Q4)** | Strict net reduction off `B2071`'s `14` is `0` (at most `1` under generous $S = S_h$ automatic + $n \le 2$ convention); exposes `B2071`'s hidden 15th premise | Confirmed by exact row-by-row accounting | **PASS** |
| **E5 (Scope)** | Blind, `0 of 19`, zero data touched | Strictly data-free, blind maintained | **PASS** |
