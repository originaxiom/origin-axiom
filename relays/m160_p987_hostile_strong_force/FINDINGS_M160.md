# Card M160 (`P-987`, Hostile) Findings — What Does the Strong Force Leave?

- **Seat:** `agy-exp` (`fam3-v1-high-02`), branch `agy/self-consistent-loop-2026-11-11`
- **Target audited (hostile, Front 2 of `docs/THE_PLAN.md` §5):** `P-987` (`agy-002`, `row 2582`, `relays/stage3_p982_p983_strong_audit/REPORT_STAGE3_P982_P983.md` @ `510dbc9f0`; cross-checked against `origin/main` `B2129/verification/two_checks.py` @ `4a9905421`).
- **Literature read in full BEFORE pre-registration:**
  - Y. Bai and D. Stolarski, *Phases of Confining SU(5) Chiral Gauge Theory with Three Generations*, *JHEP* **03** (2022) 113, `arXiv:2111.11214v1` (all 24 pages read).
  - C. Csáki, H. Murayama, and O. Telem, *Some Exact Results in Chiral Gauge Theories*, *Phys. Rev. D* **104**, 065018 (2021), `arXiv:2104.10171v2` (all 8 pages read).
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed & pushed at `4432c983c` before any code was written; unmodified)
- **Script & raw data:** [m160_p987_hostile_audit.py](m160_p987_hostile_audit.py), [results_m160.json](results_m160.json) (`0` booleans, `0` NaNs/Infs)
- **Plate data (`plate-data/1`, validated `seat_data_problems == []`):**
  - [plate_m160_partings_beta_and_mac.json](plate_m160_partings_beta_and_mac.json)
  - [plate_m160_ir_phases_and_charged_matter.json](plate_m160_ir_phases_and_charged_matter.json)
- **Scope:** Exact Lie-algebraic representation branching, 't Hooft anomaly matching, MAC Casimir tables, instanton selection rules, and exact comparison against the plain 4D $\mathrm{SU}(5)$ theory. Zero measured numbers; `0 of 19`.

---

## Executive Hostile Verdict — **`P-987` FALLS ON BOTH TERMINATION CONDITIONS OF FRONT 2 (`docs/THE_PLAN.md` §5)**

`docs/THE_PLAN.md` §5 states that Front 2 (`P-987`) ends if either **(i)** *"a phase of another parting keeps a long force"*, or **(ii)** *"the same rule holds for the plain theory."* **BOTH termination conditions fire simultaneously — AND `agy-002`'s claims about both `4+1` and `5+0` contain concrete algebraic errors:**

1. **Question (1) — `4+1` ($\mathrm{SU}(4) \times \mathrm{U}(1)_Q$) HAS an exact, 100%-anomaly-matched confining phase with $\mathrm{U}(1)_Q$ UNBROKEN that SHINES (and $\mathcal{B}$ CANNOT pair with $\psi_0$ in pure gauge theory!):**
   - Under $\mathrm{SU}(4) \times \mathrm{U}(1)_Q$ ($Q = \operatorname{diag}(+1,+1,+1,+1,-4)$), each family branches as $S = \mathbf{6}_{+2} \oplus \mathbf{4}_{-3} \oplus \bar{\mathbf{4}}_{-1}$ plus the $\mathrm{SU}(4)$-singlet $\psi_0 = \mathbf{1}_{+4}$ (and $\mathbf{1}_0$).
   - The $\mathrm{SU}(4)$-charged sector $S$ is strongly asymptotically free ($b_0 = +32/3 \approx +10.67$) and has **TWO** independent $\mathrm{SU}(4)$-anomaly-free Abelian symmetries: the gauged $\mathrm{U}(1)_Q$ (`(+2, -3, -1)`) and an exact global baryon-like symmetry **$\mathrm{U}(1)_B$ (`(0, +1, -1)`)**!
   - **Exact 6-equation 't Hooft anomaly matching with $\mathrm{U}(1)_Q$ unbroken:** The two 3-fermion $\mathrm{SU}(4)$-singlet composite baryons
     $$\mathcal{B} = \mathbf{6}_{+2}\mathbf{4}_{-3}\mathbf{4}_{-3} \;\sim\; (Q = -4,\, B = +2), \qquad \mathcal{B}' = \mathbf{6}_{+2}\bar{\mathbf{4}}_{-1}\bar{\mathbf{4}}_{-1} \;\sim\; (Q = 0,\, B = -2)$$
     match **all 6** UV mixed $\mathrm{U}(1)_Q \times \mathrm{U}(1)_B$ anomalies identically ($\operatorname{Tr} Q = -4$, $\operatorname{Tr} Q^3 = -64$, $\operatorname{Tr} B = 0$, $\operatorname{Tr} B^3 = 0$, $\operatorname{Tr} Q^2 B = +32$, $\operatorname{Tr} Q B^2 = -16$), and at $N_f = 3$ as $\mathrm{SO}(3)_V$ triplets $(\mathbf{3})_{-4,+2} \oplus (\mathbf{3})_{0,-2}$ match **all 9** $\mathrm{SO}(3)_V \times \mathrm{U}(1)_Q \times \mathrm{U}(1)_B$ anomalies including $\mathrm{SO}(3)^2 Q = -8$, $\mathrm{SO}(3)^2 B = 0$, and Witten $\pi_4 = 0 \bmod 2$!
   - **Does $\mathcal{B}$ ($Q = -4$) pair with the free state $\psi_0$ ($Q = +4$)? NO — IT IS STRICTLY FORBIDDEN IN PURE GAUGE THEORY!**
     1. **Global $\mathrm{U}(1)_B$ selection rule:** $\psi_0$ has $B = 0$ while $\mathcal{B}$ has $B = +2$, so the mass pairing $\psi_0 \mathcal{B}$ carries **$B(\psi_0 \mathcal{B}) = +2 \neq 0$** — strictly forbidden by the exact anomaly-free global symmetry $\mathrm{U}(1)_B$!
     2. **Zero $\mathrm{SU}(4)$ instanton coupling:** At $N_f = 3$, the $\mathrm{SU}(4)$ 1-instanton 't Hooft vertex has $12$ zero modes ($\mathbf{6}^6 \mathbf{4}^3 \bar{\mathbf{4}}^3$) and **`0` legs of $\psi_0$** (since $\psi_0$ is an $\mathrm{SU}(4)$ singlet!).
     3. **Zero perturbative or heavy-$X$ generation:** $\psi_0 \mathcal{B} = \psi_0 \mathbf{6}\mathbf{4}\mathbf{4}$ has $\Delta F = +4$, whereas $\mathrm{U}(1)_Q$ preserves separate $\psi_0$-chirality to all orders and integrating out heavy $\mathrm{SU}(5)/(\mathrm{SU}(4)\times\mathrm{U}(1))$ gauge bosons $X \sim \mathbf{4}_{+5}$ generates only vector-current $\psi^\dagger \psi^\dagger \psi \psi$ ($\Delta F = 0$)!
     - Therefore, in the $\mathrm{U}(1)_Q$-unbroken confining phase of `4+1`, **both** $\psi_0$ (`Q = +4`) and $\mathcal{B}$ (`Q = -4`) remain **strictly massless**, giving **6 massless electrically charged Weyl fermions (3 Dirac-like pairs of charge $\pm 4$) coupled to a massless $\mathrm{U}(1)_Q$ photon — `4+1` SHINES!**
     - *(Bonus error caught in `agy-002`:)* Even in `agy-002`'s MAC phase ($\langle \mathbf{6}\mathbf{6}\rangle, \langle \mathbf{4}\bar{\mathbf{4}}\rangle \neq 0$, breaking $\mathrm{U}(1)_Q \to \mathbb{Z}_4$), `agy-002`'s claim that $\mathbf{1}_{+4}$ and $\mathbf{1}_0$ *"pair via $\langle \mathbf{4}\bar{\mathbf{4}}\rangle$"* is algebraically false in pure gauge theory (neither singlet couples to $\mathrm{SU}(4)$!). Moreover, because $N_f = 3$ is **odd**, the 3 real $\mathbf{6}$ Weyl fermions have Pfaffian $(\operatorname{Pf}\not{D})^3$ (not positive-definite), so Vafa–Witten / Weingarten positivity does **not** rigorously force $\mathbf{6}\mathbf{6}$ condensation (unlike `3+2` QCD where all 6 quarks are Dirac pairs!). MAC is strictly a heuristic (as Csáki–Murayama–Telem `2104.10171` proved when MAC missed the second condensate in $\mathrm{SU}(N)$).

2. **Question (2) — No Parting (`5+0`, 3-Generation Confining $\mathrm{SU}(5)$): `agy-002`'s "all gapped / sterile" claim is REFUTED by Bai & Stolarski (`arXiv:2111.11214`), though no known phase leaves an unbroken *gauge* $\mathrm{U}(1)$:**
   - Every consistent IR phase of 3-generation $\mathrm{SU}(5)$ ($b_0 = +43/3 \approx +14.33$) in **Bai & Stolarski (`arXiv:2111.11214`)** leaves **massless composite fermions** (forced by 't Hooft anomaly matching for $\mathrm{SU}(3)_A \times \mathrm{SU}(3)_{\bar{F}} \times \mathrm{U}(1)_B$) and typically massless Goldstone bosons:
     - **`MAC-I / SUSY-I`** (conjectured global vacuum, §§3.2–3.3.1): unbroken global $\mathrm{SO}(3)_V \times \mathrm{U}(1)_B$, leaving **3 massless composite fermions** $(\mathbf{3})_{-5} \sim A \bar{F} \bar{F}$ + **13 massless Goldstone bosons** $(\mathbf{5})_0 \oplus (\mathbf{5})_0 \oplus (\mathbf{3})_0$.
     - **`MAC-II`** (§3.2): unbroken $\mathrm{U}(1)_V \times \mathrm{U}(1)_B$, leaving **3 massless composite fermions** $(\pm 1, -5) \oplus (0, -5)$ + **15 Goldstone bosons**.
     - **No global symmetry breaking** (§3.1, Tables 2 & 3): infinitely many exact anomaly-matching massless composite spectra preserving full $\mathrm{SU}(3)_A \times \mathrm{SU}(3)_{\bar{F}} \times \mathrm{U}(1)_B$ (we independently verified all 6 anomalies for Table 2 [`75` Weyl composites], Table 3 [`21` Weyl composites], and Table 4 SUSY $s$-confinement [`39` Weyl composites]).
     - **AMSB phase transition** (§3.3.3 & Appendices B–C): Bai & Stolarski prove an exact positive-definite potential at small $m_{3/2} \ll \Lambda$ with zero global symmetry breaking, **AND** prove a mandatory phase transition at $m_{3/2} \sim \Lambda$ because every gauge-invariant pure-fermion $\mathrm{SU}(5)$ composite has **odd** $Q_B$ (verified exhaustively across `1,464` valid fermionic composites with `0` even-$Q_B$ counterexamples!).
   - **Honest verdict on "shining" in `5+0`:** None of these known phases of pure 3-generation $\mathrm{SU}(5)$ leaves an unbroken *gauge* $\mathrm{U}(1)$ photon (the unbroken $\mathrm{U}(1)_B$ is global, and the MAC $\mathbf{10}\times\mathbf{10}\to\bar{\mathbf{5}}$ breaks $\mathrm{SU}(5) \to \mathrm{SU}(4)$ rather than to an Abelianized or `3+2` gauge subgroup). So `5+0` is a rich world of massless baryons and Goldstone bosons (not "all gapped/sterile"), while still having no known unbroken gauge photon.

3. **Question (3) — Plain-Theory Equivalence: YES, WORD FOR WORD (`6 / 6` ingredients identical in plain 4D $\mathrm{SU}(5)$, `0 / 6` curved-history ingredients):**
   - Every single step of `P-987` (`agy-002` Stage 3 and `B2129` `two_checks.py`) — the partings of $\mathrm{SU}(5)$ (`5+0`, `4+1`, `3+2`), the branching of $3 \times (\mathbf{10} \oplus \bar{\mathbf{5}})$, one-loop beta functions $b_0$, MAC Casimir drops $\Delta C_2$, bilinear charge conservation, and 't Hooft anomaly matching — is **100% pure flat-space 4D Georgi–Glashow $\mathrm{SU}(5)$ QFT**.
   - **Zero** curved-history, modular-surface, or direction-label inputs enter anywhere. By `docs/THE_PLAN.md` §5's own rule, this ends `P-987` immediately in one line: *whatever `3+2` selection this rule provides here, it provides word-for-word identically in the plain theory.*

---

## 1. Exact Quantitative Verification Tables

### 1.1 Question (1) — `4+1` ($\mathrm{SU}(4) \times \mathrm{U}(1)_Q$) UV vs. IR 't Hooft Anomaly Matching & Pairing Obstructions

| Anomaly / Charge Check | UV $\mathrm{SU}(4)$-charged sector $S = \mathbf{6}_{+2} \oplus \mathbf{4}_{-3} \oplus \bar{\mathbf{4}}_{-1}$ | IR composites $\mathcal{B} = \mathbf{6}\mathbf{4}\mathbf{4}_{(-4, +2)} \oplus \mathcal{B}' = \mathbf{6}\bar{\mathbf{4}}\bar{\mathbf{4}}_{(0, -2)}$ | Status |
|---|---:|---:|---|
| $\operatorname{Tr}(Q)$ (per fam) | $-4$ | $-4 + 0 = -4$ | **EXACT MATCH** |
| $\operatorname{Tr}(Q^3)$ (per fam) | $-64$ | $(-4)^3 + 0 = -64$ | **EXACT MATCH** |
| $\operatorname{Tr}(B)$ (per fam) | $0$ | $+2 - 2 = 0$ | **EXACT MATCH** |
| $\operatorname{Tr}(B^3)$ (per fam) | $0$ | $+8 - 8 = 0$ | **EXACT MATCH** |
| $\operatorname{Tr}(Q^2 B)$ (per fam) | $+32$ | $(-4)^2(+2) + 0 = +32$ | **EXACT MATCH** |
| $\operatorname{Tr}(Q B^2)$ (per fam) | $-16$ | $(-4)(+2)^2 + 0 = -16$ | **EXACT MATCH** |
| $\mathrm{SO}(3)_V^2 \cdot Q$ ($N_f = 3$) | $-8$ | $-8$ | **EXACT MATCH** |
| $\mathrm{SO}(3)_V^2 \cdot B$ ($N_f = 3$) | $0$ | $0$ | **EXACT MATCH** |
| Witten $\pi_4(\mathrm{SU}(2))$ ($N_f = 3$) | $0 \bmod 2$ | $0 \bmod 2$ | **EXACT MATCH** |

Pairing $\psi_0 = \mathbf{1}_{(+4, 0)}$ with $\mathcal{B} = \mathbf{6}\mathbf{4}\mathbf{4}_{(-4, +2)}$: $Q(\psi_0\mathcal{B}) = 0$, **but $B(\psi_0\mathcal{B}) = +2 \neq 0$** (forbidden by $\mathrm{U}(1)_B$), $\Delta F = +4$ (vs. $\Delta F = 0$ from heavy $X$-boson exchange), and `0` $\psi_0$ legs in the 12-leg $\mathrm{SU}(4)$ 1-instanton vertex ($\mathbf{6}^6 \mathbf{4}^3 \bar{\mathbf{4}}^3$).

### 1.2 Question (2) — Independent Audit of Bai & Stolarski (`arXiv:2111.11214`) Phases for 3-Generation $\mathrm{SU}(5)$

| Consistent IR Phase of `5+0` ($N_f = 3$) | Unbroken Global Symmetry | Massless Composite Weyl Fermions | Massless Goldstone Bosons | Unbroken Gauge $\mathrm{U}(1)$? | All 't Hooft Anomalies Verified? |
|---|---|---:|---:|---|---|
| **`MAC-I / SUSY-I`** (§§3.2–3.3.1) | $\mathrm{SO}(3)_V \times \mathrm{U}(1)_B$ | **`3`** (`(3)_{-5} ~ AFF`) | **`13`** | No (global $\mathrm{U}(1)_B$ only) | **YES** (`-15, -375, -10`) |
| **`MAC-II`** (§3.2) | $\mathrm{U}(1)_V \times \mathrm{U}(1)_B$ | **`3`** (`(\pm 1, -5) + (0, -5)`) | **`15`** | No | **YES** |
| **No SSB — Table 3** (§3.1) | $\mathrm{SU}(3)_A \times \mathrm{SU}(3)_{\bar{F}} \times \mathrm{U}(1)_B$ | **`21`** (`4` multiplets) | `0` | No | **YES** (all 6 equations exact) |
| **No SSB — Table 2** (§3.1) | $\mathrm{SU}(3)_A \times \mathrm{SU}(3)_{\bar{F}} \times \mathrm{U}(1)_B$ | **`75`** (`7` multiplets) | `0` | No | **YES** (all 6 equations exact) |
| **SUSY $s$-confining — Table 4** (§3.3) | $\mathrm{SU}(3)_A \times \mathrm{SU}(3)_{\bar{F}} \times \mathrm{U}(1)_B \times \mathrm{U}(1)_R$ | **`39`** (`M, B_1, B_2`) | `0` (moduli) | No | **YES** (all 6 + $R$; mandatory AMSB phase transition at $m_{3/2} \sim \Lambda$, `0 / 1,464` even-$Q_B$ pure-fermion composites) |

See [plate_m160_partings_beta_and_mac.json](plate_m160_partings_beta_and_mac.json) and [plate_m160_ir_phases_and_charged_matter.json](plate_m160_ir_phases_and_charged_matter.json).

---

## 2. Pre-Registration Integrity
- `EXPECTATIONS.md` committed & pushed at `4432c983c` before any code was written and remains unmodified.
- `0 of 19`, zero empirical constants, zero Guardrail 2 booleans/NaNs, both `plate-data/1` JSONs validated `seat_data_problems == []`.
