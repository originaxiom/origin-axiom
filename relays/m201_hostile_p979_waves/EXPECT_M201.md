# Blind Pre-Registration & Expectations: Card `M201` (Hostile Wave Audit of `B2132` by `P-979`'s Own Rule — `LFLFLFFF` `01` First, Exact Floor, & Gauge Dipoles `Op 4`/`Op 5`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `b29b95ac2` (`Card M201`, `row 2616`)  
**Strict Blinding Custody:** Committed **strictly before** fetching `b29b95ac2`, opening `which_pairs_may_join.py`, or running any `M201` script. **We have NOT opened the head of `B2132` at `e2a749db4`/`b29b95ac2`, `B2132`'s table of four, `row 2608`, or the SM seat's `M166`, and we will NOT open `B2132`'s table of four until our `M201` numbers are computed and committed.** *(Note: our earlier blind `M199+M200` push at `c440fde6a` already independently discovered and implemented `P-979`'s exact `Op 7d` rule `y(3/2,1/2) = -y(1/2,3/2)` on 14 closed Dirichlet histories; `M201` now targets `LFLFLFFF` with `01` first, the exact corner-free floor `T/L`, `which_pairs_may_join.py`, and the new `Op 4`/`Op 5` calculation.)*  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## 1. Pre-Registered Expectations for `M201` Items (1), (2), and (3)

### Expectation E1 — `M201` Item (0): Check `which_pairs_may_join.py`
- We expect `main`'s `which_pairs_may_join.py` to agree with our exact $6 \times 6$ projector proof (`m199_q2_operator_check.py`, pushed at `c440fde6a`): under `P-979`'s rule (`Q = +1` on `1/2`, `-1` on `3/2`, and neutral/odd `H` joining unlike labels antisymmetrically `y(3/2, 1/2) = -y(1/2, 3/2)` via `Op 7d = sigma_a H_b - sigma_b H_a`), ONLY `(1/2, 3/2)` joins at $\varepsilon = 0$, while `(1/2, 1/2)` and `(3/2, 3/2)` vanish identically (`< 1e-15`). We will check `which_pairs_may_join.py` line by line after committing this file and report any discrepancy if found.

### Expectation E2 — `M201` Item (1): `T / L` and Its Exact Corner-Free Floor on `LFLFLFFF` (`01` First) and Other Histories
- Let $T = \theta_3 = \sqrt{|V_{13}|^2 + |V_{23}|^2}$ ("how much the heaviest quark family turns") and $L = m_{d,1} / m_{d,3}$ ("how much lighter the lightest $d$-kind is than the heaviest").
- From our exact first-order perturbation formula on the `P-979` matrix $Y(\varepsilon) = \begin{pmatrix} \varepsilon c_{00} & \vec{a}^T \\ \vec{b} & \varepsilon M \end{pmatrix}$ (using ONLY actual 3D curved-history waves — NO random tables, NO sizes put in):
  $$T = \varepsilon \left\| \frac{M_u \hat{a}}{m_{u,3}} - \frac{M_d \hat{a}}{m_{d,3}} + O\Bigl(\frac{m_2}{m_3}\Bigr) \right\|, \qquad L = \varepsilon \, \frac{\bigl|\hat{b}_\perp^\dagger M_d \hat{a}_\perp\bigr|}{m_{d,3}} \;\le\; \varepsilon \, \frac{\|M_d \hat{a}_\perp\|}{m_{d,3}},$$
  yielding the **exact, 100% corner-free, basepoint-invariant floor** from the tree-level row $\hat{a}$ and the `(3/2, 3/2)` block $M$ alone (with $M_u = k_u M$, $M_d = k_d M$, $\kappa := (k_u/m_{u,3})/(k_d/m_{d,3})$):
  $$\frac{T}{L} \;\ge\; \left(\frac{T}{L}\right)_{\text{floor}} \;=\; |\kappa - 1| \cdot \frac{\|M \hat{a}\|}{\|M \hat{a}_\perp\|} + O\Bigl(\frac{m_2}{m_3}\Bigr) \qquad (\text{at }\varepsilon \ll m_2/m_3).$$
- **Expected result on `LFLFLFFF` (`01`) and across our histories:**
  1. **NO — `T / L` (and even its corner-free floor `||M a_hat|| / ||M a_perp||`!) is NOT one single number for a history whatever breaks the charge and however strongly.**
  2. Specifically, on `LFLFLFFF` (`01`) — just as on our 10 previously solved histories (`m199_step3_run.txt`) — distinct allowed `P-979`-breaking geometric wave-overlap operators (`M0` 0-deriv Levi-Civita, `M1` 1-deriv $\nabla\omega$, `M2` 2-deriv/$|\omega|^2 h\cdot h$, `Mpt` point-localized) span a **multi-dimensional (rank 2–3)** subspace of $\mathbb{R}^{2\times 2}$, giving **different** corner-free floors `||M_k a|| / ||M_k a_p||` on the exact same history!
  3. Moreover, $T/L$ scales linearly with $|\kappa - 1|$ (vanishing as $O(m_2/m_3)$ at $\kappa = 1$, jumping $5\times$–$10\times$ between $\kappa = 1.2$ and $\kappa = 2.0$ or $-1.0$), diverges to **$\infty$** for pure `(1/2, 1/2)` breaking (`Op 7c = sigma_a H_b + sigma_b H_a`), and drifts nonlinearly once $\varepsilon \gtrsim m_2/m_3$ (fails *"however strongly"*).
  4. **Special check for `LFLFLFFF` (`[1, 2, 2, 2, 1]`, self-reverse with 1 kept $\mathbb{Z}_2$ sign!):** Because `LFLFLFFF` is **self-reverse** and its unique $T$-invariant sign `01` (or `11` in palindromic basis) is **kept** by the reversal $\tilde{\tau}$, reversal symmetry restricts $\hat{a}$ to a $\tilde{\tau}$-eigenvector AND restricts every $\tilde{\tau}$-even operator $M$ to block-diagonal / anti-diagonal form on the `(+, -)` bending eigenbasis! We expect this to make `M0` (which carries $\varepsilon^{ijk}$, `T`-odd) and `M2` (`|\omega|^2 h\cdot h`, `T`-even) sit in **orthogonal** parity slots or give dramatically different `||M a|| / ||M a_p||` ratios on `LFLFLFFF`!

### Expectation E3 — `M201` Item (2): The Force's Own Field on the Label (`Op 4`: $F_{ab} J_{TM}$) and on the Own Spin (`Op 5`: $F_{ab} J_{S'}$)
- **Do `Op 4` and `Op 5` make the SAME table as the rest, or ANOTHER?**
  - **Expected: ANOTHER (distinct in BOTH `6x6` operator structure AND `SU(5)` Casimir $u/d$ weighting)!**
  - Specifically:
    1. In $6 \times 6$ spin-label algebra on $S' \otimes TM^3$, `Op 4` ($F_{ab} J_{TM}$) and `Op 5` ($F_{ab} J_{S'}$) are **linearly independent** from both `Op 6` (`D_a D_b`, `X q^2`) and `Op 7a/7b/7c`; furthermore, their sum `Op 4 + Op 5 = F_{ab} J_diag` **commutes** with `P-979` (`||P12 (F.J_diag) P32|| = 0`, so `(Op 4 + Op 5) * Y_0` **KEEPS** `P-979`!), meaning **ONLY their difference `(Op 4 - Op 5)` breaks `P-979`**, and `Op 4 * Y_0` vs `Op 5 * Y_0` have **EXACT OPPOSITE SIGNS** on the `P-979`-breaking blocks `(1/2, 1/2)` and `(3/2, 3/2)`!
    2. Because `Op 4` and `Op 5` couple directly to the `SU(5)` field strength $F_{ab}$, at 1-loop they carry **specific, calculable `SU(5)` Casimir weights** ($C_2(\mathbf{10}) = 18/5$, $C_2(\overline{\mathbf{5}}) = 12/5$, plus heavy $X, Y$ vs SM vertex exchanges $T_L \cdot T_R$), fixing their exact $u$-vs-$d$ ratio $\kappa$ rather than leaving it arbitrary!
- **How large are `Op 4` and `Op 5`, beside the little count (`X q^2`)?**
  - **Expected — SHARP TWO-CASE POWER-COUNTING RESULT:**
    1. **Without 7D Lorentz isotropy** (using only 4D Lorentz $\times$ 3D $\mathrm{SO}(3)_{\text{diag}}$ $\times$ 7D `SU(5)` $\times$ folding $T$, i.e. `docs/THE_ARGUMENT.md` as written!): the internal Pauli-label operator $\frac{c_{4,5}}{M_*} \bar{\Psi}_a \Gamma^c_S (g_7 F_{cd} \varepsilon^{dab}) \Psi_b$ (and its $S'$ twin) is **$T$-EVEN** (`(-1)(-1)(+1) = +1`) and **dimension-8 (`1/M_* = q^1`)**! Carrying it round once at 1-loop with one `Y_0` and one minimal `SU(5)` gauge vertex gives a `P-979`-breaking amplitude of order:
       $$\delta Y_{4,5} \;\sim\; c_{4,5} \, X \, q \qquad (\textbf{LARGER than the little count } X q^2 \textbf{ by } 1/q \gg 1\text{!!}).$$
    2. **With 7D Lorentz isotropy imposed** (`B2126` line 140 — forbidding direct contraction of 7D $F_{MN}$ with the internal 3D label without 3D curvature/derivatives): `Op 4` and `Op 5` are forbidden at dimension 8 (`q^1`) and first enter at dimension 9 (`q^2`), giving **$O(X q^2)$ — the SAME size as the little count**!

---

## 2. Explicit Kill Criteria (*"What Would End `B2132`"* — Said Beforehand)

`B2132`'s claim (*"by `P-979`'s law, $T/L$ is controlled / one history-level number near 2–3, whatever breaks the charge"*) is **ENDED** if **any one** of the following is proved directly on actual 3D curved-history waves (starting with `LFLFLFFF` `01`):
1. **Kill 1 (Operator Non-Universality on `LFLFLFFF` `01`):** On `LFLFLFFF` (`01`), distinct allowed `P-979`-breaking wave operators (`M0, M1, M2`, `Op 4/5`, `Op 7c`) produce **incompatible corner-free floors `||M a|| / ||M a_p||`** (and `Op 7c` gives $T/L = \infty$), proving $T/L$ is NOT one number for `LFLFLFFF` whatever breaks `P-979`.
2. **Kill 2 (`Op 4`/`Op 5` Overwhelm the Little Count by `1/q`):** Without an explicit extra 7D Lorentz-isotropy premise banning dimension-8 internal dipole-label couplings, `Op 4` and `Op 5` are $T$-even, 7D `SU(5)`-invariant, and enter 1-loop at **`O(X q)`** (`1/q` larger than `X q^2`!), breaking `P-979` much more strongly than the little count.
3. **Kill 3 (Unbounded / Collapsed $T/L$ Across Histories or $\kappa$):** Across actual curved-history waves, the corner-free floor $(T/L)_{\text{floor}}$ collapses to $0$ (at $\kappa = 1$) or blows up to $\gg 30$ / $\infty$ (depending on history/operator/$\kappa$), showing that no universal bound near `2–3` holds without specifying both the dominant breaking operator and its $u/d$ ratio $\kappa$.

0 of 19.
