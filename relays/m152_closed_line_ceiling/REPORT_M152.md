**The ceiling of the closed-history road is NO HIGHER than the plain theory's — strictly, it is LOWER (`0 of 19` under the full unforbidden law vs. plain $SU(5)$'s `5 of 19` at the matching scale, or `4 of 19` with RG running), because unforbidden $G_{\text{SM}}$-only operators on the 5D $h$-strands and 4D $Th$-special points independently free every single one of the 19 parameters (and even with all strand/point terms artificially turned off, board `E14`'s 3 literal copies + `B2074` doubling yields only `2 of 19` [`1` with RG], still strictly below plain $SU(5)$).** Only if one **both** (i) artificially sets every unforbidden 5D-strand and 4D-special-point operator to zero **and** (ii) replaces board `E14` with `B2080` 3-wave matter + `B2084` discrete real $\hat{v}$ + the volume coupling (`+11` extra choices per `B2084` §5) does a stripped bulk-only ceiling rise to **`12 of 19`** at $1/L$ (`11` if $\delta_{\text{CKM}}$ is counted undefined when $V_{\text{CKM}} = I_3$; `11`/`10` with 1-loop RG running when $v_{\text{EW}} L$ is free) — and even that artificial bulk-only idealization can **never** give **`7` (`8` with RG) of the 19** (`v_EW`, `lambda_H`, `g_GUT`, `theta_bar_QCD`, `y_t`, `y_b`, `y_tau`), while only producing **2** genuinely non-zero new ratios (repeated identically across $u, d, e$) plus trivial $V_{\text{CKM}} = I_3$.

---

# M152 Strict Blind Audit — The Ceiling of the Closed-History Road (`P-927`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M152` (`origin/main` @ `006ddf543`, `P-927`, strict and blind)
- **Embargo / Blind Discipline:**
  - Pre-registration [`EXPECT_M152.md`](./EXPECT_M152.md) committed strictly unread at **`cc52aa97c`** (`SHA-256 c90d4ffff27f3824c51202086a5e4b1d985772e081c168533240b806188ebd3d`) before fetching `006ddf543` or reading `B2084`.
  - `main`'s sealed count (`SHA-256 c5485cd612b2ca855f6833f2c808a11828f607054416cf8043486cdce5ea45ae`) and the closed line's proposal remain **UNREAD**.
  - Standalone verifier [`m152_audit.py`](./m152_audit.py) and raw transcript [`m152_audit_run.txt`](./m152_audit_run.txt) — zero imports from `main` or peer scripts, all matrix/parity/anomaly/Haar-scrambling/Jacobian-rank checks verified to `< 1e-12`, strictly **`0 of 19`** (zero comparison with measured values; *coming out* means fixed by the law).

---

## 1. The Whole Law: Fields and Every Unforbidden Term (Bulk, 5D Strands, and 4D Special Points)

### 1.1 Spacetime Geometry and Singular Loci of $\mathcal{O}_3 = N / \langle h \rangle$
The 7D spacetime is $M_7 = \mathbb{R}^{1,3} \times \mathcal{O}_3$, with $\mathcal{O}_3 = N / \langle h \rangle$, where $N$ is a closed oriented hyperbolic 3-manifold picked by a rule (`E01`–`E03`, no closing axis for `B2080`/`B2084`), Mostow-rigid up to **one overall length scale $L$** ($g_N = L^2 \hat{g}_N$). Its symmetry strata are:

1. **7D Bulk** ($\mathbb{R}^{1,3} \times \mathcal{O}_3^{\text{reg}}$):
   - Local gauge symmetry: **$SU(5)$** (`E09`, `E20`).
   - Local Lorentz symmetry: **$SO(1,3) \times SO(3)$** — *not* $SO(1,6)$, because matter carries 3D-only spin/direction (`E19`, `B2083` §5; `B2080` $\Omega^*(N; TN)$).
   - Discrete symmetries: orientation-reversing involution $T$ (leaves 4D $x^\mu$ fixed, inverts 3D $y^m \to -y^m$, locks 4D chirality to $T$ and forbids bulk Dirac masses $\bar\Psi \Psi$); orbifold identification $(x, y) \sim (x, h y)$ coupled to $P_{3+2} = \operatorname{diag}(1,1,1,-1,-1) \in SU(5)$ (`E21`, `E22`).
2. **5D $h$-Strands** ($\mathbb{R}^{1,3} \times \Sigma_a$, $a = 1, \dots, n_s$, with $n_s \in \{1, 2, 3\}$ closed braid circles per `B2074` §1, disjoint from $\operatorname{Fix}(T)$):
   - Local gauge symmetry: **$G_{\text{SM}} = C_{SU(5)}(P_{3+2}) = S(U(3) \times U(2)) \cong (SU(3) \times SU(2) \times U(1)_Y)/\mathbb{Z}_6$**.
   - Local spacetime symmetry: $SO(1,3) \times SO(2)_\perp$ (tangent $s$ along $\Sigma_a$, 2 normal directions $\perp$).
3. **4D Special Points** ($\mathbb{R}^{1,3} \times \{p_T\}$ and $\mathbb{R}^{1,3} \times \{q_{Th}\}$):
   - $\operatorname{Fix}(T)$ consists of 2 isolated points disjoint from $\operatorname{Fix}(h)$ (`E03`, `B2074` §1), swapped by $h$ into **1** 4D special point $p_T \in \mathcal{O}_3$ with stabilizer $\{1, T\}$ acting trivially on $SU(5)$ $\implies$ residual gauge group **$SU(5)$**.
   - $\operatorname{Fix}(Th)$ likewise consists of 2 isolated points (`B2084` §2), swapped by $h$ into **1** 4D special point $q_{Th} \in \mathcal{O}_3$ with stabilizer $\{1, Th\}$ acting on $SU(5)$ by **$P_{3+2}$** (`m152_audit.py` Test 2) $\implies$ residual gauge group **$G_{\text{SM}}$**!

### 1.2 Fields (Best-Case Content)
1. **7D $SU(5)$ gauge field** $A_M = (A_\mu, A_m)$ in $\mathbf{24}$ (`E09`, `E16` sets $\langle A_m \rangle = 0$):
   - Under $P_{3+2}$ (`m152_audit.py` Test 1): **12 $h$-even** massless 4D zero modes $A_\mu^{(3,2,1)} = (G_\mu, W_\mu, B_\mu)$ (non-zero directly on $\Sigma_a$ and $q_{Th}$); **12 $h$-odd** heavy modes $A_\mu^{(X,Y)}$ (mass $\sim 1/L$, vanish on $\Sigma_a$); $A_m$ has no massless 4D modes on rigid $N$.
2. **7D Matter fermions** (two interpretations tracked side by side):
   - **Best case (`B2080` + `B2084` 3-wave matter + `B2074` doubling):** Two bulk fields $\Psi_+ \oplus \Psi_-$ (overall $h$-signs $+1$ and $-1$, mandatory by `B2074` §4 for anomaly cancellation on $N/\langle h\rangle$), each in $S_7 \otimes S_3^* \otimes TN \otimes \Lambda^{\text{even}}(\mathbb{C}^5)$ (3 zero-mode waves $e_1 = x g, e_2 = h_1, e_3 = h_2$ per field).
     - Zero modes (all total $h$-parity **$+1$**, hence **ALL non-zero directly on $\Sigma_a$ and $q_{Th}$**): from $\Psi_+$, 3 generations of $(u^c_L, e^c_L) \subset \mathbf{10}_+$, $d^c_L \subset \overline{\mathbf{5}}_+$, $\nu^c_L \subset \mathbf{1}_+$; from $\Psi_-$, 3 generations of $Q_L \subset \mathbf{10}_-$, $L_L \subset \overline{\mathbf{5}}_-$.
     - *(Trap verified in Test 1: `P-912`'s single rank-2 flat bundle $\rho_2 = \chi \oplus \chi^{-1}$ CANNOT replace $\Psi_+ \oplus \Psi_-$ here — its $h$-odd $\pi_1(N)$-invariant bilinear $\Psi_+ \otimes \Psi_- - \Psi_- \otimes \Psi_+$ is antisymmetric in generation indices $(i, j)$, so contracting it with the symmetric volume tensor $N''(v)_{ij}$ on $\mathbf{10}\cdot\mathbf{10}\cdot\mathbf{5}_H$ gives **identically zero** $Y_u \equiv 0$, verified to `5.94e-14`!)*
   - **Board literal (`E14`):** 3 separate copies $\Psi_{+,I} \oplus \Psi_{-,I}$ ($I = 1, 2, 3$) of `B2083`'s 1-wave matter $S_7 \otimes S_3^* \otimes \Lambda^{\text{even}}(\mathbb{C}^5)$ (tracked as a sub-case below; strictly worse).
3. **7D Scalar (Higgs) field** $H_-$ in $\mathbf{5}$ of $SU(5)$ with overall $h$-sign $-1$ (`B2074` §4, `B2084`):
   - Carries the rod-change shape $\mathrm{Sym}^2(T^*N)$ (3 zero-mode waves $H^{(1)}, H^{(2)}, H^{(3)}$ — a 3-Higgs-doublet sector in 4D, `B2084` §6.1).
   - Under $h = -P_{3+2}$ (Test 1): weak doublet $H_2 \subset \mathbf{5}$ has total $h$-parity **$+1$** (light zero modes, **non-zero directly on $\Sigma_a$ and $q_{Th}$**); color triplet $H_3 \subset \mathbf{5}$ has parity $-1$ (heavy, $\sim 1/L$).
   - Note on `B2084`'s *"value discrete and coupling the volume's"*: in `B2084` §4, *"its value discrete"* fixes the **unit direction** $\hat{v} \in S^2$ among the 3 or 7 real self-returning directions of $C(v,v,\cdot) \propto v$ (NOT the VEV magnitude $v_{\text{EW}}$ in GeV, and NOT the scalar quartic $\lambda_H$!), and *"its coupling the volume's"* fixes the **bulk cubic Yukawa tensor shape** to $N_{ijk} = \partial_i \partial_j \partial_k N$ (NOT the overall Yukawa prefactors $\kappa_u, \kappa_d, \kappa_e$ and NOT the scalar quartic $\lambda_H$).

### 1.3 Every Unforbidden Term in the Action $S = S_{\text{bulk}} + \sum_{a=1}^{n_s} S_{\Sigma_a} + S_{p_T} + S_{q_{Th}}$

#### (A) 7D Bulk ($\int_{\mathbb{R}^{1,3} \times \mathcal{O}_3} d^4x\,d^3y\,\sqrt{|g|}$, gauge group $SU(5)$, Lorentz $SO(1,3)\times SO(3)$)
1. **Gauge kinetic terms** (3 separate $SO(1,3)\times SO(3)$ blocks):
   $$-\frac{1}{4 g_{7,\parallel}^2}\operatorname{Tr}(F_{\mu\nu}^2) - \frac{1}{2 g_{7,\text{mix}}^2}\operatorname{Tr}(F_{\mu m}^2) - \frac{1}{4 g_{7,\perp}^2}\operatorname{Tr}(F_{mn}^2).$$
2. **Fermion kinetic terms** (since $\Lambda^{\text{even}} = \mathbf{1} \oplus \mathbf{10} \oplus \overline{\mathbf{5}}$ is reducible under $SU(5)$, 6 separate blocks for $\alpha \in \{+,-\}$, $r \in \{0,2,4\}$):
   $$\sum_{\alpha=\pm}\sum_{r \in \{0,2,4\}} Z_{\alpha,r}\!\left(i\bar\Psi_{\alpha,r}\Gamma^\mu D_\mu \Psi_{\alpha,r} + c_{\alpha,r}\, i\bar\Psi_{\alpha,r}\Gamma^m D_m \Psi_{\alpha,r}\right).$$
   *(Bulk Dirac mass $m\bar\Psi\Psi$ is forbidden by $T$. Wait: singlet Majorana mass $M_R \mathbf{1}_+ \mathbf{1}_+$ only affects $\nu^c$, outside the 19 massless-$\nu$ SM parameters.)*
3. **Bulk Yukawa terms** (verified in Test 1 to `< 1.12e-14`):
   - **Key `B2074` Doubling Theorem (Test 1):** Because $\Psi_+$ and $\Psi_-$ are distinct fields and $\mathbf{10}, \overline{\mathbf{5}}$ are distinct $SU(5)$ irreps, there are **THREE** linearly independent $SU(5)$-invariant bulk Yukawa operators (plus $\nu^c$):
     $$\mathcal{L}_{\text{Yuk, bulk}} = \kappa_u\, N_{ijk}(\mathbf{10}_+^i \mathbf{10}_-^j)\mathbf{5}_H^k + \kappa_d\, N_{ijk}(\overline{\mathbf{5}}_+^i \mathbf{10}_-^j)\overline{\mathbf{5}}_{H^*}^k + \kappa_e\, N_{ijk}(\mathbf{10}_+^i \overline{\mathbf{5}}_-^j)\overline{\mathbf{5}}_{H^*}^k + \kappa_\nu\, N_{ijk}(\mathbf{1}_+^i \overline{\mathbf{5}}_-^j)\mathbf{5}_H^k + \text{h.c.}$$
     On zero modes, $\mathcal{O}_d$ couples **only** $Q d^c H_2^*$ while $\mathcal{O}_e$ couples **only** $L e^c H_2^*$! **Thus $\kappa_d$ and $\kappa_e$ are INDEPENDENT even in the 7D bulk — `B2074` doubling breaks plain $SU(5)$'s $m_b = m_\tau$ relation!**
   - *(Without granting `B2084`'s volume-coupling choice, each of $\kappa_u, \kappa_d, \kappa_e$ splits into the **5** unforbidden non-derivative $SO(3)$ cubic contractions of `B2084` §1. Under board `E14`'s 3 literal copies, $\kappa_u, \kappa_d, \kappa_e$ are **3 arbitrary $3\times 3$ complex matrices**.)*
4. **Bulk scalar ($H_-$) kinetic & potential terms:**
   $$|D_\mu H|^2 - c_H |D_m H|^2 - m_0^2 |H_0|^2 - m_{\text{tf}}^2 |H_{\text{tf}}|^2 - \xi_1 R |H_0|^2 - \xi_2 R |H_{\text{tf}}|^2 - \xi_3 R^{mn}(H^\dagger H)_{mn} - \sum_k \lambda_k\, \mathcal{Q}_k(H_0, H_{\text{tf}}),$$
   where $\mathcal{Q}_k$ runs over all $SU(5) \times SO(3)$-invariant quartics ($\ge 5$ independent quartics of the trace $H_0$ and trace-free $H_{\text{tf}}$ parts).
5. **Infinite tower of non-renormalizable 7D EFT operators:** Because $[g_7] = -3/2$, 7D Yang–Mills is a non-renormalizable EFT with cutoff $\Lambda_{\text{UV}}$, allowing infinitely many higher-dimension bulk terms (including derivative Yukawas $\Lambda_{\text{UV}}^{-1}\bar\Psi (D_m H)\Psi$, $(D F)^2$, $|H|^6$, etc.).

#### (B) 5D $h$-Strands ($\int_{\mathbb{R}^{1,3}\times \Sigma_a} d^4x\,ds$, $a = 1,\dots,n_s$; gauge group $G_{\text{SM}}$, Lorentz $SO(1,3)\times SO(2)_\perp$)
Every 4D zero mode ($G_\mu, W_\mu, B_\mu$; $Q, u^c, d^c, L, e^c, \nu^c$; $H_2$) has total $h$-parity **$+1$**, and $\mathrm{Sym}^2(\mathbb{R}^3)$ decomposes under $h = \operatorname{diag}(+1,-1,-1)$ into **4 $h$-even components** ($S_{ss}$ spin-0, $\operatorname{tr}_\perp S$ spin-0, $S_{\perp,\text{tf}}$ spin-2 doublet) and 2 $h$-odd components (Test 2). Nothing on the line forbids on EACH strand $\Sigma_a$:
1. **Separate $G_{\text{SM}}$ gauge kinetic terms:**
   $$-\frac{1}{4}\!\left(\frac{1}{g_{3,a}^2}\operatorname{Tr}G_{\mu\nu}^2 + \frac{1}{g_{2,a}^2}\operatorname{Tr}W_{\mu\nu}^2 + \frac{1}{g_{1,a}^2}B_{\mu\nu}^2\right) - \frac{1}{2}\!\left(\frac{1}{\tilde g_{3,a}^2}\operatorname{Tr}G_{\mu s}^2 + \frac{1}{\tilde g_{2,a}^2}\operatorname{Tr}W_{\mu s}^2 + \frac{1}{\tilde g_{1,a}^2}B_{\mu s}^2\right).$$
2. **Separate $G_{\text{SM}} \times SO(2)_\perp$ fermion kinetic terms** for each of $f \in \{Q, u^c, d^c, L, e^c, \nu^c\}$ across the 4 quadratic $SO(2)_\perp$ invariants of $(S_{ss}, \operatorname{tr}_\perp S, S_{\perp,\text{tf}})$ (creating 5 independent $3\times 3$ wave-function renormalization matrices on the 3 zero-mode waves!).
3. **Separate $G_{\text{SM}} \times SO(2)_\perp$ Yukawa couplings:**
   $$\sum_{r=1}^{20}\!\left(\kappa_{u,a}^{(r)}\,(Q u^c H_2)_r + \kappa_{d,a}^{(r)}\,(Q d^c H_2^*)_r + \kappa_{e,a}^{(r)}\,(L e^c H_2^*)_r + \kappa_{\nu,a}^{(r)}\,(L \nu^c H_2)_r + \text{h.c.}\right).$$
   **Verified in Test 2 (`m152_audit.py`):** There are **20** linearly independent $SO(2)_\perp$ cubic invariants (**14** $O(2)_\perp$ parity-even) per sector per strand, and even on **one** strand ($n_s = 1$) with exact conformal $e_1 = x g$ + 2 trace-free bending waves $e_2(s), e_3(s)$, the 14 $O(2)_\perp$-even couplings already span **rank `9 / 9`** of arbitrary $3\times 3$ matrices $Y_u, Y_d, Y_e$!
4. **Separate $H_2$ strand kinetic, mass, and quartic terms:** $\delta Z_{H_2,a}|D_\mu H_2|^2 - \delta m_{H_2,a}^2 |H_2|^2 - \delta\lambda_{H_2,a}|H_2|^4$ (split across $SO(2)_\perp$ tensor components).
5. **5D Chern–Simons terms:** $\sum_I c_{\text{CS},a}^{(I)} \omega_5^{(I)}(A_{\text{SM}})$ for the non-zero $G_{\text{SM}}$ symmetric cubic traces.

#### (C) 4D Special Points ($\int_{\mathbb{R}^{1,3}\times \{p_T\}} d^4x$ [$SU(5)$] and $\int_{\mathbb{R}^{1,3}\times \{q_{Th}\}} d^4x$ [$G_{\text{SM}}$])
1. **4D topological $\theta$-terms (STRICTLY $T$-EVEN, verified to `1.000000000000` in Test 2!):**
   Because $T$ fixes 4D $x^\mu$ and inverts 3D $y^m \to -y^m$ with $|\det(-I_3)|^{-1} = +1$, $\operatorname{Tr}(F_{\mu\nu}\tilde{F}^{\mu\nu})\delta^{(3)}(y - p_*)$ is **strictly $T$-invariant**:
   $$\frac{\theta_{5,p_T}}{32\pi^2}\operatorname{Tr}(F_{\mu\nu}\tilde F^{\mu\nu})\,\delta^{(3)}(y - p_T) + \left(\frac{\theta_{3,q}}{32\pi^2}\operatorname{Tr}(G\tilde G) + \frac{\theta_{2,q}}{32\pi^2}\operatorname{Tr}(W\tilde W) + \frac{\theta_{1,q}}{32\pi^2}B\tilde B\right)\delta^{(3)}(y - q_{Th}).$$
2. **4D localized gauge kinetic terms:** $-\frac{1}{4 g_{5,p_T}^2}\operatorname{Tr}(F_{\mu\nu}^2)\delta^{(3)}(y-p_T)$ and separate $-\frac{1}{4}(g_{3,q}^{-2}G^2 + g_{2,q}^{-2}W^2 + g_{1,q}^{-2}B^2)\delta^{(3)}(y-q_{Th})$ (independently freeing $g_1, g_2, g_3$ even without the 5D strands!).
3. **4D localized fermion kinetic terms, Yukawas, scalar mass/quartic terms, and $\nu^c$ Majorana masses** — $SU(5)$-invariant at $p_T$, and full $G_{\text{SM}}$-invariant at $q_{Th}$.

---

## 2. How Many Numbers in the Law Are Its Own Free Constants?

| Regime | Free Constants in the Law | Named List of Free Constants Entering the 19 SM Parameters | Rank on the 19 SM Parameters |
|---|---|---|---|
| **Strict whole law** (Bulk + $n_s$ 5D strands + 4D special points $p_T, q_{Th}$) | **$> 100$ real** at leading order ($\infty$ in 7D EFT) | $L$; $g_{7,\parallel}, g_{7,\text{mix}}, g_{7,\perp}$; $g_{3,a}, g_{2,a}, g_{1,a}$ & $g_{k,q}$ (**3** net gauge couplings); $\theta_{5,p_T}, \theta_{3,q}$ + $\arg(\kappa_u\kappa_d)$ (**1** net $\bar\theta_{\text{QCD}}$); bulk + strand/point $m_H^2, \lambda_H$ (**2** net $v_{\text{EW}}, \lambda_H$); bulk $\kappa_{u,d,e}$ + $60 n_s$ complex strand Yukawas + strand kinetic $Z_f$ + point Yukawas (**13** net flavor params); plus $\Lambda_{\text{UV}}$ & EFT tower | **`19 / 19`** (`0` fixed) |
| **Bulk-only, Board `E14`** (3 literal copies + `B2074` doubling, strands/points artificially zeroed) | **`17` real** tree-level (**`18`** w/ RG) [+ KK velocities & EFT] | $L$ & $\mu_H^2$ ($v_{\text{EW}}$ + RG scale $vL$); $\lambda_7$ ($\lambda_H$); $g_{7,\parallel}$ ($g_{\text{GUT}}$); 3 arbitrary $3\times 3$ complex matrices $Y_u, Y_d, Y_e$ (**13** flavor + **1** $\arg\det(Y_u Y_d) \to \bar\theta_{\text{QCD}}$) | **`17 / 19`** UV (`18 / 19` RG) |
| **Bulk-only, `B2080`+`B2084` best case** (3 waves + `B2074` doubling + discrete real $\hat v$ + volume coupling granted, strands/points artificially zeroed) | **`7` real** tree-level (**`8`** w/ RG) [+ KK velocities, extra 3HDM quartics, $\kappa_\nu, M_R$, EFT] | 1. $L$ (size $\leftrightarrow$ $v_{\text{EW}}$ / $M_{\text{KK}} = 1/L$)<br>2. $\mu_H^2$ (bulk Higgs mass $\leftrightarrow$ $v_{\text{EW}}$; with $L$ gives free $v_{\text{EW}}$ & free $t = \ln(1/(Lv_{\text{EW}}))$)<br>3. $\lambda_7$ (bulk Higgs quartic $\leftrightarrow$ $\lambda_H = m_H^2/(2v^2)$)<br>4. $g_{7,\parallel}$ (bulk gauge coupling $\leftrightarrow$ $g_{\text{GUT}}$)<br>5. $|\kappa_u|$ (up Yukawa prefactor $\leftrightarrow$ $y_t$)<br>6. $|\kappa_d|$ (down Yukawa prefactor $\leftrightarrow$ $y_b$)<br>7. $|\kappa_e|$ (lepton Yukawa prefactor $\leftrightarrow$ $y_\tau$, independent of $|\kappa_d|$ by `B2074`!)<br>8. $\arg(\kappa_u\kappa_d)$ (rephasing-invariant chiral phase $\leftrightarrow$ $\bar\theta_{\text{QCD}}$!) | **`7 / 19`** UV (`8 / 19` RG) |

*(Note on `v_EW` and `L`, verified in Test 4 per Guardrail 5: even if `B2084`'s "discrete value" fixed the dimensionless product $v_{\text{EW}} \cdot L = c_v$ — not just the unit direction $\hat v$ — rescaling $L \to \alpha L$, $g_7^2 \to \alpha^3 g_7^2$ keeps $g_4$ invariant while rescaling $v_{\text{EW}} \to \alpha^{-1} v_{\text{EW}}$. Thus $v_{\text{EW}}$ is **always free** while $L$ is free; fixing $v_{\text{EW}} L$ would at most eliminate the 8th RG parameter $t = \ln(1/(L v_{\text{EW}}))$.)*

---

## 3. If Everything Went Well, How Many of the 19 Could Come Out?

### 3.1 Under the Strict Whole Law (Bulk + Strands + Special Points): **`0 of 19`**
Every one of the 19 SM parameters is shifted by an independent unforbidden constant on the 5D $h$-strands and/or 4D special points:
- Gauge couplings $(g_1, g_2, g_3)$: freed by strand/point $g_{3,a}, g_{2,a}, g_{1,a}$ (`0 of 3`).
- Strong CP $\bar\theta_{\text{QCD}}$: freed by $T$-even 4D special-point $\theta_{5,p_T}, \theta_{3,q}$ and complex Yukawa phases (`0 of 1`).
- Higgs $(v_{\text{EW}}, \lambda_H)$: freed by $L$, bulk/strand/point $m_H^2$ and $\lambda_H$ (`0 of 2`).
- Fermion masses & CKM (13): freed by the 14 $O(2)_\perp$-even strand Yukawa couplings per sector (rank `9/9` on $3\times 3$ matrices $Y_u, Y_d, Y_e$ even on 1 strand, Test 2) + strand kinetic matrices (`0 of 13`).

### 3.2 Under the Stripped Bulk-Only Best Case (All Strand & Point Terms Artificially Set to Zero, `B2080`+`B2084` Granted)
If one *forbids by fiat* every 5D-strand and 4D-special-point operator AND replaces board `E14` with `B2080` 3-wave matter + `B2074` doubling + `B2084` discrete real $\hat v$ + volume coupling $N''(\hat v)$, then **`12 of 19`** come out at $1/L$ (**`11`** if $\delta_{\text{CKM}}$ is counted undefined rather than fixed when $\theta_{ij} = 0$; **`11`/`10`** with 1-loop RG running when $v_{\text{EW}} L$ is free):

| Sector | Fixed Parameter(s) | Count | What It Comes Out Of |
|---|---|---|---|
| **Gauge** (3) | $g_1/g_2 = 1$, $g_2/g_3 = 1$ | **2** at $1/L$ (**1** w/ RG if $vL$ free) | Bulk $SU(5)$ gauge unification ($g_1 = g_2 = g_3 = g_{\text{GUT}}$); with RG & free $t = \ln(1/(Lv))$, only 1 combination $(b_2-b_3)\alpha_1^{-1}+(b_3-b_1)\alpha_2^{-1}+(b_1-b_2)\alpha_3^{-1} = 0$ survives. |
| **Within-sector mass ratios** (6) | $m_u/m_c$, $m_c/m_t$, $m_d/m_s$, $m_s/m_b$, $m_e/m_\mu$, $m_\mu/m_\tau$ | **6** (only **2** distinct numbers!) | All 6 equal the **same 2** eigenvalue ratios $(|\lambda_1|/|\lambda_2|, |\lambda_2|/|\lambda_3|)$ of the real symmetric Hessian $N''(\hat v)$ from `B2084` §4 (verified in Test 3). |
| **CKM mixing** (4) | $|V_{us}| = 0$, $|V_{cb}| = 0$, $|V_{ub}| = 0$, ($J_{\text{CP}} = 0$; $\delta_{\text{CKM}}$ undefined) | **4** (or **3** w/o $\delta_{\text{CKM}}$) | Because $Y_u = \kappa_u N''(\hat v)$ and $Y_d = \kappa_d N''(\hat v)$ are proportional to the same real symmetric matrix, $V_{\text{CKM}} = I_3$ (Test 3). |
| **Total (bulk-only best case)** | | **`12` of 19** (`11` w/o $\delta$; `11`/`10` w/ RG) | *(Note: if $\hat v \in \mathbb{C}^3$ were somehow discrete & complex, Test 3 proves $N''(v)$ and $N''(v^*) = N''(v)^*$ STILL force identical mass ratios across $u, d, e$, while giving a fixed symmetric unitary $V_{\text{CKM}} = U^\dagger U^*$ with $J_{\text{CP}} \neq 0$ — still **`12` of 19** at $1/L$!)* |

*(Under board `E14`'s 3 literal copies, even bulk-only gives ONLY **`2 of 19`** at $1/L$ [`1` with RG]: just the gauge ratios $g_1/g_2, g_2/g_3$!)*

---

## 4. How Many Does the Plain Theory Get As Well, With No History?

In **Plain 4D $SU(5)$** (`B2082`: 3 copies of $\mathbf{10} \oplus \overline{\mathbf{5}}$, 1 Higgs $\mathbf{5}_H$, broken to $G_{\text{SM}}$ at $M_{\text{GUT}}$, NO history, NO orbifold strands/points, NO `B2074` doubling), verified via Haar-invariant Jacobian rank in Test 3:

- **At the UV matching scale ($M_{\text{GUT}}$): `5 of 19` fixed** (Jacobian rank `14 / 19`):
  1. $g_1 / g_2 = 1$,
  2. $g_2 / g_3 = 1$ (**2** gauge ratios from $SU(5)$),
  3. $m_d / m_e = 1$,
  4. $m_s / m_\mu = 1$,
  5. $m_b / m_\tau = 1$ (**3** mass ratios from $Y_e = Y_d^T$; note $Y_u = Y_u^T$ imposes 0 constraints on the 19 SM parameters).
- **With 1-loop RG running and free $M_{\text{GUT}}/v_{\text{EW}}$: `4 of 19` fixed** (Jacobian rank `15 / 19`):
  - **1** low-energy gauge relation + **3** mass ratios ($m_d/m_e, m_s/m_\mu, m_b/m_\tau$).
- **Overlap with the closed-history bulk-only best case:**
  - Plain $SU(5)$ gets **all `2` gauge ratios** (`1` with RG) AND **`2` of the `6` within-sector ratios** ($m_d/m_s = m_e/m_\mu$ and $m_s/m_b = m_\mu/m_\tau$, which follow from $m_d/m_e = m_s/m_\mu = m_b/m_\tau$), **PLUS** plain $SU(5)$ gets **$m_b / m_\tau = 1$**, which the closed history **LOSES** because `B2074` doubling splits $\kappa_d$ from $\kappa_e$!

---

## 5. The Road's Own Ceiling — And Which of the 19 It Can Never Give

### 5.1 The Road's Own Ceiling
1. **Strict whole-law ceiling (with unforbidden 5D-strand and 4D-special-point terms):**
   - **Closed history:** **`0 of 19`**
   - **Plain $SU(5)$:** **`5 of 19`** at $M_{\text{GUT}}$ (**`4 of 19`** with RG running)
   - **Net ceiling of the road over plain $SU(5)$:** **`-5`** (`-4` with RG) — **strictly lower than the plain theory**, because orbifold breaking on codimension-2 strands and codimension-3 special points introduces $G_{\text{SM}}$-only counterterms that destroy $SU(5)$ unification itself.
2. **Board-literal bulk-only ceiling (`E14` 3 copies + `B2074` doubling, strands/points suppressed):**
   - **Closed history:** **`2 of 19`** at $1/L$ (**`1 of 19`** with RG) — **net `-3`** below plain $SU(5)$ (loses $Y_e = Y_d^T$ to `B2074` doubling!).
3. **Absolute bulk-only fantasy ceiling (strands & points suppressed by fiat + `B2080` 3-wave matter + `B2084` discrete real $\hat v$ + volume coupling granted at `+11` choices):**
   - **Closed history:** **`12 of 19`** at $1/L$ (**`11`** without undefined $\delta_{\text{CKM}}$; **`11`/`10`** with RG if $vL$ free) — a **net `+7`** (`+6` without $\delta$) above plain $SU(5)$'s `5` (gains `+4` independent mass ratios from $N''(\hat v)$ + `+4` [`+3`] trivial CKM zeros $V_{\text{CKM}} = I_3$, while **losing `-1`** [$m_b/m_\tau$] to `B2074` doubling!).

### 5.2 Which of the 19 the Closed-History Road Can **NEVER** Give
- **Under the strict whole law:** **All `19 of 19`.**
- **Even in the absolute strand-free, point-free, bulk-only `B2080`+`B2084` best case — `7` (`8` with RG) hard-unreachable parameters that the road can NEVER give:**
  1. **`v_EW`** (electroweak / Higgs VEV scale) — both $\mu_H^2$ and the history's size $L$ are free (even fixing $v_{\text{EW}} L$ trades 1-for-1 with free $L$, Test 4).
  2. **`lambda_H`** (Higgs quartic / $m_H/v_{\text{EW}}$) — `B2084`'s volume coupling fixes only the Yukawa cubic tensor, never the bulk scalar quartic(s) $\lambda_k$.
  3. **`g_GUT`** (overall gauge coupling strength) — bulk 7D gauge coupling $g_{7,\parallel}$ is a free constant in the action.
  4. **`theta_bar_QCD`** (strong CP angle) — even with $\theta_{5,p_T} = \theta_{3,q} = 0$, the bulk Yukawa phase $\arg(\kappa_u \kappa_d)$ is rephasing-invariant and shifts $\bar\theta_{\text{QCD}}$ by $3\arg(\kappa_u \kappa_d)$ (Test 1 & Test 3).
  5. **`y_t`** (overall up-quark Yukawa scale) — free bulk constant $|\kappa_u|$ in front of $N''(\hat v)$.
  6. **`y_b`** (overall down-quark Yukawa scale) — free bulk constant $|\kappa_d|$ in front of $N''(\hat v)$.
  7. **`y_tau`** (overall charged-lepton Yukawa scale) — free bulk constant $|\kappa_e|$, **independent of $|\kappa_d|$** due to `B2074` doubling ($\overline{\mathbf{5}}_+ \mathbf{10}_- \overline{\mathbf{5}}_{H^*}$ vs. $\mathbf{10}_+ \overline{\mathbf{5}}_- \overline{\mathbf{5}}_{H^*}$, Test 1).
  *(Plus: with RG running and free $v_{\text{EW}} L$, the running log $t = \ln(1/(L v_{\text{EW}}))$ absorbs 1 of the 2 gauge-coupling relations, leaving `8` free parameters. And structurally, even in the bulk-only limit with real discrete $\hat v$, the road can never produce a **non-trivial** $V_{\text{CKM}} \neq I_3$ or **distinct** intra-sector hierarchies between $u, d, e$, because all three sectors inherit the exact same Hessian $N''(\hat v)$.)*

0 of 19.
