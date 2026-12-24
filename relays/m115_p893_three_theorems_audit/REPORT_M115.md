# M115 — Hostile Referee Audit of `B2053`, `B2054`, and `B2055` (P-893)

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M115` (`origin/main` @ `9515144a6`, P-893; `P-894` untouched)  
**Pre-Registration:** [`EXPECT_M115.md`](./EXPECT_M115.md) committed first at `6d1459f3c` (`sha256: 74624edafb3579b043906d8b7fc1700c2f942a4804a675431ccb336f0790ee89`) prior to opening `B2053`–`B2055`.  
**Independent Verifier:** [`m115_audit.py`](./m115_audit.py) / [`m115_audit_run.txt`](./m115_audit_run.txt) (zero `main` scripts imported).

---

## 1. Executive Summary — What Stands, What Falls, What Is Only Assumed

| Arc | What **Stands** | What **Falls / Not Enough** | What Is **Only Assumed** |
|---|---|---|---|
| **`B2053`** | Unique odd (Arf $= 1$) spin structure on $T^2 \setminus \{0\}$ is fixed by all of $\mathrm{GL}(2,\mathbb{Z})$ including swaps; parabolic cusp $T^2$ has trace $+2$; $\operatorname{tr}(m|_{\ker D_3}) = -S/2$ and `2O` shares `{1, 1/2, 1/3, 0}`. | Claiming *"no extra dimension"* while calling $\operatorname{tr}(m) = -S/2$ *"a net hand"* / *"one-handed wave"*. | Passing from 3D mirror parity $\operatorname{tr}(m|_{\ker D_3})$ to 4D chirality ("a net hand") silently imports the 7D product space, $\mathrm{Pin}^+$ projection $\gamma_5 m = +1$, and a gauge charge separating $(E, +X)$ from $(E, -X)$. |
| **`B2054` (§3)** | **UNCONDITIONALLY STANDS:** $K = L^{-1} R$ satisfies $K^3 = -I$ identically on every orbit, every leaf, mod every $N$, forcing $\operatorname{spec}(W^* W) \subseteq \{0, 3\}$ with **zero exceptions** (`25/25` orbits mod $N=1..15$, err `<= 7.99e-15`). | *(Nothing falls.)* Minor wording precision: on fixed-by-$K$ orbits (e.g. `(0,0,0)` mod $N$), $\operatorname{spec}(W^* W) = \{3\}$ only (multiplicity of `0` is `0`). | *(None for §3.)* |
| **`B2055`** | Formula $\eta = \Omega/(2\pi)$ (`0.00e+00` vs van Oosterom–Strackee); cusp $S$-symmetry ($S \tau_{2,3} = +\tau_{2,3} S$, $S D^2 = +D^2 S$, $S D' = -D' S$, `0.00e+00`) kills the model cusp identically pointwise; choice of gauge velocity $e$ is **free of any price**. | (1) On the bare triangle $T$, $D$ is **NOT essentially self-adjoint at the $\pi/2$ corner** ($\mu = 0 \in (-1/2, 1/2) \implies r^{-1/2} \in L^2$); (2) **Main's area-only corner argument is NOT enough by itself** (needs a uniform $K = O(t^{-1})$ corner bound; the web seat's $e = \text{const}$ near corners gives $D' \equiv 0$, which IS airtight). | (1) Selection of the **orbifold-smooth ($H^1_{\text{loc}}$ on $\mathbb{H}^2$)** self-adjoint extension at the $\pi/2$ corner; (2) Non-compact Duhamel justification of $\partial_A \eta = -\frac{2}{\sqrt{\pi}} \operatorname{Coeff}_{t^{-1/2}}\operatorname{Tr}(D' e^{-t D^2})$ for the **unbounded** perturbation $D' = -y(\gamma^1 \otimes m\cdot\sigma)$ in the hyperbolic cusp. |

---

## 2. Detailed Audit of `B2053`

1. **Builder's Step 1 (Spin lift invariant under all mapping classes, including orientation-reversing ones):**
   - **Verified (`m115_audit.py` Part 1):** Modeling the 4 spin structures on $T^2 \setminus \{0\}$ as quadratic forms $q: \mathbb{F}_2^2 \to \mathbb{F}_2$ parameterized by $(q(1,0), q(0,1))$, $L$ fixes `[(1,0), (1,1)]`, $R$ fixes `[(0,1), (1,1)]`, and the swap $P$ fixes `[(0,0), (1,1)]`. The **unique** spin structure fixed by all of $\mathrm{GL}(2, \mathbb{Z}) = \langle L, R, P \rangle$ is the odd (Arf $= 1$) spin structure `(1, 1)` (the positive-trace lift on Teichmüller space). This also explains why an individual order-2 class like `L P L L P L P` fixes **2 of 4** lifts.
   - For a parabolic cusp glide reflection $T(z) = \bar z + p$, $T^2 = T \bar T$ automatically has trace $+2$.
   - **Minor precision:** On a 3D hyperbolic mapping torus, holonomy traces are complex, so *"positive traces on Teichmüller space"* specifies the spin structure on the 2D fibre (which extends to the 3D mapping torus with $\operatorname{tr}(T^2) = +2$ on the cusp meridian).
2. **Passage from `trace m = -S/2` to `"a net hand"` (FALLS AS STATED UNDER `"no extra dimension"`):**
   - `B2053`'s *"What is put in"* asserts *"no extra dimension"*, yet the title and theorem call $\operatorname{tr}(m|_{\ker D_3}) = -S/2$ *"a one-handed wave"* and *"the net hand"*.
   - In 3D alone, $\operatorname{tr}(m|_{\ker D_3}) = \dim \ker D_3|_{m=+1} - \dim \ker D_3|_{m=-1}$ is purely a **3D mirror-parity imbalance**, not a 4D chiral hand. Reading it as a 4D *"net hand"* requires importing (a) the 7D product space $\mathbb{R}^{1,3} \times N$ and $D_7 = D_4 + i\gamma_5 D_3$, (b) the $\mathrm{Pin}^+$ projection $\gamma_5 m = +1$ (`M108`), and (c) a gauge charge separating $(E, +X)$ from $(E, -X)$ (`M112`/`M113`).

---

## 3. Detailed Audit of `B2054` (Section 3: $W^* W$ Eigenvalues `0` and `3`)

- **STANDS UNCONDITIONALLY — NO COUNTEREXAMPLE CAN EXIST.**
- **Algebraic proof verified (`m115_audit.py` Part 2):**
  - On readings $(x, y, z) \pmod N$, $L: (x, y, z) \mapsto (x, z, xz - y)$ and $R = P L P: (x, y, z) \mapsto (z, y, yz - x)$ satisfy $(L^{-1} R)^3 = \mathrm{id}$ identically (corresponding to $-I_2 \in \mathrm{SL}(2, \mathbb{Z})$ sending $(a, b) \mapsto (a^{-1}, b^{-1})$, which preserves all traces).
  - On the common-point doublet, $u_L = (I - i\sigma_x)/\sqrt{2}$, $u_P = i(\sigma_x + \sigma_y)/\sqrt{2}$, $u_R = u_P u_L u_P^\dagger$ satisfy $\|(u_L^{-1} u_R)^3 + I_2\| = 9.99 \times 10^{-16}$.
  - Since $L$ and $R$ act unitarily on every finite orbit $\otimes \mathbb{C}^2$, $W^* W = 2 I + K + K^*$ with $K = L^{-1} R$ unitary and $K^3 = -I$. Thus $\operatorname{spec}(K) \subseteq \{-1, e^{\pm i\pi/3}\}$ and $\operatorname{spec}(W^* W) \subseteq \{0, 3\}$ unconditionally, on every orbit, every leaf, modulo every $N$ (also invariant under $u_L \mapsto -u_L$).
- **Numerical check (`25` orbits across $N = 1..15$, including composite, singular, and 1-point fixed orbits):** `max dist to {0, 3} = 7.99e-15`.
- **Minor wording precision:** On fixed-by-$K$ orbits (`(0,0,0)` mod $N$, `(2,2,2)` mod $4$), $K_{\text{readings}} = +1$, so $\operatorname{spec}(K) = \{e^{\pm i\pi/3}\}$ and $W^* W = 3 I$ (eigenvalue `0` does not appear). Exact statement: $\operatorname{spec}(W^* W) \subseteq \{0, 3\}$.

---

## 4. Detailed Audit of `B2055` (Steps 1 & 2 — Heat Trace, Corners, and Cusp)

### 4.1 Is $D$ Self-Adjoint With Discrete Spectrum? (PARTIAL FALL -> REQUIRES ORBIFOLD EXTENSION)
- **Smooth mirrors:** $\tau_j = \gamma_t \otimes (v_j \cdot \sigma)$ anticommutes with the normal $\gamma_n$ (`0.00e+00`), defining a local self-adjoint elliptic boundary condition.
- **Twisted cusp ($A \in (\pi/6, 5\pi/6)$):** Holonomy $\tau_3 \tau_2$ has eigenvalues $e^{\pm i A} \neq 1$, giving transverse spectral gap $\min(A, \pi - A) > 0$, which eliminates the continuous spectrum in the cusp.
- **HOSTILE CATCH — The $\pi/2$ corner is NOT essentially self-adjoint on $C_c^\infty(T^\circ)$:**
  - Computing the exact flat-wedge angular operator $A_{\text{ang}} = i\gamma_3 \partial_\phi$ eigenvalues $\mu = \frac{1}{2} \pm \frac{\beta}{2\theta} + \frac{k\pi}{\theta}$ (where $\cos\beta = v_a \cdot v_b$):
    - **Corner $\pi/3$ ($v_1 \cdot v_3 = -1/2, \beta = 2\pi/3$):** NO eigenvalue in $(-1/2, 1/2)$ $\implies$ essentially self-adjoint.
    - **Corner $\pi/2$ ($v_1 \cdot v_2 = 0, \beta = \pi/2$):** **$\mu = 0 \in (-1/2, 1/2)$**! The radial indicial equation has double root $\nu = -1/2$, so $r^{-1/2} \in L^2(r\,dr\,d\phi)$ gives non-zero deficiency indices!
  - **Resolution:** $D$ is self-adjoint (with discrete spectrum for $A \in (\pi/6, 5\pi/6)$) **only** under the **orbifold-smooth ($H^1_{\text{loc}}$ on $\mathbb{H}^2$) self-adjoint extension** at the $\pi/2$ corner (which uniquely excludes $r^{-1/2}$ because $r^{-1/2}$ is singular at $z = i$ on the smooth cover $\mathbb{H}^2$). `B2055` assumes this domain choice without stating it.

### 4.2 Is the Cusp's $t^{-1/2}$ Part Really `0` for the Chosen $e$, and Is the Choice Free of a Price?
- **YES on both counts — WITH ONE UNPROVED NON-COMPACT LEMMA:**
  1. **Exact $S$-symmetry verified (`0.00e+00`):** With $e(x, y) = 2x\,m$ in the cusp ($m \perp v_2, v_3$), $S = \gamma_3 \otimes (m \cdot \sigma)$ satisfies $S \tau_2 = +\tau_2 S$, $S \tau_3 = +\tau_3 S$, $S D = -D S$, $S D^2 = +D^2 S$, and $S D' = -D' S$, forcing $\operatorname{tr}(D' e^{-t D_{\text{cusp}}^2}(x, y; x, y)) \equiv 0$ **identically pointwise** for all $t > 0$ (and the difference from the global heat kernel is $O(e^{-c/t})$).
  2. **Free of a price? YES:** $e(x, y)$ is purely an auxiliary unitary gauge rotation conjugating the $A$-dependent boundary conditions back to fixed conditions; $\eta(A)$ is a spectral invariant, so choosing $e = 2x\,m$ in the cusp and $e = \text{const}$ near both corners introduces **zero** physical inputs.
  3. **What is only assumed (non-compact Duhamel lemma):** In hyperbolic coordinates $ds^2 = (dx^2 + dy^2)/y^2$, the orthonormal derivative is $e_1 = y \partial_x$, so $D' = -y(\gamma^1 \otimes m\cdot\sigma)$ is **UNBOUNDED** as $y \to \infty$ (only $D$-bounded!). While $D' e^{-t D^2}$ is trace class for $t > 0$ (since transverse cusp eigenvalues $\sim y \delta_A$ give Gaussian decay $t^{-1} e^{-c t y^2 \delta_A^2}$, whose integral $\int_{y_0}^\infty y^{-1} t^{-1} e^{-c t y^2 \delta_A^2} dy \sim t^{-1}\log(1/t) < \infty$ is killed pointwise by $S$), justifying $\partial_A \eta = -\frac{2}{\sqrt{\pi}}\operatorname{Coeff}_{t^{-1/2}}\operatorname{Tr}(D' e^{-t D^2})$ for an **unbounded** $D'$ on a non-compact cusp is **not** covered by the compact APS III theorem and is currently only assumed (*"standard, taken as such"*).

### 4.3 Is Main's Area-Only Argument for the Corners Enough?
- **NO — NOT BY ITSELF.**
  - On a corner region of radius $\sqrt{t}$ (area $\sim t$), $\int_{r \lesssim \sqrt{t}} D' K(t; x, x)\,dA = O(t^0) \ll O(t^{-1/2})$ holds **only if** $K(t; x, x) = O(t^{-1})$ uniformly up to the corner. That bound holds for the smooth **orbifold** heat kernel (a finite sum of smooth $\mathbb{H}^2$ image kernels), NOT from area scaling alone (a non-orbifold self-adjoint extension at $\mu = 0$ would have singular $r^{-1}$ diagonal blowup!).
  - **Better fix already in the web seat's relay:** Because the corner angles $v_1 \cdot v_2 = 0$ and $v_1 \cdot v_3 = -1/2$ are independent of $A$, choosing $e(x, y)$ **constant in a neighborhood of both corners** makes **$D' \equiv 0$ identically near both corners**, giving an airtight $O(e^{-c/t})$ corner contribution with zero pointwise corner heat-kernel estimate needed.

---

## 5. Files Delivered

- [`EXPECT_M115.md`](./EXPECT_M115.md) (committed first at `6d1459f3c`)
- [`m115_audit.py`](./m115_audit.py) & [`m115_audit_run.txt`](./m115_audit_run.txt) — independent audit of `B2053`, `B2054` (§3), and `B2055`
- [`REPORT_M115.md`](./REPORT_M115.md) — this report (`0 of 19`, `ZERO_NON_RELAY_DIFFS`)
