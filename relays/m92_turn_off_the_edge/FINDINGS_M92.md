# Card M92 — What Moves the Turn Off the Edge? (Blind, P-895, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed and pushed at `c845dc508` with explicit pass/fail criteria after reading `B2036/verification/settle.py` and before writing or running any code; unchanged since).
- **Blind rule upheld:** `main`'s sealed expectation (`aa87197f...`) was not searched for or inspected; no other seat was consulted.
- **Computation & outputs:** [m92_turn_off_the_edge.py](m92_turn_off_the_edge.py), [m92_turn_off_the_edge_run.json](m92_turn_off_the_edge_run.json), and `plate-data/1` figures [m92_potential_sm_vs_su5.plate-data.json](m92_potential_sm_vs_su5.plate-data.json) and [m92_minima_vs_cusp_shape.plate-data.json](m92_minima_vs_cusp_shape.plate-data.json) (both validated with `plate.seat_data_problems(d) == []`).
- **Scope:** Strictly data-free (**0 of 19**).

---

## 1. Exact Klein-Bottle Signs (Why `B2036`'s Torus Sum Cannot Be Copied Directly)

On the flat Klein bottle $K = \mathbb{R}^2 / \langle T, l \rangle$ ($T: (x, y) \mapsto (x + M/2, -y)$, $l: (x, y) \mapsto (x, y + L)$, $a = T^2$), every group element is $g_{m, n} = T^m l^n$ ($m, n \in \mathbb{Z}$):
1. **Longitude $l$-sign is $+1$ for BOTH gauge bosons and matter fermions:**
   - Gauge bosons: bundle $l = +1$, bosonic spin $l = +1 \implies$ total $l$-sign $= +1$.
   - Matter fermions (in the common point's doublet $\rho_0$): bundle $l = [A, B] = -I$ cancels the antiperiodic spin structure $-1$ along $l \implies$ total $l$-sign $= (-1)(-1) = +1$ (opposite to `B2036`, where the bundle had $l = +1$).
2. **Orientation-reversing elements $T^{2k+1} l^n$ (odd $m = 2k + 1$) vanish for fermions and survive for gauge bosons:**
   - **Matter fermions:** $\operatorname{tr}_{\text{spinor}}(\Gamma_{\text{refl}}) = 0$ identically, so **all odd-$m$ terms vanish for matter**. The matter potential depends solely on even $m = 2k$ ($T^{2k} = a^k$), making $V_{\text{matter}}(\phi)$ **periodic with period $1/2$** and **even around $\phi = 1/4$**.
   - **Gauge bosons:** Under $y \mapsto -y$, $A_\mu, A_x$ (and $A_z$ in 7D) are $+1$ while $A_y$ is $-1$, giving a **strictly positive odd-$m$ trace** ($n_{\text{odd}} = +2$ in 6D, $+3$ in 7D) with strictly positive $y$-integral $\sum_n \int_0^L dy\, e^{-(2y+nL)^2/(4t)} = \sqrt{\pi t}$.
   - In case **`(i)` (SM gauge bosons alone)**, all `12` generators commute with $6Y$ ($\Delta(6Y) = 0$), so gauge bosons are completely $\phi$-independent.
   - In case **`(ii)` (whole $\mathrm{SU}(5)$)**, the `12` $X, Y$ bosons carry $\Delta(6Y) = \pm 5$ and contribute $-12\, w_{B,\text{odd}} \sum_{m \text{ odd}} c_{\text{odd}}(m) \cos(2\pi m \cdot 5\phi)$, which is **odd around $\phi = 1/4$**.

---

## 2. Direct Answers to All Four Questions (Verified Across `40 / 40` Configurations)

Tested across **`8` cusp aspect ratios** $M/L \in \{0.1, 0.25, 0.5, 1/\sqrt{3}, 1.0, 2.0, 4.0, 10.0\}$ and **`5` weight / dimension sets** (`6D_phys_d6`, `7D_phys_d6`, `light_F_d6`, `heavy_F_d6`, `B2036_exp_d4`):

| Question | Case `(i)`: SM Gauge Group Alone | Case `(ii)`: Whole $\mathrm{SU}(5)$ |
|:---|:---|:---|
| **1. Is $\phi = 1/4$ at rest? Stability?** | **YES** ($V'(1/4) = 0$ identically, period $1/2$ symmetry), and it is a **LOCAL MAXIMUM** ($V''(1/4) < 0$ in `40 / 40`, since $\sum_{q\text{ even}} q^2 = 96 > \sum_{q\text{ odd}} q^2 = 24$). | **NO** — **NOT at rest**: $V'(1/4) > 0$ strictly in `40 / 40` configurations, driven by the odd-$m$ Klein-bottle trace of the `12` $X, Y$ bosons. |
| **2. To which side does energy fall?** | **Symmetrically to both sides** ($\phi < 1/4$ and $\phi > 1/4$ are strictly degenerate). | **Strictly to the LEFT ($\phi < 1/4$)** — straight **into** the all-5-same-hand window $(1/6, 1/4)$ (and symmetrically at $\phi = 3/4$, $V'(3/4) < 0$, falling right into $(3/4, 5/6)$). |
| **3. Lowest points on $[0, 1)$? Dependence on $M/L$ or field weights?** | **Exact $\phi \in \left\{\frac{1}{5},\ \frac{3}{10},\ \frac{7}{10},\ \frac{4}{5}\right\}$** (`4` degenerate global minima). **ZERO dependence** on $M/L$, field weights, or dimension (`40 / 40`). | **Exact $\phi \in \left\{\frac{1}{5},\ \frac{4}{5}\right\}$** (`2` global minima; $\frac{3}{10}, \frac{7}{10}$ are lifted by the odd-$m$ $X, Y$ bosons). **ZERO dependence** on $M/L$, field weights, or dimension (`40 / 40`). |
| **4. Group left there, and hands of $Q, u, d, e, L$?** | **SM group** ($\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$). At $\frac{1}{5}, \frac{4}{5}$: **all `5` share one hand** (`+2` at $1/5$, `-2` at $4/5$; $\nu^c$ wall). At the degenerate minima $\frac{3}{10}, \frac{7}{10}$: **mixed hands** ($Q, L = \pm 2$ opposite to $u, d, e = \mp 2$). | **Whole $\mathrm{SU}(5)$ is restored unbroken** ($V(\pm 1/5) = e^{\mp 4\pi i/5} I_5 \in Z(\mathrm{SU}(5))$ — the $3+2$ split is undone!), AND **all `5` of $Q, u, d, e, L$ share one and the same nonzero hand** (`+2` at $1/5$, `-2` at $4/5$; $\nu^c$ wall). |

### Why $\phi = 1/5$ and $4/5$ Are Exact, Universal Minima Independent of $M/L$ and Field Weights

At $\phi = 1/5$ (and $4/5$):
1. **Every $\mathrm{SU}(5)$ gauge boson term** has $5\phi \in \mathbb{Z}$, so $\cos(2\pi m \cdot 5\phi) = +1$ for **every** $m \in \mathbb{Z}$ (both even and odd) — placing $V_{\text{boson}}$ at its exact global minimum.
2. **Every matter harmonic $k \ge 1$** has **exact zero derivative** at $\phi = 1/5$ because $\operatorname{Tr}(6Y) = 0$ separately inside $\mathbf{10}$ ($6(1) + 3(-4) + 1(6) = 0$) and $\mathbf{\bar 5}$ ($3(2) + 2(-3) = 0$):
   $$\frac{d}{d\phi} \sum_{i \in \mathbf{10}} \cos(4\pi k q_i \phi)\Big|_{\phi = 1/5} = -4\pi k \sin\!\left(\frac{4\pi k}{5}\right) \sum_{i \in \mathbf{10}} q_i = 0,$$
   and identically for $\mathbf{\bar 5}$. Moreover, $V''_{\text{matter}}(1/5) > 0$ (`10` states of $\mathbf{10}$ sit at $\cos(4\pi/5) = -0.809 < 0$, dominating the `5` states of $\mathbf{\bar 5}$ at $+0.309$), making $\phi = 1/5, 4/5$ exact global minima of $V_{\text{matter}}$ as well!

---

## 3. Verdict Against Pre-Registered Pass / Fail Criteria (`c845dc508`)

- **E1 (Q1):** **PASS** — in `(i)` $\phi = 1/4$ is at rest and a local maximum (`40 / 40`); in `(ii)` $V'(1/4) > 0$ strictly (`40 / 40`).
- **E2 (Q2):** **PASS** — `(i)` falls symmetrically to both sides; `(ii)` falls strictly left into $(1/6, 1/4)$.
- **E3 (Q3):** **PASS (and sharpened)** — not only do `(ii)`'s minima lie in $(1/6, 1/4) \cup (3/4, 5/6)$ near $1/5, 4/5$, they are **pinned to exact $\phi = 1/5, 4/5$** (and `(i)` to exact $\{1/5, 3/10, 7/10, 4/5\}$) with **zero** shift across all `40` $(M/L, \text{weight}, d)$ configurations, proved analytically from $\operatorname{Tr}_{\mathbf{10}}(6Y) = \operatorname{Tr}_{\mathbf{\bar 5}}(6Y) = 0$.
- **E4 (Q4):** **PASS** — all `5` of $Q, u, d, e, L$ share one hand at every global minimum of `(ii)`, and the unbroken group at exact $\phi = 1/5, 4/5$ is **the whole $\mathrm{SU}(5)$** (while `(i)` keeps SM with a 50/50 degeneracy between all-same-hand at $1/5, 4/5$ and doublet/singlet-split hands at $3/10, 7/10$).
- **E5:** **UPHELD** — blind, data-free (`0 of 19`).
