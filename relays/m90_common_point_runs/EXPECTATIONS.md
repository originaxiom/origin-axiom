# Pre-Registered Expectations — Card M90: The Common Point on Every Closed Run (Blind, P-893, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M90` (blind, `P-893`, data-free, `0 of 19`; sealed main answer NOT inspected, no other seat consulted)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M90`.
- **Fixed size bound chosen before computing:** Exhaustive enumeration of **all** cyclic words $L^{m_1} P L^{m_2} P \cdots L^{m_k} P$ ($k$ odd, $m_j \ge 1$, up to cyclic rotation) for all sizes **$N = \sum_{j=1}^k m_j$ from `1` to `16`** (plus the degenerate size-`0` word $P$), complemented by exact transfer-matrix counts up to $N = 40$ and the exact Perron–Frobenius large-$N$ limit.

## Expectations (Testable Predictions Before Computation)

- **E1 (Exact $\mathrm{SU}(2)$ representation of the moves and what decides the share of the phase circle where $S \neq 0$):**
  At the unique irreducible $\mathrm{SU}(2)$ common point $\rho_0 : F_2 \to \mathrm{SU}(2)$ with $\operatorname{tr}(A) = \operatorname{tr}(B) = \operatorname{tr}(AB) = 0$ (e.g. $A = \mathbf{i}$, $B = \mathbf{j}$, $AB = \mathbf{k}$, so $l = [A, B] = -I$ and the entire 2D space lies in $W = \ker(l + I)$):
  - The moves $L : (A, B) \mapsto (A, BA)$ and $P : (A, B) \mapsto (B, A)$ act by conjugation by $U_L = \frac{1 - \mathbf{i}}{\sqrt{2}}$ (order `8` in $\mathrm{SU}(2)$, order `4` in $\mathrm{SO}(3)$) and $U_P = \frac{\mathbf{i} + \mathbf{j}}{\sqrt{2}}$ (order `4` in $\mathrm{SU}(2)$, order `2` in $\mathrm{SO}(3)$).
  - Together, $U_L$ and $U_P$ generate the **binary octahedral group $2O \subset \mathrm{SU}(2)$** (order `48`), projecting to the **octahedral group $O \cong S_4 \subset \mathrm{SO}(3)$** (order `24`).
  - For any closed run $w = L^{m_1} P \cdots L^{m_k} P$ with monodromy intertwiner $U(w) \in 2O$ having eigenvalues $e^{\pm i\phi}$ ($\phi \in [0, \pi/2]$ up to $\pm U$) and orientation-reversing lift $X(\theta) = e^{i\theta} U(w)$, the cusp sign sum is $S(\theta) = \operatorname{sgn}(\sin(\theta + \phi)) + \operatorname{sgn}(\sin(\theta - \phi))$.
  - Therefore, the **share of the phase circle $\theta \in [0, 2\pi)$ on which $S(\theta) \neq 0$** is determined **solely** by the conjugacy class (equivalently, the order $d \in \{1, 2, 3, 4\}$) of the image of $U(w)$ in $O \cong S_4$:
    $$\mathrm{share}(w) = 1 - \frac{2\phi_{\min}(w)}{\pi} = \frac{2}{\pi} \arcsin\!\left(\frac{|\operatorname{tr} U(w)|}{2}\right) \in \left\{0,\ \frac{1}{3},\ \frac{1}{2},\ 1\right\}:$$
    - order `1` in $S_4$ ($|\operatorname{tr} U| = 2$): **share = `1`**;
    - order `4` in $S_4$ ($|\operatorname{tr} U| = \sqrt{2}$): **share = `1/2`**;
    - order `3` in $S_4$ ($|\operatorname{tr} U| = 1$): **share = `1/3`**;
    - order `2` in $S_4$ ($|\operatorname{tr} U| = 0$): **share = `0`** ($S(\theta) \equiv 0$ identically).

- **E2 (Exact parity selection rule by size $N$):**
  In $S_4$, both $U_L$ (4-cycle) and $U_P$ (transposition) are **odd** permutations. Since $k$ is odd, $\operatorname{sgn}_{S_4}(U(w)) = (-1)^{N + k} = -(-1)^N$:
  - **Every even size $N$** maps exclusively into the odd coset $S_4 \setminus A_4$ (`6` elements of order `4`, `6` of order `2`), so **only shares `{0, 1/2}` can occur** (shares `1/3` and `1` have count `0` at every even $N$).
  - **Every odd size $N$** maps exclusively into the even subgroup $A_4$ (`1` of order `1`, `8` of order `3`, `3` of order `2`), so **only shares `{0, 1/3, 1}` can occur** (share `1/2` has count `0` at every odd $N$).

- **E3 (Large-$N$ limit):**
  Because the step generators in the transfer matrix on $S_4 \times \mathbb{Z}/2\mathbb{Z}$ mix all of $A_4$ (at odd $N$) and $S_4 \setminus A_4$ (at even $N$), we expect exact **uniform equidistribution** in the large-$N$ limit (for both cyclic necklaces and rooted words, with exponential convergence):
  - **Odd $N \to \infty$:** fraction **`1/12`** at share `1`, **`2/3` (`8/12`)** at share `1/3`, **`1/4` (`3/12`)** at share `0`; **mean share = `11/36`** ($\approx 0.305556$); fraction of runs with nonzero share = **`3/4`**.
  - **Even $N \to \infty$:** fraction **`1/2` (`6/12`)** at share `1/2`, **`1/2` (`6/12`)** at share `0`; **mean share = `1/4`** ($= 0.25$); fraction of runs with nonzero share = **`1/2`**.
  - **Combined (averaged over even and odd $N$):** fraction `1/24` at share `1`, `1/4` at share `1/2`, `1/3` at share `1/3`, `3/8` at share `0`; **mean share = `5/18`** ($\approx 0.277778$); fraction of runs with nonzero share = **`5/8`** ($= 0.625$).
  - (We will verify directly via the exact transfer matrix whether the walk is primitive on each parity coset or whether any extra subgroup obstruction alters these limiting fractions.)

- **E4 (Strict scope — `0 of 19`):**
  Nothing is put in except the moves $L, R, P$ and the common point $\rho_0$. No knot is chosen, no empirical parameter is touched, and no sealed answer is inspected.
