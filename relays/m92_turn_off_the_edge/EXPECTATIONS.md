# Pre-Registered Expectations — Card M92: What Moves the Turn Off the Edge? (Blind, P-895, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M92` (blind, `P-895`, data-free, `0 of 19`; sealed main expectation `aa87197f...` NOT inspected, no other seat consulted; `B2036/verification/settle.py` read first as instructed)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M92`.

## Pre-Registered Klein-Bottle Signs (Checked From First Principles, Not Copied From B2036)

On the flat Klein bottle $K = \mathbb{R}^2 / \langle T, l \rangle$ ($T: (x, y) \mapsto (x + M/2, -y)$, $l: (x, y) \mapsto (x, y + L)$, $a = T^2$):
1. **Longitude $l$-sign:**
   - Gauge bosons: bundle $l = +1$, bosonic spin $l = +1 \implies$ total $l$-sign $= +1$.
   - Matter fermions (in the common point's doublet $\rho_0$): bundle $l = [A, B] = -I$ cancels the antiperiodic spin structure $-1$ on $l \implies$ total $l$-sign $= (-1)(-1) = +1$ (opposite to `B2036`, where the bundle had $l = +1$).
2. **Orientation-reversing elements $T^{2k+1} l^n$ (odd $m = 2k + 1$):**
   - **Matter fermions:** $\operatorname{tr}_{\text{spinor}}(\Gamma_{\text{refl}}) = 0$, so **every odd-$m$ term vanishes identically for fermions**. Thus the matter potential depends ONLY on even $m = 2k$ ($T^{2k} = a^k$), making it **periodic with period $1/2$** and **even around $\phi = 1/4$**.
   - **Gauge bosons:** Under $y \mapsto -y$, $A_\mu$ and $A_x$ (and $A_z$ in 7D) are $+1$ while $A_y$ is $-1$, giving a **strictly positive odd-$m$ trace** ($n_{\text{odd}} = +2$ in 6D, $+3$ in 7D) with strictly positive $y$-integral $\sum_n \int_0^L dy\, e^{-(2y+nL)^2/(4t)} = \sqrt{\pi t}$. For the `12` $X, Y$ bosons ($\Delta(6Y) = \pm 5$), odd-$m$ terms carry $\cos(2\pi (2k+1)\cdot 5\phi)$, which is **odd around $\phi = 1/4$**.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — Is $\phi = 1/4$ at rest in `(i)` and `(ii)`, and its stability?):**
  - **In `(i)` (SM gauge bosons alone):** SM gauge bosons commute with $6Y$ ($\Delta(6Y) = 0$, completely $\phi$-independent). Only the matter fermions depend on $\phi$, and since $V_{\text{matter}}(\phi)$ is even around $1/4$, **$\phi = 1/4$ IS at rest ($V'(1/4) = 0$)**. Because $\sum_{q \text{ even}} q^2 = 96 > \sum_{q \text{ odd}} q^2 = 24$ on $\Lambda^{\text{even}}$, $V''_{\text{matter}}(1/4) < 0$, so **$\phi = 1/4$ is a LOCAL MAXIMUM (unstable)**.
  - **In `(ii)` (whole $\mathrm{SU}(5)$ gauge bosons):** **NO**, $\phi = 1/4$ is **NOT at rest** ($V'(1/4) > 0$ strictly!), because the odd-$m$ Klein-bottle trace of the `12` $X, Y$ bosons contributes a strictly positive slope $V'_{\text{boson, odd}}(1/4) > 0$.
  - **Pass / Fail for E1:** PASS if $V'(1/4) = 0$ and $V''(1/4) < 0$ in `(i)`, and $V'(1/4) > 0$ in `(ii)` across all $M/L > 0$ and both 6D and 7D weights. FAIL otherwise.

- **E2 (Question 2 — To which side does the energy fall?):**
  - **In `(i)`:** Falls **symmetrically to both sides** of $\phi = 1/4$ ($\phi < 1/4$ and $\phi > 1/4$ are degenerate by period-$1/2$ reflection symmetry).
  - **In `(ii)`:** Because $V'(1/4) > 0$, the energy falls **to the left ($\phi < 1/4$, INTO the all-5-same-hand window $(1/6, 1/4)$)** (and symmetrically at $\phi = 3/4$, $V'(3/4) < 0$, falling to the right into $(3/4, 5/6)$).
  - **Pass / Fail for E2:** PASS if `(i)` is symmetric and `(ii)` falls strictly to $\phi < 1/4$ (into $(1/6, 1/4)$). FAIL if `(ii)` falls to $\phi > 1/4$.

- **E3 (Question 3 — Global minima on $[0, 1)$, and dependence on $M/L$ and field weights):**
  - **In `(i)` (SM alone):** `4` degenerate global minima on $[0, 1)$: one pair symmetric around $1/4$ ($\phi_* \in (1/6, 1/4)$ and $1/2 - \phi_* \in (1/4, 1/3)$) and its conjugate pair around $3/4$, with $\phi_*$ depending mildly on $M/L$ (via the relative even-$m$ harmonic weights).
  - **In `(ii)` (whole $\mathrm{SU}(5)$):** The $X, Y$ bosons have deep minima at $\phi \in \{0, 1/5, 2/5, 3/5, 4/5\}$, and the matter fermions break that 5-fold degeneracy in favor of **$\phi_{\min} \approx 1/5$ and $1 - \phi_{\min} \approx 4/5$** (strictly inside $(1/6, 1/4)$ and $(3/4, 5/6)$). We will test explicitly whether $\phi_{\min}$ sits **strictly off $1/5$** (pulled slightly by $V'_{\text{matter}}(1/5) \neq 0$, depending on $M/L$ and the boson/fermion weight ratio) or is pinned to exact $1/5$.
  - **Pass / Fail for E3:** PASS if `(ii)`'s global minima lie strictly inside $(1/6, 1/4) \cup (3/4, 5/6)$ near $1/5, 4/5$ across a wide scan of $M/L$ and weights, while `(i)` has 4-fold degenerate minima splitting equally between $(1/6, 1/4) \cup (3/4, 5/6)$ and $(1/4, 1/3) \cup (2/3, 3/4)$. FAIL if `(ii)`'s global minimum falls outside $(1/6, 1/4) \cup (3/4, 5/6)$ (e.g. at $\phi = 0$ or $2/5$).

- **E4 (Question 4 — Unbroken gauge group and hands of $Q, u, d, e, L$ at the lowest points):**
  - **In `(i)`:** Gauge group is SM ($\mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)$); half the degenerate minima (those in $(1/6, 1/4) \cup (3/4, 5/6)$) give all `5` of $Q, u, d, e, L$ one shared hand, while the other half (in $(1/4, 1/3) \cup (2/3, 3/4)$) give **mixed hands**!
  - **In `(ii)`:** Every global minimum lies strictly inside $(1/6, 1/4) \cup (3/4, 5/6)$, so **all `5` of $Q, u, d, e, L$ get ONE AND THE SAME NONZERO HAND** (`+2` near $1/5$, `-2` near $4/5$; $\nu^c$ on wall). The unbroken gauge group is **$\mathrm{SU}(5)$** if $\phi_{\min} = 1/5$ exactly, or **the Standard Model group $\mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)$** if the matter slope $V'_{\text{matter}}(1/5) \neq 0$ pulls $\phi_{\min} \neq 1/5$!
  - **Pass / Fail for E4:** PASS if all `5` of $Q, u, d, e, L$ share one hand at every global minimum of `(ii)`, and the unbroken group ($\mathrm{SU}(5)$ vs SM) is settled directly by checking $V'_{\text{matter}}(1/5)$ and $|\phi_{\min} - 1/5|$.

- **E5 (Strict scope — `0 of 19`):**
  Blind, data-free, no empirical parameters touched.
