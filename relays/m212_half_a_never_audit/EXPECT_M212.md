# Cold Pre-Registration & Expectations: Card `M212` (Hostile Audit of the SM Seat's "Half a Never" — 7D Parity, Bulk Operators, Loops With Chiral Matter, and Localized Point Terms at $x_1, x_2$)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `470544ef7` (`Card M212`, `row 2664`, auditing SM seat `row 2661`, `relays/sm_M179_P992/REPORT.md`, *On 8*)  
**Strict Blinding Custody:** Committed **strictly before** fetching `470544ef7`, opening `relays/sm_M179_P992/REPORT.md`, or running any `M212` code.  
**Policy:** Strictly **`0 of 19`** (pure law alone; **zero** mention of measured outcomes), **`ZERO_NON_RELAY_DIFFS`**.

---

## Pre-Registered Cold Expectations (Four Hostile Fronts)

### 0. The Core Argument Under Audit
- The folding $T: (x^0, \vec{x}; \vec{y}) \mapsto (x^0, \vec{x}; -\vec{y})$ has $\det(T) = -1$ (3 mirrors); 4D parity $P_4: (x^0, \vec{x}; \vec{y}) \mapsto (x^0, -\vec{x}; \vec{y})$ also has $\det(P_4) = -1$; their product $P_4 T$ has $\det(P_4 T) = +1$ and lies in the connected 7D Lorentz group $\mathrm{SO}^+(1,6)$.
- Hence any 7D bulk Lagrangian invariant under $\mathrm{SO}^+(1,6)$ and $T$ is invariant under $(P_4 T)^{-1} T = P_4$ (times whatever $T$ does to the 5 letters).
- **Expected Overall Verdict:** The SM seat's claim holds **only** for the lowest-dimension bare bulk gauge term $\operatorname{Tr}(F \wedge F)$ — and **BREAKS** on at least three of the four fronts below!

### 1. Front 1: What the Turn $T$ Does to the Five Letters (and How It Takes the Force)
- Under Line 12, $T$ either acts trivially on $\mathrm{SU}(5)$ (`Case 1A`: $A_M \mapsto +T^* A_M$, giving $P_4$) or takes all 5 letters to their opposites = outer charge conjugation $C$ of $\mathrm{SU}(5)$ (`Case 1B`: $A_M \mapsto -T^* A_M^T$, giving $CP_4 = P_4 C$).
- **For the bare quadratic term $\operatorname{Tr}(F_{\mu\nu} \tilde{F}^{\mu\nu})$:** Because every automorphism of $\mathrm{SU}(5)$ (inner or outer $C$) preserves the Killing form $\operatorname{Tr}(X Y)$, $\operatorname{Tr}(F \wedge F)$ is $C$-even and $P_4$-odd — so **both** $P_4$ and $CP_4$ forbid a bare 4D $\theta$-term in a strictly $\mathrm{SO}^+(1,6)$-invariant bulk.
- **HOWEVER, Case 1A ($P_4$) and Case 1B ($CP_4$) split sharply on higher operators and complex phases:**
  - In **Case 1A ($P_4$, no $C$):** $P_4$ does **not** conjugate complex Yukawa couplings $c \in \mathbb{C}$ of a complex Higgs $5_H$, leaving arbitrary complex phases unprotected!
  - In **Case 1B ($CP_4$ with $C$):** $C$ flips the sign of the symmetric cubic invariant $d_{ABC} = 2\operatorname{Tr}(\{T^A, T^B\} T^C)$ (`C-ODD = -1`), opening **$T$-even, $\mathrm{SO}^+(1,6)$-invariant** 7D pseudoscalar operators with $\varepsilon^{M_1\dots M_7}$!

### 2. Front 2: A Term With One More Derivative Living in Seven Directions Only
- **7D Chern–Simons $\mathrm{CS}_7(A)$ (and gravitational $\mathrm{CS}_3(\omega) \wedge \operatorname{Tr}(F^2)$):**
  - Since $\mathrm{CS}_7(A) \sim \operatorname{Tr}(A \wedge F^3)$ has $4$ gauge fields (`C-EVEN = +1`) and uses $\varepsilon_7$ (`T-space-ODD = -1`), we expect $\mathrm{CS}_7(A)$ to be **$T$-ODD** in **both** Case 1A and Case 1B — forbidden continuously, **except** possibly at discrete $\mathbb{Z}_2$ quantized levels ($e^{i\pi} = -1$, shifting $\theta$ by $\pi$ mod $2\pi$!).
- **Higher-dimension 7D $\varepsilon_7$-operators with one covariant derivative $D$:**
  - In **Case 1B ($T$ includes $C$ on $\mathrm{SU}(5)$)**, we expect **non-vanishing, gauge-invariant, $\mathrm{SO}^+(1,6)$-invariant, $T$-EVEN** 7D bulk operators built from $\varepsilon^{M_1\dots M_7}$ (`-1`) times a $C$-odd trace (such as $\operatorname{Tr}(F_{M_1 M_2} F_{M_3 M_4} F_{M_5 P} D_{M_6} F^P{}_{M_7}) - \text{reverse}$, or $d_{ABC} F^A (D F^B)(D^2 F^C)$), because $(-1)_{\varepsilon_7} \times (-1)_C = +1$! (To be checked explicitly in matrix code for non-vanishing on $\mathrm{SU}(5)$ and 4D $G\tilde{G}$ reduction!)

### 3. Front 3: What a Loop Round the History Makes of a Law Without an Arrow Once Chiral Matter Is Left
- **Pure gauge + chiral-folded KK fermion determinant (before Higgs VEV):** Because $M_w$ admits orientation-reversing $T$ pairing nonzero Dirac eigenvalues $+\lambda \leftrightarrow -\lambda$, the APS $\eta$-invariant $\eta(\not{D}_3)$ is expected to vanish mod $2$ (giving at most $\Delta\theta \in \{0, \pi\}$ from zero modes / torsion) as long as the bulk action itself preserves $P_4$ or $CP_4$.
- **Once 4D chiral matter + Higgs Yukawas exist (with nonzero CKM phase $J_{\text{CKM}} \neq 0$):**
  - The physical strong-force arrow is $\bar{\theta} = \theta_{\text{bare}} + \arg\det(Y_u Y_d)$, and $T$ projects out opposite-hand 4D fermions (breaking $\mathrm{SO}^+(1,6)$ and $P_4$ maximally in the low-energy spectrum!).
  - Once $CP_4$ is broken anywhere (to get $J_{\text{CKM}} \neq 0$ — whether via complex couplings in Case 1A, or via a complex Yukawa / Higgs / 1-loop geodesic phase), **loops round the history (heavy $X, Y$ + Higgs + KK thresholds) generically shift $\arg\det(Y_u Y_d)$ and $\theta_{\text{eff}}$ away from zero**! Even a bare $\theta_{\text{bare}} = 0$ in the bulk is NOT preserved as $\bar{\theta} = 0$ once chiral matter with CP-violating Yukawas is present!

### 4. Front 4: What May Stand at the Two Special Points $x_1, x_2$ — and Whether Any Line of `THE_ARGUMENT.md` Keeps It Away
- **Expected Verdict: THE CLEANEST, MOST DIRECT BREAK!**
- At the two isolated fixed points $x_1, x_2$ of $T$, the localized 4D worldvolume $\mathbb{R}^{1,3} \times \{x_p\}$ **explicitly breaks** $\mathrm{SO}^+(1,6) \to \mathrm{SO}^+(1,3) \times \mathrm{SO}(3)$, so $P_4 T \in \mathrm{SO}^+(1,6)$ is **NOT** a symmetry at $x_1, x_2$!
- Because $T$ fixes $x_p$ and leaves all four 4D coordinates $(x^0, \vec{x})$ untouched, the marginal dimension-4 localized term
  $$S_{\text{pts}} = \sum_{p=1}^2 \theta_p \int_{\mathbb{R}^{1,3} \times \{x_p\}} \operatorname{Tr}(F_{\mu\nu} \tilde{F}^{\mu\nu})\, d^4 x$$
  is **100% 4D Lorentz-invariant, 100% $\mathrm{SU}(5)$ gauge-invariant, 100% $T$-EVEN (in BOTH Case 1A and Case 1B!), and 100% compliant with Line 12** (*"nothing at the two points tells one letter from another"* — $\operatorname{Tr}(F\tilde{F})$ treats all 5 letters identically!).
- **NO line on `docs/THE_ARGUMENT.md` keeps $\theta_1, \theta_2$ away from $x_1, x_2$!** On the contrary, Weak Place 11 (*"everything that is allowed does happen"*) actively requires them to be present!

0 of 19.
