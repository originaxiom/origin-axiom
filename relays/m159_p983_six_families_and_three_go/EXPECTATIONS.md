# Card M159 (`P-983`) — Pre-Registered Expectations: Six Families, and Three of Them Go (`B2129`, Section 2)

- **Seat:** `agy-exp` (`fam3-v1-high-02`), branch `agy/self-consistent-loop-2026-11-11`
- **Target card:** `M159` (`7dcd88982`, `S312y`, `docs/seats/agy-exp.md`; `P-983`, `B2129` section 2)
- **Required literature read in full BEFORE pre-registration:**
  - S. S. Razamat and D. Tong, *Gapped Chiral Fermions*, *Phys. Rev. X* **11**, 011063 (2021), `arXiv:2009.05037v3` (all 28 pages read: §§1–4 and Appendix A).
  - Y. BenTov and A. Zee, *The Origin of Families and $SO(18)$ Grand Unification*, *Phys. Rev. D* **93**, 065036 (2016), `arXiv:1505.04312`.
  - `origin/main` references: `B2129` (`FINDINGS.md` & `verification/each_line.py`) and `B2091` (`FINDINGS.md`).
- **Scope & Guardrails:** Exact representation theory, anomaly polynomials, discrete cobordism indices, one-loop gauge beta functions, and Wilsonian RG stability on $\Lambda^*(\mathbb{C}^5) \otimes \mathbb{C}^3$. Zero measured numbers; `0 of 19`.
- **Timestamp:** Pre-registered, committed, and pushed BEFORE writing or running any Phase 2 code.

---

## 1. What Razamat & Tong (`arXiv:2009.05037`) Actually Establish (and Require)

Reading the full 28 pages of `arXiv:2009.05037` establishes four strict continuum-$d=3+1$ requirements that govern `P-983`:
1. **No pure 4-fermion gapping in 4D continuum (Introduction & Appendix A):** Four-fermion operators are strictly irrelevant in 4D ($\Delta = 6 > 4$), and lattice strong-coupling Eichten–Preskill proposals have failed to produce a gapped chiral phase in finite parameter scans (Golterman–Petcher–Rivas). Moreover, Appendix A proves via the elliptic-Gamma supersymmetric index that **without gauging a new non-Abelian force $H$, NO chiral collection of fields can be symmetrically gapped** (the index can equal $1$ only by bilinear pairs $R_i + R_j = 2, Q_i + Q_j = 0$).
2. **Mandatory auxiliary confining gauge sector $H$ (§2, Rules of the Game):** Continuum symmetric mass generation in $d = 3+1$ requires introducing (i) a brand-new asymptotically-free, non-Abelian gauge group $H$ commuting with $G$ and free of mixed 't Hooft anomalies with $G$, (ii) extra vector-like auxiliary fermions (cancelling any Witten anomaly of $H$ and bringing $H$ into an $s$-confining window such as $\mathrm{Sp}(1) = \mathrm{SU}(2)$ with $6$ doublets), and (iii) scalar superpartners + gaugino (surviving only small soft breaking $\tilde{\mu} \ll m \sim \Lambda_H$ so composite scalar mesons do not become tachyonic and break $G$, §2.2 Eq. (2.5)).
3. **$\mathrm{SU}(5)$ / SM only — NOT $\mathrm{Spin}(10)$ (§2.2 $N=5$ & §2.3):** Razamat & Tong gap one chiral family of $\mathrm{SU}(5)$ ($\mathbf{10} \oplus \bar{\mathbf{5}}$) or $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)_Y/\mathbb{Z}_6$ (`15` + sterile singlet) by charging **only** $\bar{\mathbf{5}}$ (plus vector-like pairs) under $H = \mathrm{SU}(2)_{\text{aux}}$ while leaving $\mathbf{10}$ an $H$-singlet. This explicitly breaks $\mathrm{Spin}(10) \to \mathrm{SU}(5)$, and adds `12` extra Weyl fermions + scalars + gaugino per family.
4. **$\mathrm{Spin}\text{-}\mathbb{Z}_4$ mod-16 cobordism index (§3):** Under $U^2 = (-1)^F$, $\nu_4 = n_+ - n_- \bmod 16$ vanishes for `16` states (`1` full $\mathbf{16}$), whereas `15` SM states without a 16th neutral singlet have $\nu_4 = 15 \equiv -1 \pmod{16} \neq 0$ (which is why §2.3 must include a neutral singlet).

---

## 2. Pre-Registered Predictions for All Three Questions of `M159`

### Question 1 — *What tells the two halves apart is whether the number of letters is even or odd. Is there anything on a history that hears just that, and could bind?*
- **Prediction 1A (Exact algebra of the 6 families on $\Lambda^*(\mathbb{C}^5) \otimes \mathbb{C}^3$):**
  - Reproducing `B2129` §2 independently from the 32 subsets of $\{0, 1, 2, 3, 4\}$: with `turned = 5, own = +1` (or `turned = 0, own = -1`), both $\Lambda^{\text{even}}$ (`16` states, $N \in \{0, 2, 4\}$) and conjugated $\overline{\Lambda^{\text{odd}}}$ (`16` states, $-N \in \{-5, -3, -1\}$) yield the **identical** left-handed $\mathrm{Spin}(10)$ representation $\mathbf{16}$ and identical shifted Cartan spectrum $Q_X = 2 N_{\text{signed}} - 5 \cdot \operatorname{sgn} \in \{-5 [1], -1 [10], +3 [5]\}$ (Wait: we will verify the exact sign formula cleanly in code), giving $3 + 3 = 6$ chiral families.
  - The unique operator telling the two halves apart is the $\mathbb{Z}_2$ letter-count parity $(-1)^N$ (equivalently the difference generator $Q_{\text{half}} = +1$ on the 3 even families, $-1$ on the 3 odd families).
  - Every 4-body singlet inside one half has $(-1)^N = (+1)^4 = (-1)^4 = +1$ (blind to $(-1)^N$!).
- **Prediction 1B (Yes, the turn $T$ hears $(-1)^N$; NO, nothing on a history can bind on it — ends at Question 1!):**
  - On a closed odd history (`B2091`), the turn $T$ acting on all 5 letters *literally* acts as $(-1)^N$ — so the history **does** hear even vs. odd letter count.
  - **However, NOTHING on a history (and NO simple gauge group acting cleanly on the 3 odd families alone while preserving $\mathrm{Spin}(10)$) can confine and bind them:**
    1. $T|_{\text{letters}} = (-1)^N \cong \mathbb{Z}_2$: discrete — zero running coupling, cannot confine.
    2. $Q_{\text{half}} \cong \mathrm{U}(1)_{\text{half}}$ (anomaly-free between even and odd halves, $\operatorname{Tr}(Q_{\text{half}}) = \operatorname{Tr}(Q_{\text{half}}^3) = \operatorname{Tr}(Q_{\text{half}} G^2) = 0$): Abelian — strictly IR-free ($b_0 = -64 < 0$), cannot confine.
    3. $H = \mathrm{SU}(3)_{\text{odd}}$ on the 3 odd families ($\mathbf{3}$): **cubically anomalous** ($A(H^3) = 16 \neq 0$) — inconsistent.
    4. $H = \mathrm{SO}(3)_{\text{odd}} \sim \mathrm{SU}(2)_{\text{odd}}$ on the 3 odd families (real triplet $\mathbf{3}$, adjoint): $16$ Weyl adjoints $\implies$ $b_0^{\text{non-SUSY}} = -14 < 0$ and $b_0^{\text{SUSY}} = -26 < 0$ — **massively IR-free**, cannot confine.
    5. $H = \mathrm{SU}(2)_{\text{odd}}$ on $\mathbf{2} \oplus \mathbf{1}$: only touches 2 odd families (leaving **4**, not 3!), has $b_0^{\text{SUSY}} = -2 < 0$ (IR-free), and non-SUSY $N_f = 8$ Dirac flavors of $\mathrm{SU}(2)$ lies in the Banks–Zaks conformal window rather than confining.
    6. Razamat–Tong's $\mathrm{SU}(2)_{\text{aux}}$ $s$-confinement on 3 families at once ($18$ doublets): $b_0^{\text{SUSY}} = 6 - 9 = -3 < 0$ (**IR-free**), and scaling to $H = \mathrm{Sp}(7)$ requires $> 150$ new auxiliary fields not present on any history!
  - **Termination verdict for Question 1:** A history-native process taking `6 -> 3` **ends rigorously at Question 1**.

### Question 2 — *If it takes three, why not six?*
- **Prediction 2:**
  - Across $n_{\text{fam}} = 0, 1, 2, 3, 4, 5, 6$, for `16`-state families ($\Lambda^{\text{even}}$ / $\mathbf{16}$), **every** perturbative anomaly, Witten $\pi_4$ anomaly, and $\mathrm{Spin}\text{-}\mathbb{Z}_4$ mod-16 anomaly ($\nu_4 = 16 n_{\text{fam}} \equiv 0 \pmod{16}$) vanishes identically for every $n_{\text{fam}}$. Thus no gauge or gravitational anomaly stops $6 \to 3 \to 0$.
  - Leaving 3 behind (as in BenTov & Zee `arXiv:1505.04312`, where $\mathrm{Spin}(18) \supset \mathrm{Spin}(10)\times\mathrm{Spin}(8)$ splits $\mathbf{256} = (\mathbf{16}, \mathbf{8}_s) \oplus (\overline{\mathbf{16}}, \mathbf{8}_c)$ and `SO(8)` is broken by hand) works **only** by explicitly assigning the binding force $H$ to one half and declaring the other 3 families neutral — strictly more unforced input than simply choosing one half (`own opposite`).

### Question 3 — *Turn it round: if whole families can go so, what holds the three that we have?*
- **Prediction 3 (Exact Parallel to Our `P-980` Rest-State Stability Criterion):**
  - **What holds 3 families WITHOUT an auxiliary confining force $H$ (the "water at rest" mechanism):** Two exact locks — (i) zero $G$-invariant bilinears ($\operatorname{Hom}_G(\mathbf{16}^{\otimes 2}, \mathbf{1}) = 0$) and (ii) strict 4D IR-irrelevance of 4-fermion operators ($\Delta_4 - 4 = +2 > 0$, so weak 4-fermion touches snap back to $0$ exponentially in $\log(\Lambda/\mu)$, just like our `P-980` positive restoring curvature $\lambda_{\min}(1+T) \approx 0.894 > 0$, combined with Razamat–Tong Appendix A's exact index no-go without gauging $H$). In the repo's argument, this is literally **Line 5 ("nothing else")**.
  - **What holds 3 families EVEN IF arbitrary auxiliary confining forces $H$ ARE allowed (Exact Anomaly Obstruction Table):**
    - $G = \mathrm{Spin}(10)$ or $\mathrm{SU}(5)$ alone (`16`/family): **DOES NOT HOLD** (zero anomaly for every $n_{\text{fam}}$).
    - **Continuous $\mathrm{SU}(3)_{\text{fam}}$:** **HOLDS STRICTLY** (cubic 't Hooft anomaly $A(\mathrm{SU}(3)_{\text{fam}}^3) = 16 \neq 0$ forbids symmetric gapping of 3 families!).
    - **Real $\mathrm{SO}(3)_{\text{space}}$ (the 3 spatial directions of `B2091` / `B2126`):** **DOES NOT HOLD BY ANOMALY!** ($A(\mathrm{SO}(3)^3) = 0$, Witten index $16 \cdot T(\mathbf{3}) = 32 \equiv 0 \pmod 2$, $\Omega_5^{\mathrm{Spin}}(B\mathrm{SO}(3)) = 0$!).
    - **15-state SM without the 16th neutral state + $\mathrm{Spin}\text{-}\mathbb{Z}_4$:** **HOLDS** ($\nu_4 = 45 \equiv 13 \pmod{16} \neq 0$), but fails immediately when $\Lambda^0$ (the 16th state) is present!

---

## 3. What Would End / Falsify Our Predictions

1. If any compact simple Lie group $H$ acting faithfully on 3 chiral families of $\mathbf{16}$ (leaving the other 3 neutral and preserving $\mathrm{Spin}(10)$ or $\mathrm{SU}(5)$ without adding extra vector-like matter) is simultaneously anomaly-free (`A(H^3) = 0`, Witten `0 mod 2`), asymptotically free ($b_0 > 0$), AND confining (outside the Banks–Zaks conformal window), then our Question 1 negative theorem is **refuted**!
2. If any gauge/gravitational/cobordism anomaly of $\mathrm{Spin}(10) \times \mathrm{SO}(3)_{\text{space}}$ turns out to be nonzero for 3 families of $\mathbf{16}$, our Question 3 contrast between $\mathrm{SU}(3)_{\text{fam}}$ and $\mathrm{SO}(3)_{\text{space}}$ is **refuted**!
3. If our independent Weyl-character calculation of 4-body singlets or our elliptic-Gamma index check disagrees with `B2129` `each_line.py` or Razamat–Tong Appendix A, we report and fix the discrepancy immediately.
