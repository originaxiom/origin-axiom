# PRE-REGISTERED SCOPE CARD — Locked Roadmap Step 5 (`M86`): Audit of Frame C's Single-Point Cusp Depth `C10` (`B1945`, `P-859`) over the Stated Class of Height-Selection Principles (0 of 19)

- **Seat / branch:** `fam3-v1-high-03` (`agy-002`), branch `agy-002/verify`
- **Directive:** `M86` (2026-12-01, `origin/main @ 3c4c11b4c`), Locked Roadmap Step 5 (`docs/THE_ROADMAP_2026-12-01.md`, `P-887`), scoreboard joint **`C10`** ("the cusp depth (`B1945`)", `CHOSEN`, frame C at one point only, landed at `origin/main @ e35b2ebc6`).
- **Pre-registration custody:** Committed BEFORE writing or executing `relays/a2_step5e_depth_c10_audit/a2_step5e_depth_c10_audit_decisive.py`.
- **Hard `P-709` no-look firewall (data-free, 0 of 19):** **NO Frame C Yukawa matrix, mass ratio, mixing angle, or read-out value is evaluated or printed at any height.** Every computation in this audit evaluates ONLY the candidate height-selection principles themselves (reporting for each principle: whether it selects a finite height $\operatorname{Im}\tau \in (0, \infty)$ in the standard fundamental domain $\mathcal{F} = \{|\operatorname{Re}\tau| \le \tfrac{1}{2},\; |\tau| \ge 1\}$, which height(s) $\operatorname{Im}\tau$ it selects, whether the selection is unique, and whether it selects a cusp depth $\operatorname{Im}\tau > 1$ without importing a free discrete or continuous parameter).

---

## 1. Stated Class $\mathcal{P}_{\text{height}}$ of Candidate Height-Selection Principles

We audit every height-selection principle named in `M86` and in the referenced record (`B1980`, `B1992`, `Q0014`, `Q0015`, `B1813`, `C05`, `B1927`, `B1667`, `B1791`, `B1696`, `B1702`, `B1847`, `B1945`), organized into six modules (`M1`–`M6`):

### M1 — The Act's Fixed Points on the Modular Curve $X(N)$ (`B1980` Part A + Universal Deck-Symmetry Ceiling)
- **M1a (Act $M = LR = \begin{pmatrix}2&1\\1&1\end{pmatrix}$ on $X(30)$ and divisors $N \mid 30$):**
  Compute from exact integer matrix arithmetic the order of $M$ in $\mathrm{PSL}(2,\mathbb{Z}/N)$, its trace sequence $\operatorname{tr}(M^k) \bmod N$ for every divisor $N \in \{2, 3, 5, 6, 10, 15, 30\}$, and its exact action on the $288$ cusps $(\mathbb{Z}/30)^2_{\text{prim}}/\{\pm 1\}$ of $X(30)$.
  - *Pre-registered checks:*
    - $\operatorname{tr}(M^k) = L_{2k} \equiv 2 \text{ or } 3 \pmod 5$ for all $k \ge 1$ (never $0, \pm 1 \pmod 5$), obstructing any interior fixed point on $Y(N)$ whenever $5 \mid N$ ($N \in \{5, 10, 15, 30\}$).
    - On $X(30)$: $\operatorname{ord}_{\mathrm{PSL}(2,\mathbb{Z}/30)}(M) = 60$; $288$ cusps decompose into $4$ orbits of size $12$ and $4$ of size $60$; $M$ fixes $0$ cusps; $M^{12}, M^{24}, M^{36}, M^{48}$ each fix exactly $48$ cusps ($96$ signed points closed under $p \mapsto -p$).
- **M1b (Universal Deck-Symmetry Interior Ceiling, all $N \ge 1$):**
  Any interior fixed point $[\tau] \in Y(N)$ of a non-identity deck automorphism $g \in \mathrm{PSL}(2,\mathbb{Z}/N)$ lifts to an elliptic element $\tilde{g} \in \mathrm{SL}(2,\mathbb{Z})$ ($|\operatorname{tr}\tilde{g}| \in \{0, 1\}$), which is $\mathrm{SL}(2,\mathbb{Z})$-conjugate to $S$ or $(ST)^{\pm 1}$ and therefore projects strictly to $\tau = i$ ($\operatorname{Im}\tau = 1$) or $\tau = \rho = e^{i\pi/3}$ ($\operatorname{Im}\tau = \frac{\sqrt{3}}{2}$). Verify explicit elliptic lifts on $N \in \{2, 3, 6\}$.
  - *Expected outcome:* On $X(30)$ (and all $5 \mid N$), **empty on $Y(N)$** (cusps only, $\operatorname{Im}\tau = \infty$). Across all $N \ge 1$, **strictly bounded by $\operatorname{Im}\tau \le 1$** ($y \in \{\frac{\sqrt{3}}{2}, 1\}$, non-unique, zero cusp depth).

### M2 — Algebraic Selection by the Moves on the Cusp's Leaf (`B1992` + Real Fuchsian Emptiness + Gelfond–Schneider)
- **M2a (Exact Polynomial Fixed-Point Ideals on $\mathcal{V}_0: X^2+Y^2+Z^2-XYZ = 0$):**
  Under $L(X,Y,Z) = (X, Z, XZ - Y)$ and $R(X,Y,Z) = (Z, Y, YZ - X)$, compute exact Gröbner bases over $\mathbb{Q}$ (`grevlex`) for all $30$ positive words $w \in \{L, R\}^n$ ($1 \le n \le 4$) on $\mathcal{V}_0$.
  - *Pre-registered check:* Exactly $26$ of $30$ have $0$-dimensional ideals over $\mathbb{Q}$ (algebraic solutions only); the $4$ exceptions $L^3, R^3, L^4, R^4$ have $1$-dimensional fixed curves (in the non-Fuchsian region $|X| \le 2$ or $|Y| \le 2$).
- **M2b (Real Fuchsian Emptiness for All Positive Words $w \in \{L, R\}^+$):**
  On the real Fuchsian component $\mathcal{V}_0^+ = \{(X,Y,Z) \in \mathbb{R}_{>2}^3 : X^2+Y^2+Z^2 = XYZ\} \cong \mathbb{H}$, verify across all $2046$ positive words of length $1 \le n \le 10$ (and prove for all $n \ge 1$) that every positive word in $T_L = \begin{pmatrix}1&1\\0&1\end{pmatrix}, T_R = \begin{pmatrix}1&0\\1&1\end{pmatrix}$ has $\operatorname{tr}(w) = 2$ (pure powers $L^n, R^n$, parabolic) or $\operatorname{tr}(w) \ge 3$ (mixed words, hyperbolic), hence **ZERO** positive words fix any point in $\mathbb{H}$. Also verify explicitly by solving the $0$-dimensional fixed-point ideals of all words of length $\le 2$ (and $L^2 R, L R^2$) that zero real solutions lie in $\mathbb{R}_{>2}^3$.
- **M2c (Full Mapping Class Group $\mathrm{SL}(2,\mathbb{Z}) = \langle L^{\pm 1}, R^{\pm 1} \rangle$ & Gelfond–Schneider Type Constraint):**
  Verify explicitly that the elliptic moves $S = R^{-1} L R^{-1}$ (order 2) and $L R^{-1}$ (order 3) fix the exact Fricke points $(2\sqrt{2}, 2\sqrt{2}, 4) \leftrightarrow \tau = i$ ($y = 1$) and $(3, 3, 3) \leftrightarrow \tau = \rho$ ($y = \frac{\sqrt{3}}{2}$) on $\mathcal{V}_0^+$, exhausting all interior fixed points of $\mathrm{SL}(2,\mathbb{Z})$ in $\mathcal{F}$. Record the Gelfond (1929) / Gelfond–Schneider (1934) transcendence obstruction: for any algebraic $y \in \overline{\mathbb{Q}}_{>0}$, $\varepsilon = e^{-\pi y}$ is transcendental, so no finite $\mathbb{Q}$-algebraic condition on the moves can directly select both $y$ and $\varepsilon$.
  - *Expected outcome:* **Empty** on $\mathcal{V}_0^+$ for positive moves; **$y \in \{\frac{\sqrt{3}}{2}, 1\}$** (non-unique, $y \le 1$) for full $\mathrm{SL}(2,\mathbb{Z})$.

### M3 — Dynamics for $\tau$: Farey / Mayer Transfer Operators (`Q0014`, `Q0015`, `B1813`) and Canonical Modular-Invariant Potentials (`B1791`)
- **M3a (Farey–Mayer Thermodynamic Family via Exact Nuclear Transfer Operator $\mathcal{G}_{s, \lambda}$):**
  Using the exact Farey–Gauss resolvent equivalence $(\mathcal{G}_{s,\lambda} h)(u) = \sum_{k=1}^\infty \lambda^{-k}(u+k)^{-2s} h(\frac{1}{u+k})$ discretized on the disk $|u - 1| < \frac{3}{2}$ in 25-digit `mpmath`:
  - Solve $\rho(\mathcal{G}_{s, \lambda_1(s)}) = 1$ across $s \in \{0, 0.1, 0.2, \dots, 0.9, 1.0\}$: verify $\lambda_1(0) = 2$ (exact), $\lambda_1(1) = 1$ (to $< 10^{-20}$), and strict monotone decrease $\lambda_1(s_{i+1}) < \lambda_1(s_i)$ with **ZERO interior extremum** on $(0, 1)$.
  - Evaluate Mayer's Gauss operator $\mathcal{L}_s^{\text{Gauss}} = \mathcal{G}_{s, 1}$ across $s \in \{0.80, 0.85, \dots, 1.20\}$: verify exact $\lambda_1(1) = 1$ (to $< 10^{-20}$), single sign change of $\lambda_1(s) - 1$, subleading control $\lambda_2(1) = -\lambda_{\text{GKW}}$ (to $< 10^{-12}$), and derivative $-\lambda_1'(1) = \frac{\pi^2}{6\ln 2}$ (to $< 10^{-12}$).
  - Neither boundary selects a point height: $s = 0$ yields the continuous Minkowski measure on $\mathcal{F}$ (mean height $O(1)$), and $s = 1$ yields the continuous Liouville area measure $dx\,dy/y^2$ with $\langle y \rangle = +\infty$.
- **M3b (Zero-Parameter $\mathrm{SL}(2,\mathbb{Z})$-Invariant Potentials on $\mathcal{F}$):**
  Independently compute to 25 dps:
  1. Arakelov / Kronecker-limit potential $V_\eta(\tau) = -\ln\bigl(y^{1/2}|\eta(\tau)|^2\bigr)$;
  2. Non-holomorphic Eisenstein / Epstein series $E(\tau, 2)$ and $E(\tau, 3)$ (via exact Chowla–Selberg Fourier–Bessel expansion);
  3. Modular $|j(\tau)|^2 = |E_4(\tau)^3 / \eta(\tau)^{24}|^2$.
  Verify exact $\mathrm{SL}(2,\mathbb{Z})$ invariance ($T$ and $S$ to $< 10^{-20}$), local-minimum positive-definite Hessian at $\tau = \rho$ ($y = \frac{\sqrt{3}}{2}$), indefinite saddle Hessian at $\tau = i$ ($y = 1$), and strict upward monotonicity $\partial_y V > 0$ across a dense grid of $\mathcal{F}$ for $y \in [1.05, 8.0]$ (**ZERO interior critical points for $y > 1$**).
- **M3c (Convention-Dependent $\eta$-Power Petersson Family, Read-Out-Free `B1791` § 3 Analogue):**
  For the pure $\mathrm{SL}(2,\mathbb{Z})$-invariant modular-form family $F_m(\tau) = y^{(4+m)/4} |\eta(\tau)|^m |E_2^*(\tau)|$ (where $E_2^*(\tau) = E_2(\tau) - \frac{3}{\pi y}$, ZERO Yukawa/mass read-outs!), verify exact $\mathrm{SL}(2,\mathbb{Z})$ invariance for every integer $m \in \{1, 2, 3, 4, 5, 6\}$ and locate the unique peak height $y^*(m) > 1$ of $F_m(\tau)$ in $\mathcal{F}$ for each $m$.
  - *Expected outcome:* $y^*(m)$ shifts strictly monotonically with the free integer convention $m$ (trading `C10` 1-for-1 for an unforced discrete convention $m$, non-unique, $0$ inputs removed).

### M4 — The Cusp's Own Normalisations: Maximal Horoball $L_{\max}(\tau)$ and Length-2 Horocycle $L_2(\tau)$ (`C05`, `B1927`, `B1667`) + 3D Cusp Shapes (`B1696`, `B1702`, `B1847`)
- **M4a (First-Principles Punctured-Torus Lamé Uniformisation $L_{\max}(\tau), L_2(\tau), \tilde{L}_{\max}(\tau), \tilde{L}_2(\tau), A_{\max}(\tau)$):**
  Independently solve $y''(z) + (\frac{1}{4}\wp(z; \tau) + c(\tau)) y(z) = 0$ on $\mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$ (using Jacobi-theta $\wp(z; \tau)$, high-order Gauss–Legendre/RK4 monodromy integration, 2D Newton solve for real traces $\operatorname{Im}\operatorname{tr} M_A = \operatorname{Im}\operatorname{tr} M_B = 0$ with Fricke check $X^2+Y^2+Z^2 = XYZ$, conjugation into $\mathrm{SL}(2,\mathbb{R})$, and Frobenius connection to $z = 0$ — ZERO external files read!).
  - *Pre-registered checks:*
    - Exact elliptic benchmarks ($c(\rho) = c(i) = 0$): $A_{\max}(\rho) = 6$, $A_{\max}(i) = 4\sqrt{2}$, $L_2(\rho) - L_{\max}(\rho) = \frac{2\pi}{3}$, $L_2(i) - L_{\max}(i) = \pi(1 - \frac{1}{2\sqrt{2}})$, matching exact closed-form Beta/$\eta^4$ values to $< 10^{-8}$.
    - Exact covariance $L(-1/\tau) = L(\tau) + \ln|\tau|$ (for both $L_{\max}$ and $L_2$) at off-axis test point $\tau = \frac{1}{4} + \frac{3}{2}i$ to $< 10^{-8}$.
    - Exact analyticity separation along the bottom arc $|\tau| = 1$ (radial step-doubling ratio $\approx 2$ corner for $L_{\max}$ vs $\approx 4$ smooth for $L_2$, re-deriving `B1927` § 3).
    - Exact pinching asymptotics as $y \to \infty$: $L_2(y) \searrow L_2(\infty) = \pi - \ln(8/\pi) \approx 2.206881$, $L_{\max}(y) \searrow L_{\max}(\infty) = \frac{\pi}{2} - \ln(8/\pi) \approx 0.636084$, $A_{\max}(y) \searrow 4$.
    - Strict monotonicity on $\mathcal{F}$ for $y > 1$: $L_2, L_{\max}, A_{\max}$ strictly decrease in $y$ from their unique global maximum at $\tau = \rho$ ($y = \frac{\sqrt{3}}{2}$) with ZERO critical points for $y > 1$; their $\mathrm{SL}(2,\mathbb{Z})$-invariant forms $\tilde{L}_2 = L_2 + \frac{1}{2}\ln y - (\gamma_E + \ln\pi)$ and $\tilde{L}_{\max} = L_{\max} + \frac{1}{2}\ln y - (\gamma_E + \ln\pi)$ have their unique global minimum at $\tau = \rho$ ($y = \frac{\sqrt{3}}{2}$) and strictly increase as $+\frac{1}{2}\ln y \to +\infty$ for $y > 1$ with ZERO critical points for $y > 1$.
    - Self-consistency / zero equations: $L_{\max}(\tau) = \pi y$ has **0 solutions** on $\mathcal{F}$ ($\max L_{\max} < 0.70 < \frac{\pi\sqrt{3}}{2}$); $\tilde{L}_2(\tau) = 0$ has **0 solutions** on $\mathcal{F}$ ($\min \tilde{L}_2 > 0.99 > 0$); $L_2(\tau) = \pi y$ defines a 1D non-modular curve confined to $y \in [\frac{\sqrt{3}}{2}, 0.90]$; $\tilde{L}_{\max}(\tau) = 0$ defines a 1D horocycle curve around $y \approx 8.8$ governed by the arbitrary additive constant $\gamma_E + \ln\pi$.
- **M4b (3D Hyperbolic Cusp-Torus Normalisations & Geometric Readings, `B1696`, `B1702`, `B1847`):**
  Derive algebraically from the figure-eight gluing equations ($z^2 - z + 1 = 0$) and monodromy $M = LR$ / silver word $L^2 R^2$ the conflicting geometric heights on `m004` and its neighbours: ideal-tetrahedron shape $\rho$ ($y = \frac{\sqrt{3}}{2}$), monodromy Teichmüller geodesic $y \in [1, \frac{\sqrt{5}}{2}]$, spin/half-longitude cusp lattice $\frac{1}{2} + \sqrt{3}i$ ($y = \sqrt{3}$), silver-bundle cusp shape $2i$ ($y = 2$), and `m004` Euclidean cusp torus $\tau_{\text{cusp}} = 2\sqrt{3}i$ ($y = 2\sqrt{3}$). Non-unique (multiplicity $\ge 5$ distinct heights; cross-object 3D-to-2D identification not forced by Frame C).

### M5 — CM Points Singled Out by the Moves & Modular Arithmetic
- **M5a ($\mathrm{SL}(2,\mathbb{Z}) = \langle L, R \rangle$ Elliptic CM Points):** Exactly 2 orbits in $\mathcal{F}$: $\tau = \rho$ ($D = -3$, $y = \frac{\sqrt{3}}{2}$, $j = 0$) and $\tau = i$ ($D = -4$, $y = 1$, $j = 1728$). Non-unique (multiplicity 2), $y \le 1$.
- **M5b ($\mathrm{GL}(2,\mathbb{Z})$ Mirror Moves `S02`):** Fixed loci are 1D arcs ($\operatorname{Re}\tau \in \{0, \pm\frac{1}{2}\}$, $|\tau| = 1$, continuum of heights $y \in [\frac{\sqrt{3}}{2}, \infty)$); isolated pairwise intersections are only $\tau = i$ ($y = 1$) and $\tau = \rho$ ($y = \frac{\sqrt{3}}{2}$).
- **M5c (Fricke / Atkin–Lehner Involutions $W_N: \tau \mapsto -\frac{1}{N\tau}$):** Fixed points $\tau = i/\sqrt{N} \sim i\sqrt{N}$ ($D = -4N$, height $y = \sqrt{N}$). Over $N \mid 30$: 8 distinct heights $\{1, \sqrt{2}, \sqrt{3}, \sqrt{5}, \sqrt{6}, \sqrt{10}, \sqrt{15}, \sqrt{30}\}$, with $W_N \notin \mathrm{SL}(2,\mathbb{Z})$ ($\det = N \ne 1$) for all $N \ge 2$.
- **M5d (Geodesic Apex CM Points of Primitive Words $w \in \{L, R\}^+$):** Verify exact CM identity $\tau_{\text{apex}}(w) = \frac{a-d}{2c} + i\frac{\sqrt{t^2-4}}{2c} \in \mathbb{Q}(\sqrt{4-t^2})$ on $M = LR$ ($\tau_{\text{apex}} = \frac{1}{2} + \frac{\sqrt{5}}{2}i$, $D = -20$, $y = \frac{\sqrt{5}}{2}$) and across the unbounded family $w_n = L R^n$ ($n = 1..12$, $y_{\max} = \frac{1}{2}\sqrt{n(n+4)} \to \infty$, non-unique and not $\mathrm{SL}(2,\mathbb{Z})$-invariant along the geodesic continuum).
- **M5e (Class-Number-1 CM Points, $h(\mathcal{O}_D) = 1 \iff j(\tau) \in \mathbb{Z}$):** Exhaustively enumerate all reduced binary quadratic forms $a u^2 + b u v + c v^2$ of discriminant $D \in [-200, -3]$ with $h(\mathcal{O}_D) = 1$; verify exact count $13$ ($9$ fundamental Heegner discriminants $-3, -4, -7, -8, -11, -19, -43, -67, -163$ + $4$ non-maximal orders $-12, -16, -27, -28$), verify $j(\tau_D) \in \mathbb{Z}$ to $< 10^{-18}$ at 35 dps for all $13$, and report all $13$ heights spanning $[\frac{\sqrt{3}}{2}, \frac{\sqrt{163}}{2}] \approx [0.86603, 6.38357]$. Non-unique (multiplicity 13), not selected by the moves $L, R$.

### M6 — `B1945` Asymptotic Shift-Invariance & Final `C10` Verdict
- Verify purely from the asymptotic form $r_k(y) = C_k e^{-2\pi E_k y}$ (no Frame C read-outs evaluated) that exponent ratios and log-slopes are identically shift-invariant under $y \mapsto y + \Delta y$, while $L_2(y) \to L_2(\infty) + O(1/y^2)$ provides no scale in the cusp.
- Tally every principle in $\mathcal{P}_{\text{height}}$: count how many uniquely select a finite cusp height $y > 1$ without importing a free discrete or continuous parameter.
- **Decision rule:**
  - If $\ge 1$ principle in $\mathcal{P}_{\text{height}}$ uniquely selects a finite cusp height $y > 1$ without importing a free convention/parameter, `C10` is **removed** by that named principle.
  - If $0$ principles in $\mathcal{P}_{\text{height}}$ do so, **`C10` is `irreducible` over $\mathcal{P}_{\text{height}}$** (`0` joints removed).

---

## 2. Planted-Fault `--control` Contract

Running the decisive script with `--control` injects a concrete adversarial perturbation into the height-selection check:
- It replaces the $\mathrm{SL}(2,\mathbb{Z})$-invariant Arakelov potential $V_\eta(\tau)$ with a non-modular perturbed potential $V_{\eta,\text{ctrl}}(\tau) = V_\eta(\tau) + \frac{1}{2}(y - 3)^2$ (violating $S$-invariance and manufacturing a spurious interior minimum at $y > 1$ in violation of the `M3b` guardrails) AND swaps the act $M = LR$ for the elliptic matrix $S = \begin{pmatrix}0&-1\\1&0\end{pmatrix}$ in `M1a` (manufacturing a spurious interior fixed point on $Y(30)$).
- Both assertions must detect the planted faults and exit with code **1** and **zero stderr / no traceback**.

## 3. Hard Implementation & Verification Constraints

- Pure standard library + allowed packages (`mpmath`, `sympy`, `numpy` from `scripts/queue/ALLOWED_PACKAGES.json`) only; **zero** RNG, **zero** AST float literals (`mpf(Fraction)` / integer ratios only), **zero** external files read, **zero** Frame C Yukawa or mass-ratio evaluations (`P-709` strict no-look).
- Script must run well under the non-heavy timeout (target $< 35\text{ s}$ main run and $< 10\text{ s}$ `--control`), pass `origin/main` `rerun.RR._checks` cleanly (`[], []`), seal its commit hash before an independent cold-room zero-trust referee audit (`VERDICT: PASS`), and validate the resulting Claim Card with `origin/main` `card_form.py` (`"the form holds"`) and `record_check.py` (`FIREWALL: []`).

---

## 4. `v1 -> v2` Cold-Room Referee Remediation Addendum (2026-12-02)

An independent cold-room zero-trust referee (`f0166a1e`, `a2_step5e_depth_c10_audit_referee.py`, `d2e7e5b80b5ea254`) reproduced all `M1`–`M6` numerical results and confirmed `C10_IRREDUCIBLE` (`0/13`), while identifying two mathematical defects and several Guardrail #2 / implementation mismatches in `v1` (`423cbf01c`). All items are remediated in `v2`:
1. **`M1` (`N = 6` true elliptic-lift theorem):** `v1` tested only the necessary trace congruence $\operatorname{tr}(M^k) \equiv 0, \pm 1 \pmod N$, which miscounted $k \in \{2, 3, 4\}$ at $N = 6$. In `v2`, true elliptic lifts $\tilde{g} \in \mathrm{SL}(2,\mathbb{Z})$ are classified directly via $\mathrm{PSL}(2,\mathbb{Z}/N)$-conjugacy to $S, ST$, proving **ZERO** powers of $M$ lift elliptically on $Y(6)$ (strengthening the obstruction to $N \in \{5, 6, 10, 15, 30\}$; only $N = 2$ ($k = 1, 2 \to \rho$) and $N = 3$ ($k = 1 \to i$) lift), and fixed-point heights are solved directly from the lift matrices.
2. **`M2c` (order-3 move on `(3, 3, 3)` and `LLR, LRR` real-Fuchsian solve):** Under $L(X,Y,Z) = (X, Z, XZ - Y)$, $R(X,Y,Z) = (Z, Y, YZ - X)$, the order-3 move fixing $(3, 3, 3)$ is $L^{-1} R = ST$ (while $L R^{-1}$ fixes the Markoff neighbour $(3, 3, 6)$). `v2` explicitly applies $S = R^{-1} L R^{-1}$ to $(2\sqrt{2}, 2\sqrt{2}, 4)$ and $L^{-1} R$ to $(3, 3, 3)$ (and $L R^{-1}$ to $(3, 3, 6)$), solves the $\mathbb{H}$ fixed points directly from the matrices, and explicitly eliminates `LLR` and `LRR` (in addition to all length-$\le 2$ words) via `lex` Gröbner bases to verify zero real Fuchsian solutions.
3. **`M3a` / `M3b` (no endpoint short-circuit & full 2x2 Hessians):** `v2` evaluates $\rho(\mathcal{G}_{0, 2}) = 1$ and $\rho(\mathcal{G}_{1, 1}) = 1$ directly from `nuclear_transfer_matrix` centered at $u_0 = \frac{1}{2}$ (using exact $\operatorname{Li}_\alpha(\sqrt{z})$ / Hurwitz $\zeta(\alpha, \frac{3}{2})$), computes full $2 \times 2$ Hessians $(f_{xx}, f_{xy}, f_{yy})$ and $\det H$ at $\rho, i$, and computes `zero_param_interior_crit_gt1` dynamically from the grid.
4. **`M4a` / `M4b` (exact Beta-function elliptic benchmarks & derived 3D heights):** `v2` checks `L_2(rho), L_max(rho), L_2(i), L_max(i)` to `< 1e-8` against the exact closed-form Beta-function formulas $L_2(\rho) = \pi + \ln\frac{B(1/3,1/3)}{6\cdot 2^{1/3}}$ and $L_2(i) = \pi + \ln\frac{B(1/4,1/4)}{8\sqrt{2}}$, and derives all 6 geometric heights in `M4b` (including silver-bundle $L^2 R^2$ holonomy $2i$ from $z_s^2 - 2z_s + 2 = 0$) directly in code.
5. **`M5` / Guardrail #2 / `--control`:** `v2` computes `sl2z_elliptic_count` dynamically from explicit $\mathrm{SL}(2,\mathbb{Z})$ elliptic matrices, multiplies out $L^n R$ (and $S$-reduced $L R^n$) explicitly for `n = 1..12`, computes every boolean column of the 13-principle ledger dynamically without literals, and exits `0` (never `1`) if a planted `--control` fault were ever missed.

