# Pre-Registered Blind Expectations: Card M173 (`P-962` — "They Go Round Each Other")

**Seat:** `agy-002` (`agy-002/verify`)  
**Date:** 2026-12-26  
**Baseline:** `origin/main @ 14aa4d329`  
**Main's sealed hash:** `d3ea8b65600d737de81b67e5a4cd0f6ff8bf3824b526782f26e4bb54496ba08d` (unread)  
**Authorized files opened on `origin/main`:** `docs/seats/agy-002.md`, `frontier/B2107_.../FINDINGS.md`, `frontier/B2109_.../FINDINGS.md` (and nothing else on `P-962`).  
**Data Policy:** Strictly **0 of 19** (no empirical numbers anywhere).

All five answers below are derived **strictly by hand** and committed **before** writing or running any program.

---

## By-Hand Derivations & Pre-Registered Predictions (Q1–Q5)

### Q1. Reading off how much two rings of `l` and `r` go round each other ($\operatorname{lk}(\tilde{u}, \tilde{v})$)
In $T^1\mathcal{M} = \mathrm{PSL}_2(\mathbb{Z})\backslash\mathrm{PSL}_2(\mathbb{R}) \cong S^3 \setminus K_{\text{trefoil}}$, every closed oriented geodesic lifts to a modular knot on the Birman–Williams / Ghys Lorenz template $L(0, 0)$ (a positive braid with all `l`-strands passing over all `r`-strands). Ordering infinite periodic cyclic rotations lexicographically with `l < r`:
- **Combinatorial formula:**
  $$\operatorname{lk}(\tilde{u}, \tilde{v}) = \#\big\{(i, j) : u^{(i)} = l\,W\,r\cdots,\; v^{(j)} = r\,W\,l\cdots\big\} = \#\big\{(i, j) : u^{(i)} = r\,W\,l\cdots,\; v^{(j)} = l\,W\,r\cdots\big\},$$
  where $W$ is any finite (possibly empty) word of `l` and `r`.
- **Exact structural identities (pre-registered):**
  1. Positive and symmetric for all distinct primitive modular knots: $\operatorname{lk}(u, v) = \operatorname{lk}(v, u) \ge 1$.
  2. Invariant under `l <-> r` ($\operatorname{lk}(\operatorname{swap}(u), \operatorname{swap}(v)) = \operatorname{lk}(u, v)$) and under simultaneous reversal ($\operatorname{lk}(u^{-1}, v^{-1}) = \operatorname{lk}(u, v)$, where $w^{-1} = \operatorname{rev}(\operatorname{swap}(w))$).
  3. **Exact Crossing Decomposition Identity:**
     $$I_{\text{cross}}(u, v) = 2\big(\operatorname{lk}(u, v) + \operatorname{lk}(u, v^{-1})\big)$$
     (exact for all distinct unoriented geodesics $u, v$; `0` mismatches expected).
  4. **Exact Cusp / Rademacher Identity:** For every cyclic word $u$ and every $m > \max(\text{run}_l(u), \text{run}_r(u))$,
     $$\operatorname{lk}(u, l^m r) = \#l(u), \qquad \operatorname{lk}(u, r^m l) = \#r(u), \qquad \operatorname{lk}(u, l^m r) - \operatorname{lk}(u, r^m l) = \#l(u) - \#r(u) = \Phi(u) = \operatorname{lk}(\tilde{u}, K_{\text{trefoil}}).$$

### Q2. Which sizes agree with themselves?
- **Exact prediction:** The **exact same hyperbolic lengths** $\ell(w) = 2\operatorname{arccosh}(\tfrac{1}{2}\operatorname{tr} M_w)$ of the evenly curved modular surface $\mathcal{M}$ as in `B2107`.
- **Two independent by-hand proofs:**
  1. *Combinatorial:* Since $\ell(v^{-1}) = \ell(v)$, pairing $v$ and $v^{-1}$ gives $\sum_v \operatorname{lk}(u, v) e^{-\ell(v)} = \frac{1}{4}\sum_v I_{\text{cross}}(u, v) e^{-\ell(v)}$ identically at every cutoff!
  2. *3D Helicity / Arnold:* On $T^1\mathcal{M}$, $d\omega_X = \omega_H \wedge \omega_V = \iota_X \mathrm{vol}$, so the asymptotic linking density per unit length squared is $\frac{1}{\operatorname{Vol}(T^1\mathcal{M})} = \frac{3}{2\pi^2} = \frac{1}{4}\cdot\frac{6}{\pi^2}$, and the Rademacher closed-1-form freedom vanishes identically by `l <-> r` symmetry.

### Q3. Linear response to a small disturbance (named by hand before running!)
Split any mean-zero disturbance $\delta\ell(v)$ into its **direction-even** part ($\delta\ell(v^{-1}) = +\delta\ell(v)$: does NOT hear the direction) and **direction-odd** part ($\delta\ell(v^{-1}) = -\delta\ell(v)$: DOES hear the direction):

1. **For what DOES NOT hear the direction (even $m$: Maass waves & even-$k$ holomorphic forms):**
   - By the exact identity $I_{\text{cross}}(u, v) = 2(\operatorname{lk}(u, v) + \operatorname{lk}(u, v^{-1}))$, the linear-response operator on the entire direction-even subspace is **100% identical** to `B2109`!
   - Every mode with Casimir eigenvalue $L$ returns **`-2 / L`**:
     - Even-$k$ holomorphic cusp forms ($L = -k(k-1)$): **`+2 / (k(k-1))`** — weight 12 ($k=6$): **`+1/15 = +0.06667`**; weight 16 ($k=8$): **`+1/28 = +0.03571`**; weight 20 ($k=10$): **`+1/45 = +0.02222`**; weight 24 ($k=12$, mult 2): **`+1/66 = +0.01515`**.
     - Maass waves ($L > 0$): **`-2 / L`** — first odd Maass cusp form ($L = 91.14$): **`-0.02194`**; continuous cusp spectrum ($L \ge 1/4$): down to **`-8`**.

2. **For what DOES hear the direction (odd $m$: odd-$k$ holomorphic forms, odd-$m$ Maass modes $*d\phi$, & $k=1$ Rademacher):**
   - Unlike `B2109` (where crossing annihilates the entire direction-odd subspace to `0`), linking **hears** direction-odd modes because $\operatorname{lk}(u, v) - \operatorname{lk}(u, v^{-1}) \neq 0$.
   - From our by-hand 3D Maurer–Cartan curl identity ($\operatorname{curl}^2 - \operatorname{curl} + L = 0$ on co-closed 1-forms) and the unique telescoping directed kernel $K_{\text{link}}(\theta) = (1 - |\theta|/\pi)|\sin\theta|$ (whose Fourier coefficients are $\hat{K}(m) = \frac{1}{\pi(1 - m^2)}$ for **every** $m \neq \pm 1$, both even and odd, and $\frac{1}{4\pi}$ at $m = \pm 1$):
     - **Odd-$k$ holomorphic cusp forms ($k \ge 3$ odd, $L = -k(k-1)$):** We predict they return with the **EXACT SAME formula `-2 / L = +2 / (k(k-1))`**, restoring the exact tones missing from `B2109`:
       - **Weight 18 ($k = 9$):** **`+1/36 = +0.02778`**
       - **Weight 22 ($k = 11$):** **`+1/55 = +0.01818`**
       - **Weight 26 ($k = 13$):** **`+1/78 = +0.01282`**
     - **Odd-$m$ Maass modes ($u = *d\phi$, $L > 0$):** Because the $m = \pm 1$ boundary hits the pole of $1/(1 - m^2)$ (yielding $(A_{\text{odd}} - 1)/(2L)$ vs $A_{\text{odd}}/(2L)$ from $K_{\text{link}}(\theta)$ alone, or exact $-2/L$ if the $m = \pm 1$ mode carries an additional $\cos\theta$ term), we predict a **negative** return on odd-$m$ Maass modes, and explicitly test numerically whether the odd-$m$ Maass eigenvalues match `-2 / L` (e.g. `-0.02194` at $L = 91.14$ and continuous cusp spectrum down to `-8`) or a shifted value!
   - **Falsifiers:** Any sign flip (`-1/36` instead of `+1/36`), factor-of-2 discrepancy (`+1/72` instead of `+1/36`), or vanishing (`0`) on weight 18 ($k=9$) or weight 22 ($k=11$), or any discrepancy on even-$m$ modes vs `B2109`.

### Q4. Making `l` dearer and `r` cheaper ($\delta\ell(v) = +\varepsilon(\#l(v) - \#r(v)) = +\varepsilon\,\Phi(v)$)
- Unlike `B2109` (where crossing returns **exact `0`** after one step), under linking **`l - r` does NOT vanish**.
- Because $\operatorname{lk}(u, l^m r) - \operatorname{lk}(u, r^m l) = \Phi(u)$ (`l`-heavy rings link more with `l`-heavy rings than with `r`-heavy rings), making `l` dearer and `r` cheaper causes `l`-heavy rings to lose more linking than `r`-heavy rings: **the disturbance comes back with the OPPOSITE SIGN (`l` cheaper, `r` dearer — strictly negative response!)**.
- Furthermore, because $\Phi$ is the non-square-integrable Rademacher / cusp-meridian class ($k = 1$, $L = 0$), we predict that its negative response grows in magnitude as the run-length cutoff $M$ increases (we will explicitly measure its growth law vs. $M$, checking whether it diverges toward $-\infty$ or approaches a finite negative limit, and whether it is an exact or approximate eigenmode).

### Q5. What going round tells that crossing does not
1. **Unchanged:** The self-consistent sizes themselves (same hyperbolic lengths $\ell(w)$) and the entire direction-even half of the linear-response spectrum (`-2/L` on Maass waves and even-$k$ forms).
2. **New (invisible to crossing):**
   - **Orientation / direction of every history:** Distinguishes $v$ from $v^{-1}$, making the **odd-$k$ holomorphic cusp forms** (weights $18, 22, 26, \dots$ at `1/36, 1/55, 1/78, ...`) and odd-direction Maass modes audible.
   - **The missing trefoil knot ($K_{\text{trefoil}}$) & Rademacher winding $\Phi = \#l - \#r$:** Crossing kills `l - r` in one step; linking hears it directly ($\operatorname{lk}(u, l^m r) - \operatorname{lk}(u, r^m l) = \Phi(u) = \operatorname{lk}(\tilde{u}, K_{\text{trefoil}})$) and pushes back against it!
   - **Universal positive 3D linking:** Every pair of distinct modular knots links positively ($\operatorname{lk} \ge 1$), including a geodesic with its own reverse ($\tilde{u}$ and $\widetilde{u^{-1}}$), which are identical unoriented lines in 2D.
