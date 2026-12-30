# Hostile Audit (`Card M212`): The SM Seat's "Half a Never" (*On 8*, Row `2661`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `470544ef7` (`Card M212`, `row 2664`), auditing `origin/sm/banking:relays/sm_M179_P992/REPORT.md` (*On 8*, `row 2661`)  
**Method Label (Protocol §12):** Recomputed on another family of model, with expectations committed first (`EXPECT_M212.md` committed cold at `cf3d9a5f3` prior to fetching `470544ef7` and opening the SM report); explicit matrix verification (`Cl(1,6)`, $\mathfrak{su}(5)$, 7D field-strength jets, Haar $\mathrm{SU}(3)^3$ basis scrambling `< 1e-12`) + SnapPy orientation-reversing symmetry checks.  
**Independent Script & Output:** [`m212_parity_cs_and_loops_audit.py`](./m212_parity_cs_and_loops_audit.py), [`m212_audit_run.txt`](./m212_audit_run.txt) (exit `0`).  
**Scope Policy:** **The law alone.** Strictly **`0 of 19`** — zero reference to any measured outcome. **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Result

**The SM seat's claim — *"An odd closing was put in for the hand alone. It takes the strong force's own arrow away as well"* — holds ONLY for the smooth 7D bulk away from $x_1, x_2$ and BEFORE mass-giving couplings, and BREAKS cleanly on the theory as a whole.**

Specifically, across the four fronts asked by `M212`:

| Front | What Is Tested | Result on the SM Seat's Claim | Key Computed Evidence (`m212_audit_run.txt`) |
|---|---|---|---|
| **Front 1** | What the turn $T$ does to the five letters, and how it takes the force | **Bulk $\operatorname{Tr}(F\wedge F)$ SURVIVES; Yukawa phases UNPROTECTED** | Every $\mathrm{Aut}(\mathfrak{su}(5))$ preserves $\operatorname{Tr}(XY)$ (`0.00e+00`); keeping $\mathrm{SU}(5)$ intact (`24/24` zero modes) **forces** trivial action on $\mathfrak{su}(5)$ (`Case 1A`: $U_T = -I_5$ on $\mathbb{C}^5$, whereas outer $C$ kills `14/24` and breaks $\mathrm{SU}(5) \to \mathrm{SO}(5)$). Hence $R^{-1}T = P_4$ is **unitary $P_4$, NOT $CP_4$** — leaving complex holomorphic Yukawa phases $c = e^{i\phi}$ 100% invariant (`|L_Y(P_4)-L_Y| = 0.00e+00`)! |
| **Front 2** | A term with one more derivative living in 7D only | **SURVIVES in $\mathrm{SU}(5)$-preserving Case 1A (with sharp Caveats)** | $\mathrm{CS}_7(A)$ (`dim 7`, 3 derivatives) and $\mathrm{CS}_3(A)\wedge\operatorname{Tr}(F^2)$ are strictly **$T$-ODD (`-1.0000000000`)** in both Case 1A & 1B (and continuous in $A$, forcing $k=0$ classically). $\mathcal{O}_7$ (`3F+1D`) vanishes by Bianchi (`2.36e-12`). $\mathcal{O}_9^{(-)}$ (`4F+1D`, $C$-odd) IS **$T$-EVEN (`+1.0000000000`)** in Case 1B, but vanishes on Case 1B's surviving $\mathrm{SO}(5)$ (`7.28e-12`). 7D parity anomaly $\int_{S^4\times S^4}\mathrm{ch}_4 = 1$ (odd) $\times 3$ (Line 10) $= 3$ (odd) is cancelled ONLY by Line 9 ($\dim\Sigma_3 = 2 \implies 6$, even!). All 6 closed odd histories are amphicheiral in SnapPy (`2 CS(M_w) in Z`). |
| **Front 3** | What a loop round the history makes of a law without an arrow once chiral matter is left | **Pure massless KK: SURVIVES (vacuous); Massive chiral matter with $J_{\text{CKM}}\neq 0$: BREAKS** | On pure massless chiral KK modes, $\{T, D_3\} = 0$ forces $\eta(D_3) = 0$ (`-1.39e-16`), positive real KK masses, and $t$-independent supertrace $\operatorname{Tr}(T e^{-t D_3^2}) = 3$ (`0.00e+00`). **HOWEVER:** $\{P_4, S_T\} = \{U(P_4 T), \gamma_5\} = 0$ (`0.00e+00`), so the $T$-chirality projection maximally breaks $P_4$; and once mass-giving couplings break $CP$ to yield $J_{\text{CKM}} \neq 0$, **1-loop geodesic-wrapping vertex/threshold corrections** generically shift $\arg\det(Y_u Y_d)$ at $O(X)$ (`+0.070452 rad` at $X=0.05$; Haar $\mathrm{SU}(3)^3$ invariant to `1.8e-15`), unlike pure Hermitian WFR (`1.39e-17`). |
| **Front 4** | What may stand at $x_1, x_2$, and whether ANY line of `THE_ARGUMENT.md` keeps it away | **UNCONDITIONAL BREAK — ZERO lines forbid it!** | At $x_1, x_2$, the 4D worldvolume breaks $\mathrm{SO}^+(1,6) \to \mathrm{SO}^+(1,3) \times \mathrm{SO}(3)$ ($\exp(\frac{\pi}{2} J_{14})$ moves $(x^1=1, y=0)$ to $\|y'\| = 1.0 \neq 0$). The **marginal, dimension-4** operator $\sum_{p=1}^2 \theta_p \delta^{(3)}(y-x_p)\operatorname{Tr}(F_{\mu\nu}\tilde{F}^{\mu\nu})$ is **100% $\mathrm{SO}^+(1,3)$-invariant (`1.28e-15`), $\mathrm{SU}(5)$-invariant (`4.70e-16`), $S_5$/Line-12-invariant (`1.20e-16`), and $T$-EVEN (`+1.000000000000`) in BOTH Case 1A and 1B**, while being $P_4$-ODD (`-1.000000000000`). **0 of 14 lines** in `THE_ARGUMENT.md` forbid it, and Weak Place 11 actively requires it. |

**The Bottom Line Against the Headline Claim:**  
Line 8 (*odd closing*) does **not** give *"half a never for nothing"*. Line 8 itself creates the two isolated fixed points $x_1, x_2$ (*"Closing brings in two places"*, `THE_ARGUMENT.md` line 38). It removes the bare arrow from the 7D bulk with one hand while **simultaneously opening two 4D fixed points where the exact same marginal, dimension-4, gauge-invariant, $T$-even, Line-12-compliant arrow $(\theta_1 + \theta_2)\operatorname{Tr}(F_{\mu\nu}\tilde{F}^{\mu\nu})$ is completely allowed** with the other hand. Excluding it requires adding a brand-new line imposing 4D mirror/CP symmetry at $x_1, x_2$ by hand — the exact same input as excluding the arrow directly in four dimensions.

---

## Front 1: What the Turn $T$ Does to the Five Letters — and How It Takes the Force

### 1.1 The 7D Rotation Identity $R = P_4 T \in \mathrm{SO}^+(1,6)$
In coordinates $(x^0, x^1, x^2, x^3;\; y^1, y^2, y^3)$ with metric $\eta = \mathrm{diag}(+1,-1,-1,-1,-1,-1,-1)$:
- The spatial turn $T = \mathrm{diag}(+1,+1,+1,+1,-1,-1,-1)$ has $\det(T) = -1$ (three mirrors).
- 4D spatial parity $P_4 = \mathrm{diag}(+1,-1,-1,-1,+1,+1,+1)$ has $\det(P_4) = -1$ (three mirrors).
- Their product $R = P_4 T = \mathrm{diag}(+1,-1,-1,-1,-1,-1,-1)$ has $\det(R) = +1$ and is explicitly realized inside the connected group $\mathrm{SO}^+(1,6)$ as three commuting $\pi$-rotations mixing 4D and 3D planes:
  $$R = \exp(\pi J_{14})\exp(\pi J_{25})\exp(\pi J_{36}), \qquad \|R - R_{\exp}\|_{\max} = 2.22 \times 10^{-16}.$$
Therefore, any bulk action invariant under both $\mathrm{SO}^+(1,6)$ and the orbifold identification $T$ is invariant under $R^{-1} T = P_4$ on coordinates composed with whatever internal action $\alpha_T$ the turn $T$ exerts on $\mathrm{SU}(5)$ and matter.

### 1.2 Exhaustive Classification of How $T$ Can Take the Five Letters and the Force
By Line 12 (*"At the special points nothing tells one letter from another"*), and `THE_ARGUMENT.md` line 58 (*"it takes all over or none, by line 12"*), every valid involutive action ($\alpha_T^2 = \mathrm{id}$) on $\mathbb{C}^5$ and $\mathfrak{su}(5)$ falls into one of three cases (verified explicitly on all 24 orthonormal Hermitian generators $T^A$ of $\mathfrak{su}(5)$ in `[1.3]`–`[1.4]`):

1. **Case 1A — Linear sign-flip on all five letters ($\theta_a \mapsto \pm \theta_a$, i.e. $U_T = \pm I_5 \in \mathrm{U}(5)$, `THE_ARGUMENT.md` line 58):**
   - Conjugation on $\mathfrak{su}(5)$ is **trivial**: $U_T T^A U_T^\dagger = +T^A$ for all $A = 1,\dots,24$.
   - **4D gauge zero-mode survival ($T(A_\mu) = +A_\mu$):** **`24 / 24`** — the full $\mathrm{SU}(5)$ gauge algebra survives intact.
   - **Action on $\operatorname{Tr}(F_{\mu\nu}\tilde{F}^{\mu\nu})$:** algebra sign $+1$, spatial $\det(T) = -1 \implies$ total **$T$-ODD (`-1`)**.
   - **Induced 4D bulk symmetry:** $R^{-1} T = P_4$ (**unitary 4D spatial parity, NO charge conjugation $C$**).

2. **Case 1B — Outer charge conjugation $C$ ($\theta_a \leftrightarrow \theta_a^\dagger$, i.e. $A_M \mapsto -T^* A_M^T$ on $\mathfrak{su}(5)$):**
   - **4D gauge zero-mode survival ($A_\mu = -A_\mu^T$):** ONLY **`10 / 24`** antisymmetric generators survive; **`14 / 24`** symmetric generators are projected out — **breaking $\mathrm{SU}(5) \to \mathrm{SO}(5)$** at the orbifold scale (incompatible with Line 3 and the known three forces!).
   - **Action on invariant tensors of $\mathfrak{su}(5)$ (`[1.4]`):**
     - Killing form $\operatorname{Tr}(T^A T^B)$: **$C$-EVEN (`0.00e+00`)**, so $\operatorname{Tr}(F\wedge F)$ is STILL $C$-even and $T$-odd in the bulk!
     - Antisymmetric structure constants $f_{ABC}$: **$C$-EVEN (`0.00e+00`)**.
     - Symmetric cubic tensor $d_{ABC} = 2\operatorname{Tr}(\{T^A, T^B\} T^C)$: **$C$-ODD (`0.00e+00`, $\max|d_{ABC}| = 0.5000$)**.

3. **Case 1C — Attempted naive sign flip $A_M \mapsto -A_M$:**
   - **Not a Lie-algebra automorphism** of non-Abelian $\mathfrak{su}(5)$: because $F_{MN} = \partial_M A_N - \partial_N A_M - i[A_M, A_N]$, flipping $A \to -A$ flips the derivative terms relative to the commutator (`||F[-A] + F[A]|| = 15.6500`).

### 1.3 Verdict on Front 1 (and the Hidden Catch on Yukawa Phases)
- **For the bare bulk quadratic force term $\operatorname{Tr}(F\wedge F)$, the SM seat's step SURVIVES Front 1:** every Lie-algebra automorphism of $\mathfrak{su}(5)$ (inner or outer) preserves the Killing form with $+1$, so $\det(T) = -1$ makes the bare bulk $\theta$-term $T$-odd regardless of how $T$ acts on the letters.
- **Hidden catch exposed by Front 1:** Because keeping $\mathrm{SU}(5)$ unbroken (`24/24`) **forces Case 1A**, the bulk symmetry $R^{-1} T = P_4$ is **unitary $P_4$, NOT $CP_4$**. Explicit verification in `Cl(1,6)` (`[1.5]`) shows that for a holomorphic $\mathrm{SU}(5)$ Yukawa $L_Y = c\,(\Psi_1^T C_7 \Psi_2) H + \text{h.c.}$ with arbitrary complex coupling $c = e^{0.73 i}$:
  - Since $\Gamma^{0T} C_7 \Gamma^0 = -C_7$ (`0.00e+00`), under unitary $P_4$ ($\Psi \mapsto \Gamma^0 \Psi$, $H \mapsto -H$, $c \mapsto c$ without complex conjugation):
    $$|L_Y(P_4) - L_Y| = 0.00 \times 10^0 \qquad (\text{vs. } |L_Y(CP_4) - L_Y| = 2.0501).$$
  - Because $\mathbf{10}\cdot\mathbf{10}\cdot\mathbf{5}_H$ and its Hermitian conjugate live in **conjugate** $\mathrm{SU}(5)$ representations, unitary $P_4$ cannot exchange them and leaves **arbitrary complex Yukawa phases completely unconstrained** already in the 7D bulk!

---

## Front 2: A Term With One More Derivative Living in Seven Directions Only

To test every 7D-only gauge/gravitational term with one more derivative (or one covariant derivative $D$ contracted with $\varepsilon^{M_1\dots M_7}$, which exists in 7D only), we construct a generic smooth 7D $\mathrm{SU}(5)$ jet $(A_M, \partial_P A_M, \partial_P \partial_Q A_M)$ satisfying the exact 7D Bianchi identity $\|D_{[P} F_{MN]}\| = 4.47 \times 10^{-15}$ and evaluate all candidate 7D operators directly under $T$ (Case 1A and Case 1B) in `[2.1]`–`[2.4]`:

### 2.1 Explicit 7D Operator Table (`m212_audit_run.txt`, `[2.1]`–`[2.2]`)

| 7D-Only Operator | Dim / Deriv | Generic $\mathrm{SU}(5)$ Value | Ratio under $T$ (`Case 1A`: $\mathrm{id}$) | Ratio under $T$ (`Case 1B`: $C$) | Status |
|---|---|---|---|---|---|
| $\mathrm{CS}_7(A) = \operatorname{Tr}(A F^3 - \frac{2}{5} A^3 F^2 + \frac{1}{5} A^5 F - \frac{1}{35} A^7)$ | dim 7 (3 derivs) | $1.3864 \times 10^4$ | **`-1.0000000000`** | **`-1.0000000000`** | $T$-ODD in both cases; continuous in $A \implies k = 0$ classically |
| $\mathrm{CS}_3(A) \wedge \operatorname{Tr}(F^2)$ (and $\mathrm{CS}_3(\omega)\wedge\operatorname{Tr}(F^2)$) | dim 7 (3 derivs) | $2.3064 \times 10^4$ | **`-1.0000000000`** | **`-1.0000000000`** | $T$-ODD in both cases; continuous in $A \implies$ forbidden classically |
| $\mathcal{O}_7 = \varepsilon^{M_1\dots M_7}\operatorname{Tr}(F_{M_1 M_2} F_{M_3 M_4} D_{M_5} F_{M_6 M_7})$ | dim 7 ($3F+1D$) | $2.3551 \times 10^{-12}$ | `0 (Bianchi)` | `0 (Bianchi)` | Vanishes identically by $D_{[M_5}F_{M_6 M_7]} = 0$ |
| $\mathcal{O}_9^{(+)} = \varepsilon^{M_1\dots M_7}[\operatorname{Tr}(F F F_{\cdot P} D F^P{}_\cdot) + \text{rev}]$ | dim 9 ($4F+1D$, $C$-even) | $2.4707 \times 10^5$ | **`-1.0000000000`** | **`-1.0000000000`** | $T$-ODD in both cases |
| $\mathcal{O}_9^{(-)} = \varepsilon^{M_1\dots M_7}[\operatorname{Tr}(F F F_{\cdot P} D F^P{}_\cdot) - \text{rev}]$ | dim 9 ($4F+1D$, $C$-odd) | $2.7221 \times 10^5$ | **`-1.0000000000`** | **`+1.0000000000`** | **$T$-EVEN in Case 1B** (`(-1)_space * (-1)_C = +1`)! **BUT** vanishes on Case 1B's surviving $\mathrm{SO}(5)$ (`7.28e-12`)! |

- **Why there is NO classical discrete $\theta = \pi$ loophole from $\mathrm{CS}_7(A)$:** Unlike a 4D topological term $\theta \int c_2(F)$ (where $\int c_2(F) \in \mathbb{Z}$, so $\theta = \pi$ satisfies $e^{i\pi n} = e^{-i\pi n}$), the functional $S_{\mathrm{CS}_7}[A] = k \int \mathrm{CS}_7(A)$ varies **continuously** with $A$. Under $T$, $S_{\mathrm{CS}_7}[T^* A] = -S_{\mathrm{CS}_7}[A]$, so requiring $e^{i S[T^* A]} = e^{i S[A]}$ for all smooth gauge configurations forces $2 k \int \mathrm{CS}_7(A) \in 2\pi\mathbb{Z}$ for all $A$, hence **$k = 0$**.
- **7D fermion bulk mass & dipole terms (`[1.2]`):** Under $S_T = \gamma_5$ on the 8-component `Cl(1,6)` spinor $\Psi$, the 7D kinetic term $\bar{\Psi} i\Gamma^M D_M \Psi$ is $T$-EVEN (`0.00e+00`), while both the 7D Dirac mass $\bar{\Psi}\Psi$ (`T-ODD err = 0.00e+00`) and the 7D chromo-dipole $\bar{\Psi}\Gamma^{MN} F_{MN}\Psi$ (all `21/21` components have $T$-sign `-1`) are strictly **$T$-ODD**.

### 2.2 Quantum 7D Parity Anomaly ($\pm \frac{1}{2}\mathrm{CS}_7$) & Amphicheirality of $M_w$
- **7D bulk parity anomaly (`[2.3]`):** From explicit $5\times 5$ and $10\times 10$ $\mathfrak{su}(5)$ representation matrices, we verify
  $$\operatorname{Tr}_{\mathbf{10}\oplus\overline{\mathbf{5}}}(F^4) = -2\operatorname{Tr}_{\mathbf{5}}(F^4) + 3\big(\operatorname{Tr}_{\mathbf{5}}(F^2)\big)^2 \qquad (\text{err} = 0.00\times 10^0),$$
  giving an **ODD** 8D Chern character on a unit $\mathrm{SU}(2)\times\mathrm{SU}(2) \subset \mathrm{SU}(5)$ instanton on $S^4 \times S^4$:
  $$\int_{S^4 \times S^4} \mathrm{ch}_4(\mathbf{10}\oplus\overline{\mathbf{5}}) = 1 \quad (\text{ODD!}).$$
  Multiplying by Line 10 ($\dim TM_w = 3$) gives $3 \times 1 = 3$ (**ODD** — a single 8-component 7D spinor carrying $TM_w$ **would** suffer a 7D parity anomaly forcing a parity-breaking half-integer $\pm\frac{1}{2}\mathrm{CS}_7(A)$!). **Only Line 9** ($\dim\Sigma_3 = 2$) doubles the multiplicity to $2 \times 3 \times 1 = 6$ (**EVEN**), cancelling the 7D parity anomaly mod $1$!
- **Exact SnapPy amphicheirality of closed curved odd histories (`[2.4]`):** Using SnapPy's orientation-sensitive `symmetry_group().is_amphicheiral()`, **all 6** closed curved odd histories — both self-reverse (`LFFFFF`, `LFLFFFF`, `LLFLLFLF`, `LFLFLFFF`) and non-self-reverse (`LLFFLFFF`, `LLFFFLFF`) — are verified amphicheiral (`True`), versus `False` on chiral controls (`m003(-2,3)` Weeks manifold and `m004(1,2)`). Hence $2\,\mathrm{CS}(M_w) \in \mathbb{Z}$ for every closed odd history.

### 2.3 Verdict on Front 2
In the $\mathrm{SU}(5)$-preserving Case 1A (with Line 9 cancelling the 7D parity anomaly), **the SM seat's bulk claim SURVIVES Front 2**: no classical or parity-anomalous 7D-only bulk gauge operator with one more derivative generates a continuous 4D strong-force arrow. (In Case 1B, $\mathcal{O}_9^{(-)}$ IS $\mathrm{SO}^+(1,6)$-invariant and $T$-even, but Case 1B breaks $\mathrm{SU}(5)\to\mathrm{SO}(5)$ where $\mathcal{O}_9^{(-)}$ vanishes identically.)

---

## Front 3: What a Loop Round the History Makes of a Law Without an Arrow, Once Matter of One Hand Is Left

Front 3 splits sharply into **two mathematically distinct regimes**:

### 3.1 Regime 3A: Pure Gauge + Massless Chiral Matter (Lines 1–14 Alone, No Mass-Giving Couplings)
On the folded space $M_w / T$ without Yukawas/Higgs, the internal 3D curl/Dirac operator $D_3$ satisfies $\{T, D_3\} = 0$ (`0.00e+00`) with Lefschetz chiral zero-mode count $L(T) = 3$. Verified explicitly in `[3.1]`:
1. Every nonzero eigenvalue pairs $+\lambda_k \leftrightarrow -\lambda_k$, so the APS $\eta$-invariant vanishes identically: $\eta(D_3, s=1) = -1.39 \times 10^{-16}$.
2. In the $T$-invariant 4D KK spectrum ($\psi_L \otimes \omega_+$, $\psi_R \otimes \omega_-$), every heavy KK pair has **positive real Dirac mass** $|\lambda_k| > 0$, giving **$\Delta\theta_{\text{KK}} = 0.00\times 10^0$**.
3. The twisted heat-kernel supertrace $\operatorname{Tr}(T e^{-t D_3^2}) = 3$ is **strictly independent of $t$** across $t \in [0.01, 10]$ (`max err = 0.00e+00`), confirming exact Atiyah–Bott cancellation of all non-orientable geodesic loops $\tilde{\gamma} = T \circ \gamma$ in the pure-gauge determinant.

Moreover, while all quarks are massless (as in Lines 1–14 as written), any 4D $\theta$-angle is unphysical anyway (removable by a chiral $\mathrm{U}(1)_A$ rotation — verified in `[3.2](iv)`: $u_R \to e^{i\alpha} u_R$ shifts $\arg\det(Y_u Y_d)$ by $-3\alpha$ with error `0.00e+00`).

### 3.2 Regime 3B: Once Matter of One Hand Has Mass & Quark CP Violation ($J_{\text{CKM}} \neq 0$) — **BREAKS**
The moment mass-giving interactions are added so that a strong-force arrow $\bar{\theta} = \theta_{\text{bare}} + \arg\det(Y_u Y_d)$ is even physically defined:
1. **$T$-chirality projection maximally breaks $P_4$ (`[1.2]`):** In explicit `Cl(1,6)` matrices,
   $$\|\{U(P_4 T), \gamma_5\}\| = 0.00 \times 10^0, \qquad \|\{S_{P_4}, S_T\}\| = 0.00 \times 10^0.$$
   Thus $P_4$ does **not** commute with the orbifold projection $\frac{1 + T}{2}$: it maps every physical 4D left-handed zero mode into the projected-out $T = -1$ sector!
2. **Tree-level complex Yukawas are already allowed by $P_4$ (`[1.5]`):** As proved in Front 1, Case 1A gives unitary $P_4$ (not $CP_4$), which permits arbitrary complex bulk Yukawa couplings $c \in \mathbb{C}$, yielding $\arg\det(Y_u Y_d) \neq 0$ already at tree level.
3. **1-loop geodesic wrapping round the history shifts $\bar{\theta}$ at $O(X)$ (`[3.2]`):** Even if one enforces real tree-level Yukawas $(Y_u^{(0)}, Y_d^{(0)})$ by hand (giving $|J_{\text{CKM}}| = 0$, $\arg\det(Y_u Y_d) = 0$ in `[3.2](i)`), once $CP$ is broken anywhere to produce $J_{\text{CKM}} \neq 0$, we must separate two classes of 1-loop corrections (verified across 20 independent Haar $\mathrm{SU}(3)_Q \times \mathrm{SU}(3)_{u_R} \times \mathrm{SU}(3)_{d_R}$ basis scrambles to `< 1e-12`):
   - **Pure Hermitian wave-function renormalization** ($Y \mapsto Z_L^{1/2} Y Z_R^{1/2}$ with Hermitian $Z = e^{X A}$, `A = A^\dagger`): can generate $|J_{\text{CKM}}| = 6.541 \times 10^{-3} \neq 0$ while keeping $\arg\det(Y_u Y_d) = +1.39 \times 10^{-17} = 0$ (since $\det(e^{X A}) = e^{X \operatorname{Tr} A} > 0$).
   - **1-loop vertex / heavy-$X,Y$ + colored-triplet-Higgs geodesic-wrapping thresholds** ($Y_u \mapsto Y_u^{(0)} + X \Delta_u$, $Y_d \mapsto Y_d^{(0)} + X \Delta_d$, with distinct $\mathbf{10}\cdot\mathbf{10}\cdot\mathbf{5}_H$ vs $\mathbf{10}\cdot\overline{\mathbf{5}}\cdot\overline{\mathbf{5}}_H$ group channels): **generically shift $\arg\det(Y_u Y_d)$ away from zero at $O(X)$**! At $X = 0.05$, explicit evaluation yields $|J_{\text{CKM}}| = 5.221 \times 10^{-3}$ and **$\Delta\bar{\theta}_{\text{1-loop}} = +0.070452\text{ rad}$** (matching linear $O(X)$ formula $\operatorname{Im}\operatorname{Tr}(X\Delta_u Y_u^{-1} + X\Delta_d Y_d^{-1}) = +0.041037\text{ rad}$ to leading order; Haar scrambling error **`1.8e-15`**).

Thus, while pure massless KK loops do not break the bulk symmetry, **any completion with chiral masses and $J_{\text{CKM}} \neq 0$ generically regenerates the strong-force arrow at 1-loop via vertex/threshold loops round the history** unless an extra protective mechanism (such as Nelson–Barr or Peccei–Quinn) is added on top.

---

## Front 4: What May Stand at the Two Special Points $x_1, x_2$ — and Whether Any Line Keeps It Away

**This is the cleanest, most direct, unconditional break of the SM seat's claim.**

### 4.1 Explicit Symmetry Breakdown at $x_1, x_2$ and Survival of the Marginal Arrow
At each isolated fixed point $x_p \in \{x_1, x_2\}$ of the turn $T$, the localized 4D worldvolume $\mathbb{R}^{1,3} \times \{x_p\}$ is pinned to $y = x_p$. A continuous rotation $\exp(\theta J_{14}) \in \mathrm{SO}^+(1,6)$ mixing 4D and 3D directions moves a worldvolume point $(x^1 = 1, y = 0)$ off the fixed locus to $\|y'\| = 1.0000 \neq 0$ at $\theta = \pi/2$ (`[4.2]`). Consequently, at $x_1, x_2$:
$$\mathrm{SO}^+(1,6) \;\longrightarrow\; \mathrm{SO}^+(1,3) \times \mathrm{SO}(3).$$
Because $P_4 T = \mathrm{diag}(+1,-1,-1,-1;\;-1,-1,-1)$ has $\det_4(P_4) = -1$ and $\det_3(T) = -1$, **$P_4 T \notin \mathrm{SO}^+(1,3) \times \mathrm{SO}(3)$** — it is **NOT** a symmetry of the point action at $x_1, x_2$!

Therefore, the **marginal, dimension-4** localized gauge operator
$$S_{\text{pts}} = \sum_{p=1}^{2} \frac{\theta_p}{32\pi^2} \int_{\mathbb{R}^{1,3} \times \{x_p\}} \varepsilon^{\mu\nu\rho\sigma} \operatorname{Tr}\!\big(F_{\mu\nu} F_{\rho\sigma}\big)\, d^4 x$$
gives an arbitrary free 4D strong-force arrow $\theta_{\text{eff}} = \theta_1 + \theta_2$. Explicit numerical checks in `[4.1]` (at generic 4D $\mathrm{SU}(5)$ field strength with $L_0 = -61.134803$) verify every required invariance to machine precision:
- **4D Lorentz $\mathrm{SO}^+(1,3)$ invariance** (20 random boosts & rotations): rel err = **`1.28e-15`**.
- **Normal $\mathrm{SO}(3)$ invariance:** exact (scalar in $y$-indices).
- **$\mathrm{SU}(5)$ gauge invariance** (20 Haar-random $U \in \mathrm{SU}(5)$): rel err = **`4.70e-16`**.
- **$S_5$ letter-permutation invariance / Line 12** (20 random permutations): rel err = **`1.20e-16`**.
- **Orbifold turn $T$ invariance at $x_p$:** ratio = **`+1.000000000000`** in **BOTH** Case 1A ($\alpha_T = \mathrm{id}$) and Case 1B ($\alpha_T = C$) — **100% $T$-EVEN!**
- **4D parity $P_4$ at $x_p$:** ratio = **`-1.000000000000`** ($P_4$-ODD, directly carrying the strong-force arrow!).

### 4.2 Line-by-Line Audit of `docs/THE_ARGUMENT.md` (Lines 1–14 + Weak Place 11)

| Line(s) of `THE_ARGUMENT.md` | What the Line Requires | Does It Forbid $\theta_1, \theta_2$ at $x_1, x_2$? |
|---|---|---|
| **1** | Further dimensions with lengths & time; spin in all directions | **No** — $S_{\text{pts}}$ is 4D Lorentz-invariant on $\mathbb{R}^{1,3}\times\{x_p\}$. |
| **2, 3, 4** | Five anticommuting letters; one $\mathrm{SU}(5)$ force; chiral 4D anomaly cancellation | **No** — $\operatorname{Tr}(F_{\mu\nu}\tilde{F}^{\mu\nu})$ is a single $\mathrm{SU}(5)$-invariant topological density. |
| **5** | Nothing else is there | **No** — uses only the existing $\mathrm{SU}(5)$ gauge field $A_\mu$ already on the list. |
| **6, 7** | Two records & tick; closed history is a 3-space with lengths at rest | **No** — $S_{\text{pts}}$ is topological (metric-independent!) on $\mathbb{R}^{1,3}\times\{x_p\}$. |
| **8** | Odd closing; $T^2 = 1$ | **No — Line 8 CREATES $x_1, x_2$!** And $S_{\text{pts}}$ is strictly $T$-EVEN (`+1.000000000000`). |
| **9, 10, 11** | Matter carries $\Sigma_3$, direction $TM_w$, even letter products | **No** — pure gauge operator; independent of matter representation. |
| **12** | *At the special points nothing tells one letter from another* | **No** — $\operatorname{Tr}(F\tilde{F})$ treats all 5 letters 100% identically (`1.20e-16`). |
| **13, 14** | Sign $\chi$ on two records parting $5 \to 3+2$; neither point hears $\chi$ | **No** — $S_{\text{pts}}$ does not use $\chi$ at all; it couples uniformly to all of $\mathrm{SU}(5)$ (hence equally to $\mathrm{SU}(3)$, $\mathrm{SU}(2)$, $\mathrm{U}(1)$). |
| **Weak Place 11** | *Everything that is allowed does happen* | **ACTIVELY REQUIRES $\theta_1, \theta_2$ to be present!** |

### 4.3 What Line Would Be Needed to Keep $\theta_1, \theta_2$ Away (and Its Cost)
- **Zero lines on `docs/THE_ARGUMENT.md` forbid $\theta_1, \theta_2$ at $x_1, x_2$.**
- Nor can one add a blanket rule *"no localized terms may stand at $x_1, x_2$"* without colliding head-on with `B2134` §3 (`M206`), which already relies on localized point tensions at $x_1, x_2$ to hold a curved history at rest.
- To exclude $\theta_1, \theta_2$ at $x_1, x_2$, one must add an explicit **new line** imposing 4D mirror symmetry $P_4$ (or $CP_4$) independently on the localized law at the two special points:
  > *"At the two special points, the law is kept by one mirror in the four further dimensions."*
- That new line is **not** a free consequence of Line 8 — it is the exact same by-hand input as imposing 4D mirror/CP symmetry to exclude $\theta_{\text{bare}}\operatorname{Tr}(F\tilde{F})$ in the plain 4D theory. Even the SM seat's *"first half, for nothing"* therefore does **not** hold as a consequence of the 14 lines of `THE_ARGUMENT.md`.

---

0 of 19.
