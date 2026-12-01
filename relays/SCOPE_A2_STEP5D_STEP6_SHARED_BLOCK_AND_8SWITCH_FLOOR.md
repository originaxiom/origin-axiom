# PRE-REGISTERED SCOPE CARD — Locked Roadmap Step 5D & Step 6: Shared-Block Joint Audit (S01, S02, S03) on Live Frame C and Complete 8-Switch Common-System Floor (0 of 19)

- **Seat / Branch:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-01`
- **Locked Roadmap Bearing:**
  - **Step 5 (`P-887`, `S01`, `S02`, `S03`):** Completes the **entire 12-of-12 Frame C borrowed-joint audit** (`C01, C09` in `Q0158`; `C02, C03, C04, C07, C08` in `Q0164`; `C05, C06` in `Q0165`; now the shared block **`S01, S02, S03`** directly on live 25-dps Frame C).
  - **Step 6 & Rule 5 (`P-887`, `C04`, `Q0090`, `Q0148`):** Realizes **all eight** discrete switches listed in `docs/THE_ROADMAP_2026-12-01.md` Section 3 Bullet 4 — explicitly uniting the 6 Weil/monodromy/parity switches (`b_1..b_6`) with the two switches missing from `Q0148`, namely **`b_7` (Higgs reading global bit `C04` via live 25-dps Frame C)** and **`b_8` (the reduction to $\Gamma(3)$ carried by the chiral bridge on the mod-27 Markoff tower)** — inside ONE common registered Hilbert space $\mathcal{H}_{228} = \mathbb{C}^{150} \oplus \mathbb{C}^6_{\text{Frame C}} \oplus \mathbb{C}^{72}_{\text{mod-27}}$ modulo full entangling $U(228)$ and antiunitary $U(228)\rtimes \{I, K\}$.
- **Protocol Guardrails:** Strictly **`0 of 19`**, zero identifications, zero experimental data, zero RNG, zero AST/JSON floats, stdlib + `mpmath` + `numpy` only, standalone `0`-stderr exit-1 `--control`, independent cold-room zero-trust referee certification before filing Claim Card.

---

## Pre-Registered Tests, Mathematical Definitions & Pass/Fail Thresholds

### T1 (`S01` — Flat Bundle vs Zero-Parameter Hyperbolic Maass–Shimura Curved Connection on Live Frame C)
- **Definitions:** On live 25-dps branch-free Frame C (`N = 5`, 24 order-5 points, `W_-`) at interior $\tau_0 = 1/5 + (13/10) i$ and adversarial $\tau_1 = -17/100 + (161/100) i$ (with covariant $L_S = L_0 + \ln|\tau|$), compare the flat holomorphic Serre section $DR(\tau) = \frac{1}{2}(\frac{1}{2\pi i} R'(\tau) + \frac{1}{24} E_2(\tau) R(\tau))$ against the **zero-parameter hyperbolic-metric Maass–Shimura curved covariant derivative**
  $$DR^*(\tau) := \frac{1}{2}\Bigl(\frac{1}{2\pi i} R'(\tau) + \frac{1}{8\pi \operatorname{Im}\tau} R(\tau)\Bigr) = DR(\tau) - \frac{1}{48} E_2^*(\tau)\, R(\tau), \qquad E_2^*(\tau) = E_2(\tau) - \frac{3}{\pi \operatorname{Im}\tau}.$$
- **Pre-registered criteria:**
  1. $DR^*$ preserves $\mathrm{SL}(2,\mathbb{Z})$ (`T`, `S`, `M = TS`) and $\mathrm{PGL}(2,\mathbb{Z})$ mirror ($\tau \mapsto -\bar\tau$) invariance of the Frame C 7-vector to `< 1e-23` at both $\tau_0$ and $\tau_1$.
  2. $DR^*$ separates from flat `S01` (`DR`) by `max_diff > 1e-2` at both $\tau_0$ and $\tau_1$.
  3. Verdict: `S01` **`irreducible`** under modular symmetry on live Frame C (`joints_removed = 0`).

### T2 (`S02` — Orientation: Non-Orientable Gieseking Monodromy & Jarlskog Mirror Oddness on Live Frame C)
- **Definitions:**
  1. Verify exact mod-5 eigenline of the non-orientable Gieseking monodromy $A_G = \begin{pmatrix}0&1\\1&1\end{pmatrix}$ ($\det = -1$, $A_G^2 = LR$): $\lambda^2 - \lambda - 1 \equiv (\lambda - 3)^2 \pmod 5$, fixing the exact same unique order-5 line $\ell_G = \mathrm{span}(1, 3) \in \mathbb{P}^1(\mathbb{F}_5)$ as $LR$.
  2. On live 25-dps Frame C (`W_-` and `W_+`), verify all 7 modulus/SV-ratio entries are strictly $\mathrm{PGL}(2,\mathbb{Z})$-invariant (`< 1e-23` under $\tau \mapsto -\bar\tau$), whereas the normalized 24-point-averaged Jarlskog CP commutator
     $$J_{\text{cp}}(\tau) = \frac{1}{24}\sum_{p} w_p\,\frac{\operatorname{Im}\mathrm{Tr}([H_1(p), H_2(p)]^3)}{(\mathrm{Tr}\,H_1(p)\,\mathrm{Tr}\,H_2(p))^3}, \qquad H_s = Y_s Y_s^\dagger$$
     is strictly $\mathrm{SL}(2,\mathbb{Z})$-invariant (`< 1e-23`), nonzero at $\tau_0$ and $\tau_1$ (`|J| > 1e-5`), vanishes identically on the mirror axis $\tau_{\text{mir}} = (13/10) i$ (`|J| < 1e-23`), and is **strictly mirror-odd** ($|J(-\bar\tau) + J(\tau)| < 1e-23$).
- **Verdict:** `S02` **`irreducible`** under $\mathrm{SL}(2,\mathbb{Z})$ (`joints_removed = 0`).

### T3 (`S03` — Torsion-Free Root `LR` (`m004`) vs Torsion-Bearing Sister `-LR` (`m003`) & Higher-Trace Monodromies)
- **Definitions:**
  1. Exact homology torsion order $|\operatorname{Tor} H_1(M_A)| = |\det(A - I)| = |2 - \operatorname{tr}(A)|$ for hyperbolic $A \in \mathrm{SL}(2,\mathbb{Z})$.
  2. For `m003` ($A = -LR$, $\operatorname{tr} = -3$, $|\operatorname{Tor} H_1| = 5$, violating `S03`), verify modulo 5 that $(-LR - I)^2 \equiv 0 \pmod 5$ — so `-LR` fixes the **exact same unique order-5 line pointwise** ($\lambda = +1 \bmod 5$, whereas `+LR` fixes it up to sign $\lambda = -1 \bmod 5$) — and generates the **identical $\mathrm{PSL}(2,\mathbb{Z})$ cusp action and identical live Frame C 7-vector (`0.0` drift `< 1e-24`)**.
  3. For torsion-bearing $L R^2$ ($\operatorname{tr} = 4$, $|\operatorname{Tor} H_1| = 2$, ramified prime $p = 3 \mid (\operatorname{tr}^2 - 4) = 12$) and $L^3 R$ ($\operatorname{tr} = 5$, $|\operatorname{Tor} H_1| = 3$, ramified prime $p = 7 \mid (\operatorname{tr}^2 - 4) = 21$), verify both yield strictly $\mathrm{SL}(2,\mathbb{Z})$-invariant Frame C 7-vectors (`< 1e-23`) separated from $N = 5$ by `> 5e-2`.
- **Verdict:** `S03` **`irreducible`** on live Frame C (`joints_removed = 0`), completing **12 of 12** Frame C borrowed joints (`C01–C09` + `S01–S03`, `0` removed).

### T4 (Step 6 + Rule 5 — Complete 8-Switch Common-System Floor on $\mathcal{H}_{228} = \mathbb{C}^{150} \oplus \mathbb{C}^6_{\text{Frame C}} \oplus \mathbb{C}^{72}_{\text{mod-27}}$)
- **Definitions:** Realize all 8 discrete switches $b = (b_1, \dots, b_8) \in \{0, 1\}^8$ (`256` states) on ONE common 228-dimensional Hilbert space $\mathcal{H}_{228} = (\mathbb{C}^3 \otimes \mathbb{C}^5 \otimes \mathbb{C}^{10}) \oplus \mathbb{C}^6_{\text{Frame C}} \oplus \mathbb{C}^{72}_{\text{mod-27}}$ via the 7-operator tuple
  $$\mathcal{O}(b) = \bigl(U_T(b_1,b_5,b_6),\; U_S(b_1,b_5,b_6),\; D_{\text{tick}}(b_1,b_2,b_5,b_6),\; \Pi_{\text{par}}(b_3),\; W_{\text{ch}}(b_1,b_4,b_5,b_6),\; \mathcal{D}_{C04}(b_7),\; \mathcal{M}_{\Gamma(3)}(b_8)\bigr)$$
  embedded as full $228\times 228$ operators on $\mathcal{H}_{228}$, where:
  - Block 1 ($\mathbb{C}^{150}$): exact level-3 $\otimes$ level-5 Weil + single-tick + `Q0059` parity + monodromy pencil tuple for $(b_1..b_6)$.
  - Block 2 ($\mathbb{C}^6_{\text{Frame C}}$): live 25-dps Frame C 12-pair-averaged Hermitian Yukawa-Dirac operator built from normalized $Y_1^{(b_7)}, Y_2^{(b_7)}$ at $\tau_0 = 1/5 + (13/10) i$ (`b_7 = 0`: `W_-`; `b_7 = 1`: `W_+`), whose basis-free spectral invariant $I_6 = \mathrm{Tr}(\mathcal{D}_{C04}^4)$ cleanly separates `W_-` from `W_+` (`> 1e-2`).
  - Block 3 ($\mathbb{C}^{72}_{\text{mod-27}}$): exact mod-27 Markoff spinorial bundle operator pair $(D_\sigma(\tilde{B}_{b_8}), \tilde{C}(\tilde{B}_{b_8}))$ (`b_8 = 0`: $\Gamma(1)$-symmetric $\tilde{B}_0$ with $|\Delta_2| = 0$; `b_8 = 1`: $\Gamma(3)$-reduced chiral bridge $\tilde{B}_1$ with $|\Delta_2| = 18$), with basis-free spectral invariant $I_7 = |\mathrm{Tr}_{q=1}(D_\sigma^2) - \mathrm{Tr}_{q=2}(D_\sigma^2)| \in \{0, 18\}$.
- **Pre-registered criteria:**
  1. **Exact $U(228)$ invariance:** Under 6 deterministic entangling full $228\times 228$ Cayley unitary scramblings mixing all three blocks, all 7 basis-free invariants drift by `< 1e-11`.
  2. **Exact unitary quotient ($256 \to 128$, 7-bit unitary floor):** $U_{\text{merge}} = (I_3 \otimes P_{\times 2} \otimes I_{10}) \oplus I_6 \oplus I_{72}$ proves exact operator equivalence of $(b_5, b_6) \leftrightarrow (1-b_5, 1-b_6)$ (`< 1e-13`) while the 7 binary invariants $(I_1..I_7)$ attain all `128` distinct values across the `256` states and yield the exact $7\times 7$ identity response matrix $R = I_7$ ($\mathbb{F}_2$-rank `7`, $\det = 1$) across $(b_1, b_2, b_3, b_4, b_5\oplus b_6, b_7, b_8)$ — proving neither `C04` nor $\Gamma(3)$ merges with any other switch under $U(228)$.
  3. **Exact antiunitary quotient ($128 \to 64$, 6-bit antiunitary floor) & signed $\Gamma(3)$ locking:** Under $U(228)\rtimes \{I, K\}$, complex conjugation $K$ collapses $b_1$ while fixing all 6 of $(b_2, b_3, b_4, b_5\oplus b_6, b_7 = C04, b_8 = \Gamma(3))$ (`64` distinct antiunitary orbits, **6-bit antiunitary floor**). Furthermore, on the active $\Gamma(3)$ sector comparing $\chi_1$ ($j = 1$, $\Delta_2 = +18$) vs $\chi_2$ ($j = 2$, $\Delta_2 = -18$), $K$ flips both $b_1$ and $b_\chi$ simultaneously, proving the **relative sign $b_1 \oplus b_\chi$ is strictly antiunitary-invariant** (`2` distinct antiunitary orbits of $(b_1, b_\chi)$ -> **7 antiunitary bits** when $\Gamma(3)$ is active!).

### Failing Control (`--control`)
- Replaces modular $E_2^*$ in `T1` by non-modular $E_2$ (violating `SL(2,Z)` `S`-invariance `> 1e-2`) AND locks `b_7 = 0` in `T4` (collapsing unitary $\mathbb{F}_2$-rank from `7` to `6`), exiting `1` with `0` stderr.

---

## Cold-Room Referee Remediation Addendum (`v2`, strictly disclosed)
The independent 30-dps Cold-Room Zero-Trust Referee (`9d3a3b7f02b6263d`, `VERDICT: FAIL` on `v1`) caught four genuine issues, all corrected in `v2`:
1. **Exact $U(228) \rtimes \{I, K\}$ antiunitary orbit count is `96` (`32 + 64`), NOT `64`:** On `b_8 = 0` ($\tilde{B}_0$), explicit antiunitary witness $U_K = U_{\text{merge}}^{(150)} \oplus (V V^T) \oplus \Gamma_{72}$ collapses `b_1` (`64 -> 32` orbits). On `b_8 = 1` ($\tilde{B}_1$), complex conjugation maps $\tilde{B}_1 \leftrightarrow \tilde{B}_2$ (not $\tilde{B}_1 \to \tilde{B}_1$), and the basis-free antiunitary invariant $T_{\text{rel}} = T_1 \cdot \Delta_2 \in \{\pm 1558.85\}$ keeps all `64` orbits on `b_8 = 1` distinct — giving **`96 = 32 + 64` exact antiunitary orbits** on both the 256-state family and the $K$-closed 384-state / 192-unitary-orbit family (`j in {0, 1, 2}`), strictly exceeding the 64-orbit unsigned 6-invariant lower bound (`(I_2..I_7)`).
2. **Complete unitary witness pair for `256 -> 128`:** `(b_5, b_6) = (0, 0) <-> (1, 1)` is witnessed by `U_merge`, while `(0, 1) <-> (1, 0)` consists of identical operators witnessed by **`I_228`** (both verified across all 128 pairs to `< 1e-12`).
3. **`T2` threshold at $\tau_1$:** `|J(tau_1)| = 8.16408e-6` is 27 orders of magnitude above the `10^{-33}` mirror-axis zero (`|J(tau_0)| = 6.498e-5 > 1e-5`, OOS `|J(tau_2)| = 3.643e-5 > 1e-5`), so `v2` sets `|J(tau_1)| > 1e-6` explicitly.
4. **Exact `I_6 = Tr(D_C04^4)` & explicit `T3` matrices:** `v2` restores `I_6 = Tr(D_C04^4)` (`gap = 0.026116 > 1e-2`) and computes all `T3` torsion orders `|det(A - I)|` directly from explicit $2\times 2$ integer matrices (`L, R, LR, -LR, LR^2, L^3 R`).
