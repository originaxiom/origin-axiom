# Pre-Registered Expectations — Card M107: In How Many Versions May Matter Stand? (Blind, P-914, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M107` (blind, `P-914`, data-free, `0 of 19`; main's sealed answer `2d27dc60...`, the SM seat's half-turn page, and `agy-002`'s `M135` NOT inspected; only `B2071` read for Question 4's `14`-choice list)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M107`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — Multi-version rule & exact lists for $n = 1 \dots 4$, with $h$ and without $h$):**
  - On the closed odd-swap orbifold $X_n$ read up to the half-turn $h$ ($a \mapsto a^{-1}, b \mapsto b^{-1}$, commuting with $T$), $h$ is orientation-preserving in 3D and fixes the constant 0-form $1 \in H^0$ and the twisted volume 3-form $\star 1 \in H^3(X_n; \chi_{\text{or}})$ with $h^* = +1$. Thus for every hyperbolic odd-swap run ($t \ge 1$) and every $n \ge 1$, the cohomology of $X_n / \langle h \rangle$ twisted by $(T \mapsto \lambda, h \mapsto \sigma \in \{\pm 1\})$ (trivial on fibre) is:
    - $(\lambda, \sigma) = (+1, +1) \implies (1\text{ L}, 0\text{ R})$ (net `+1`, $H^0$);
    - $(\lambda, \sigma) = (-1, +1) \implies (0\text{ L}, 1\text{ R})$ (net `-1`, $H^3$);
    - all other $(\lambda, \sigma)$ (including **every** $\sigma = -1$!) $\implies (0\text{ L}, 0\text{ R})$ (net `0`).
  - Therefore, summing over any collection of versions $(\phi_T, \phi_h)$ with multiplicities $m(\phi_T, \phi_h) \in \mathbb{Z}_{\ge 0}$, the net chiral hand of a charged state with $(T, S)$-eigenvalues $(\mu, s)$ is $D(\mu, s) = m(\mu^{-1}, s) - m(-\mu^{-1}, s)$, which is constrained solely by $D(-\mu, s) = -D(\mu, s)$.
  - By `M105`'s rank-`14/15` Cartan cubic-anomaly theorem ($\ker(M_3) = \mathbb{Q}\cdot\mathbf{1}_{15}$), all 15 charged hands must equal a single integer $c \in \mathbb{Z}$.
  - **The exact rule (for all $n \ge 1$ at once, chiral standing $c \neq 0$):** A commuting pair $(S, T) \in \mathrm{SU}(5)$ ($S^2 = I_5$, $T^{2n} = I_5$) can stand with nonzero chiral charged matter and no anomaly **if and only if** the set of 15 charged-state eigenvalue pairs
    $$\mathcal{E}(S, T) = \{(\lambda_i^{-1}, s_i) : 1 \le i \le 5\} \cup \{(\lambda_i \lambda_j, s_i s_j) : 1 \le i < j \le 5\}$$
    contains **no antipodal pair $(\zeta, \sigma)$ and $(-\zeta, \sigma)$** (same $S$-sign, opposite $T$-phase). (Without $h$: drop $s_i$, i.e. set $S = I_5$, requiring no opposite pair $\{z, -z\} \subset E(T)$.)
  - **Lists for $n = 1 \dots 4$ (predictions to verify exhaustively):**
    - **Without $h$ ($S = I_5$):** At $n = 1$: **only $T = I_5$ (`1` class)**. At $n = 2$: we predict **only $T = I_5$ (`1` class)** (to be verified exhaustively across all `14` classes). At $n = 3$: **all** odd-order $T$ ($T^3 = I_5$, including the `3 + 2` SM split $\operatorname{diag}(\omega_3, \omega_3, \omega_3, 1, 1)$!) stand (plus check exhaustively if any order-6 $T$ stands). At $n = 4$: even-order $T$ stand too (including $k = (1, 1, 1, 1, 4) \bmod 8$).
    - **With $h$ ($S^2 = I_5$, $ST = TS$):** At $n = 1$: we predict **`5` conjugacy classes** of commuting $(S, T)$: all `3` classes of $S$ with $T = I_5$ (namely $I_5$, `3 + 2`, `4 + 1`), plus the `2` classes with $T = S \neq I_5$. For $n = 2, 3, 4$, we will exhaustively enumerate all commuting conjugacy classes $(S, T)$ and also separately check whether $c = 0$ vector-like charged pairs occur trivially by doubling antipodal versions.
  - **Pass / Fail for E1:** PASS if explicit $h$-equivariant Mayer–Vietoris cohomology confirms $H^*(X_n; L_\lambda)^{h = -1} = 0$ and exhaustive enumeration for $n = 1 \dots 4$ matches the no-antipodal-pair criterion identically. FAIL otherwise.

- **E2 (Question 2 — What the run and the half-turn do to the five):**
  - **Half-turn $h$ on the five places $\mathbb{Z}/5\mathbb{Z}$ ($j \mapsto -j \pmod 5$):** Matrix $S_h$ has eigenvalues `(+1, +1, +1, -1, -1)` ($\det = +1 \in \mathrm{SU}(5)$, order `2`, unbroken gauge group $\mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)_Y$). **CAN stand** as $S$ along $h$ (with $T = I_5$, or $T = S_h$, for every $n \ge 1$, in `2` versions $\phi_h = \pm 1$ whose equal multiplicity is forced by anomalies); **cannot stand** as $T$ without $h$.
  - **The run itself on the five places modulo own level `5` ($j \mapsto \alpha j \pmod 5$, $\alpha \in \{2, 3\}$ of order `4` for all own-level-`5` runs $t \equiv \pm 1 \pmod 5$):** Matrix $P_\alpha$ has eigenvalues `(+1, +1, -1, +i, -i)` ($\det = -1$; any $\mathrm{SU}(5)$ scalar lift $\zeta P_\alpha$ has $\zeta^5 = -1$). Because $\{+\zeta, -\zeta\}$ both lie in $S_h = +1$ and $\{+i\zeta, -i\zeta\}$ both lie in $S_h = -1$, **CANNOT stand** for any scalar lift $\zeta$, any $n \ge 1$, any number of versions/copies, with or without $h$!
  - We will **also** compute the exact unitary $\mathrm{Weil}_5(H)$ matrices (normalized into $\mathrm{SU}(5)$) for all own-level-`5` runs (`LP, L^4 P, (LP)^3, L^6 P, L^2 P L P L P`) and check whether $\mathrm{Weil}_5(H)$ can stand with or without $h$.
  - **Pass / Fail for E2:** PASS if exact eigenvalue and antipodal-pair checks confirm $S_h$ stands (with $h$) and $\zeta P_\alpha$ fails universally (with and without $h$). FAIL otherwise.

- **E3 (Question 3 — What becomes of the two special points under $h$, what else $h$ leaves, and whether anything handed can live there by itself):**
  - $h(z, u) = (z, u + 1/2)$ swaps the two old special points $p_0 = (0, 0)$ and $p_1 = (0, 1/2)$, merging them into **one** special point $[p_0]$ with stabilizer $\langle T \rangle \cong \mathbb{Z}_{2n}$, while folding the axis $[0, 1/2]$ in half creates a **new second special point** at the midpoint $p_{1/4} = (0, 1/4)$ with stabilizer $\langle T h \rangle \cong \mathbb{Z}_{2n}$ (same local $S_{2n}$ geometry, different monodromy $T h$).
  - In the bulk $M_H$, $h$ fixes the 3 nonzero 2-torsion points of $\Sigma_{1,1}$, leaving **$k \in \{1, 2, 3\}$ closed order-2 cone circles** (`1` for $S_3$ order `3` like $LP$, `2` for order `2` like $L^2 P$, `3` for order `1` like $(LP)^3$).
  - **Nothing with a net hand can live on the fixed circles by itself** (every circle has $\chi(S^1; L) = 0$ for every local system $L$, orientable or twisted!), and **neither special point can carry an integer hand by itself** (each contributes $\pm 1/2$; together they give $\pm 1$ when $h = +1$ and cancel to $0$ when $h = -1$).
  - **Pass / Fail for E3:** PASS if explicit fixed-point + orbifold-cohomology calculation confirms the two special points ($\langle T \rangle$ and $\langle T h \rangle$), the $k \in \{1, 2, 3\}$ order-2 circles, and $\chi = 0$ on every circle and on $h = -1$. FAIL otherwise.

- **E4 (Question 4 — Strict count against `B2071`'s `14` choices):**
  - Strictly counted against `B2071`'s `14`, allowing versions and $h$ takes **ZERO (`0`) net choices off the list** (a trade, not a saving — and at most `1` ONLY under the generous convention that $S = S_h$ is not charged separately once $h$ is quotiented AND at $n \le 2$ so extra $T$'s do not return!). Specifically: Row 8's `2` choices (fibre sign of type `3 + 2`) come off, while "read space up to $h$" (`+1`), "allow versions / pick $S = S_h$ over $S = I_5$" (`+1` to `+2`), and the loss of Row 7's all-$n$ uniqueness of $T = I_5$ (for $n \ge 3$) come back on. Moreover, `B2071`'s own `14` had left "one version" uncounted (making the single-version list `15`). The real gain is structural (moving the `3 + 2` split off the fibre so it works on the tick $LP$, with $m(+1) = m(-1)$ forced by anomalies), not a strict reduction below `14`.
  - **Pass / Fail for E4:** PASS if the exact Q1/Q2/Q3 results support this strict row-by-row accounting with zero hidden trades.

- **E5 (Strict scope — `0 of 19`):** Blind, strictly data-free, no empirical numbers touched.
