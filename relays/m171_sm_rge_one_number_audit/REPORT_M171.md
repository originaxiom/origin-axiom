# Report M171 — Strict Audit of `sm/banking` `ON_THE_WAY_DOWN.md` (`P-951`, `P-952`)

- **Seat / branch:** `agy-002` (`fam3-v1-high-03`), `agy-002/verify`
- **Card:** `M171` (`origin/main @ ade9abc53`; target files `relays/sm_thoughts_2026-12-24/ON_THE_WAY_DOWN.md` and `A_RELATION_THAT_EVERY_HISTORY_KEEPS.md` on `sm/banking @ 46e66f6f0`).
- **Discipline:** Strictly **`0 of 19`** — letters only, every gauge strength, Yukawa matrix, and RG interval drawn at random; zero measured numbers looked up or entered anywhere.
- **Pre-registration:** [`EXPECT_M171.md`](EXPECT_M171.md) committed strictly **UNREAD** before fetching `46e66f6f0` at **`8ac3021bf`** (`SHA-256 10c8e6b40168ca04731ae53760bb56378ac53960e8418d763ccccd9ffd04046a`).
- **Standalone verification:** [`m171_audit.py`](m171_audit.py) / [`m171_audit_run.txt`](m171_audit_run.txt) (zero imports from `main` or peers; all tests `T1`–`T4` passed with exit code `0`, Haar unitary basis-scrambling error `2.97e-13`, Guardrail 4 ODE benchmark error `1.45e-13`).

---

## Executive Verdict (In One Paragraph)

1. **Q1 (Formula):** **Yes, 100% exact at 1-loop** for $n_g = 3$ families and $n_H = 1$ doublet: rebuilding all beta functions and anomalous dimensions from the charges alone yields $\rho = x_1^{20/41} x_3^{8/7}$ (`T1`, verified on full $3 \times 3$ complex matrix 1-loop RGEs to `6.11e-14`, `T2`) — with two clarifications: (a) $x_1, x_3$ must be **squared-coupling ratios** $\alpha_i(\mu)/\alpha_i(\Lambda) = g_i^2(\mu)/g_i^2(\Lambda)$ (not linear $g_i$), and (b) the formula does **not** require `B2087`'s single UV strength $\alpha_1(\Lambda) = \alpha_3(\Lambda)$ (it holds for arbitrary non-unified UV strengths!).
2. **Q2 (Section 2 proof & smallness):** **Yes, Section 2's proof holds cleanly** — even for complex matrices and $O(1)$ large mixing $t_1, t_2, t_3$ (`T2`: error `6.11e-14` at `max 2nd-largest t_i = 0.454`) — provided **$y_d, y_e \ll 1$**, **$y_c, y_u \ll 1$** *(omitted from §4's table!)*, and **$y_\nu \ll 1$** (`T3`). Conversely, pure 2-loop universal gauge running does *not* break the algebraic Long relation; it shifts only the single scalar $\rho \to \rho_{\text{eff}}$ (`T3[3D]`: error drops from `8.95e-3` to `4.18e-16`).
3. **Q3 (Both relations together & unknowns):** Depends sharply on what is treated as known (`T4`):
   - **Purely in letters** (neither $\Lambda$ nor IR $g_i, y_t$ given): **`2` unknowns ($\rho, z$), `0` equality tests** (only inequalities $\rho > 0, z > 1, g(\rho) \ge 0$; note `g(\rho) >= 0` already rejects `55.7%` of random 8-tuples even for Long alone, `T4[4A]`).
   - **Knowing IR $(g_1, g_2, g_3, y_t)$ with unknown UV scale $\Lambda$** (no `B2087`, no differences, no two-point terms): **`1` unknown ($\Lambda$) eliminated between `2` equations $\implies$ `0` unknowns left, `1` genuine test** (`T4[4B]`: residual `1.29e-11` on `15` true histories vs. $\ge 5.3 \times 10^{-2}$ on `15` controls).
   - **If `B2087` ($\alpha_1(\Lambda) = \alpha_3(\Lambda)$) is imposed as §1 states:** $(\alpha_1(\mu), \alpha_3(\mu))$ **already fixes $\Lambda$ and $\rho$ (`T4[4C]`: `2.78e-17`)**, contradicting §3's claim that $\rho$ is unknown, and leaving **`0` unknowns (`1` test from Long alone, `2` from Long + Short)**.

---

## 1. Q1 — Rebuilding the 1-Loop Formula From the Charges Alone (`T1` & `T2`)

From the `SU(3) x SU(2) x U(1)` fermion representations $Q_L (3, 2, +\frac{1}{6})$, $u_R (3, 1, +\frac{2}{3})$, $d_R (3, 1, -\frac{1}{3})$, $L_L (1, 2, -\frac{1}{2})$, $e_R (1, 1, -1)$ and scalar doublet $H (1, 2, +\frac{1}{2})$ with $SU(5)$ hypercharge normalization $k_1 = \frac{3}{5}$ ($g_1^2 = \frac{5}{3} g'^2$):

- **1-loop gauge beta coefficients** $b_i = -\frac{11}{3} C_2(G_i) + \frac{2}{3}\sum_{\text{Weyl}} T_i + \frac{1}{3}\sum_{\text{scalar}} T_i$:
  $$b_1 = \frac{4}{3} n_g + \frac{1}{10} n_H = \frac{41}{10}, \qquad b_2 = -\frac{22}{3} + \frac{4}{3} n_g + \frac{1}{6} n_H = -\frac{19}{6}, \qquad b_3 = -11 + \frac{4}{3} n_g = -7 \qquad (n_g = 3,\; n_H = 1).$$
- **1-loop Yukawa gauge pulls** $c_f^{(i)} = 3\big(C_2^{(i)}(f_L) + C_2^{(i)}(f_R)\big)$ (with $C_2^{(1)} = k_1 Y^2$):
  $$c_d = \left(\frac{1}{4},\; \frac{9}{4},\; 8\right), \qquad c_e = \left(\frac{9}{4},\; \frac{9}{4},\; 0\right), \qquad c_u = \left(\frac{17}{20},\; \frac{9}{4},\; 8\right).$$
- **Exact integration for squared-mass ratio $\rho = (y_d/y_e)^2_{\text{IR}} / (y_d/y_e)^2_{\text{UV}}$:**
  With $t = \frac{1}{16\pi^2}\ln(\mu/\Lambda)$ and $\frac{d g_i^2}{dt} = 2 b_i g_i^4 \implies g_i^2\,dt = \frac{d\ln g_i^2}{2 b_i}$:
  $$\frac{d}{dt}\ln\!\left(\frac{y_d^2}{y_e^2}\right) = -2\sum_{i=1}^3 (c_d^{(i)} - c_e^{(i)})\,g_i^2 \implies \ln\rho = \sum_{i=1}^3 \frac{-(c_d^{(i)} - c_e^{(i)})}{b_i}\,\ln\!\left(\frac{g_i^2(\mu)}{g_i^2(\Lambda)}\right) = \frac{20}{41}\ln x_1 + 0\cdot\ln x_2 + \frac{8}{7}\ln x_3.$$
  Thus **$\rho = x_1^{20/41} x_3^{8/7}$** matches `ON_THE_WAY_DOWN.md` §1 identically (`T1` also tabulates $(n_g, n_H) \in \{(1,1),(2,1),(3,1),(4,1),(3,2)\}$, showing e.g. 2HDM shifts `20/41` to `10/21`).
- **Full $3 \times 3$ complex matrix 1-loop ODE check (`T2`, Guardrails 3 & 4):**
  Integrating the full coupled 1-loop matrix RGEs (`DOP853`, ODE gauge benchmark err `1.45e-13`) on `25` random complex UV histories with **non-unified** random UV gauge couplings $g_i^2(\Lambda) \in [0.15, 0.45]$ and random $O(1)$ large mixing:
  - Haar unitary basis-scrambling error across $(U_Q, U_u, U_d, U_L, U_e)$: **`2.97e-13`**.
  - Max Long-relation relative error with $\rho$: **`6.11e-14`** (without $\rho$: $\ge 8.5 \times 10^{-4}$ up to $O(1)$).
  - Max Short-relation relative error with $(\rho, z)$ (where $z = \exp(+3\int_\mu^\Lambda y_t^2 dt) > 1$): **`6.75e-13`** (without $z$: up to `27%` in our random draws).

---

## 2. Q2 — Does Section 2's Proof Hold, and What Must Be Small? (`T2` & `T3`)

**Section 2's proof holds rigorously** in the exact limit $Y_u = \operatorname{diag}(y_t, 0, 0)$ and $Y_d, Y_e, Y_\nu \to 0$:
- In this limit, $Y_u(t)$ stays rank-1 along Row 1 with zero rotation, so $-\frac{3}{2} Y_u Y_u^\dagger Y_d$ rescales **only Row 1** of $Y_d$ (multiplying both $a$ and $b$ by $z > 1$ while preserving the direction of the 2-vector $p$), whereas Rows 2 and 3 of $Y_d$ (and all of $Y_e$) scale by family-universal scalar factors $f_d, f_e$ whose ratio squared is $\rho = (f_d/f_e)^2$. Hence $s, n, d$ scale cleanly by $(\rho, \rho, \rho^2)$ relative to $Y_e$, and **$y_t$ drops out of the Long relation completely**, even for complex matrices and **$O(1)$ large mixing $t_1, t_2, t_3$** (`T2`).

**Exact smallness requirements (`T3`):**

| Perturbation away from Section 2's limit | Mechanism breaking Section 2 | Measured max Long rel. error (`T3`, $\Delta t = 0.12$) | Noted in `ON_THE_WAY_DOWN.md` §4? |
|---|---|---|---|
| **Finite $y_d, y_e$** ($Y_d Y_d^\dagger, Y_e Y_e^\dagger$ + $u_t$ rotation) | Breaks zero column of $Y_d$, rotates $u_t$ away from Row 1, shifts $s, n, d$ at $O(y_{de}^2 \Delta t)$ | `3.4e-5` ($y/y_t=0.01$), `4.3e-4` ($0.03$), `2.6e-3` ($0.1$), `2.6e-2` ($0.3$) | **Yes** (matches §4 order of magnitude) |
| **Non-zero 2nd u-kind $y_c$** ($Y_u$ not rank-1) | $-\frac{3}{2} Y_u Y_u^\dagger Y_d$ acts on **Rows 2–3**, directly shifting $s, n, d$ at $O(\frac{3}{2} y_c^2 \Delta t)$ | `1.2e-5` ($y_c/y_t=0.01$), `2.9e-3` ($0.1$), `1.0e-2` ($0.3$) | **NO — missing from §4 table!** |
| **Non-zero Dirac $Y_\nu$** acting on $L_L$ | $-\frac{3}{2} Y_\nu Y_\nu^\dagger Y_e$ acts on all rows of $Y_e$ | `5.6e-4` ($y_\nu=0.01$), `3.2e-2` ($0.1$), `3.1e-1` ($0.5$) | **Yes** (caveat below §4 table) |
| **Mixing $t_1, t_2, t_3$** | **Does NOT need to be small!** | `6.1e-14` even at $O(1)$ mixing (`T2`) | Implicitly respected |
| **Pure 2-loop gauge running** ($\delta G_d \propto g_3^4$) | Family-universal on Rows 2–3 $\implies$ shifts **only $\rho \to \rho_{\text{eff}}$**, does **not** break Long algebra! | `8.95e-3` at 1-loop $\rho$ $\to$ **`4.18e-16`** at $\rho_{\text{eff}}$ (`T3[3D]`) | Overstated as breaking Long in §4 |

---

## 3. Q3 — Unknown Counting & Testability With Both Relations Together (`T4`)

The Long relation with $\rho$ inserted is a **cubic equation in $\rho$**:
$$\frac{P(l)}{d}(s - n)\,\rho^3 - T(l)\,\rho^2 + n S(l)\,\rho + (d - s n) = 0,$$
with the physical positivity requirement $\rho > 0$ and $g(\rho) = \rho S(l) - s - \rho^3 P(l)/d \ge 0$. Note also that the second short relation of `A_RELATION_THAT_EVERY_HISTORY_KEEPS.md` (`T(l)-T(m)=n(S(l)-S(m))`) is algebraically redundant with `{Long, Short 1}` (at IR it picks up $(1 - z) a'(\rho)(s - n)$), so there are **2** independent relations, not `3`.

| Regime (what is assumed known besides the 8 numbers `(m, l, t)`) | Unknowns | Equality tests | Notes & verification (`T4`) |
|---|---|---|---|
| **Long alone, unknown $\rho$** (no `B2087`) | **`1`** ($\rho$) | **`0`** | Weak **inequality test** remains: `100%` (`2000/2000`) of random 8-tuples have $\rho > 0$, but only **`44.3%` (`886/2000`)** also satisfy $g(\rho) \ge 0$ (`T4[4A]`). |
| **Long + Short, purely in letters** (IR $g_i, y_t$ *not* given) | **`2`** ($\rho, z$) | **`0`** | Only inequalities $\rho > 0, z > 1, g(\rho) \ge 0$. |
| **Long + Short, knowing IR $(g_1, g_2, g_3, y_t)$**, unknown scale $\Lambda$ (no `B2087`, no differences, no two-point terms) | **`0`** (`1` scale $\Lambda$ eliminated) | **`1`** | **Confirmed (`T4[4B]`):** solving `Long(rho)=0` fixes $\rho \to \Lambda \to z_{\text{pred}}$; Short residual is **`1.29e-11`** on `15` true histories vs. $\ge 5.3 \times 10^{-2}$ on `15` difference-broken controls! |
| **Imposing `B2087` ($\alpha_1(\Lambda) = \alpha_3(\Lambda)$) as written in §1** | **`0`** ($\Lambda$ already fixed by $\alpha_1, \alpha_3$!) | **`1`** (Long alone) / **`2`** (Long + Short) | **Logical slip in §1 vs. §3 (`T4[4C]`):** $\alpha_1(\Lambda) = \alpha_3(\Lambda)$ already fixes $\Delta t$ to `2.78e-17` from $(\alpha_1(\mu), \alpha_3(\mu))$ alone — so §1's definition of $x_1, x_3$ cannot coexist with §3's claim that $\rho$ is unknown! |

---

## 4. Q4 — What Is Put In That the Page Does Not Say

1. **Desert hypothesis (no intermediate thresholds between $\mu$ and $\Lambda$):** Any extra charged matter or scalar doublets between $\mu$ and $\Lambda$ alter $(b_1, b_3)$ and change `20/41` and `8/7` (`T1` & `T3[3D]`: e.g. `n_H = 2` shifts `20/41` $\to$ `10/21` and gives `1.8e-3` error if `20/41` is used).
2. **`x_1, x_3` are squared couplings $\alpha_i(\mu)/\alpha_i(\Lambda)$** (not linear $g_i$), and `B2087`'s single UV strength $\alpha_1(\Lambda) = \alpha_3(\Lambda)$ is *unnecessary* for $\rho$ yet *fixes $\Lambda$* if invoked.
3. **Strict rank-1 $Y_u$ (`y_c = y_u = 0`):** Required for Section 2's proof (`T3[3B]`), omitted from §4's error table.
4. **Shared Higgs doublet for $Y_d$ and $Y_e$** (1-Higgs SM or Type-I/II 2HDM): If $Y_d$ and $Y_e$ couple to different doublets, $T_d \neq T_e$ no longer cancels and an extra unknown ($\tan\beta$ / doublet ratio) enters $\rho$.
5. **IR $(g_1, g_2, g_3, y_t)$ are all imported to compute $z(\Lambda)$** in §3 Item 2 — notably **$g_2$ re-enters through $y_t$'s own RGE** even though $g_2$ cancelled out of $\rho$!
6. **$\overline{\text{MS}}$ running masses above $m_t$ & zero finite threshold corrections** at $\mu = m_t$ (matching 5-flavor QCD+QED to 6-flavor SM and pole-to-$\overline{\text{MS}}$ conversion) and at $\Lambda$ (beyond §4's flagged UV loop bound).
7. **Absence of a Landau pole** below the scale $\Lambda$ inferred from `Long(rho) = 0` (and discrete root selection if the Long cubic has $>1$ positive root with $g(\rho) \ge 0$).

0 of 19.
