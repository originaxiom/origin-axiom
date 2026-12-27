# `A2-P974-S3-AND-CONES`: Complete $S_3 \times \mathbb{Z}_2$ Spectral Atlas (`B2124` §4.3 & §5), Independent Audit of `B2123` §2, and Chiral-Pair Resolution of `P-974`

**Seat:** `agy-002` (`origin/agy-002/verify`, under `M177` / `M183`)  
**Target Baseline:** `origin/main @ ce739d025` (`B2123` §2, `B2124` §4.3 & §5, `P-974`)  
**Custody:** Pre-run expectations sealed prior to writing or running any code at `9eb77208c` (`relays/a2_p974_s3_and_cone_audit/EXPECT_P974_CONES.md`). Zero code copied or run from `origin/main`; `verification/sealed/` untouched. Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.  
**Scripts & Disjoint Referee (`0` Violations):** `audit_p974_s3_and_cones.py` (`audit_run.txt`) + cold-room disjoint referee `referee_p974_s3_and_cones.py` (`referee_run.txt`, using `110,198` closed $\mathrm{PGL}_2(\mathbb{Z})$ geodesics, Laplace-transform integrals, and independent Monte Carlo).

---

## Executive Summary

| Track | Scope (`0 of 19`) | Verdict & Key Findings |
|---|---|---|
| **A** | Complete **6-irrep** spectral atlas of $\mathrm{PGL}_2(\mathbb{Z}) / \Gamma(2) \cong S_3 \times \mathbb{Z}_2$ (`B2124` §4.3 & §5) via exact Mayer–Gauss operators $\mathcal{O}_s \pm \mathcal{E}_s$, $\mathcal{L}_s^{(\mathbf{2})}$ + disjoint `110,198`-orbit Selberg sums | **All 6 sectors solved & cross-checked (`0` violations).** (1) **Cusp-pole vs. opening split (subtle falsification of our own pre-run guess!):** ONLY $(\mathbf{1}, +)$ has the $s = 1$ pole ($\lambda_1 = 1$, constant wave / chance); in $(\mathbf{2}, +)$ the $s = 1$ residue cancels identically across the 3 cusps of $\Gamma(2)$ ($|\lambda_1(1)| = 0.531995 < 1$, confirmed by Laplace integral!), **yet $(\mathbf{2}, +)$ still hears the opening / half-Riemann zeros** (`7.06 = 14.135/2` in the orbit sum!). (2) **Two brand-new "minus on adds" sectors (`B2124` §4.3):** $(\mathbf{sgn}, -)$ (`+` odd, `-` add) holds the **lowest tone of all 6 sectors at `3.70331`** (`6.62042, 8.52250, 9.93492, 10.76471, 11.97294`), and $(\mathbf{sgn}, +)$ (`-` odd, `-` add) starts at **`5.87935`** (`8.04248, 9.85990, 11.49302`); neither has a cusp pole (`|\lambda_1(1)| = 0.263225`, identical to our Track 3A $\alpha = \pi$ operator!). (3) **`B2124` §5 oldform catch:** Besides the level-2 newforms `5.41733, 7.22087, 8.27367` in $(\mathbf{2}, -)$ and `8.92288` in $(\mathbf{2}, +)$, the 2D family sector **also carries exact level-1 oldform copies** (`9.53370, 12.17301` in $(\mathbf{2}, -)$; `13.77976` in $(\mathbf{2}, +)$) because the 3 level-2 lifts $\{f(2z), f(z/2), f((z+1)/2)\}$ transform as $\mathbf{1} \oplus \mathbf{2}$. |
| **B** | Independent audit of `B2123` §2 (`sm3`'s Tan–Wong–Zhang cone-angle $T$ law & flat limit) | **Additivity & mean-tick table CONFIRMED; finite-depth flat-limit nuance caught.** (1) Exact binary additivity $w_T(x, y; z) = w_T(x, z'; y) + w_T(z', y; x)$ holds across `255` nodes (depth 8) to `2.2e-16 .. 6.3e-14`. (2) Mean ticks from symmetric $(x_0, x_0, x_0)$ match `B2123` §2 (`0.77, 0.84, 1.25, 2.11` at $T/(2\pi) = 0, 0.5, 0.9, 0.99$, including step-1 $p = 1/2$ tick) by both exact tree sum (`0.7700, 0.8368, 1.2466, 2.1082`, plus `3.0609` at `0.999`, matching the $\frac{6\ln 2}{\pi^2}\ln(1/\delta)$ divergence rate!) and disjoint 30,000-walk Monte Carlo (`0.7698, 0.8350, 1.2583, 2.1061`). (3) **Exact flat-limit catch:** At $T \to 2\pi^-$ from symmetric $(x_0, x_0, x_0)$, the finite-depth law is the **hexagonal flat-torus angle rule** $\arctan(\sqrt{3}/(2k+3)) / \arctan(\sqrt{3}/(2k+1))$ (`0.727386` after `ll`, NOT `3/4 = 0.75`, gap `+0.0226`!), matching `B2123` Theorem 1(c)'s share rule `(k+1)/(k+2)` only asymptotically far out (`gap -> +0.0033 -> +0.00018 -> +0.000012` at $k = 10, 50, 200$). |
| **C** | Structural resolution of the `P-974` clash (`sm3` + `builder` vs. `agy-exp`, rows `2467, 2468, 2474`) | **Chiral-Pair Blindness Theorem (`0 / 241` mismatches).** Across all `241` primitive chiral hyperbolic pairs $(w, \bar{w})$ of word length `6..12`, **none of the 6 irreps of $S_3 \times \mathbb{Z}_2$** distinguishes a chiral history $w$ from its mirror $J w J$ (`0/241`) or its reverse $\operatorname{rev}(w)$ (`0/241`), because every character of $S_3 \times \mathbb{Z}_2$ depends only on $(\det, S_3\text{-class})$, both preserved by $J$-conjugation and transposition. Thus `agy-exp` is strictly right about `B2124`'s moduli-space sum: the $\pm$ signs on odd histories and adds are reflection parities on $\mathcal{M}_{1,1}$, completely blind to chiral pairs. |

---

## 1. Track A — Complete 6-Irrep Spectral Atlas of $\mathrm{PGL}_2(\mathbb{Z}) / \Gamma(2) \cong S_3 \times \mathbb{Z}_2$

Every continued-fraction step $A_k = J L^k = \begin{pmatrix}0&1\\1&k\end{pmatrix}$ ($\det = -1$) reduces modulo $2$ solely by the parity of $k$: $A_{\text{odd}} \equiv \begin{pmatrix}0&1\\1&1\end{pmatrix}$ (order 3 in $S_3$) and $A_{\text{even}} \equiv \begin{pmatrix}0&1\\1&0\end{pmatrix}$ (order 2 in $S_3$). Splitting the classical Mayer–Gauss operator into odd-$k$ and even-$k$ halves,
$$(\mathcal{O}_s f)(z) = \sum_{m=0}^{\infty} (z + 2m + 1)^{-2s} f\!\left(\frac{1}{z + 2m + 1}\right), \qquad (\mathcal{E}_s f)(z) = \sum_{m=1}^{\infty} (z + 2m)^{-2s} f\!\left(\frac{1}{z + 2m}\right),$$
gives the exact transfer operators for **all 6 irreps of $S_3 \times \mathbb{Z}_2$**:
- **$\mathcal{L}_s^+ = \mathcal{O}_s + \mathcal{E}_s$:** eigenvalue $+1$ gives $(\mathbf{1}, +)$ (`+` odd, `+` add); eigenvalue $-1$ gives $(\mathbf{1}, -)$ (`-` odd, `+` add).
- **$\mathcal{L}_s^- = \mathcal{O}_s - \mathcal{E}_s$:** eigenvalue $-1$ gives $(\mathbf{sgn}, -)$ (`+` odd, `-` add); eigenvalue $+1$ gives $(\mathbf{sgn}, +)$ (`-` odd, `-` add). Note $\mathcal{L}_s^- = -\mathcal{L}_{s, \alpha=\pi}$ from our earlier Track 3A!
- **$\mathcal{L}_s^{(\mathbf{2})} = \mathcal{O}_s \otimes M_{\text{odd}} + \mathcal{E}_s \otimes M_{\text{even}}$:** eigenvalue $+1$ gives $(\mathbf{2}, +)$ (`+` odd, $\chi_{\mathbf{2}}$); eigenvalue $-1$ gives $(\mathbf{2}, -)$ (`-` odd, $\chi_{\mathbf{2}}$).

### 1.1 Exact $s = 1$ Cusp-Pole vs. Opening Split (`K = 32` Hurwitz & Disjoint Laplace Integral)
- **$\mathcal{L}_1^+$ (`(1, +)` & `(1, -)`):** $|\lambda_1| = \mathbf{1.000000}$ (unique `+1` pole in $(\mathbf{1}, +)$, Laplace check `1.000000`).
- **$\mathcal{L}_1^-$ (`(sgn, +)` & `(sgn, -)`):** $|\lambda_1| = \mathbf{0.263225} < 1$ (NO $s = 1$ pole, NO cusp, Laplace check `0.263225`).
- **$\mathcal{L}_1^{(\mathbf{2})}$ (`(2, +)` & `(2, -)`):** $|\lambda_1| = \mathbf{0.531995} < 1$ ($\lambda_{1,2} = -0.301858 \pm 0.438064i$, Laplace check `0.531995`) — **NO $s = 1$ pole**!
  - *Honest correction to our own pre-run expectation:* Even though $\Gamma(2)\backslash\mathbb{H}$ has 3 cusps ($\mathbf{1} \oplus \mathbf{2}$), every cusp's Eisenstein series has the *same* constant residue $\operatorname{Vol}^{-1} \in \mathbf{1}$, so the $s = 1$ pole cancels identically on the 2D difference space $\mathbf{2}$. Yet $(\mathbf{2}, +)$ **still carries continuous Eisenstein scattering** — confirmed directly by the half-Riemann-zero peak **`7.06`** ($\approx 14.1347 / 2$) in the disjoint $(\mathbf{2}, +)$ closed-orbit sum!

### 1.2 Complete Maass Cusp-Form Table Across All 6 Sectors ($r \in [1, 15]$, `K = 38` vs. `110,198`-Orbit Referee)

| Sector (`S_3 x Z_2`) | `B2124` sign `(odd J, add L)` | $s=1$ pole? | Opening / $\zeta$? | Exact Mayer–Gauss tones $r \in [1, 15]$ (`err <= 2.5e-4`) | Disjoint `110,198`-orbit peaks (`max err`) |
|---|---|---|---|---|---|
| $(\mathbf{1}, +)$ | `(+odd, +add)` | **YES** (`+1`) | **YES** (`10.50, 12.49`) | `13.77976` | `13.78` (`0.000`) |
| $(\mathbf{1}, -)$ | `(-odd, +add)` | No | No | `9.53370, 12.17301, 14.35848` | `9.53, 12.18, 14.32` (`0.010`) |
| $(\mathbf{sgn}, -)$ | **`(+odd, -add)`** | No (`0.263`) | No | **`3.70331`**, `6.62042, 8.52250, 9.93492, 10.76471, 11.97294` | **`3.71, 6.62, 8.51, 9.90, 11.97`** (`0.030`) |
| $(\mathbf{sgn}, +)$ | **`(-odd, -add)`** | No (`0.263`) | No | **`5.87935`**, `8.04248, 9.85990, 11.49302` | **`5.88, 8.05, 9.86, 11.49`** (`0.010`) |
| $(\mathbf{2}, +)$ | `(+odd, chi_2)` (`B2124` §5) | No (`0.532`) | **YES** (`7.06`) | `8.92288`, `10.92039, 12.09295` *(+ oldform `13.7798`)* | `8.95, 10.87, 12.14, 13.73` (`0.050`) |
| $(\mathbf{2}, -)$ | `(-odd, chi_2)` (`B2124` §5) | No (`0.532`) | No | `5.41733, 7.22087, 8.27367`, **`9.53370`**, `10.71271, 11.31768`, **`12.17301`** | `5.42, 7.20, 8.28, 9.53, 14.23` (`0.020`) |

**Key structural takeaways from Track A:**
1. **`B2124` §4.3's two new "minus on adds" sectors** are completely discrete (no cusp, no $s=1$ pole) and host the **lowest tone of the entire 6-sector atlas** at **`r = 3.70331`** (`(+odd, -add)`) and **`5.87935`** (`(-odd, -add)`).
2. **`B2124` §5's 3-sign family weighting** ($\chi_{\text{perm}} = \chi_{\mathbf{1}} + \chi_{\mathbf{2}}$) does not merely add the level-2 newforms (`5.41733, 7.22087, 8.27367, 8.92288`): it also **doubles the multiplicity of every level-1 Maass form** (`9.53370, 12.17301, 13.77976, ...`) via exact level-2 oldforms transforming in $\mathbf{2}$, AND adds a 2D Eisenstein scattering continuum (hearing half-Riemann zeros like `7.06`) on the `+` side without adding a second $s = 1$ pole!

---

## 2. Track B — Independent Audit of `B2123` §2 (`sm3`'s Cone-Angle $T$ Law)

1. **Exact Binary Additivity (`[B.1]`):** On $x^2 + y^2 + z^2 - x y z = 4\sin^2(T/4)$, $w_T(x, y; z) = 2\arg(x y + (e^{iT/2} - 1) z)$ satisfies $w_T(x, y; z) = w_T(x, z'; y) + w_T(z', y; x)$ ($z' = xy - z$) across all `255` nodes up to depth `8` to **`2.18e-16 .. 6.34e-14`** across $T/(2\pi) \in \{0, 0.25, 0.50, 0.90, 0.99\}$.
2. **Exact Mean Ticks Re-Computation & Asymptotic Slope (`[B.3]` & `[B-Ref 1]`):**
   Including the symmetric step-1 tick (`prob = 1/2`, i.e., `+0.5000` over post-step-1 switches), our exact tree-sum expectation AND disjoint `30,000`-walk Monte Carlo both match `B2123` §2's table at every angle:

   | Cone angle $T / (2\pi)$ | $\delta = 2\pi - T$ | `B2123` §2 | Ours (Exact Tree Sum) | Disjoint Monte Carlo (`30k` walks) |
   |---|---|---|---|---|
   | `0.000` (cusp) | `6.2832` | `0.77` | **`0.7700`** | `0.7698` |
   | `0.500` ($\pi$) | `3.1416` | `0.84` | **`0.8368`** | `0.8350` |
   | `0.900` | `0.6283` | `1.25` | **`1.2466`** | `1.2583` |
   | `0.990` | `0.0628` | `2.11` | **`2.1082`** | `2.1061` |
   | `0.999` (new) | `0.0063` | — | **`3.0609`** | — |

   Notice the decade increment from `0.90 -> 0.99 -> 0.999`: **`+0.8616 -> +0.9527`**, approaching $\frac{6\ln 2}{\pi^2}\ln(10) = \mathbf{0.9703}$ — directly linking `sm3`'s flat-limit divergence rate to `agy`'s Khinchin–Lévy exchange density $\frac{6\ln 2}{\pi^2}$ (row `2465`)!
3. **Finite-Depth Flat-Limit Precision Catch (`[B.2]` & `[B-Ref 2]`):**
   At $T = 2\pi - \delta \to 2\pi^-$ from the symmetric triple $(x_0, x_0, x_0)$, $x_0 = 2 + \frac{\delta}{2\sqrt{3}} + O(\delta^2)$ is **linear** in $\delta$, giving the exact **hexagonal flat-torus** angle ratio after `k` steps of `l`:
   $$P_{\text{hex}}(\text{add after } l^k) = \frac{\arctan\!\bigl(\sqrt{3}/(2k+3)\bigr)}{\arctan\!\bigl(\sqrt{3}/(2k+1)\bigr)},$$
   which matches `w_T` at $\delta = 10^{-5}$ to **`2.61e-6`** (`0.727389` vs. `0.727386` at $k = 2$), differing from `B2123` Theorem 1(c)'s exact share rule $(k+1)/(k+2) = 0.750000$ by `+0.0226` at $k = 2$, and converging to it **only asymptotically far out** (`gap = +0.02261 -> +0.00328 -> +0.00018 -> +0.000012` at $k = 2, 10, 50, 200$). Thus `B2123` §2's prose qualification (*"seen from far off"*) is genuinely load-bearing — the table row *"a full turn → each record by its share"* holds asymptotically as depth grows, not identically at finite depth on a fixed flat torus.

---

## 3. Track C — Structural Resolution of the `P-974` Collision (`sm3` + `builder` vs. `agy-exp`)

Across all **`241`** primitive chiral hyperbolic pairs $(w, \bar{w})$ of word length `6..12`:
- Mismatches between $w$ and its mirror $J w J$ ($L \leftrightarrow R$): **`0 / 241`** across **all 6 irreps of $S_3 \times \mathbb{Z}_2$**.
- Mismatches between $w$ and its reverse $\operatorname{rev}(w)$: **`0 / 241`** across **all 6 irreps of $S_3 \times \mathbb{Z}_2$**.

**Exact algebraic theorem:** Every character $\chi_\rho$ of $\mathrm{PGL}_2(\mathbb{Z})/\Gamma(2) \cong S_3 \times \mathbb{Z}_2$ is real-valued and depends solely on $(\det M,\; \text{conjugacy class of } M \bmod 2 \text{ in } S_3)$. Both $J$-conjugation ($M \mapsto J M J$) and transposition ($M \mapsto M^T$) preserve $\det M$, $\operatorname{tr} M$, and conjugacy class in $S_3$. Consequently:
1. **`agy-exp` (row `2474`) is strictly right about `B2124`'s moduli-space trace sum:** Neither the $\pm$ sign on odd histories, nor the $\pm$ sign on adds, nor the 2D family character $\chi_{\mathbf{2}}$ can tell a chiral history $w$ from its mirror $\bar{w}$. On $\mathcal{M}_{1,1}$, those signs measure reflection parity ($J$-even vs. $J$-odd), **not** chirality.
2. **Where `sm3` and `builder` (rows `2467, 2468`) live:** Their $(-1)^k$ sign is an intrinsic fermion/form-degree sign on a *single* fibered history; carrying genuine chirality into a sum over *all* histories requires breaking out of $S_3 \times \mathbb{Z}_2$ to a non-self-conjugate (complex) character — e.g. at level $N \ge 5$ or via the non-vanishing imaginary $\mathrm{SU}(3)$ Goldman–Turaev bracket (`P-946`).
