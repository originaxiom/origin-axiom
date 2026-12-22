# `QHC-8` Frozen Pure-Listening Protocol (Notebook Room — Guardrails 1–11 & Upgraded Rules U1–U5)

- **Location:** `/Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc8_complex_interference_and_3d_annealing/`
- **Two-Room Isolation & Quarantine:** Zero files in `/Users/dri/.gemini/antigravity/scratch/origin-axiom-agy-cusp-2026-11-20` are modified. Zero contact with `m004` / Standard Model scaffolding / Codex `.py` code.
- **Vocabulary Firewall (Guardrail 9):** Zero physics or expectation-proxy nouns in any probe script, Phase-2 script, or raw/Phase-2 JSON output.
- **Explicit Parameter Pricing (Guardrails 1 & 5):** Probe 1 is strictly zero-parameter. Probe 2 explicitly imports **`1` continuous control parameter** (inverse temperature $\beta$, swept across a pre-frozen whole-family ladder $\beta \in \{0.0, 0.2, 0.5, 1.0, 2.0, \infty\}$ plus a 5-stage cooling schedule) and optionally **`1` volume-band constraint** (`|T - T_0| <= 200`, tested side-by-side against unconstrained volume).
- **Upgraded `v2.0` Discipline (Rule U1):** Every index set, seed, step count, threshold formula, lattice size, and group list frozen below MUST match the executed scripts 1-to-1 and be audited by `hostile-referee-v2`.

---

## Frozen Definitions

### Probe 1 — Complex $U(1)$ State-Sum Interference & Exact Unitary Modular $(S, T)$ Matrices (`probe1_dw_state_sum_interference.py`)
- **Group Ensemble (`14` Non-Trivial Groups):** All `13` non-trivial groups `2 <= |G| <= 8` (`Z_2, Z_3, Z_4, V_4, Z_5, Z_6, S_3, Z_7, Z_8, C4xC2, C2^3, D_4, Q_8`) plus **`A_4` (`|G| = 12`)**.
- **Part 1A — Exact 2D & 3D Dijkgraaf–Witten State Sums (Zero Floats — Exact Global Minimum Over Entire $H^k(G, \mathbb{F}_p)$):**
  - For every manifold (`T^2`, `T^3`, `RP^3`, `L(3,1)`), extract a maximal $\mathbb{F}_p$-linearly independent subset of $Z^k(G, \mathbb{F}_p)$ under the manifold evaluation map (rank $\le 7$ across all `14` groups) and evaluate ALL $p^{\text{rank}}$ linear combinations, computing the **100% basis-independent global minimum** over all $[\omega] \in H^k(G, \mathbb{F}_p)$:
  - **2D `T^2` (`F_2`):** Untwisted `Z^0(T^2)` vs. global minimum twisted `min_{w2 in H^2} Z^{w2}(T^2)`.
  - **3D `T^3` (`F_2`):** Untwisted `Z^0(T^3)` vs. global minimum twisted `min_{w3 in H^3} Z^{w3}(T^3)` (`C_2^3`: `64 -> 22`).
  - **3D `RP^3 = L(2, 1)` (`F_2`):** Untwisted `|G| * Z^0(RP^3)` vs. global minimum twisted `min_{w3 in H^3} |G| * Z^{w3}(RP^3)` (revealing total cancellation `0` on `Z_2, Z_6, C4xC2` AND negative amplitudes `-2` on `V_4, S_3, D_4, A_4` and `-6` on `C2^3`!). Cross-check EVERY minimizing witness directly on the explicit triangulated `RP^3 = sd^1(16-cell)/Z_2` (`V = 40, T = 192, chi = 0`) across `Z_2, V_4, S_3, D_4, Q_8, C2^3, A_4`.
  - **3D `L(3, 1)` (`F_3`, Eisenstein integers `a + b*zeta_3 in Z[zeta_3]`):** Untwisted `|G| * Z^0(L(3,1))` vs. minimum-modulus twisted `|G| * Z^{w3}(L(3,1))` (exact squared modulus `a^2 - a*b + b^2`, conjugation-invariant `|b|` and `2a - b`, strictly non-real iff `|b| > 0`). Cross-check EVERY minimizing witness directly on the explicit triangulated `L(3,1) = sd^1(C_6*C_6)/Z_3` (`V = 56, T = 288, chi = 0`) across `Z_3, Z_6, S_3, A_4`.
- **Part 1B — Exact Cyclotomic Unitary Modular $(S, T)$ Matrices & Verlinde Fusion Integers of Twisted Quantum Doubles:**
  - Verify exact unitarity ($S^\dagger S = I$, $T^\dagger T = I$), exact $SL(2, \mathbb{Z})$ modular relation $(ST)^3 = S^2$ and $S^4 = I$, and exact Verlinde non-negative integer fusion rules $N_{ab}^c = \sum_d S_{ad} S_{bd} \overline{S_{cd}} / S_{0d} \in \mathbb{Z}_{\ge 0}$ in **exact cyclotomic integer arithmetic** (`Z[i]`, `Z[zeta_9]`, `Z[zeta_3]`) across `7` modular tensor categories:
    1. `D(Z_2)` (`N = 4`, untwisted toric double, `Z[i]`),
    2. `D^w(Z_2)` (`N = 4`, twisted double-semion `T = diag(1, 1, i, -i)`, `Z[i]`),
    3. `D(Z_3)` (`N = 9`, untwisted, `Z[zeta_9]`),
    4. `D^w(Z_3)` (`N = 9`, twisted `H^3(Z_3, F_3)`, ninth roots of unity in `T`, `Z[zeta_9]`),
    5. `D(S_3)` (`N = 8`, non-abelian untwisted double, `Z[zeta_3]`),
    6. `D^{w3}(C2^3)` (`N = 22`, `8` dim-1 + `14` non-abelian dim-2 sectors from Type-III $\omega_3(a,b,c) = (-1)^{a_0 b_1 c_2}$, `Z[i]`),
    7. `D(D_4)` (`N = 22`, untwisted non-abelian double, `Z[i]`, verifying exact matching quantum dimensions, `T`-spectrum `{+1: 14, -1: 6, +i: 1, -i: 1}`, and `verlinde_nonzero_entries = 736` against `D^{w3}(C2^3)`!).

---

### Probe 2 — Finite-Temperature Metropolis 3D Pachner Annealing (`probe2_3d_metropolis_annealing.py`)
- **Starting Configurations (Exact `QHC-7` Frustrated Minima):**
  1. `Init_S3`: `QHC-7`'s `3D_d5_plus44_S3` (`V = 505, T = 2,616, chi = 0, edeg = [3, 8], E5 = 2,505, d_s(16->32) = 2.4690`).
  2. `Init_T3`: `QHC-7`'s `3D_Regge51_plus44_T3` (`V = 527, T = 2,870, chi = 0, edeg = [3, 8], E5 = 3,043, d_s(16->32) = 2.5234`).
- **Exact Integer Detailed-Balance Metropolis–Hastings Acceptance Rule (Zero Floats):**
  - Energy $E = E_{\text{curv}}^{(3D)}(5) = \sum_{e \in E} (\deg(e) - 5)^2$.
  - Every run clones its starting complex via `.clone()` (initializing `IndexedSet` in canonical sorted live-tet order) before running sweeps.
  - **Move Proposal Distribution (`20,000` Proposals Per Temperature):** Each step draws `mv = rng.next_u32() % 3`:
    - `mv == 0`: proposes a `2-3` move on a uniform live face (`1/F`); exact reverse `3-2` probability is `1/E_3'`, giving exact Hastings ratio $H_{2\to 3} = F / E_3'$ (where $E_3'$ is the exact post-move degree-3 edge count).
    - `mv == 1`: proposes a `3-2` move on a uniform degree-3 edge (`1/E_3`); exact reverse `2-3` probability is `1/(F - 2)`, giving exact Hastings ratio $H_{3\to 2} = E_3 / (F - 2)$.
    - `mv == 2`: proposes a `4-4` move on a uniform degree-4 edge + uniform diagonal (`1/(2 E_4)`); exact reverse `4-4` probability is `1/(2 E_4')`, giving exact Hastings ratio $H_{4\to 4} = E_4 / E_4'$ (where $E_4'$ is the exact post-move degree-4 edge count).
  - **Exact Detailed-Balance Acceptance ($\beta = \text{beta\_tenths} / 10$, `beta_tenths in {0, 2, 5, 10, 20}`, plus `inf = -1` greedy quench):**
    - For $\beta = \infty$ (`beta_tenths < 0`): accept iff $\Delta E < 0$.
    - For finite $\beta \ge 0$: compute exact rational $\exp(\beta |\Delta E|) = N / D$ via 60-term exact integer Taylor series `sum_{k=0}^{60} (beta_tenths * |dE|)^k / (10^k * k!)`, form exact target acceptance ratio $A / B = (h_{\text{num}} / h_{\text{den}}) \cdot \exp(-\beta \Delta E)$ (`A = h_num * D, B = h_den * N` for $\Delta E > 0$; `A = h_num * N, B = h_den * D` for $\Delta E < 0$; `A = h_num, B = h_den` for $\Delta E = 0$ or $\beta = 0$). Accept unconditionally if $A \ge B$; otherwise draw deterministic 32-bit unsigned `u = SplitMix32(seed).next_u32()` and accept iff `u * B < (A << 32)` (exact integer cross-multiplication, zero truncation error!).
    - Deterministic seeds: `0x1000 + idx` (`S3_Unconst` ladder `idx=0..5`), `0x2000 + idx` (`S3_Band200` ladder `idx=0..5`), `0x3000 + st_i` (`S3_SimAnneal_Quench` stages `st_i=0..3`), `0x4000 + st_i` (`T3_SimAnneal_Quench` stages `st_i=0..3`).
  - **Two Volume Modes Tested Side-by-Side:**
    - `Unconstrained_V` (`S^3` ladder `beta in {0.0, 0.2, 0.5, 1.0, 2.0, inf}`): tests unconstrained detailed-balance volume behavior (`T` expansion at hot $\beta$ vs. cold equilibrium).
    - `Band_T200` (`S^3` ladder `beta in {0.0, 0.2, 0.5, 1.0, 2.0, inf}` AND `5`-stage cooling quench `0.2 -> 0.5 -> 1.0 -> 2.0 -> inf` [`5,000` proposals per finite stage + greedy quench] on BOTH `S^3` and `T^3`): explicitly rejects any `2-3`/`3-2` move (in BOTH Metropolis stages AND the Stage-5 greedy quench!) that would leave `[T_0 - 200, T_0 + 200]`.
- **Exact Observables:** `V, E, F, T, chi, bad_faces, min_edge_deg, max_edge_deg, E_curv_d5, m23, m32, m44, uphill_acc`, exact integer 4-regular dual-graph lazy-walk return sums `R_int_sum(sigma)` (`sigma = 1..32`, `64` evenly-spaced dual tetrahedra) giving exact `d_s(4->8, 8->16, 16->32)`.
