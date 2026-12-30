# Blind Pre-Registration & Expectations: Cards `M199` + `M200` (Renewed Hostile Wave Audit of `B2132` — Heaviest Quark Family Alone, No Reversal Needed)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `e2a749db4` (`M199`, `M200`; `docs/seats/agy-002.md` delivered via listener)  
**Strict Blinding Custody:** Committed **strictly before** writing or running any `M199`/`M200` script, and **without opening** the head of `B2132` at `e2a749db4`, `row 2608`, or the SM seat's `M166` (nor fetching `e2a749db4` at all).  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## 1. Exact Mathematical Setup (`P-979` Law on Actual Curved-History Waves)

From `B2126` (`row 2542`, already on record at pre-`M199` commit `094486ea3`):
- Under `P-979`'s multiplicative $\mathbb{Z}_2$ charge (`+1` on spin `1/2`, `-1` on spin `3/2`, and `-1` on the scalar doublet $H$ because the label-antisymmetric coupling joins `1/2` with `3/2` only), the exact ($\varepsilon = 0$) Yukawa matrix in basis `(0 = spin 1/2, 1 & 2 = two spin-3/2 bendings)` has the form:
  $$Y_0 = \begin{pmatrix} 0 & a_1 & a_2 \\ b_1 & 0 & 0 \\ b_2 & 0 & 0 \end{pmatrix}$$
  where $\vec{a} = (a_1, a_2)$ is the tree-level overlap of the twisted closed step (`Q_0`, `1/2`) with the two untwisted bendings (`u^c/d^c`, `3/2`) and the closed-step doublet $H$ (`m_3 = ||a||`, heaviest), and $\vec{b} = (b_1, b_2)$ is the 1-loop ("once round the history") overlap of the two twisted bendings (`Q_1, Q_2`, `3/2`) with the untwisted size (`u^c/d^c`, `1/2`, which vanishes at tree level) (`m_2 = ||b||`, middle).
- Adding a `P-979`-breaking perturbation of strength $\varepsilon$ fills the forbidden `(1/2, 1/2)` entry $\varepsilon c_{00}$ and the forbidden `(3/2, 3/2)` $2 \times 2$ block $\varepsilon M$:
  $$Y(\varepsilon) = \begin{pmatrix} \varepsilon c_{00} & a_1 & a_2 \\ b_1 & \varepsilon M_{11} & \varepsilon M_{12} \\ b_2 & \varepsilon M_{21} & \varepsilon M_{22} \end{pmatrix}.$$

---

## 2. Pre-Registered Expectations for `M199` Q(1)–Q(3) and `M200` Q(4)

### Expectation E1 — `M199` Q(1): Does `P-979`'s Charge Set the Heaviest Apart, for $u$ and $d$, on a Curved Odd History With NO Symmetry At All?
- **Expected answer: YES** (at $\varepsilon = 0$ exact `P-979`, independent of whether the history has any reversal or cyclic symmetry!).
- **Reason:** At $\varepsilon = 0$, the left-handed Gram matrix $Y_0 Y_0^\dagger = \mathrm{diag}(\|\vec{a}\|^2,\; \vec{b}\vec{b}^\dagger)$ is **exact block-diagonal** `1 (+) 2` on **every** curved odd history (asymmetric or symmetric alike!), pinning the heaviest left-handed eigenstate strictly to $e_0 = (1, 0, 0)^T$ (the closed-step `1/2` wave `Q_0`) for **both** $Y_u$ and $Y_d$ simultaneously, regardless of the direction of $\vec{a}_u, \vec{a}_d$ or $\vec{b}_u, \vec{b}_d$! Hence $\theta_3 = \sqrt{|V_{13}|^2 + |V_{23}|^2} = 0$ identically at $\varepsilon = 0$ on asymmetric curved odd histories with no symmetry at all (while the light-light mixing $|V_{12}|$ between the two bendings is generically $O(1)$ because $\hat{b}_u \neq \hat{b}_d$ unless aligned).
- **Wave check we will perform:** Construct actual closed hyperbolic asymmetric odd histories (zero reversal symmetry, zero cyclic symmetry, carrying a $T$-invariant $\mathbb{Z}_2$ sign, e.g. from the `n = 7..9` census) AND solve for their actual 3D harmonic waves ($\omega$ from $\Delta \psi = 0$, untwisted & twisted bendings $h_{ij}$ from $(\Delta - 3)\phi = 0$) to compute real overlap tensors $\vec{a}, M$ on actual curved histories (not just random matrices!).

### Expectation E2 — `M199` Q(2): Going Round Once With Everything You Can Carry — What Breaks `P-979`?
- **Expected answer:**
  1. **Minimal 7D `SU(5)` gauge + curved Levi-Civita 1-loop (and all-loop) exchange (`I_6` and $\omega \cdot J_{\text{diag}}$ on $S' \otimes TM^3$):** **PRESERVES** `P-979` (`||P12 O P32|| = 0`) if the bare action contains only minimal gauge coupling + Levi-Civita + the `P-979`-odd `1/2 <-> 3/2` Yukawa (`Op 7c`/`7d`)! (Notice a sharp check we must perform: with `P-979`-odd Yukawa `Y_0`, a **3-Yukawa** or **1-loop Higgs self-energy / vertex** has an **odd** number of $H$'s — `(-1)^3 = -1` — so even pure-Yukawa 1-loop preserves `P-979`!)
  2. **What BREAKS `P-979` on `docs/THE_ARGUMENT.md` (Lines 3, 8, 10, 12 + Weak Place 11):**
     - Non-minimal 7D `SU(5)` gauge dipoles (`F_{ab} J_{TM}`, `F_{ab} J_{S'}`),
     - 2-derivative traceless covariant operators (`D_a D_b - (1/3)g_{ab} D^2`, i.e. `X q^2` / curvature-coupled two-derivative terms),
     - The `P-979`-even 0-derivative Yukawa contraction `H . (J_{S'} + J_{TM})` (forbidden only by `P-979` itself, not by `THE_ARGUMENT.md`!),
     - Additive Yukawa terms at the two special fixed points $x_1, x_2$ of $T$ (where $\omega(x_p) \neq 0$ and $h_{ab}(x_p) \neq 0$),
     - Any non-minimal `1`-loop diagram generated when a bare `F_{ab}` or `D_a D_b` term is carried round once with heavy $X, Y$ gauge waves.
  3. **Extra check specific to `M199` (asymmetric curved history):** Verify explicitly on actual curved waves whether the **tree-level** `(3/2, 1/2)` overlap $\vec{b}_{\text{tree}}$ truly vanishes on an asymmetric curved history (or only on constant-curvature $\mathbb{H}^3$ because $\mathrm{tr}(h) = 0$ and $\nabla^i h_{ij} = 0$!) and confirm `P-979` holds with `0` tree-level breaking on asymmetric histories.

### Expectation E3 — `M199` Q(3) & `M200` Q(4): Ratio $R = \theta_3 / (m_{d,1} / m_{d,3})$ — Is It One Number for a History Whatever Breaks the Charge and However Strongly, and Can a History Make It Much Larger Than 2–3 (or 30)?
By exact first-order perturbation theory on $Y(\varepsilon)$ (derived by hand before running any code!):
$$m_{d,1} = \varepsilon \, \bigl|\hat{b}_{d,\perp}^\dagger M_d \hat{a}_{d,\perp}\bigr| + O(\varepsilon^2), \qquad \theta_3 = \varepsilon \, \left\| \frac{M_u \hat{a}_u}{m_{u,3}} - \frac{M_d \hat{a}_d}{m_{d,3}} + \frac{c_{00}^{(u)*}\vec{b}_u}{m_{u,3}^2} - \frac{c_{00}^{(d)*}\vec{b}_d}{m_{d,3}^2} \right\| + O(\varepsilon^2),$$
giving at small $\varepsilon \ll 1$:
$$R(\varepsilon) := \frac{\theta_3}{m_{d,1}/m_{d,3}} = \frac{\left\| \frac{M_u \hat{a}_u}{m_{u,3}} - \frac{M_d \hat{a}_d}{m_{d,3}} + O(m_2/m_3) \right\|}{\left|\hat{b}_{d,\perp}^\dagger M_d \hat{a}_{d,\perp} / m_{d,3}\right|} + O(\varepsilon).$$

From this exact formula, we pre-register **FOUR** sharp predictions:
1. **Dependence on strength $\varepsilon$ (*"however strongly"*):**
   - For a **fixed** breaking operator $M$ in the small-$\varepsilon$ regime ($\varepsilon \ll m_2/m_3$), **$\varepsilon$ cancels out** so $R(\varepsilon) \to R_0$ (a constant independent of $\varepsilon$!).
   - For **large** $\varepsilon$ ($\varepsilon \gtrsim m_2 / m_3$ or $O(1)$), nonlinear saturation ($\theta_3 \le 1$, $m_{d,1}/m_{d,3}$ growing toward $O(1)$) causes $R(\varepsilon)$ to **drift strongly** away from $R_0$ — so $R$ is **NOT** independent of strength *"however strongly"*.
2. **Dependence on what breaks the charge (*"whatever breaks the charge"*):**
   - **EXPECTED: NO — $R$ is NOT one single number for a history whatever breaks the charge!**
   - Specifically, $R_0$ depends on **BOTH**:
     - **(a) Which operator $M$ breaks `P-979`** (different operators $M$ — e.g. `H . J_diag` vs `D_a D_b` vs `F_{ab} J_{TM}` vs additive point terms — have different $2 \times 2$ matrices on the 2D bending space, changing $\|M\hat{a}\| / |\hat{b}_\perp^\dagger M \hat{a}_\perp|$; in particular a pure `(1/2, 1/2)` breaker $c_{00} \neq 0, M = 0$ sends $R \to \infty$ because $m_{d,1} = 0$ while $\theta_3 \neq 0$!), AND
     - **(b) The relative $u$-vs-$d$ strength ratio $\kappa := (k_u / m_{u,3}) / (k_d / m_{d,3})$** (if $M_u / m_{u,3} = M_d / m_{d,3}$ with $\hat{a}_u = \hat{a}_d$, the leading $O(\varepsilon)$ term in $\theta_3$ **cancels to 0**, collapsing $R_0$ down to $O(m_2 / m_3) \ll 1$!! Conversely, if $k_u/m_{u,3} \neq k_d/m_{d,3}$ — e.g. from `SU(5)` Casimirs $C_2(\mathbf{10}) = 18/5$ vs $C_2(\overline{\mathbf{5}}) = 12/5$ — then $R_0 \propto |\kappa - 1|$!).
   - **WAIT — ONE CRUCIAL SUB-CASE TO CHECK ON ACTUAL WAVES:** What if on a given history $M_w$, the **ONLY** geometrically allowed `3/2 x 3/2` overlap matrix $M_{\text{geom}}$ is **1-dimensional** (unique up to an overall scalar per sector, e.g. on a symmetric history or for one specific invariant tensor)? Even then, $R_0$ still varies with $\kappa = (k_u/m_{u,3})/(k_d/m_{d,3})$ and with any second operator ($c_{00}$ or point term)! We will compute **all** distinct geometric `3/2 x 3/2` overlap matrices directly on actual closed hyperbolic odd-history waves to see how many independent tensors exist and what exact $R$ values they produce!
3. **Can a history make $R$ much larger than 2–3 (or > 30)?**
   - **EXPECTED: YES!** Whenever $\hat{b}_{d,\perp}^\dagger M_d \hat{a}_{d,\perp}$ is **zero or anomalously small** on a history (for example: on a **self-reverse** history or **cyclic-power** history where symmetry aligns $\hat{a}_\perp$ and $\hat{b}_\perp$ into opposite eigenspaces, OR on an asymmetric history where the geometric wave overlap $|\hat{b}_\perp^\dagger M \hat{a}_\perp|$ happens to be small compared to $\|M \hat{a}\|$!), $m_{d,1}/m_{d,3}$ is suppressed (or vanishes at $O(\varepsilon)$, dropping to $O(\varepsilon^2)$!) while $\theta_3$ stays $O(\varepsilon)$, pushing **$R \gg 30$ (even $R \sim 1/\varepsilon \to \infty$!)**.

---

## 3. Explicit Kill Criteria (*"What Would End `B2132`'s New Sentence"* — Said Beforehand)

`B2132`'s renewed headline (*"the heaviest quark family hardly turns into the two others, on every curved odd history, by `P-979`'s charge alone, with $R \sim 2\text{--}3$"*) is **ENDED** if **any one** of the following is proved on actual closed curved odd-history waves:
1. **Kill A (`P-979` Fails on Asymmetric Curved Waves):** On a closed curved odd history with no symmetry at all, `P-979`'s charge fails to decouple the heaviest family for $u$ and $d$ simultaneously at $\varepsilon = 0$ (e.g., $\theta_3 > 0$ at $\varepsilon = 0$ or $\vec{b}_{\text{tree}} \neq 0$ breaking the `1/2` isolation).
2. **Kill B (Minimal 1-Loop Destroys `P-979`):** Going round once with **only** minimal 7D `SU(5)` gauge waves + Levi-Civita connection (no extra non-minimal operators) generates an $O(g^2)$ `P-979`-breaking mixing $\theta_3$ on an asymmetric curved history.
3. **Kill C (Unbounded / Uncontrolled $R$ on Actual Waves):** On actual curved-history waves, $R = \theta_3 / (m_{d,1}/m_{d,3})$ is **not** bounded near `2–3` (e.g. varies across orders of magnitude — from $O(m_2/m_3) \ll 1$ to $\gg 30$ or $\infty$ — depending on the history, the `P-979`-breaking operator, or the $u/d$ breaking ratio, so *"hardly turns by 2–3 times $m_{d,1}/m_{d,3}$"* cannot be stated universally without naming the breaking operator and $u/d$ ratio!).

0 of 19.
