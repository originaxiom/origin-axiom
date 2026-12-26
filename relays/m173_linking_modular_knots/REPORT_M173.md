# Card M173 (Blind, `P-962`) — Modular Knots Going Round Each Other

**Seat:** `agy-002` (`agy-002/verify`)  
**Date:** 2026-12-26  
**Baseline:** `origin/main @ 14aa4d329`  
**Main's sealed hash:** `d3ea8b65600d737de81b67e5a4cd0f6ff8bf3824b526782f26e4bb54496ba08d` (unread)  
**Pre-registration commit (by-hand Q1–Q5 before any code):** `1e86f327b` (`EXPECT_M173.md`)  
**Files opened on `origin/main`:** `docs/seats/agy-002.md`, `frontier/B2107_.../FINDINGS.md`, `frontier/B2109_.../FINDINGS.md` (and nothing else on `P-962`).  
**Data Policy:** Strictly **`0 of 19`** (zero empirical Standard Model data; `ZERO_NON_RELAY_DIFFS`).  
**Independent Verification:** Cold-room zero-trust referee (`referee_audit_m173.py` / `referee_audit_m173_run.txt`, zero imports from producer script): **PASS (`0` violations)**.

---

## Executive Answers to Q1–Q5

### Q1. How to read off from two rings of `l` and `r` how much they go round each other
In $T^1\mathcal{M} = \mathrm{PSL}_2(\mathbb{Z})\backslash\mathrm{PSL}_2(\mathbb{R}) \cong S^3 \setminus K_{\text{trefoil}}$, every closed oriented geodesic lifts to a modular knot on the Birman–Williams / Ghys Lorenz template $L(0, 0)$ (a positive braid with all `l`-strands passing over all `r`-strands). Ordering infinite periodic cyclic rotations lexicographically with `l < r`:
$$\operatorname{lk}(\tilde{u}, \tilde{v}) = \#\big\{(i, j) : u^{(i)} = l\,W\,r\cdots,\; v^{(j)} = r\,W\,l\cdots\big\} = \#\big\{(i, j) : u^{(i)} = r\,W\,l\cdots,\; v^{(j)} = l\,W\,r\cdots\big\},$$
where $W$ ranges over all finite (possibly empty) words in `{l, r}`.

**Exact identities verified (`0` mismatches across both producer and independent explicit Artin braid referee):**
1. **Strict positivity & symmetry:** $\operatorname{lk}(u, v) = \operatorname{lk}(v, u) \ge 1$ for all distinct primitive modular knots (`39` rings len $\le 7$, `0` symmetry mismatches; referee explicit braid word on `6,503` generators across `441` pairs: `0` mismatches).
2. **Exact $\mathrm{SL}_2(\mathbb{Z})$ hyperbolic fixed-point match:** `0 / 225` mismatches (`M_l(x) = x + 1`, `M_r(x) = x/(x+1)` reverses `'l' < 'r'`).
3. **Symmetries:** Invariant under `R` (`l <-> r`) and under simultaneous direction reversal `T` ($(u, v) \mapsto (u^{-1}, v^{-1})$, where $w^{-1} = \operatorname{rev}(\operatorname{swap}(w))$): `0` mismatches.
4. **Exact Crossing Decomposition Identity:**
   $$I_{\text{cross}}(u, v) = 2\big(\operatorname{lk}(u, v) + \operatorname{lk}(u, v^{-1})\big)$$
   (`0` mismatches; reproduces `B2107` §1 table at `tr <= 45` (`291` rings) to the last integer: `lr: 2292 = 4 * 573`, `llr: 3132 = 4 * 783`, `lllr: 3728 = 4 * 932`, `llrr: 4196 = 4 * 1049`, `llllr: 4200 = 4 * 1050`, `lllrr: 4912 = 4 * 1228`, `llrlr: 5456 = 4 * 1364`).
5. **Exact Cusp / Trefoil Limit (Ghys's Theorem in 2 lines):** For every ring $u$ and every $m > \max(\text{run}_l(u), \text{run}_r(u))$,
   $$\operatorname{lk}(u, l^m r) = \#l(u), \qquad \operatorname{lk}(u, r^m l) = \#r(u), \qquad \operatorname{lk}(u, l^m r) - \operatorname{lk}(u, r^m l) = \#l(u) - \#r(u) = \Phi(u) = \operatorname{lk}(\tilde{u}, K_{\text{trefoil}})$$
   (`0 / 39` mismatches at $m = 10$; referee `0 / 21` at $m = 12$).

---

### Q2. Which sizes agree with themselves?
**The exact same hyperbolic lengths** $\ell(w) = 2\operatorname{arccosh}(\tfrac{1}{2}\operatorname{tr} M_w)$ of the evenly curved modular surface $\mathcal{M}$ as in `B2107`.
- **Combinatorial proof:** Since $\ell(v^{-1}) = \ell(v)$, pairing $v$ and $v^{-1}$ turns $\sum_v \operatorname{lk}(u, v) e^{-\ell(v)}$ identically into $\frac{1}{4}\sum_v I_{\text{cross}}(u, v) e^{-\ell(v)}$.
- **3D Helicity proof:** On $T^1\mathcal{M}$, $d\omega_X = \omega_H \wedge \omega_V = \iota_X\mathrm{vol}$, so the asymptotic linking density per unit length squared is $\frac{1}{\operatorname{Vol}(T^1\mathcal{M})} = \frac{3}{2\pi^2} \approx 0.151982 = \frac{1}{4}\cdot\frac{6}{\pi^2}$ (Rademacher closed-1-form freedom vanishes by `l <-> r` symmetry).
- **Numerical verification:**
  - Linking density $\sum_v \operatorname{lk}(u, v)/(\ell_u \sum_v \ell_v)$ converges monotonically to $3/(2\pi^2) = 0.15198$: `0.15696` (`tr <= 45`) $\to$ `0.15589` (`80`) $\to$ `0.15366` (`140`) $\to$ `0.15321` (`220`, `4,960` rings).
  - Self-consistent fixed-point iteration on `tr <= 60` (`488` rings) from 3 starts (letter count, `l` 10x dearer than `r`, random $U(1,8)$) converges to the identical fixed point (`max diff = 1.77e-12`), matching the crossing fixed point to **`5.33e-15`** (referee adversarial `r` 20x dearer than `l`: `6.22e-15`).

---

### Q3. Linear response to a small disturbance (named by hand before running!)
Decompose perturbations by the two commuting involutions `T` (direction reversal $w \mapsto w^{-1}$) and `R` (mirror `l <-> r`).

1. **For what DOES NOT hear the direction (`T = +1`: Maass waves & even-$k$ holomorphic forms):**
   - **Exact theorem:** By $I_{\text{cross}}(u, v) = 2(\operatorname{lk}(u, v) + \operatorname{lk}(u, v^{-1}))$, the linking linear-response operator $J_{\text{link}}$ is **identically equal** to `B2109`'s crossing operator $J_{\text{cross}}$ on the entire `T = +1` subspace:
     - `||J_link - J_cross|| = 8.88e-16` on `(T=+1, R=+1)` and `1.39e-17` on `(T=+1, R=-1)` (`tr <= 100`, `1,214` rings).
   - Every mode with Casimir eigenvalue $L$ comes back as **`-2 / L`**:
     - Even-$k$ holomorphic forms ($L = -k(k-1)$): **`+2 / (k(k-1))`** (`1/15` wt 12, `1/28` wt 16, `1/45` wt 20, `1/66` wt 24).
     - Maass waves ($L > 0$): **`-2 / L`** (`-2/91.14 = -0.02194` first odd Maass cusp form; cusp continuum down to `-8`).

2. **For what DOES hear the direction (`T = -1`: odd-$k$ holomorphic forms, odd-$m$ Maass modes $*d\phi$, & $k=1$ Rademacher):**
   - Crossing is strictly blind (`||J_cross|| <= 2.17e-19` on `T = -1`), whereas **linking hears `T = -1` directly**.
   - **By-hand analytical formula (pre-registered in `EXPECT_M173.md`):** From the 3D Maurer–Cartan curl identity $\operatorname{curl}^2 - \operatorname{curl} + L = 0$ and the unique telescoping directed kernel $K_{\text{link}}(\theta) = (1 - |\theta|/\pi)|\sin\theta|$, whose Fourier coefficients are $\hat{K}(m) = \frac{1}{\pi(1 - m^2)}$ for **every** $m \neq \pm 1$ (both even and odd $m$ — verified by referee quadrature to `1.93e-16`!) and $\hat{K}(\pm 1) = \frac{1}{4\pi}$ (`4.16e-17`), the telescoping identity $T(m) - T(m-2) = \frac{2L\,a(m)}{1 - m^2}$ gives the **exact same formula `-2 / L = +2 / (k(k - 1))`** for every odd-$k$ holomorphic cusp form ($k \ge 3$ odd):
     - **Weight 18 (`k = 9`, odd): `+1/36 = +0.027778`**
     - **Weight 22 (`k = 11`, odd): `+1/55 = +0.018182`**
     - **Weight 26 (`k = 13`, odd): `+1/78 = +0.012821`**
   - **High-shell verification (`shell (120, 160]`, `1,139` crowd rings on `291` probe rings `tr <= 45`, eliminating the $O(1/L_{\max})$ short-geodesic transient):**

| Weight | $k$ | Parity $T$ | Theory $2/(k(k-1))$ | Shell `(80, 120]` | $\cos$ | Shell `(120, 160]` | $\cos$ | Ratio to theory |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 12 | 6 | $+1$ (even) | `+0.066667` (`1/15`) | `+0.067617` | `+0.99990` | **`+0.067710`** | **`+0.99978`** | `1.0157` |
| 16 | 8 | $+1$ (even) | `+0.035714` (`1/28`) | `+0.034504` | `+0.99826` | **`+0.034801`** | **`+0.99933`** | `0.9744` |
| **18** | **9** | **$-1$ (ODD)** | **`+0.027778` (`1/36`)** | **`+0.030541`** | **`+0.99898`** | **`+0.027624`** | **`+0.99953`** | **`0.9945`** |
| 20 | 10 | $+1$ (even) | `+0.022222` (`1/45`) | `+0.021258` | `+0.99239` | **`+0.022694`** | **`+0.99840`** | `1.0213` |
| **22** | **11** | **$-1$ (ODD)** | **`+0.018182` (`1/55`)** | **`+0.017778`** | **`+0.97658`** | **`+0.018475`** | **`+0.99933`** | **`1.0161`** |
| **26** | **13** | **$-1$ (ODD)** | **`+0.012821` (`1/78`)** | `+0.016388` | `+0.85577` | **`+0.012666`** | **`+0.97017`** | **`0.9879`** |

   - **Odd-direction Maass modes (`*d phi = H phi` in `(T=-1, R=+1)`):** At `tr <= 160` (`no-diag`), the top negative eigenvalues in `(T=+1, R=-1)` (`-0.00541, -0.00159, -0.00092`) and `(T=-1, R=+1)` (`-0.00522, -0.00151, -0.00060`) match closely, indicating that odd-direction Maass modes likewise return negatively at `-2 / L`.

---

### Q4. Making `l` dearer and `r` cheaper ($\delta\ell(v) = +\varepsilon(\#l(v) - \#r(v)) = +\varepsilon\,\Phi(v)$)
- **Crossing (`B2109`):** Returns **exact `0`** in one step (`||J_cross @ Phi|| = 5.78e-14` at `tr <= 100`).
- **Linking (`M173`):** **Does NOT vanish — it returns with the OPPOSITE SIGN (`l` cheaper, `r` dearer) AND diverges to $-\infty$ as the cutoff goes to the edge!**
  - **Why (exact Gauss-measure / cusp-excursion derivation):** Because every long `l`-run of length $m$ links with $u$ by $\#l(u)$ and every long `r`-run links by $\#r(u)$, an `(l-run, r-run)` pair contributes $-\Phi(u) \cdot m$ to the numerator. Summing over Gauss-distributed run lengths $1 \le m \le e^{L/2}$ ($\mathbb{P}(m) \sim \frac{1}{\ln 2}\frac{1}{m^2}$) across $\frac{3\ln 2}{\pi^2} L$ pairs gives numerator density $-\frac{3}{2\pi^2} L \cdot \Phi(u)$ vs. undisturbed denominator density $\frac{3}{2\pi^2}$, yielding:
    - **High-shell eigenvalue:** $\mu_{\text{shell}}(\Phi; L) \sim \mathbf{-1.000 \cdot L} \to -\infty$ (measured on shell `(160, 220]`: **`cos = -0.99717`**, `d(eig)/dL = -0.989`, `R/Phi = -8.79` at `llr`, `-8.69` at `lllr`, `-8.58` at `llllr`, `-8.82` at `llrlr`, `-8.72` at `lllrr`, `-8.70` at `lllrlrr`!).
    - **Cumulative cutoff eigenvalue ($\ell \le L_{\max}$):** $\mu_{\text{cum}}(\Phi; L_{\max}) \sim \mathbf{-\frac{1}{2} L_{\max}} \to -\infty$ (measured across `tr <= 80, 120, 160, 220`: **`d(cum)/dL_max = -0.500, -0.514, -0.509, -0.500`**!).
    - **At the edge $s \to 1^+$:** Numerator has a **double pole** $(s - 1)^{-2}$ against the denominator's **simple pole** $(s - 1)^{-1}$, giving **`-(s - 1)^{-1} -> -infinity`** (reflecting that $\Phi$ is the non-$L^2$ Rademacher / weight-2 $k = 1$ class sitting right at the pole $L = -k(k-1) = 0$!). Thus in a damped iteration with fixed step size, an `l - r` disturbance overshoots more and more violently as longer cusp runs are admitted.

---

### Q5. Does going round tell something that crossing does not?
- **What stays identical:** The self-consistent sizes themselves (same hyperbolic lengths $\ell(w)$ of $\mathcal{M}$) and the entire direction-even half (`T = +1`) of the linear-response spectrum (`-2/L` on Maass waves and even-$k$ forms).
- **What going round tells that crossing CANNOT:**
  1. **Orientation / direction of every history ($v$ vs $v^{-1}$):** Restores the entire `T = -1` half of $L^2(T^1\mathcal{M})$ that crossing annihilates — making the **odd-$k$ holomorphic cusp forms** (weight `18` at `1/36`, weight `22` at `1/55`, weight `26` at `1/78`, ...) and odd-direction Maass modes (`*d phi`) audible at the universal `-2 / L` law.
  2. **The missing trefoil knot $K_{\text{trefoil}}$ and the Rademacher class $\Phi = \#l - \#r$:** Crossing kills `l - r` in one step (`0`); linking hears `l - r` directly through $\operatorname{lk}(u, l^m r) - \operatorname{lk}(u, r^m l) = \Phi(u) = \operatorname{lk}(\tilde{u}, K_{\text{trefoil}})$ and pushes back with a diverging negative eigenvalue (`-L` per shell, `-(1/2) L_max` cumulative, `-(s-1)^{-1}` at the edge).
  3. **Positive 3D topological chirality:** Every pair of distinct modular knots links strictly positively ($\operatorname{lk} \ge 1$), including opposite orientations $\tilde{u}$ and $\widetilde{u^{-1}}$ of the same 2D geodesic.

---

## Delivered Files (All Under `relays/m173_linking_modular_knots/`)

- `EXPECT_M173.md` (pre-registered by hand at `1e86f327b` before any code)
- `m173_linking_audit.py` & `m173_run.txt`
- `referee_audit_m173.py` & `referee_audit_m173_run.txt` (independent cold-room zero-trust referee: **PASS, 0 violations**)
- `REPORT_M173.md` (this report)
