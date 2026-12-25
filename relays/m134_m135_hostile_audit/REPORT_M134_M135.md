# M134 & M135 Hostile Referee Report — `B2071` (`P-913`) & SM Seat's `WHAT_IS_LEFT_OF_THE_HALF_TURN.md` (`P-910`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Targets:**
  - **Card `M134`:** `B2071` (`origin/main @ 5314da062`)
  - **Card `M135`:** `relays/sm_thoughts_2026-12-24/WHAT_IS_LEFT_OF_THE_HALF_TURN.md` (`sm/banking @ b5694cea1`)
- **Pre-registration:** [`EXPECT_M134_M135.md`](./EXPECT_M134_M135.md) committed prior to fetching/reading either target at `b88078a74` (`sha256: 9f283188db2b03e3deef25f4b58a50feeccf8b2f41014b068a5484d885a098c9`).
- **Independent verifier:** [`m134_m135_audit.py`](./m134_m135_audit.py) and raw output [`m134_m135_audit_run.txt`](./m134_m135_audit_run.txt) (zero `main`/SM/builder code or data imported).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Card `M134` — Hostile Audit of `B2071` (`P-913`, Matter Is the Forms)

### 1. Is "matter is the forms, the hand being the parity of the degree" one premise, two, or the old four in a coat?
- **On flat spaces it is literally the old four in a canonical topological-twist coat; as a premise count it is AT LEAST TWO (and arguably THREE once the 7D Lorentz break is priced) — NOT one (`m134_m135_audit.py` `[M134-1]`):**
  - Full $S_4 \otimes \Omega^*(N)$ has `32` complex components (vector-like, net hand `0`). Restricting via $\gamma_5 \otimes (-1)^p = +1$ to the chiral half $\mathcal{H}_+ = (S_{4,L} \otimes \Omega^{\text{even}}) \oplus (S_{4,R} \otimes \Omega^{\text{odd}})$ (`dim = 16`, Hermitian kinetic block decoupling `|P_+ K_op P_-| = 0.00e+00`) is a mandatory second choice (`B2071` §3 counts this: `2` in Row 3).
  - On the orientable double cover $N_{\text{or}}$, pulling $\Omega^{\text{odd}}$ back via the Hodge star $*_3$ identifies $\mathcal{H}_+$ (`16` complex dim) **exact-isomorphically** with $(S_{4,L} \oplus S_{4,R}) \otimes (S_3 \otimes S_3^*) = \Psi_{7D} \otimes E_{\text{cp}}$ (`16` complex dim), and $T^* *_3 = -*_3 T^*$ (`0.00e+00`) reproduces the exact $\mathrm{Pin}^+$ reflection sign flip between $L$ and $R$ (`|*_3 T*|_odd *_3 + T*|_even| = 0.00e+00`). Thus on flat histories (`Pbca`, `P a -3`), forms literally absorb all four old choices `(3D spin, E_cp = S_3*, Pin+ sign, quarter/trivial lift)` into one canonical cotangent bundle.
  - **What Row 3 = `2` still hides (outside the coat):**
    1. **Breaking 7D Lorentz invariance (`SO(1,6) -> SO(1,3) x O(3)`):** In `B2064`/`B2065`, matter was a 7D spinor; here it is a **hybrid** `4D spinor (x) 3D form` (topological twist), which is **not** $\mathrm{SO}(1,6)$-covariant on curved spaces (and a genuine 7D Kähler–Dirac field would give `4` copies in 4D and fail on curved 4D spacetime). Row 4 ("four more dimensions") now silently carries *"spinors in the 4, forms in the 3"*.
    2. **Orbifold-smooth boundary condition** at the special points & axis (cover-invariant forms vs relative/Dirichlet forms vanishing at the singular set, which would kill the constant 0-form; `B2071` §5 #3 notes this). *(Note: ordinary forms $\Omega^*(N)$ vs twisted pseudoforms $\Omega^*(N; \mathrm{or}_N)$ only flip `(1,0,0,0) <-> (0,0,0,1)`, i.e. overall L/R convention.)*

### 2. Is the axis really of no account? (Forms at the axis, and matter's index there)
- **NO — THE AXIS IS STILL OF ACCOUNT IN THREE CONCRETE WAYS (`m134_m135_audit.py` `[M134-2]`):**
  1. **By `B2071` §2's OWN TABLE (matter's index around the axis):** Independently verified across `n = 1..7` (`3, 14, 42, 99, 201, 364, 612` Weyl classes for $V_T^{2n} = I_5$): for $n \in \{1, 2, 3, 4\}$, `0` nothing-charged anomaly-free fields exist ($V_T = I_5$ is strictly unique); for **$n \ge 5$**, **`12, 10, 66, ...`** nothing-charged anomaly-free fields appear (starting with $V_T = \zeta_5 I_5$ at $n = 5$, which leaves all `24` $SU(5)$ forces + **`1` sterile Weyl $\nu^c \in \Lambda^0$**!). Thus freeing the axis ($n \ge 5$) **forces** adding the new premise *"something charged stands"*.
  2. **Closing at the axis ($V_T^{2n} = I_5$ vs gauge-only $V_T^{2n} \in Z(SU(5))$ vs "closes at none"):**
     - Gauge-field-only closing around the axis allows $V_T^{2n} \in Z(SU(5))$ (`15, 70, 210, 495, 1001, 1820, 3060` classes — ~5× larger); $V_T^{2n} = I_5$ holds specifically because **charged matter** ($\Lambda^2, \Lambda^4$) must close around the axis!
     - **`B2071` §2's Theorem overreaches on *"and even for a $T$ that closes at none"*:** If $V_T^{2n} \neq I_5$, the gauge bundle does **not** extend as an orbifold bundle across the axis (it creates a singular codim-2 Aharonov–Bohm vortex along the axis), so $N_{\text{closed}}$ has no closed orbifold de Rham cohomology for it (deleting the axis yields a non-compact space where $H^1 \neq 0$ and $d + d^*$ is non-Fredholm!).
  3. **Forms & physics at the axis:** An order-$n$ cone axis ($n \ge 2$) is a codimension-2 singular line with deficit angle $2\pi(1 - 1/n)$ requiring a 4-brane stress-energy source (`M131`) and an explicit orbifold-smoothness domain condition across the axis (plus in §4, an axis drops the $TN$ index from `-3` to `-1`!).

### 3. Section 2's proof: does it use anything not said? And the premise that something charged stands?
- **Algebraic proof verified (`0.00e+00`):** Across 50 random $(a_i, b_{ij}) \in \{-1, 0, +1\}^{15}$, the exact coefficient of $x_1 x_2 x_3$ in the $SU(5)$ cubic anomaly polynomial is `6(a_5 - b_{45})` (`err = 0.00e+00`), forcing all `15` charged hands equal (`+1` $\implies V_T = I_5$; `-1` impossible; `0` $\implies$ nothing charged stands).
- **Three things used by §2's proof that are NOT said:**
  1. **Abelian / trivial fibre holonomy ($V_A = V_B = I_5$, diagonalizable $V_T \in SU(5)$):** *"The four charges $x_i$ always stay gauged"* holds **only** when the background commutes with a maximal torus $U(1)^4 \subset SU(5)$ — it excludes non-abelian flat $SU(5)$ backgrounds on $\pi_1^{\text{orb}}(N_{\text{closed}})$ (such as `B2066`'s 6 non-abelian $Q_8$ fields on `Pbca`, which break $U(1)^4$).
  2. **Closing at the axis ($V_T^{2n} = I_5$):** Required for the closed-orbifold index formula $\text{hand}(z) = \delta_{z,1} - \delta_{z,-1}$ to exist geometrically (so *"even for a $T$ that closes at none"* is only an algebraic extrapolation outside the geometric domain).
  3. **The uncharged $\nu^c$ singlet still stands on all "nothing charged" fields:** On every one of the `12, 10, 66, ...` nothing-charged solutions, $\Lambda^0 = \nu^c$ has $z = +1$ and keeps **`1` left-handed sterile Weyl fermion** (`1 != 0 mod 16` for $\mathrm{Pin}^+$ / Dai–Freed, though 4D perturbatively anomaly-free).
- **"Something charged stands" IS a genuine load-bearing premise** for $n \ge 5$ (see §2 above and §5 below).
- *(Also independently confirmed §1's `min |det(H +- lam I)| = 1.000000 > 0` across $t = 1..15, n = 1..8$, and §5's fibre-sign check on `Pbca`: `triv -> (1,0,0,0)`, `chi_a, chi_b, chi_ab -> (0,0,1,0)`, all with $\chi = +1$.)*

### 4. Section 4: `B2067`'s three goes; a direction gives three without an axis and one with — is that right on a curved space?
- **`B2067`'s three genuinely goes (`m134_m135_audit.py` `[M134-3]`):** Without $E_{\text{cp}}$'s $Q_8$ sign absorption, flat 1D characters fixed strictly by $H_6 = L L P L P L P$ number $|\det(H_6^T - I)| = \mathbf{6}$, and all `6` have hand `+1` for forms (`6`, not `3`).
- **"A direction ($TN$) gives `-3` without an axis and `-1` with one" on a CURVED space — RIGHT FOR THE NET INDEX, WRONG IF READ AS COHOMOLOGY OR EXACT ZERO-MODE COUNT:**
  - **Net elliptic index holds even when curved:** By Kawasaki's orbifold index theorem for $D_{TN} = d_\nabla + d_\nabla^*$ on $\Omega^*(N_{\text{closed}}, TN)$, the 3D bulk Euler density vanishes identically (odd dim `3`), the 1D cone-axis stratum vanishes identically ($\dim = 1 \implies e(TS^1) = 0$), and the two isolated inversion points contribute $\frac{2}{2n}\sum_{k=0}^{n-1}(-1 + 2\cos\frac{(2k+1)\pi}{n})$, verified to give **`-3.000000000000`** for $n = 1$ and **`-1.000000000000`** for $n = 2..8$.
  - **Two sharp curved-space catches:**
    1. **No de Rham cohomology on curved spaces ($d_\nabla^2 = R \neq 0$):** Verified explicitly on round $S^3$ (`||d_nabla^2||_F = 3.464102`, `|d_nabla^2(e_1) - R(e_1)| = 0.00e+00`): because the Levi-Civita curvature $R \neq 0$, $(\Omega^*(N, TN), d_\nabla)$ is **not even a cochain complex**!
    2. **Index only, not "exact 3 waves":** Unlike flat `Pbca` (where $TN = \chi_x \oplus \chi_y \oplus \chi_z$ splits into 3 flat lines with Betti numbers `(0,0,0,3)`), on a curved space Weitzenböck curvature enters $D_{TN}^2 = \Delta_\nabla + \mathcal{R}$ so extra vector-like zero-mode pairs `(3 + k, k)` are not excluded, and $TN$ is an irreducible spin-3/2-like bundle coupled directly to Riemann curvature.

### 5. The count (`16 -> 13`)
- **`13` IS UNDER-COUNTED BY AT LEAST `1` — HONEST COUNT IS `14` (OR `15` IF THE 7D-LORENTZ-BREAKING HYBRID SPLIT IS PRICED):**
  - **The hard bug (`+1` missing — a trade called a saving):** Row 2 drops `"least axis"` (`3 -> 2`, `-1`), claiming *"the axis does not matter"*. Yet §2's own table proves that freeing the axis ($n \ge 5$) creates `12, 10, 66, ...` anomaly-free nothing-charged solutions, forcing the new premise **`"something charged stands"`** (`+1`, admitted in §5 #5 yet **omitted from §3's table**!). Either bound the axis ($n \le 4$: Row 2 stays `3`) OR free the axis and add `"something charged stands"` (`+1` in Row 7) — **net change from Row 2 + Row 7 is `0`, NOT `-1`!**
  - **Genuine saving is at most `-2` (Row 3: `4 -> 2`, giving `16 -> 14`):** Replacing `(3D spin, E_cp, lift, quarter phase)` by `(3D forms + parity-of-degree half)` genuinely drops the lift & quarter-phase knobs. If one also prices breaking 7D Lorentz invariance (`S_4 \otimes \Omega^*(N)` instead of a 7D spinor, hidden between Rows 3 & 4) or orbifold-smoothness at the singularities, the count is **`15`** (net saving `1`).

---

## Card `M135` — Hostile Audit of SM Seat's `WHAT_IS_LEFT_OF_THE_HALF_TURN.md` (`sm/banking @ b5694cea1`)

### 1. Do our four points from `M130` touch it?
- **The four matter-projection points of `M130` §4 DO NOT TOUCH IT (`m134_m135_audit.py` `[M135]`):**
  - Point 1 ($\det = -1 \notin SU(5)$): Gone — $\rho(h) = \operatorname{diag}(+1,+1,+1,-1,-1) \in SU(5)$ has $\det = +1$, no $M = (-1)^{\text{deg}}$ sign added.
  - Point 2 ($\mathbb{Z}_2(M)$ mod-16 phase `8 mod 16`): Gone — matter is unprojected (`Psi_+ (+) Psi_-` has `8 + 8 = 16 = 0 mod 16`).
  - Point 3 (non-real 5D $SU(3)$ rep `4*(3)` on the fixed lines): Gone — verified both $\Psi_+$ (`2*(3) + 2*(3bar)`) and $\Psi_-$ (`2*(3) + 2*(3bar)`), and their sum (`4*(3) + 4*(3bar)`), are 5D vector-like (`net = 0`).
  - Point 4 (broken 7D reality $\mathcal{C}_7$): Gone — `|[star_5 K, Lambda*(P_{3+2})]| = 0.00e+00`, so $\mathcal{C}_7$ survives on BOTH $\Psi_+$ and $\Psi_-$ separately!
- **HOWEVER, our geometric catch from `M130` §1 STILL HITS IT:** The gauge field still lives on the singular codimension-2 orbifold $N_{\text{closed}} / \langle h \rangle$ with **three 1D half-turn lines** (`Pbca -> Ibca`, `P a -3 -> Ia-3`), requiring orbifold boundary conditions along the 3 lines.

### 2. May the forces be asked something that matter is not?
- **On the UNDIVIDED space $N_{\text{closed}}$ (`B2065`'s space): NO — violates locality and is NOT a consistent truncation of Yang–Mills–Dirac (`m134_m135_audit.py` `[M135]`):**
  - The SM seat's slogan (*"What is consistent for every field of $SU(5)$ is consistent for some of them"*) is **FALSE for interacting gauge + matter fields on $N_{\text{closed}}$**!
  - Constraining $A(h x) = \rho(h)(h_* A)(x)\rho(h)^{-1}$ while leaving $\Psi(x)$ and $\Psi(h x)$ independent is **non-local on $N_{\text{closed}}$** (coupling matter at $x$ and at the distant point $h(x)$ to the exact same gauge degree of freedom).
  - Furthermore, while the restricted gauge group $G_h$ leaves $S[\Psi, A]$ invariant (`err = 4.98e-14`), varying $S$ on $N_{\text{closed}}$ with respect to the **dropped** gauge modes $\delta A_{\text{dropped}}$ ($\delta A(h x) = -\rho(h)(h_* \delta A)(x)\rho(h)^{-1}$) gives a **NON-ZERO matter source current** (`|dS / dA_dropped| = 9.300801`, matching $\bar\Psi_+ \delta A \Psi_- + \bar\Psi_- \delta A \Psi_+$ to `3.33e-16`)! Matter on $N_{\text{closed}}$ actively sources the dropped gauge components.
- **On the DIVIDED space $N_{\text{closed}} / \langle h \rangle$: YES as a local 7D orbifold QFT, PROVIDED gravity also lives on $N/\langle h \rangle$ AND matter is explicitly DOUBLED to two bulk fields $\Psi_+ \oplus \Psi_-$:**
  - Verified exact decoupling `|S_tot - (S_+ + S_-)| = 8.26e-15` and exact $\mathbb{Z}_2$ deck symmetry $(\Psi_+, \Psi_-) \mapsto (\Psi_+, -\Psi_-)$ (`0.00e+00`).
  - **Sharp physical consequences of that local QFT on $N/\langle h \rangle$:**
    1. **Gravity must also live on $N/\langle h \rangle$** (metric fluctuations on $N_{\text{closed}}$ with $g(x) \neq g(h x)$ destroy $h$-equivariance of $A$).
    2. **Each bulk matter field is separately 4D-anomalous (`[M135]`):** $\Psi_+$ alone gives `8` Weyl states `(u^c, d^c, e^c, nu^c)` with `Y^3 = +48, SU(3)^3 = -2, SU(3)^2 Y = -4`; $\Psi_-$ alone gives `8` Weyl states `(Q, L)` with `Y^3 = -48, SU(3)^3 = +2, SU(3)^2 Y = +4`. You only get `1` anomaly-free generation by putting **TWO** separately-anomalous bulk multiplets on $N/\langle h \rangle$!
    3. **Complete $X, Y$ decoupling between $(Q, L)$ and $(u^c, d^c, e^c, \nu^c)$:** Because $S[\Psi_+ + \Psi_-, A] = S[\Psi_+, A] + S[\Psi_-, A]$, **no gauge boson (not even massive $X, Y$ KK modes!) ever couples $\Psi_-$ to $\Psi_+$**, and the exact $\mathbb{Z}_2$ deck symmetry forbids any bilinear mass/Yukawa coupling between $(Q, L)_0 \subset \Psi_-$ and $(u^c, d^c, e^c, \nu^c)_0 \subset \Psi_+$ unless a scalar breaks the deck symmetry (lives on $N$, not $N/\langle h \rangle$).

### 3. Content & Choice Count: Is that one choice, or two?
- **Content confirmed:** Independently verified `12` unbroken SM forces (`8 + 3 + 1`) + `12` $h$-odd $X, Y$ KK forces, and `1` whole anomaly-free generation (`16` Weyl states) on every closed odd history — requiring **both** $\Psi_+$ and $\Psi_-$ on $N/\langle h \rangle$.
- **Choice count — AT LEAST TWO (AND ARGUABLY THREE), NOT ONE (`16` OR `17`, NOT `15`):**
  1. **Re-attaching $\rho(h)$ to the `5` + dividing by $h$ (`1` or `2` choices):** In `B2065`/`B2071`, the moves do NOT act on the `5` ($V_T = I_5$). Choosing $g(h x) = \rho(h) g(x) \rho(h)^{-1}$ with Weil `j -> -j` simultaneously **(a)** divides the forces/space by $h$ (adding 3 codim-2 singular lines) AND **(b)** picks the `3 + 2` class `diag(+1,+1,+1,-1,-1)` out of $SU(5)$'s three order-2 classes (`5+0` $\to 24$ forces, `3+2` $\to 12$ forces, **`1+4` `diag(+1,-1,-1,-1,-1)` $\to 16$ forces**, all $\det = +1$!) — which is already a `2`-for-`2` trade for Row 8!
  2. **Doubling matter on the divided space / asymmetry between forces and matter (`+1` choice):** On $N/\langle h \rangle$ (the only local formulation), keeping both $\Psi_+$ and $\Psi_-$ is an explicit extra choice (doubling the bulk matter field so two separately-anomalous halves cancel each other — or equivalently choosing to divide forces by $h$ while withholding $h$ from matter).
  - Thus the SM seat's `15` is **too low by at least `1`**: even bundling (1a)+(1b) as `1` choice gives **`2` choices total** (**`16`**, zero saving over `B2065`), and pricing (1a), (1b), and (2) separately gives **`3` choices** (**`17`**).

### 4. Bonus Check on SM Seat's §5 (`B2068` §3 — Why a Special Point Needs No Source)
- **Classically exact, quantum-mechanically incomplete:** The SM seat's dimensional argument (*a 3D point source needs a length, and $\mathbb{R}^3/\pm 1$ has no length*) is a clean restatement of our `M131` classical result — **and its own escape clause (*"whatever the theory adds that carries no length of its own"*) confirms our `M131` quantum catch:** a 7D QFT *does* carry lengths of its own ($\ell_{\text{UV}} = \Lambda_{\text{UV}}^{-1}$, $\ell_7$, $g_7^2$), which is exactly why `B2066` §3 gets a non-zero localized 1-loop 3-brane tension (`-1` $\sim \Lambda_{\text{UV}}^4\,\delta^{(3)}(x)$, coupling to gravity with length $G_7 \Lambda_{\text{UV}}^4$) at the special point!
