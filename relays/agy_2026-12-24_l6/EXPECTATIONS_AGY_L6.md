# EXPECTATIONS_AGY_L6 — Pre-Committed Blind Protocol for Card M54 / P-893

- **Date:** 2026-12-24
- **Lane / Branch:** `agy` (`agy/cusp-action-2026-11-20`)
- **Assignment:** `M54` (`origin/main`, register row `P-893`), blind pure listening by our own hyperbolic 3D Dirac collocation solver (**0 of 19**, data-free, no claim card, run at `nice -n 10`).
- **Blindness & Custody Rule:** Neither `B2053` nor `B2054`–`B2059` (nor `main`'s sealed `M54` answer `SHA-256 ea45a92547ab0536cde554fa2db94f525698b8de26a07d73620972a6d78bfa17`) has been read. This file is committed **alone** to git **before** any `M54` Dirac solver code is written or executed. No manifold, bundle convention, grid, cutoff, or acceptance threshold below may be altered after running.

---

## 1. Manifolds, Maximal-Cusp Geometry, Spin Lifts, and Common-Point `2O x U(1)` Bundles

Every odd-swap closed word $H$ in the moves $L, R$ and orientation-reversing swap $P$ ($P L P = R$, $P^2 = \mathrm{id}$) defines a non-orientable cusped hyperbolic 3-manifold $M_H$ whose oriented double cover is the once-punctured torus bundle $M_{H^2}$:

$$\pi_1(M_{H^2}) = \langle A, B, t \mid t A t^{-1} = \phi_{H^2}(A),\; t B t^{-1} = \phi_{H^2}(B) \rangle,$$

with cusp torus $\pi_1(\partial M_{H^2}) = \langle t, \lambda \rangle$ where $t$ is the suspension / meridian generator ($\deg_t(t) = +1$, $\deg_t(A) = \deg_t(B) = 0$) and $\lambda = [A, B] = A B A^{-1} B^{-1}$ is the fiber boundary ($\deg_t(\lambda) = 0$, $t \lambda = \lambda t$).

### 1.1 Canonical Hyperbolic Normalization & Mirror-Invariant Spin Lifts

On all four oriented double covers (built via SnapPy `b++<word>` and verified against every relator to `< 1e-13`), we conjugate the $\mathrm{SL}(2, \mathbb{C})$ holonomy so that:
1. The cusp sits at $\infty$ with **maximal isometric-sphere radius normalized to $R_{\max} = \max_{g \in \Gamma \setminus \Gamma_\infty} |c(g)|^{-1} = 1.000000$**;
2. The canonical mirror-invariant spin lift (`tr(a) == conj(tr(c))` on `LLRR`/`LLLRRR`, `tr(b) == conj(tr(c))` on `LRLRLR`) satisfies
   $$M_t = +\begin{pmatrix} 1 & L_t \\ 0 & 1 \end{pmatrix} \quad (s_t = +1), \qquad M_\lambda = -\begin{pmatrix} 1 & i L_\lambda \\ 0 & 1 \end{pmatrix} \quad (s_\lambda = -1,\; L_\lambda > 0).$$

| Role | Half Word $H$ | Double Cover $H^2$ (SnapPy) | Volume | $L_t$ (max-cusp) | $L_\lambda$ (max-cusp) | Cusp Area | Spin Lift Signs |
|---|---|---|---:|---:|---:|---:|---|
| Control | `L P` | `L R` (`b++LR` / `m004`) | `2.029883212819` | `1.00000000` | `3.46410162` (`2 sqrt(3)`) | `3.4641` | `a:-1, b:+1` |
| **Primary (Size 2)** | **`L L P`** | **`L L R R` (`b++LLRR` / `m136`)** | **`3.663862376709`** | **`1.68179283`** (`2^(3/4)`) | **`3.36358566`** (`2^(7/4)`) | **`5.6569`** (`4 sqrt(2)`) | `a:+1, b:+1, c:+1` |
| Size 3a | `L L L P` | `L^3 R^3` (`b++LLLRRR`) | `4.813819186104` | `2.02221989` | `3.36007049` | `6.7948` | `a:-1, b:-1, c:-1` |
| Size 3b | `L P L P L P` | `(L R)^3` (`b++LRLRLR`) | `6.089649638458` | `3.00000000` | `3.46410162` (`2 sqrt(3)`) | `10.3923` | `a:-1, b:-1, c:+1` |

### 1.2 Common-Point `SU(2)` Bundle Extended by `2O` and Free Meridian Phase

At the common fixed point $\rho_0(A) = \mathbf{i}$, $\rho_0(B) = \mathbf{j}$ in $Q_8 \subset \mathrm{SU}(2)$ ($\rho_0(\lambda) = \mathbf{i}\mathbf{j}\mathbf{i}^{-1}\mathbf{j}^{-1} = -I_2$), every move $L, R, P$ acts by conjugation in the binary octahedral group $2O \subset \mathrm{SU}(2)$ ($u_L = (1-\mathbf{i})/\sqrt{2}$, $u_R = (1-\mathbf{j})/\sqrt{2}$, $u_P = (\mathbf{i}+\mathbf{j})/\sqrt{2}$). Turning the meridian around the whole circle is parametrized by the canonical angle $\alpha = \theta / (2\pi) \in [0, 1)$:

$$\rho_\alpha(g) = e^{2\pi i \alpha \deg_t(g)} \rho_0(g) \in \mathrm{U}(2), \qquad \widetilde{\rho}_\alpha(t) = s_t \rho_\alpha(t) = e^{2\pi i \alpha} \rho_0(t),$$

so that around the fiber boundary $\lambda$, the twisted boundary factor is $s_\lambda \rho_\alpha(\lambda) = (-1)(-I_2) = +I_2$ (periodic on $\mathbb{C}^2$ for all $\alpha$), and the exact **cusp wall angles** $\alpha_{\text{wall}} \in [0, 1)$ where $\widetilde{\rho}_\alpha(t)$ has eigenvalue $+1$ (opening a $k = 0$ continuous-spectrum cusp channel at $\lambda_{\text{Dirac}} = 0$) are:

| Double Cover | Canonical $\rho_0(t) \in 2O$ (`tr`, evals) | $|\operatorname{im}(\rho_0)|$ | Exact Cusp Wall Angles $\alpha_{\text{wall}} \in [0, 1)$ | Open Arcs Partitioning $S^1$ |
|---|---|---:|---|---|
| `L R` (`m004`) | `tr = +1`, $\{e^{\pm i\pi/3}\}$ (`2` of `2T` at $\alpha = 0$) | `24` (`2T`) | $\{1/6,\; 5/6\}$ (two single walls) | Arc 1: $(-1/6, 1/6)$ (len $1/3$); Arc 2: $(1/6, 5/6)$ (len $2/3$) |
| **`L L R R` (`m136`)** | **`tr = 0`, $\{+i, -i\}$ (`k` in $Q_8$ at $\alpha = 0$)** | **`8` (`Q_8`)** | **$\{1/4,\; 3/4\}$ (two single walls)** | **Arc A: $(-1/4, 1/4)$ (len $1/2$); Arc B: $(1/4, 3/4)$ (len $1/2$)** |
| `L^3 R^3` | `tr = +1`, $\{e^{\pm i\pi/3}\}$ | `24` (`2T`) | $\{1/6,\; 5/6\}$ (two single walls) | Arc 1: $(-1/6, 1/6)$ (len $1/3$); Arc 2: $(1/6, 5/6)$ (len $2/3$) |
| `(L R)^3` | `tr = +2`, $\{+1, +1\}$ ($+I_2$ at $\alpha = 0$) | `8` (`Q_8`) | $\{0\}$ (one double wall) | Single open circle $(0, 1)$ (len $1$) |

*(Note on $Q_8$ spin-structure gauge equivalence: on `m136`, the two mirror-invariant spin lifts `(+1,+1,+1)` and `(-1,+1,-1)` are unitarily conjugate via $\mathbf{k} \in Q_8$ at identical $\alpha$, while the two non-mirror-invariant lifts `(+1,+1,-1)` and `(-1,+1,+1)` are unitarily conjugate via $\mathbf{i}, \mathbf{j}$ to `(+1,+1,+1)` shifted by $\alpha \mapsto \alpha + 1/2$. On `(L R)^3`, all four $s_t = +1$ lifts are unitarily conjugate via $Q_8$ at identical $\alpha$. All of these equivalences are verified numerically as `CTRL-3`.)*

---

## 2. Frozen Solver Settings, Grids, Controls, and Acceptance Criteria

### 2.1 Collocation & Bessel Solver Parameters (Frozen)
- **Stage 1 (Full-Circle Sweep at $\lambda = 0$):**
  - On every manifold, evaluate `72` uniform angles $\alpha_k = k / 72$ ($k = 0, \dots, 71$; step $1/72$, hitting $0, 1/6, 1/4, 1/3, 1/2, 2/3, 3/4, 5/6$ identically) **plus** `6` near-wall interior probes $\alpha_{\text{wall}} \pm \{0.005, 0.015, 0.030\}$ around each wall.
  - Primary collocation height $Y_1 = 0.60$ (maximal-cusp units, where every Ford-reduced point satisfies $t_{\text{out}} > Y_1$ on all four manifolds), spectral cutoff `cut = 12`, oversampled horosphere grid (`nx x ny` chosen so `n_rows >= 4 * n_cols`: `14 x 28` on `LR`, `18 x 28` on `LLRR`, `20 x 28` on `LLLRRR`, `24 x 28` on `LRLRLR`), full R-only QR + SVD recording `sv_1..sv_6`.
- **Stage 2 (Localization of Isolated Crossings & Nonzero-$\lambda$ Eigenvalue Tracking):**
  - Every non-plateau local minimum of `sv_1(alpha)` below `0.20` is refined by 1D bounded minimization (`minimize_scalar`) to locate $\alpha^*$ to `< 10^{-5}`.
  - Across each open arc and through every isolated crossing and wall approach, run our exact Bessel $K_{1/2 \pm i\lambda}$ solver (`lam != 0`) to track the lowest real Dirac eigenvalue branches $\lambda_1(\alpha), \lambda_2(\alpha)$ directly (determining both linear flow slopes $f = d\lambda / d\theta$ at isolated zero modes and the continuous-spectrum wall-departure asymptotics near every $\alpha_{\text{wall}}$).
- **Stage 3 (High-Resolution Dual-Height & PDE Confirmation):**
  - At representative interior angles of every arc (midpoint and quarter-points) and at every detected isolated zero mode $\alpha^*$, run `cut = 10, 12, 14` at $Y_1 = 0.60$ AND independent height $Y_2 = 0.65$ (`cut = 14`), plus out-of-sample automorphy residual on disjoint Ford points and 3D hyperbolic Dirac PDE residual.
- **Zero-Mode Acceptance Criteria (Frozen):**
  - An interior angle $\alpha$ (with $\operatorname{dist}(\alpha, \alpha_{\text{wall}}) \ge 0.02$) is counted as holding $m$ square-integrable zero modes iff:
    1. `sv_1, ..., sv_m < 1e-3` at Stage 1 (`cut = 12`) and `< 1e-4` at Stage 3 (`cut = 14`, both $Y_1 = 0.60$ and $Y_2 = 0.65$), with monotone convergence `sv_k(cut=14) < 0.35 * sv_k(cut=10)`;
    2. Clear spectral gap `sv_{m+1} > 0.05` (at $\operatorname{dist}(\alpha, \alpha_{\text{wall}}) \ge 0.02$);
    3. Out-of-sample automorphy residual `< 1e-4` and 3D Dirac PDE residual `< 1e-9`;
    4. Exact Bessel $\lambda$-scan confirms $|\lambda_j(\alpha)| < 10^{-4}$ for $j = 1, \dots, m$.
  - A mode is classified as **pinned on an open arc** iff $m \ge 1$ holds at every sampled interior point of that arc (including near-wall probes to within `0.005` of both bounding walls, where the continuous-spectrum edge approaches $0$) with $|\lambda_j(\alpha)| < 10^{-4}$ across the arc and leaves zero only at the cusp walls $\alpha_{\text{wall}}$.

### 2.2 Mandatory Calibration Controls (Must All Pass Before Interpreting Targets)
- **`CTRL-1` (`L R` / `m004` at $\alpha = 0$, first wave `B2035`/`B2037`):** $m = 2$ (`sv_1, sv_2 < 1e-5`, `sv_3 > 0.5`), and Bessel flow slope $|d\lambda / d\theta| = 1.387396 \pm 10^{-3}$ (matching `B2037`'s closed form $3\Gamma(1/3)^6 / (8 \cdot 2^{2/3} \pi^3 \operatorname{Vol}(m004))$), leaving zero immediately for $\alpha \neq 0$.
- **`CTRL-2` (`L R` / `m004` on Arc 2 $(1/6, 5/6)$, second wave `B2040`):** $m = 1$ pinned at zero across $(1/6, 5/6)$ (including $\alpha = 1/2$, `sv_1 < 1e-5`, `sv_2 > 0.5`), leaving zero at $\alpha = 1/6$ and $\alpha = 5/6$.
- **`CTRL-3` ($Q_8$ Spin-Structure Gauge Equivalence):** On `m136`, spin lift `(-1,+1,-1)` matches `(+1,+1,+1)` to `< 1e-12`, and `(+1,+1,-1)` matches `(+1,+1,+1)` shifted by $\alpha + 1/2$ to `< 1e-12`; on `(L R)^3`, all four $s_t = +1$ lifts agree to `< 1e-12`.
- **`CTRL-4` (3-Fold Cover Consistency `(L R)^3 -> L R`):** Every interior zero-mode multiplicity and nonzero-$\lambda$ eigenvalue of our direct `(L R)^3` solver at $\beta \in (0, 1)$ matches the union over $j \in \{0, 1, 2\}$ of our `m004` solver at $\alpha_j = (\beta + 1/2 + j) / 3 \pmod 1$.

---

## 3. Pre-Committed Blind Expectations (Recorded Before Any Run)

From pure geometry (`B2050`'s wall-parity jump at single cusp walls and the 3-fold cover `(L R)^3 -> L R`) alone, without reading `B2053`:
1. **`L L P -> L L R R` (`m136`, primary size 2):** Single cusp walls at $\alpha = 1/4$ and $\alpha = 3/4$ split $S^1$ into $(-1/4, 1/4)$ and $(1/4, 3/4)$. One half-circle is expected to carry an **odd** pinned multiplicity (expected $m = 1$) and the other an **even** pinned multiplicity (expected $m = 0$ generically), with walls at $1/4$ and $3/4$ where pinned modes leave. We do **not** assume beforehand which half-circle holds the pinned mode or whether isolated accidental crossings ($m \ge 2$) occur inside either half-circle — the full 72-angle sweep will report whatever exists.
2. **`L L L P -> L^3 R^3` (size 3a):** Single cusp walls at $\alpha = 1/6$ and $\alpha = 5/6$ split $S^1$ into $(-1/6, 1/6)$ and $(1/6, 5/6)$, with opposite parities of pinned zero modes on the two arcs (listening blindly for both pinned multiplicities and any isolated crossings).
3. **`L P L P L P -> (L R)^3` (size 3b):** Double cusp wall at $\alpha = 0$. By exact 3-fold covering from `m004`, we expect $m = 2$ pinned zero modes across the entire open circle $(0, 1)$ (leaving at $\alpha = 0$) plus an isolated enhancement to $m = 4$ at $\alpha = 1/2$ (lifting `m004`'s $\alpha = 0$ unprotected pair).
