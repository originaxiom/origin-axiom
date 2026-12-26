# Pre-Registered Expectations for Card M171 (`sm/banking` `ON_THE_WAY_DOWN.md` Strict RGE Audit, `P-951`, `P-952`)

- **Seat / branch:** `agy-002` (`fam3-v1-high-03`), `agy-002/verify`
- **Card:** `M171` (received on `origin/main @ ade9abc53`, `P-951`, `P-952`; strictly **`0 of 19`**, letters only, all strengths drawn at random, zero measured numbers looked up or remembered into any program).
- **Custody:** Committed strictly **UNREAD** before fetching `origin/sm/banking @ 46e66f6f0` or opening `ON_THE_WAY_DOWN.md` or `A_RELATION_THAT_EVERY_HISTORY_KEEPS.md`.

---

## Pre-Registered Expectations (Before Reading Target Files)

1. **Q1 — First-order (1-loop) formula rebuilt from charges alone:**
   - Rebuilding the full 1-loop `SU(3) x SU(2) x U(1)` Yukawa RGEs directly from the fermion/Higgs representations and hypercharges (via explicit Casimir $C_2(R) = (N^2-1)/(2N)$ and $Y^2$, verified against a textbook/algebraic benchmark per Guardrail 4, with zero measured values):
     $$\frac{d Y_f}{d t} = Y_f \left( \text{Yukawa matrix terms} + T\,I - G_f\,I \right), \qquad t = \frac{1}{16\pi^2}\ln(\mu/\mu_0),$$
     we expect the gauge running factor $G_d - G_e = \left(8 g_3^2 + \frac{9}{4} g_2^2 + \frac{5}{12} g_1^2\right) - \left(\frac{9}{4} g_2^2 + \frac{15}{4} g_1^2\right) = 8 g_3^2 - \frac{10}{3} g_1^2$ (using GUT-normalized $g_1^2 = \frac{5}{3} g'^2$, i.e. $8 g_3^2 - 2 g'^2$ in SM normalization — we will derive the exact rational coefficients cleanly from hypercharges $Y_Q, Y_u, Y_d, Y_L, Y_e, Y_H$ and check both conventions!).
   - We will verify whether the SM seat's exact coefficient(s) and sign(s) match our independent charge-only derivation to `< 1e-12`, and test directly on random $3 \times 3$ complex Yukawa matrices integrated via full matrix 1-loop ODEs (`scipy.integrate.solve_ivp`, `rtol=1e-12, atol=1e-14`), including mandatory Haar unitary basis-scrambling (`Guardrail 3`).

2. **Q2 — Validity of Section 2's proof and exact smallness conditions:**
   - In any 1-loop matrix RGE where $Y_u^\dagger Y_u$ enters $\frac{dY_d}{dt}$ via $-\frac{3}{2} Y_d Y_u^\dagger Y_u$ (and $T = \operatorname{tr}(3 Y_u^\dagger Y_u + 3 Y_d^\dagger Y_d + Y_e^\dagger Y_e)$ enters all three identically), **the heavy u-kind ($y_t^2$) can drop out of a combination of eigenvalues ONLY if:**
     - (a) Either the combination cancels $\operatorname{tr}(Y_u^\dagger Y_u)$ and $T$ algebraically (e.g., exact determinant/ratio cancellations — which in 1-loop matrix RGEs require either zero off-diagonal mixing or taking specific ratios where the $y_t^2$ terms cancel), AND
     - (b) The remaining non-cancelling Yukawa terms ($y_b^2, y_\tau^2, y_c^2$, and/or CKM off-diagonal terms $|V_{ts}|^2 y_t^2, |V_{td}|^2 y_t^2$, or 2-loop $g_3^2 y_t^2$ terms!) are **small**!
   - By testing on random $3 \times 3$ matrices across **four regimes** (hierarchical small-mixing, hierarchical large-mixing, non-hierarchical $O(1)$ $y_b, y_\tau$, and arbitrary $O(1)$ $Y_u, Y_d, Y_e$), we expect to pinpoint **precisely** what must be small for Section 2's proof to hold and where it breaks at $O(y_b^2, y_\tau^2, |V_{td,ts}|^2 y_t^2)$!

3. **Q3 — Parameter counting with both relations taken together:**
   - If one relation carries **1 unknown running factor** (say $\eta = \exp(\int (G_d - G_e)\,dt)$) from UV to IR, then that single relation by itself merely *defines/absorbs* the 1 unknown number $\eta$ and **tests nothing** (`0` testable constraints, unless $\eta$ is bounded/computed from gauge running).
   - If a **second** independent relation is carried down by the **EXACT SAME** 1 unknown number $\eta$ (with a fixed known power $\eta^r$ from the charges!), then taking **both** relations together allows **eliminating $\eta$ completely**, leaving **`0` unknown numbers** and **`1` genuine, scale-independent, parameter-free test** (provided the two relations are algebraically independent and do not introduce a second unknown number such as a separate $y_t$-integral factor $\xi_t = \exp(\int \frac{3}{2} y_t^2 dt)$!).
   - Conversely, if the second relation brings in a **second** unknown running integral (e.g. $\xi_t$ from $y_t^2$, or a different gauge combination $g_2, g_1$!), then `2` relations with `2` unknown numbers leave **`0` tests**! We will compute the exact Jacobian rank of the running-factor exponent matrix to settle Q3 rigorously.

4. **Q4 — Hidden assumptions not stated on the page:**
   - We will audit every unstated physical/mathematical assumption behind 1-loop SM running: (i) no intermediate thresholds / desert between UV and IR (no extra scalars, vector-like fermions, or heavy states shifting $G_f$ or $b_i$), (ii) 1-loop truncation (2-loop mixed gauge-Yukawa terms $g_3^2 y_t^2$ and $g_3^4$ do NOT generally cancel in the same ratio!), (iii) 1-Higgs-doublet SM vs. 2HDM (in 2HDM, $Y_u, Y_d, Y_e$ couple to different doublets so $T$ does NOT cancel identically between $Y_d$ and $Y_e$ unless $\Phi_d = \Phi_e$, and $\tan\beta$ enhances $y_b, y_\tau$!), (iv) exact diagonalization / small-mixing / small-$y_b, y_\tau$ assumptions, (v) real/Hermitian vs. general complex matrix symmetry at UV, and (vi) zero finite threshold matching corrections at the UV scale and at $m_t / M_Z$.
