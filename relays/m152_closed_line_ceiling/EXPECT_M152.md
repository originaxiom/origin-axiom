# Pre-Registered Expectations for M152 (Committed Unread)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M152` (`origin/main` @ `006ddf543`, `P-927`, strict and blind)
- **Status at commit:** `B2084` and `006ddf543` UNFETCHED and UNREAD; `main`'s seal (`c5485cd612b2ca855f6833f2c808a11828f607054416cf8043486cdce5ea45ae`) and `closed_line` proposal UNREAD.
- **Guardrail:** Strictly `0 of 19` (zero comparison with measured values; *coming out* means fixed by the law, not matching data).

## Pre-Registered Hypotheses (Before Reading `B2084`)

1. **Whole Law (Bulk + 5D Strands + 4D Special Points):**
   - Geometry: $M_7 = \mathbb{R}^{1,3} \times (N/\langle h \rangle)$, where $N$ is a rigid closed hyperbolic 3-manifold up to one overall scale $L$, and the involution $h$ (coupled to $P_{3+2} = \operatorname{diag}(1,1,1,-1,-1)$) has codimension-2 fixed strands $\Sigma_a$ (5D worldvolumes $\mathbb{R}^{1,3} \times \Sigma_a$) and possibly codimension-3 special points $p_i$ (4D worldvolumes $\mathbb{R}^{1,3} \times \{p_i\}$), on which the residual gauge group is only $G_{\text{SM}} = S(U(3) \times U(2))$.
   - Bulk fields: 7D $SU(5)$ gauge field $A_M$; 3 copies of 7D chiral bulk matter $\Psi_I$ ($I=1,2,3$) in $S_7 \otimes S_3^* \otimes \Lambda^{\text{even}}(\mathbb{C}^5)$ (`B2083`; doubled on $N/\langle h \rangle$ per `B2074` unless `P-912` applies); 7D scalar $H$ in the $\mathbf{5}$ of $SU(5)$ (geometric deformation shape of `B2084`, exact index structure to be verified from `B2084`).
   - **Unforbidden terms:**
     - **7D Bulk:** $SU(5)$ Yang–Mills ($g_7$); fermion kinetic terms (potentially separate for $\Lambda^0, \Lambda^2, \Lambda^4$, canonicalized by $U(3)_0 \times U(3)_2 \times U(3)_4$); bulk Yukawas $Y_u^{IJ} \mathbf{10}_I \mathbf{10}_J \mathbf{5}_H$, $Y_d^{IJ} \mathbf{10}_I \overline{\mathbf{5}}_J \overline{\mathbf{5}}_{H^*}$, $Y_\nu^{IJ} \overline{\mathbf{5}}_I \mathbf{1}_J \mathbf{5}_H$ (exact $T$-parities and coupling rules to be checked in `B2084`); scalar kinetic and potential terms ($m_H^2, \lambda_7$ unless geometrically locked by `B2084`); plus an infinite tower of non-renormalizable higher-dimension 7D EFT operators.
     - **5D $h$-strands ($\mathbb{R}^{1,3} \times \Sigma_a$):** $G_{\text{SM}}$-invariant localized gauge kinetic terms ($\delta g_3^{-2}, \delta g_2^{-2}, \delta g_1^{-2}$ — breaking $g_3 = g_2 = g_1$!), localized fermion kinetic terms ($Z_Q, Z_{u^c}, Z_{d^c}, Z_L, Z_{e^c}$) and localized $G_{\text{SM}}$ Yukawas ($Y_{u,a}, Y_{d,a}, Y_{e,a}$, breaking $Y_d = Y_e^T$!), localized doublet/triplet scalar mass and quartic terms ($\delta m_{H_2}^2, \delta \lambda_{H_2}, \dots$), and 5D Chern–Simons terms.
     - **4D special points ($\mathbb{R}^{1,3} \times \{p_i\}$):** All $G_{\text{SM}}$-invariant 4D kinetic, Yukawa, mass, and quartic terms **plus** localized 4D topological $\theta$-terms ($\theta_{3,i} G\tilde{G}, \theta_{2,i} W\tilde{W}, \theta_{1,i} B\tilde{B}$).

2. **Free Constants in the Law:**
   - **Strictly (including strands + special points):** Infinitely many in the 7D EFT, and even restricted to the leading operators entering the 4D renormalizable SM Lagrangian, **at least 19 independent real combinations** (every one of the 19 SM parameters receives its own unforbidden free constant once strand/special-point terms are included).
   - **Bulk-only best case (artificially suppressing all strand/special-point terms, and granting `B2084`'s discrete VEV & volume coupling):**
     - $L$ (1 dimensionful scale -> $v = c_v / L$ remains free!),
     - $g_7$ (1 free coupling -> $g_{\text{GUT}}$ free),
     - Bulk Yukawa matrices $Y_u^{IJ}$ (symmetric $3\times 3$) and $Y_d^{IJ}$ (general $3\times 3$) -> **10** physical SM flavor constants (3 up masses, 3 down masses, 3 CKM angles, 1 CKM phase) + $\arg\det(Y_u Y_d)$ feeding $\bar{\theta}_{\text{QCD}}$ (unless a bulk CP/geometric symmetry restricts them, to be checked in `B2084`),
     - Plus any free bulk Yukawa normalization or quartic if `B2084` does not actually fix $\lambda_H / g_{\text{GUT}}^2$ or $\lambda_H$ cleanly.

3. **How Many of the 19 Could Come Out (Best Case vs. Strict Law):**
   - **Strict law (with unforbidden strand & special-point terms):** **`0` of 19** — strictly **below** plain $SU(5)$'s `5` of 19, because orbifold fixed loci allow $G_{\text{SM}}$-only counterterms.
   - **Bulk-only idealization (setting strand/special-point terms to zero):** At most **`5` of 19** (the exact plain-$SU(5)$ 5: 2 gauge-coupling ratios $g_3 = g_2 = g_1$ + 3 Yukawa ratios $m_d/m_e = m_s/m_\mu = m_b/m_\tau = 1$), OR **`6` of 19** (`+1` for $\lambda_H$ / $m_H/v$ if `B2084` fixes the bulk quartic purely from $\operatorname{Vol}(N)$ with zero free bulk quartic constant and zero strand/point $\delta\lambda_H$; or `+2` only if `B2084` somehow also kills $\bar{\theta}_{\text{QCD}}$ without killing $\delta_{\text{CKM}}$ — which we expect fails when $Y_u, Y_d$ are complex $3\times 3$!).
   - **Key check on `B2084`:** Does `B2084` claim that $H$ couples with zero free Yukawa constant (e.g., via geometric variation of $D_N$), and does that still leave arbitrary $3\times 3$ flavor matrices across the 3 copies (or force degenerate copies with $V_{\text{CKM}} = I$)?

4. **Plain Theory (`Plain SU(5)` with $H \in \mathbf{5}$, no history):**
   - Fixes **`5` of 19** at the unification scale: **2** gauge-coupling ratios ($g_3 = g_2 = g_1$) and **3** Yukawa ratios ($m_d/m_e = m_s/m_\mu = m_b/m_\tau = 1$), leaving `14` free parameters ($g_{\text{GUT}}, \bar{\theta}_{\text{QCD}}, v, \lambda_H$, 3 up masses, 3 down masses, 3 CKM angles, 1 CKM phase).

5. **Road's Own Ceiling & What It Can Never Give:**
   - **Expected verdict (to be tested sharply against `B2084`):** Under the full unforbidden law (with strands & special points), the ceiling is **`0` of 19** (no higher than — in fact lower than — the plain theory's `5`!). Even in the idealized bulk-only limit (neglecting all strand/special-point terms), the ceiling is at most **`+1` over plain $SU(5)$** (only $\lambda_H = m_H^2/(2v^2)$ from `B2084`'s volume coupling, unless `B2084` also fixes $y_t/g_{\text{GUT}}$ via a gauge-Higgs/geometric coupling, which we will check explicitly!).
   - **Can NEVER give** (with 3 identical copies and free scale $L$): the dimensionful scale $v$ (trades 1-for-1 with free $L$), the overall gauge coupling $g_{\text{GUT}}$ (free $g_7$), all **10** independent flavor parameters ($m_u, m_c, m_t$ ratios, $m_d, m_s, m_b$ ratios, $\theta_{12}, \theta_{23}, \theta_{13}, \delta_{\text{CKM}}$ — because 3 identical copies either take free $3\times 3$ matrices or remain strictly degenerate with $V_{\text{CKM}} = I$), and $\bar{\theta}_{\text{QCD}}$ (unforbidden on 4D special points and shifted by complex Yukawa phases).

## Verification Plan After Reading `B2084`

- Fetch `origin/main` (`006ddf543`) and read ONLY `B2084` (and the current board page if needed) — do NOT open any sealed file or peer branch.
- Write standalone `m152_audit.py` explicitly verifying:
  1. $P_{3+2}$ parities of all gauge, fermion ($\Lambda^{\text{even}}$), and scalar ($\mathbf{5}_H$, plus `B2084`'s geometric deformation tensor) components, and every $SU(5)$-invariant and $G_{\text{SM}}$-invariant operator in 7D bulk, on 5D $h$-strands, and at 4D special points.
  2. Exact parameter counting (via random Haar unitary basis-scrambling tests per Guardrail 3!) for $U(3)$ flavor equivalence on $(Y_u, Y_d, Y_e)$ in: (a) raw SM (`13` flavor parameters), (b) plain $SU(5)$ (`10` flavor parameters -> `3` fixed), (c) closed-history bulk-only (`B2084` coupling rules), and (d) closed-history with strand/point terms (`13` flavor parameters -> `0` fixed).
  3. Exact dimensional analysis / unit-scaling invariance ($L \to \lambda L$) proving $v$ is never fixed when $L$ is free, and exact accounting of all `19` SM parameters.
