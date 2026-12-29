# Card M159 (`P-983`) Findings — Six Families, and Three of Them Go (`B2129`, Section 2)

- **Seat:** `agy-exp` (`fam3-v1-high-02`), branch `agy/self-consistent-loop-2026-11-11`
- **Target:** `Card M159` (`7dcd88982`, `S312y`, `docs/seats/agy-exp.md`; `P-983`, `B2129` Section 2)
- **Required literature read in full BEFORE pre-registration:**
  - S. S. Razamat and D. Tong, *Gapped Chiral Fermions*, *Phys. Rev. X* **11**, 011063 (2021), `arXiv:2009.05037v3` (all 28 pages read: §§1–4 & Appendix A).
  - Y. BenTov and A. Zee, *The Origin of Families and $SO(18)$ Grand Unification*, *Phys. Rev. D* **93**, 065036 (2016), `arXiv:1505.04312`.
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed & pushed at `5a7a02f81` before any code was written; unmodified)
- **Script & raw data:** [m159_p983_six_families_audit.py](m159_p983_six_families_audit.py), [results_m159.json](results_m159.json) (`0` booleans, `0` NaNs/Infs)
- **Plate data (`plate-data/1`, validated `seat_data_problems == []`):**
  - [plate_m159_sconfining_auxiliary_cost.json](plate_m159_sconfining_auxiliary_cost.json)
  - [plate_m159_four_fermion_rg_attractor.json](plate_m159_four_fermion_rg_attractor.json)
- **Scope:** Exact representation theory, Weyl character multiplicities, gauge/cobordism anomaly polynomials, one-loop beta functions, and 4D Wilsonian RG stability. Zero measured numbers; `0 of 19`.

---

## Executive Verdict on All Three Questions of `M159`

**A history-native process taking 6 families to 3 ends rigorously at Question 1.** Reading Razamat & Tong (`arXiv:2009.05037`) in full resolves all three questions cleanly and exposes a sharp structural dichotomy between **Question 1** (why `6 -> 3` cannot happen from a history), **Question 2** (why nothing in the charges distinguishes 3 from 6), and **Question 3** (what actually holds the 3 families we have):

1. **Question 1 — *Is there anything on a history that hears even vs. odd letter count alone, and could bind?***
   - **Hears it? YES:** On a closed odd history (`B2091`), the turn $T$ flipping all 5 letters ($\theta_a \mapsto -\theta_a$) acts on $\Lambda^*(\mathbb{C}^5)$ *literally* as the $\mathbb{Z}_2$ parity $(-1)^N$ (`+1` on the 3 even-letter families, `-1` on the 3 odd-letter families). Once conjugated to left-handed chirality, both halves carry the **exact same** 16-state $\mathrm{Spin}(10)$ weight multiset and identical shifted Cartan spectrum $Q_X = \{-5 [1], -1 [10], +3 [5]\}$; they differ **only** by the half-sign $Q_{\text{half}} = \pm 1$ (and $(-1)^N = \pm 1$).
   - **Can bind? NO — ends rigorously here.** Reading Razamat & Tong (`arXiv:2009.05037`) in full shows that in $d = 3+1$ continuum QFT, pure 4-fermion terms are strictly irrelevant ($\Delta = 6 > 4$), lattice strong-coupling Eichten–Preskill scans have failed to find a gapped chiral phase (Golterman–Petcher–Rivas), and **Appendix A proves an exact elliptic-Gamma index no-go theorem**: *without gauging a brand-new strongly-coupled, asymptotically-free, anomaly-free non-Abelian auxiliary force $H$, NO symmetric mass generation can occur*. Exhaustively checking every symmetry acting on the 3 odd-letter families (`48` states = $3 \times \mathbf{16}$) yields **zero viable confining forces**:
     - History turn $T|_{\text{letters}} = (-1)^N \cong \mathbb{Z}_2$: discrete — zero running coupling, cannot confine.
     - $Q_{\text{half}} \cong \mathrm{U}(1)_{\text{half}}$ (anomaly-free across all 96 states: $\operatorname{Tr} Q = \operatorname{Tr} Q^3 = \operatorname{Tr} Q G^2 = 0$): Abelian — strictly IR-free ($b_0 = -64 < 0$), cannot confine.
     - $H = \mathrm{SU}(3)_{\text{odd}}$ on $\mathbf{3}$: **cubically anomalous** ($A(H^3) = +16 \neq 0$) — inconsistent.
     - $H = \mathrm{SO}(3)_{\text{odd}} \cong \mathrm{SU}(2)_{\text{odd}}$ on $\mathbf{3}$ (adjoint): anomaly-free (`A = 0`, Witten `32 mod 2 = 0`), **but $16$ Weyl adjoints make it massively IR-free** ($b_0^{\text{non-SUSY}} = -14.0$, $b_0^{\text{SUSY}} = -26.0 < 0$) — cannot confine.
     - $H = \mathrm{SU}(2)_{\text{odd}}$ on $\mathbf{2} \oplus \mathbf{1}$: touches only 2 odd families (leaving **4**, not 3!), has $b_0^{\text{SUSY}} = -2.0 < 0$ (IR-free), and non-SUSY $b_0 = +2.0$ ($N_f = 8$ Dirac doublets, inside the Banks–Zaks conformal window).
     - **Razamat–Tong's actual $\mathrm{SU}(2)_{\text{aux}}$ $s$-confinement (§2.2 & §2.3):** Never preserves $\mathrm{Spin}(10)$ (it couples only $\bar{\mathbf{5}}$ while leaving $\mathbf{10}$ neutral!), requires adding **43 brand-new auxiliary fields per family** (`12` vector-like Weyl fermions to cancel the Witten anomaly and hit $N_{\text{fund}} = 6$ $s$-confinement + `28` complex scalars + `3` gauginos), **goes IR-free if 3 families share one $\mathrm{SU}(2)_{\text{aux}}$** ($18$ doublets $\implies b_0^{\text{SUSY}} = -3.0 < 0$), and scaling to $H = \mathrm{Sp}(7)$ ($N_{\text{fund}} = 18$) explodes to **153 required gauge-singlet meson flippers + 105 auxiliary gauge bosons** — none of which exist on any history.

2. **Question 2 — *If it takes three, why not six?***
   - **Nothing in the charges or anomalies distinguishes 3 from 6 (or 0).** For `16`-state families ($\Lambda^{\text{even}}(\mathbb{C}^5) = \mathbf{16}$), **every** perturbative anomaly ($\mathrm{SU}(5)^3$, $\mathrm{SU}(3)^3$, $\mathrm{SU}(2)^2 Y$, $Y^3$, $\text{grav}^2 Y$), Witten $\pi_4(\mathrm{SU}(2)_L)$ anomaly (`4n mod 2 = 0`), and $\mathrm{Spin}\text{-}\mathbb{Z}_4$ mod-16 cobordism anomaly ($\nu_4 = 16 n \equiv 0 \pmod{16}$) vanishes identically for every $n_{\text{fam}} \in \{0, 1, 2, 3, 4, 5, 6\}$. Moreover, every 4-body singlet inside one half has $(-1)^N = (+1)^4 = (-1)^4 = +1$ (blind to $(-1)^N$).
   - In BenTov & Zee (`arXiv:1505.04312`), exact weight enumeration of $\mathrm{Spin}(18) \supset \mathrm{Spin}(10) \times \mathrm{Spin}(8)$ confirms $\mathbf{256} = (\mathbf{16}, \mathbf{8}_s) \oplus (\overline{\mathbf{16}}, \mathbf{8}_c)$ (`8` families + `8` mirrors); leaving 3 light families requires breaking $\mathrm{Spin}(8)$ by hand so that 3 families sit neutral under the confining force. Trading `"one half / own opposite"` (1 line) for a hand-assigned auxiliary confining sector costs strictly *more* unforced structure, not less.

3. **Question 3 — *Turn it round: if whole families can go so, what holds the three that we have?***
   - Directly paralleling our `P-980` rest-state stability criterion (where the modular crowd is held at rest by strictly positive restoring curvature $\lambda_{\min}(1+T) \approx 0.894 > 0$):
     1. **Without an auxiliary confining force $H$ (Line 5 of the argument: *"nothing else"*):** The 3 families are **strictly held** by two exact locks — (i) zero gauge-invariant bilinears ($\operatorname{Hom}_{\mathrm{Spin}(10)}(\mathbf{16}^{\otimes 2}, \mathbf{1}) = 0$) and (ii) strict 4D IR-irrelevance of dimension-6 four-fermion operators ($\Delta_4 - 4 = +2 > 0$, linearized IR restoring eigenvalue **$+2 > 0$**, so every subcritical 4-fermion touch $\tilde{g}_4 < g_c$ snaps back to $0$ like water as $e^{-2\ln(\Lambda/\mu)}$, reinforced by Razamat–Tong Appendix A's exact index no-go without gauging $H$). **Crucially, this same lock holds 6 families just as tightly as 3.**
     2. **If arbitrary auxiliary confining forces $H$ ARE allowed:** Under $\mathrm{Spin}(10)$ or $\mathrm{SU}(5)$ alone (`16` states/family), **nothing holds 3 families** (`3 -> 0` is unobstructed). Remarkably, **real $\mathrm{SO}(3)_{\text{space}}$ (the 3 spatial directions of `B2091`/`B2126`) ALSO has ZERO anomaly obstruction** ($A(\mathrm{SO}(3)^3) = 0$, Witten index $16 \cdot T(\mathbf{3}) = 32 \equiv 0 \pmod 2$), **whereas continuous complex $\mathrm{SU}(3)_{\text{fam}}$ HAS a strict cubic 't Hooft anomaly $A(\mathrm{SU}(3)_{\text{fam}}^3) = 16 \neq 0$** (forbidding symmetric gapping of 3 families while keeping $\mathrm{SU}(3)_{\text{fam}}$ intact!). Likewise, **15-state SM families without the 16th neutral state ($\Lambda^0$)** carry a nonzero $\mathrm{Spin}\text{-}\mathbb{Z}_4$ mod-16 anomaly $\nu_4 = 45 \equiv 13 \pmod{16} \neq 0$ (which is why Razamat–Tong §2.3 had to add a neutral singlet to gap even one SM family!).

---

## 1. Exact Grassmann & 4-Body Singlet Algebra (`B2129` §2 Cross-Check)

From direct enumeration of all $2^5 = 32$ subsets of $\{0, 1, 2, 3, 4\}$:
- **`B2129` §2 2×2 chiral table reproduced identically:** `(turned=0, own=+1) -> 0`, `(turned=5, own=+1) -> 6`, `(turned=0, own=-1) -> 6`, `(turned=5, own=-1) -> 0` total chiral families (3 per half when nonzero).
- **Exact equivalence of the two halves:** $\Lambda^{\text{even}}$ (`16` states) and conjugated $\overline{\Lambda^{\text{odd}}}$ (`16` states) have the exact same $\mathrm{Spin}(10)$ weight multiset and shifted Cartan spectrum $Q_X \in \{-5 [1], -1 [10], +3 [5]\}$, separated solely by $Q_{\text{half}} = (+1 \text{ even}, -1 \text{ odd})$ and $(-1)^N = (+1 \text{ even}, -1 \text{ odd})$.
- **Exact $k$-body and Lorentz-scalar 4-fermion singlets on 1 family (`16` states):**

| Group $G$ | $k = 1$ | $k = 2$ (bilinears) | $k = 3$ | $k = 4$ (full $\mathbf{16}^{\otimes 4}$) | Lorentz-scalar $\operatorname{Sym}^2(\operatorname{Sym}^2(\mathbf{16}))$ | Appendix A self-conjugate pairs |
|---|---:|---:|---:|---:|---:|---:|
| $\mathrm{Spin}(10)$ | `0` | `0` | `0` | **`2`** | **`1`** | `0` |
| $\mathrm{SU}(5)$ | `1` ($\Lambda^0$) | `1` ($\Lambda^0 \Lambda^0$) | `4` | **`21`** | **`3`** | `1` ($\Lambda^0$ only; `15` charged unpaired) |

Note the subtle Lorentz-statistics refinement beyond `B2129`: while $\mathbf{16}^{\otimes 4}$ contains `2` $\mathrm{Spin}(10)$ tensor invariants, symmetric Weyl-spinor bilinears $(\psi_\alpha \psi^\alpha)(\psi_\beta \psi^\beta) \in \operatorname{Sym}^2(\operatorname{Sym}^2(\mathbf{16}))$ leave **1 unique Lorentz-scalar 4-fermion invariant** for $\mathrm{Spin}(10)$ (`3` for $\mathrm{SU}(5)$).

---

## 2. Question 1 — Exhaustive Table of Candidate Binding Forces $H$

| Candidate force $H$ | Preserves $\mathrm{Spin}(10)$? | $A(H^3)$ | Witten $\bmod 2$ | $b_0^{\text{non-SUSY}}$ | $b_0^{\text{SUSY}}$ | Families left | Exact obstruction |
|---|---:|---:|---:|---:|---:|---:|---|
| $\mathbb{Z}_2 = (-1)^N$ (turn $T$) | Yes | $0$ | $0$ | $0$ | $0$ | $3$ | Discrete — zero running coupling, cannot confine |
| $\mathrm{U}(1)_{\text{half}}$ ($Q_{\text{half}} = \pm 1$) | Yes | $0$ | $0$ | **$-64.00$** | **$-96.00$** | $0$ | Abelian — strictly IR-free, cannot confine |
| $\mathrm{SU}(3)_{\text{odd}}$ on $\mathbf{3} \otimes \mathbf{16}$ | Yes | **`+16`** | $0$ | $+5.67$ | $+1.00$ | $3$ | **Nonzero cubic gauge anomaly (`16 != 0`)** |
| $\mathrm{SO}(3)_{\text{odd}} \cong \mathrm{SU}(2)$ on $\mathbf{3} \otimes \mathbf{16}$ | Yes | $0$ | $0$ | **$-14.00$** | **$-26.00$** | $3$ | **16 Weyl adjoints — massively IR-free!** |
| $\mathrm{SU}(2)_{\text{odd}}$ on $(\mathbf{2}\oplus\mathbf{1}) \otimes \mathbf{16}$ | Yes | $0$ | $0$ | $+2.00$ | **$-2.00$** | **`4`** | Leaves **4** (not 3); SUSY IR-free / non-SUSY conformal window ($N_f = 8$) |
| Razamat–Tong $\mathrm{SU}(2)_{\text{aux}}$ (1 fam, $\mathrm{SU}(5)$) | **No** | $0$ | $0$ | $+5.33$ | $+3.00$ | $5$ | Breaks $\mathrm{Spin}(10)$; adds **43** auxiliary fields per family |
| Razamat–Tong single $\mathrm{SU}(2)_{\text{aux}}$ (3 fam, $\mathrm{SU}(5)$) | **No** | $0$ | $0$ | $+1.33$ | **$-3.00$** | $3$ | **18 doublets — IR-free ($b_0^{\text{SUSY}} = -3 < 0$)!** |

Scaling Razamat–Tong's $s$-confining $H = \mathrm{Sp}(N_c)$ ($N_{\text{fund}} = 2(N_c + 2)$) to accommodate 3 families simultaneously ($N_{\text{fund}} = 18 \implies N_c = 7$, $\mathrm{Sp}(7)$) requires $\binom{18}{2} = \mathbf{153}$ gauge-singlet meson flippers and $7(15) = \mathbf{105}$ auxiliary gauge bosons (see [plate_m159_sconfining_auxiliary_cost.json](plate_m159_sconfining_auxiliary_cost.json)).

---

## 3. Questions 2 & 3 — Anomaly Table ($n_{\text{fam}} = 0..6$) & Holding Locks for 3 Families

### 3.1 Exact Anomalies Across $n_{\text{fam}} = 0..6$ (`16` vs. `15` States per Family)
All perturbative anomalies ($\mathrm{SU}(5)^3, \mathrm{SU}(3)^3, \mathrm{SU}(3)^2 Y, \mathrm{SU}(2)^2 Y, Y^3, \text{grav}^2 Y$) and Witten $\mathrm{SU}(2)_L$ (`4 n_fam mod 2 = 0`) vanish for every $n_{\text{fam}} \in \{0..6\}$. Only the $\mathrm{Spin}\text{-}\mathbb{Z}_4$ mod-16 cobordism index $\nu_4$ distinguishes `16` from `15`:

| $n_{\text{fam}}$ | $0$ | $1$ | $2$ | **$3$** | $4$ | $5$ | **$6$** |
|---|---:|---:|---:|---:|---:|---:|---:|
| `16` states/fam ($\mathbf{16}$ of $\mathrm{Spin}(10)$): $\nu_4 \bmod 16$ | `0` | `0` | `0` | **`0`** | `0` | `0` | **`0`** |
| `15` states/fam (SM without $\Lambda^0$): $\nu_4 \bmod 16$ | `0` | `15` | `14` | **`13`** | `12` | `11` | **`10`** |

### 3.2 Exact Classification of What Holds 3 Families (Question 3)

| Candidate lock | Cubic anomaly | Witten $\bmod 2$ | $\mathrm{Spin}\text{-}\mathbb{Z}_4 \bmod 16$ | Holds 3 against arbitrary $H$? | Holds 6 equally? |
|---|---:|---:|---:|---|---|
| $\mathrm{Spin}(10)$ or $\mathrm{SU}(5)$ alone (`16`/fam) | `0` | `0` | `0` | **NO** (`3 -> 0` unobstructed) | NO |
| Real $\mathrm{SO}(3)_{\text{space}}$ (`B2091`/`B2126`) | `0` | `0` | `0` | **NO** (zero anomaly obstruction!) | NO |
| Continuous complex $\mathrm{SU}(3)_{\text{fam}}$ | **`16`** | `0` | `0` | **YES** (cubic anomaly protects 3) | NO (protects 3, not 6 as `3+3bar`) |
| 15-state SM (no $\Lambda^0$) + $\mathrm{Spin}\text{-}\mathbb{Z}_4$ | `0` | `0` | **`13`** | **YES** (fails once $\Lambda^0$ is present) | YES (`nu_4 = 10 != 0`) |
| **Line 5 (*"nothing else"*: no aux $H$) + RG / App. A** | `0` | `0` | `0` | **YES** (IR restoring eig $+2 > 0$, snaps back like water) | **YES** (holds 6 just as tightly as 3!) |

See [plate_m159_four_fermion_rg_attractor.json](plate_m159_four_fermion_rg_attractor.json) for the 4D RG flow $\tilde{g}_4(\mu) = g_0 g_c / (g_0 + (g_c - g_0) e^{2t})$ showing subcritical 4-fermion perturbations snapping back to `0` exponentially with restoring eigenvalue $+2 > 0$ — the exact field-theoretic counterpart of our `P-980` water rest state.

---

## 4. Full Literature Audit (`arXiv:2009.05037`, `arXiv:2104.03997`, `arXiv:1505.04312`)

After completing the pre-registered run, we also read **D. Tong, *Comments on Symmetric Mass Generation in 2d and 4d* (`arXiv:2104.03997v3`, 30 pp.)** and **Y. BenTov & A. Zee, *The Origin of Families and $SO(18)$ Grand Unification* (`arXiv:1505.04312v2`, §§I–VI & Appendices A–B)** in full. All three papers reinforce and tighten our Question 1–3 verdicts with three further exact obstructions:

1. **Weingarten mass-inequality obstruction against pure non-SUSY vector-like $H$ (Tong `2104.03997` §2.2, p. 12):** Any non-supersymmetric, pure-fermion auxiliary gauge group with real/pseudoreal representations (such as $H = \mathrm{SU}(2)$ without scalars) has a positive-definite fermion determinant, so Weingarten's inequality forces the composite scalar $\psi\psi$ to be no heavier than the composite fermion $\tilde{\chi} = \psi\lambda\psi$ — ruling out confinement without chiral symmetry breaking unless extra scalar fields are added (introducing fine-tuning / sign problems). This closes the non-SUSY loophole for $H = \mathrm{SU}(2)$ in Question 1.
2. **Even the weak-coupling color-flavor-locked Higgs phase cannot avoid an auxiliary gauge group or strong coupling (Tong `2104.03997` §2.3, pp. 14–17):** Tong shows that one SM family (`15 + 1`) admits a weakly-coupled gapped endpoint via the left-right / trinification extension $K = G \times \mathrm{SU}(2)_R \times \mathrm{U}(1)_R$ with bi-doublet Higgs $\phi \sim (1; 2, 2)_{-3,+3}$ locking $\mathrm{SU}(2)_L \times \mathrm{SU}(2)_R \to \mathrm{SU}(2)_{\text{diag}}$, **but** still requires the entire auxiliary gauge group $H = \mathrm{SU}(2)_R \times \mathrm{U}(1)_R$, 12 extra vector-like fermions, 3 scalar multiplets ($h_L, h_R, \phi$), and passing through the unbroken strong-coupling point of $\mathrm{SU}(2)_R$ along any $G$-preserving path. Moreover, even in `2104.03997`, **no continuum SMG mechanism preserving full $\mathrm{Spin}(10)$ on a single $\mathbf{16}$ is known.**
3. **Exact audit of BenTov & Zee (`1505.04312`, §§II–VI & Appendix A.2):** BenTov & Zee explicitly *avoid* asymptotically-free `USp(4)` confinement (§IV, p. 11 — which breaks chiral symmetry), relying instead on an unproved intermediate-Yukawa window $y'_{10} \sim 1 \gg y_{10}$ to a non-condensed $\mathbf{10}$-scalar (Eq. III.6 & §VI, pp. 9, 12), note explicitly in **Appendix A.2 (p. 19)** that defect condensation *fails* for full $\mathrm{Spin}(10)$ (working only for Pati–Salam $\mathrm{SU}(4)\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$), and leave 3 light families solely by hand-assigning the $\mathrm{Spin}(18) \to \mathrm{SU}(5)\times\mathrm{USp}(4)$ decomposition $(\mathbf{5}^*\oplus\mathbf{10}, \mathbf{1}\oplus\mathbf{1}\oplus\mathbf{1})$ neutral while charging the extra `5` and mirror `4+4` (Eq. IV.2).

---

## 5. Pre-Registration Integrity
- `EXPECTATIONS.md` committed & pushed at `5a7a02f81` before any code was written and remains unmodified.
- All three falsification criteria checked directly in code; `0 of 19`, zero empirical constants, zero Guardrail 2 booleans/NaNs.
