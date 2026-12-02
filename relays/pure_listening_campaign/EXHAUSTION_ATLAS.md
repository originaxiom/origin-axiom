# Complete Bare-Object Pure Listening & Exhaustion Atlas (`agy-002`, `0 of 19`)

- **Date:** `2026-12-02`
- **Seat / Branch:** `agy-002`, `origin/agy-002/verify`
- **Pre-Registered Charter:** `relays/pure_listening_campaign/CHARTER.md` (committed `3bb1dee31` before Voice 1 ran)
- **Protocol Compliance:** Strictly `0 of 19`, zero Frame C / SM scaffolding, **zero** new Claim Cards in `relays/claims/` (per `M87` item 3 and `origin/main @ 56fbac2be`: *"pure listening ends in silence, not at the exit gate; never measured by frame C's joints or the nineteen's rows"*), `ZERO_NON_RELAY_DIFFS`.
- **Verification Standard:** All 6 producer scripts (`voice1`–`voice6`) run under `python3 -I` with `AST_FLOATS = 0`, zero RNG, zero hardcoded verdict booleans, cleanly failing adversarial `--control` (`rc = 1, stderr = 0`), and **`6/6` independent Cold-Room Zero-Trust Referees (`VERDICT: PASS`, `0` unresolved defects)**.

---

## Verification & SHA-256 Manifest (`6 / 6 VERDICT: PASS`)

| Voice | Producer (`SHA-256` 12-hex) | Producer Output | Cold-Room Referee (`SHA-256` 12-hex) | Referee Output | Referee Result |
|---|---|---|---|---|---|
| Charter | `CHARTER.md` (`e8722f953608`) | — | Pre-registered commit `3bb1dee31` | — | LOCKED |
| Voice 1 (3-Adic Bridge) | `voice1_3adic_bridge.py` (`5f21bc864225`) | `9eb61ff5a7d6` | `voice1_3adic_bridge_referee.py` (`2519e0eb7355`) | `d6660c3cc0f2` | `PASS (16/16)` |
| Voice 2 (Non-Invertible `End(F_2)`) | `voice2_noninvertible_flow.py` (`d7a17db5d57d`) | `5341cc52acbf` | `voice2_noninvertible_flow_referee.py` (`a182c790a3a7`) | `4ca016be5fe6` | `PASS (9/9)` |
| Voice 3 (Quantum Skein `Sk_A`) | `voice3_quantum_skein.py` (`e46f75055580`, v2) | `df9df652f81e` | `voice3_quantum_skein_referee.py` (`7713b1b05294`) | `3cffe55ec1ad` | `PASS (11/11)` |
| Voice 4 (Goldman Symplectic) | `voice4_goldman_symplectic.py` (`eb6e08497aaa`) | `588320385990` | `voice4_goldman_symplectic_referee.py` (`d5217b7462fe`) | `df7bfed0629e` | `PASS (10/10)` |
| Voice 5 (Higher-Rank `SL(3)`) | `voice5_higher_rank_sl3.py` (`5a862afbd204`) | `f31aaf4b1727` | `voice5_higher_rank_sl3_referee.py` (`5090af7decb8`) | `819f38527df4` | `PASS` |
| Voice 6 (3D -> 4D Census) | `voice6_3d_to_4d_topology.py` (`a28d8181a1be`) | `9ab010b69d0d` | `voice6_3d_to_4d_topology_referee.py` (`93cc9265925b`) | `a9f74a144fbf` | `PASS (10/10)` |

---

## Core Results & Silence State in the Object's Own Terms (Updated per M89 / Author's Ruling at `56fbac2be`)

1. **Voice 1 — 3-Adic Bridge (`V_{-2}(Z_3)`):**
   - **Observed behaviour:** Real Markoff tree (`12,286` nodes to depth 12) is trapped on the exact 3-adic sphere $v_3(x,y,z) = (1,1,1)$ with $\gcd(a,b,c) = 1$. Igusa local counts prove $p = 3$ has `0` smooth unit points ($m = 0$) at every depth while $p = 2$ kills inner shells ($m=1$ at mod 16, $m=1,2$ at mod 64). On $\mathcal{M}_{3^n}$ (`8 -> 72 -> 648 -> 5,832 -> 52,488`), the 1-coordinate chain collapses to exact cycles $C_2, C_6, C_{18}$ through mod 27 (pinning global $\lambda_2(T_V) = 0.9865073342$, $\mathrm{ecc} = 3, 8, 24$), then breaks into uniform 4-way (`1:2:2:1`) branching at mod 81 and 8-way at mod 243: eccentricity freezes (`24 -> 24 -> 25`) while the new-fiber eigenvalue drops strictly below the 3-regular Ramanujan bound (`0.986507 -> 0.945348 -> 0.936741 < 2*sqrt(2)/3 = 0.942809`).
   - **Last word (object's terms):** **New behaviour at mod 81 and again at mod 243** (branching breaks the mod-27 cycle bottleneck at mod 81, 8-way branching and sub-Ramanujan new-fiber contraction appear at mod 243; not silent in the 3-adic tower beyond mod 243).

2. **Voice 2 — Non-Invertible Strata (`End(F_2)`):**
   - **Observed behaviour:** All 8 non-invertible endomorphisms shear the $\kappa$-foliation with exact divisibility $\kappa' - 2 = (\kappa - 2) Q_\phi(x,y,z)$ in $\mathbb{Z}[x,y,z]$ and exact parity selection of $(0,0,0)$ (fixed iff $\det M_\phi$ is odd; annihilated in 1 step to $\kappa = +2$ iff even). On $\mathcal{B}_{\mathrm{SU}(2)}$, Haar expectation $\mathbb{E}[\kappa^{(t)}]$ exhibits exact rational drifts (independently proved by exact symbolic Beta integration): `period_doubling` moves upward `1/2 -> 1 -> 4/3 -> 3/2 -> 54/35`, `thue_morse` moves `1/2 -> 1/3 -> 5/6 -> 25/21`, whereas symmetric `sym_21_12` $(a^2 b, a b^2)$ (`Q = xyz + 1`) crosses zero downward `1/2 -> 1/6 -> -1/15`.
   - **Last word (object's terms):** **No new behaviour from the parity classification on** for $(0,0,0)$ stability and $\kappa - 2$ divisibility; **new behaviour at `sym_21_12`** (sign-crossing downward $\mathbb{E}[\kappa^{(t)}]$ drift opposite to `period_doubling` and `thue_morse`; higher-degree endomorphisms not yet swept).

3. **Voice 3 — Canonical Quantization (`Sk_A(Sigma_{1,1})`):**
   - **Observed behaviour:** All 5 Markoff landmarks sit on one Chekhov–Fock unit-circle shear ray $u_1=u_2=u_3=e^{i\phi}$ ($\phi = 0, \pi/6, \pi/5, \pi/4, \pi/3$). At odd $N \in \{3, 5, 7\}$, smooth rays stay irreducible ($\dim = N^2$) while **only** singular nodes $(0,0,0)$ and $(2,2,2)$ collapse; $(0,0,0)$ splits as a non-split extension $0 \to V_{N-1} \to \mathbb{C}^N \to \mathbb{C}^1_{(0,0,0)} \to 0$ with exact algebra dimension $N^2 - N + 1$ (`7/9, 13/16, 21/25, 43/49`; `9/36` at $N=6$). On $V_{N-1}$, the full quantum $\mathrm{SL}(2,\mathbb{Z})$ acts with vanishing braid cocycle ($\eta^{N-1}=1$, untwisted lift $S_c^2 = C_c^3 = \pm I_{N-1}$, rigidly $-I$ at $N=3,7$, basis-invariant projective orders `4, 20, 28`, Guardrail #3 verified across 8 unitary bases). At $N = 3$, $V_2$ natively produces the **exact binary octahedral spin double cover $2O$ (`|SL(2)| = 48`) of $S_4$ (`|PGL(2)| = 24`)**.
   - **Last word (object's terms):** **No new behaviour from $N = 3$ on** in the odd-$N$ singular splitting law ($N^2 - N + 1$, vanishing braid cocycle, $S_c^2 = C_c^3 = \pm I$); **new behaviour at composite even $N = 6$** (further algebra collapse to `9/36`) and $N$-specific projective group orders (`2O` at $N=3$).

4. **Voice 4 — Canonical Goldman Symplectic Geometry:**
   - **Observed behaviour:** Global action-angle period $P(\alpha;\theta) \equiv 2\pi$ (`4.6e-32`), exact Goldman area $V(\theta) = 2\pi(\pi-\theta)$ (`3.9e-25` / `5.5e-40` ref), exact round 2-sphere pinch $A_{\text{Eucl}}/(4\pi r^2) = 1 + r^2/35 + O(r^4)$ as $\kappa \to -2^+$, and a sharp KAM order-to-chaos transition for $M = R \circ L$ across $\kappa \in [-0.618, 0]$ connecting Arnold's cat map ($2\ln\varphi = 0.962424$) at the pillowcase to integrable order-3 cube rotation ($0$) at $(0,0,0)$.
   - **Last word (object's terms):** **No new behaviour across $\kappa \in (-2, 2)$** in period or symplectic area ($2\pi$ and $2\pi(\pi-\theta)$ globally); **new behaviour across the transition interval $\kappa \in [-0.618, 0]$** (onset of positive Lyapunov exponent for $R \circ L$, with no further regime change on $(0, 2]$).

5. **Voice 5 — Higher-Rank Bare Characters (`SL(3)` on `F_2`):**
   - **Observed behaviour:** Exact Lawton polynomial $P(\vec{t})$ verified with `0` error over $\mathbb{Z}$; rank-1 achiral $(0,0,0)$ splits natively into the chiral conjugate pair $\mathbf{0}_\pm$ ($[A,B] = \omega^{\mp 1} I_3$, $t_9^2 + 3t_9 + 9 = 0$, $\Delta = -27 = -3^3$), uniquely ramified at $p = 3$ and first split over $\mathbb{F}_7$ (`[5, 6]`), with 100% disjoint chiral orbits over $\mathbb{F}_p$ ($p=2,3,5,7$). The 8D linearized tangent space at $\mathbf{0}_\pm$ is exact permutation matrices on $\mathbb{F}_3^2 \setminus \{0\}$ generating **`2T = SL(2, F_3)` (order `24`)** under $\langle L, R \rangle$ and **`GL(2, F_3)` (order `48`)** with $\mathrm{CP} = \iota \circ \tau$, decomposing identically over $\mathbb{Q}(\omega)$ as `8 = (1 + 3)_even (+) (2' + 2'')_odd` under `2T` with exact CP spinor fusion `2' (+) 2'' -> 4_irred` under `GL(2, F_3)` ($d\mathrm{CP}\,\Pi_{2'}\,d\mathrm{CP}^{-1} = \Pi_{2''}$).
   - **Last word (object's terms):** **New behaviour at rank 2 ($\mathrm{SL}(3)$)** relative to rank 1 ($\mathrm{SL}(2)$) — chiral splitting of $(0,0,0)$ into $\mathbf{0}_\pm$, prime-7 splitting, and `GL(2, F_3)` tangent spinor fusion; **higher ranks $\mathrm{SL}(n \ge 4)$ not yet probed** (not silent in rank).

6. **Voice 6 — Bare 3D -> 4D Census Topology (`701` $H_1 = \mathbb{Z}$ of `1,199`):**
   - **Observed behaviour:** Across all `701/701` $H_1 = \mathbb{Z}$ manifolds (verified by 3-prime NTT+CRT Fox calculus AND Fox-free 2/3-fold branched cover homology): `689/701` (`98.3%`) fail Fox–Milnor (`12/701` pass with explicit witnesses $f(t)$), `304/701` have $\operatorname{Arf} = 1$, `686/701` have $S^1$ signature jumps, `m137` is uniquely Alexander-trivial ($\Delta = 1$), `['m016', 'm119']` form the exact Lehmer Mahler minimum (`1.1762808183`), `s566, s592` (plus 3-gen `s908`) are proved non-$S^3$ homology-sphere complements via $\mathrm{PSL}(2,\mathbb{F}_5)$. In the 7-manifold `2T+E8` spotlight (all positive geometric tetrahedra solved to `1e-55` ref): `m004` is uniquely amphichiral (non-slice via $\operatorname{Arf} = 1$), `m032` is uniquely Fox–Milnor slice, and `|Vol(m015) - Vol(m016)| = 0` at 55 dps proves 3D hyperbolic volume does not determine 4D invariants.
   - **Last word (object's terms):** **No new behaviour within the 701-manifold census up to 9 tetrahedra** once the Fox–Milnor, Arf, signature, Alexander, Lehmer, and $\mathrm{PSL}(2,\mathbb{F}_5)$ invariants are tabulated; **higher tetrahedron counts ($\ge 10$) remain open**.

---

## Summary of Listening Status (Author's Criterion, `56fbac2be`)

Restated strictly in the object's own terms (dropping all physics-selection "walls" per `M89`):
- **Active / not yet silent:** Voice 1 (new behaviour at mod 81 and mod 243), Voice 2 (new sign-crossing behaviour at `sym_21_12`; higher-degree endomorphisms open), Voice 5 (new behaviour at rank 2 $\mathrm{SL}(3)$; higher ranks open), Voice 6 ($\ge 10$ tetrahedra open).
- **Stabilized over the tested range:** Voice 3 (no new odd-$N$ splitting behaviour from $N = 3$ on, with composite-even $N = 6$ collapse noted), Voice 4 (no new area/period behaviour across $(-2, 2)$, and no new Lyapunov regime above $\kappa = 0$).

0 of 19.
