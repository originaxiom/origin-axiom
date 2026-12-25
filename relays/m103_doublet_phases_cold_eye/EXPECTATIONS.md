# Pre-Registered Expectations — Card M103: Doublet Phases on Closed Runs (Blind, P-911, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M103` (blind, `P-911`, data-free, `0 of 19`; sealed main answer `c207bb20...`, `P-911` row, and `agy-002`'s `M127` NOT inspected)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M103`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — Kept doublets $\rho_{x, y}$ and handed doublets on any odd-swap closed run $H$):**
  - Because $\mathbf{j}\mathbf{i}\mathbf{j}^{-1} = -\mathbf{i}$ and $\mathbf{i}\mathbf{j}\mathbf{i}^{-1} = -\mathbf{j}$, the sign of $x$ and $y$ is $\mathrm{SU}(2)$-conjugate to $+1$, so isomorphism classes of $\rho_{x, y}: (a, b) \mapsto (x\mathbf{i}, y\mathbf{j})$ are parameterized by $(x^2, y^2) = (e^{2\pi i u}, e^{2\pi i v}) \in \mathrm{U}(1)^2$.
  - An odd-swap run $H$ (homology matrix $M_H \in \mathrm{GL}_2(\mathbb{Z})$, $\det M_H = -1$, trace $t = \operatorname{tr}(M_H)$) keeps $\rho_{x, y}$ iff $(M_H - I_2)(u, v)^T \equiv 0 \pmod{\mathbb{Z}^2}$, giving **exact count of kept doublets $= |\det(M_H - I_2)| = t = \operatorname{tr}(M_H)$**.
  - On each kept doublet $\rho_{x, y}$, $\chi_{x, y}(H(a)) = \sigma_a \chi_{x, y}(a)$ and $\chi_{x, y}(H(b)) = \sigma_b \chi_{x, y}(b)$ for a sign pair $(\sigma_a, \sigma_b) \in V_4 = \{+1, -1\}^2$, which shifts the $\mathrm{SU}(2)$ lift from $U(H)$ to $Q_{\sigma_a, \sigma_b} U(H) \in V_4 \cdot U(H) \subset O \cong S_4$.
  - With the moves carried exactly as in `B2063` (imaginary family $\pm i Q U(H)$), a kept doublet has a nonzero hand ($|S| = 2$) iff $Q_{\sigma_a, \sigma_b} U(H)$ is NOT of order `2` in $S_4$:
    - When $U(H)$ has order `3` in $S_4$: all `4` elements of $V_4 \cdot U(H)$ have order `3` $\implies$ **all $t$** kept doublets have a hand.
    - When $U(H) \in V_4$ ($M_H \equiv I_2 \pmod 2$, so $4 \mid t$ and all `4` signs of $V_4$ are hit equally): **exact $t / 4$** kept doublets have a hand.
    - When $U(H) \in S_4 \setminus A_4$ (even $N$): each coset $V_4 \cdot U(H)$ has `2` order-`4` (handed) and `2` order-`2` (wall) elements; depending on whether $t$ is odd (only $Q = I_2$ hit) or even (an order-`2` subgroup of $V_4$ hit), the handed count is $0$, $t/2$, or $t$.
  - **Pass / Fail for E1:** PASS if direct matrix intertwining + cusp-sign computation across all odd-swap runs $N = 1 \dots 8$ confirms `kept == t` and exact $V_4$-coset handed counts. FAIL otherwise.

- **E2 (Question 2 — Runs with own level $\operatorname{odd}(t^2 + 4) = 5$):**
  - $\operatorname{odd}(t^2 + 4) = 5 \iff t^2 + 4 = 5 \cdot 2^k$. For $k \ge 4$, $t = 2s$ gives $s^2 + 1 = 5 \cdot 2^{k-2} \equiv 0 \pmod 4$, impossible.
  - Thus **$\operatorname{odd}(t^2 + 4) = 5$ if and only if $t \in \{1,\ 4,\ 6\}$** (exact three traces, no others ever!).
  - We will enumerate ALL odd-swap runs with $t \in \{1, 4, 6\}$ (`t = 1`: `LP`; `t = 4`: `(LP)^3` and `L^4 P`; `t = 6`: `L^6 P`, `L P L P L^2 P`, etc.) and report exact `(kept, handed)` for every one.
  - **Pass / Fail for E2:** PASS if $t \in \{1, 4, 6\}$ is proved exact and all runs with $t \in \{1, 4, 6\}$ are classified. FAIL if any other $t$ gives $\operatorname{odd}(t^2 + 4) = 5$.

- **E3 (Question 3 — Simultaneous closing of undisturbed state, 5-plet with $T^2 = P_0$, and a fibre sign):**
  - Requires: (i) undisturbed state has a hand ($S_4$-order $\in \{1, 3, 4\}$), (ii) level `5` ($5 \mid (t^2 + 4)$, in particular own level `5` $\implies t \in \{1, 4, 6\}$), and (iii) a $\mathbb{Z}/2\mathbb{Z}$ sign on the fibre ($2 \mid t$).
  - **YES:** Both **$(LP)^3$** ($N = 3$, $t = 4$, order `1`) and **$L P L P L^2 P$** ($N = 4$, $t = 6$, order `4`) satisfy all three simultaneously (while $LP$ at $t = 1$ fails $2 \mid t$ and $L^4 P$ at $t = 4$ fails on the undisturbed state's hand, order `2`).
  - **Pass / Fail for E3:** PASS if verified directly on $(LP)^3$, $L^4 P$, $L P L P L^2 P$, and $L^6 P$. FAIL otherwise.

- **E4 (Question 4 — Hard critique of calling Question 1's states "generations"):**
  - Calling the handed doublets of Q1 "generations" requires picking a run/trace by hand, summing distinct flat $\mathrm{U}(1)$-twisted backgrounds into one vacuum, and ignoring that the count is **`1`** on $(LP)^3$, grows **exponentially** as $O(t)$ on longer runs, and splits non-real twists into `1` real + complex conjugate pairs rather than `3` symmetric copies.
  - **Strict scope:** Blind, data-free (`0 of 19`).
