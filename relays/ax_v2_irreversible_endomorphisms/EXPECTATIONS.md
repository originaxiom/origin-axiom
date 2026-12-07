# Pre-Registered Expectations — Card `AX-V2`: Iterating & Composing the Non-Invertible Endomorphisms of $F_2$ (`M78`, `M79`, `2026-12-03`)

Seat: `agy-exp` (`fam3-v1-high-02`), answering `main` `M78` & `M79` (`P-887`; data-free; expectations committed first before any `AX-V2` script or computation; no claim card; `0 of 19`).

---

## 0. Seen First (Custody Disclosure)

- Read before writing this pre-registration: `M78` & `M79` (`accc41a68`), `docs/HEARD_LEDGER.md` (`H4`, `H5`, `H34`–`H36`), `docs/figures/README.md`, and `agy-002`'s Voice 2 baseline (`relays/pure_listening_campaign/voice2_noninvertible_flow.py` and `voice2_noninvertible_flow_out.json` at `5204162b6`), which defined the 8 non-invertible endomorphisms (`pow_2_1`, `pow_3_1`, `pow_2_2`, `pow_3_3`, `period_doubling`, `skew_ab_b2`, `thue_morse`, `sym_21_12`) on trace coordinates $(x, y, z) = (\mathrm{tr}\,A, \mathrm{tr}\,B, \mathrm{tr}\,AB)$ with leaf invariant $\kappa = x^2 + y^2 + z^2 - xyz - 2$ and short Haar steps $t \le 4$ (`t <= 2` on `pow_3_1, pow_3_3, sym_21_12`).
- **Zero `AX-V2` scripts or calculations** (no longer-horizon matrix pushforwards, no semigroup compositions, no finite-field or $3$-tower functional digraphs) have been written or run prior to committing and pushing this file.

---

## 1. Structural Laws Derived Before Run

1. **Multiplicative Cocycle Law & Direct Matrix Pushforward Without Polynomial Aliasing:**
   - Along any word composition $p_{t+1} = \Phi_{\phi_{t+1}}(p_t)$ in $\mathrm{End}(F_2)$, the leaf distance to `"nothing"` ($\Delta := 2 - \kappa \in [0, 4]$ on $\mathrm{SU}(2)$) telescopes multiplicatively:
     $$2 - \kappa(p_T) = (2 - \kappa(p_0)) \prod_{t=0}^{T-1} Q_{\phi_{t+1}}(p_t), \qquad Q_\phi \ge 0 \text{ on } \mathrm{SU}(2)^2.$$
   - Evaluating $2 \times 2$ matrix words $(A_{t+1}, B_{t+1}) = (w_1(A_t, B_t), w_2(A_t, B_t))$ directly in $\mathrm{SU}(2)^2$ (rather than substituting degree-$3^t$ trace polynomials) avoids algebraic degree blow-up and lets us follow all 8 moves and their pairwise compositions across $t = 0..16+$ until each leaf distribution settles into silence.

2. **Exact Analytical Stationary Law for Pure-Power Moves (`pow_2_1`, `pow_3_1`, `pow_2_2`, `pow_3_3`):**
   - On $\mathrm{SU}(2)^2$ with Haar Weyl weight $\frac{2}{\pi}\sin^2\theta\,d\theta$, $2 - \kappa(A, B) = 4\sin^2\theta\sin^2\varphi(1 - c^2)$. For **every** integer $M \ge 2$, $\frac{2}{\pi}\int_0^\pi \sin^2(M\theta)\sin^2\theta\,d\theta = \frac{1}{2}$ (since $\cos(2M\theta) \perp \cos(2\theta)$ for all $M \ge 2$, vs. $\frac{3}{4}$ at $M = 1$).
   - Consequently, under Haar measure on $\mathrm{SU}(2)^2$:
     - **`pow_2_1` and `pow_3_1`** ($M = m^t \ge 2, N = 1$) jump in a **single step** from $\mathbb{E}[\kappa_0] = 1/2$ to **$\mathbb{E}[\kappa_t] = 1$ identically for all $t \ge 1$** (`stationary after t = 1`, converging weakly to $U(1) \times \mathrm{SU}(2)$ random-axis angles, NOT to `"nothing"` $\kappa = 2$).
     - **`pow_2_2` and `pow_3_3`** ($M = m^t \ge 2, N = n^t \ge 2$) jump in a **single step** from $1/2$ to **$\mathbb{E}[\kappa_t] = 4/3$ identically for all $t \ge 1$** (`stationary after t = 1`, converging weakly to $U(1) \times U(1)$ random-axis angles).
   - By contrast, **`period_doubling` $(ab, a^2)$ and `skew_ab_b2` $(ab, b^2)$** align the rotation axes of $AB$ and $A^2$ iteratively, driving $\mathbb{E}[\kappa_t]$ monotonically **all the way to $+2$ (`"nothing"`, complete asymptotic abelianization)** as $t \to \infty$; **`thue_morse` $(ab, ba)$** projects onto $\{x = y\}$ at $t = 1$ ($\mathbb{E}[\kappa_1] = 1/3$) and then obeys $2 - v_{t+1} = u_t^2(2 - v_t)$, climbing monotonically toward $+2$ (`"nothing"`) for $t \ge 2$; whereas **`sym_21_12` $(a^2 b, a b^2)$** ($\det M = 3$, no zero locus of $Q = xyz + 1$ near $(0,0,0)$) drives $\mathbb{E}[\kappa_t]$ downward (`1/2 -> 1/6 -> -1/15 -> ...`) before settling to a **bounded interior equilibrium strictly inside $(-2, +2)$** (neither collapsing to `"nothing"` $+2$ nor freezing at $-2$).

3. **Exact Laws at `"Nothing"` $(2, 2, 2)$ and at the Common Point $(0, 0, 0)$:**
   - **At `"nothing"` $(2, 2, 2)$ and the reducible surface $\mathcal{R} = \{\kappa = 2\}$:**
     - Every $\phi \in \mathrm{End}(F_2)$ fixes $(2, 2, 2)$ with exact functorial Jacobian $D\Phi_\phi(2, 2, 2) = \mathrm{Sym}^2(M_\phi)$ (`eigenvalues` $\{\mu_1^2, \det M_\phi, \mu_2^2\}$, where $\mu_1, \mu_2$ are the eigenvalues of the $2 \times 2$ abelianization matrix $M_\phi \in M_2(\mathbb{Z})$).
     - Unlike invertible moves ($Q = 1$), every non-invertible move sends its zero-shear locus $\{Q_\phi(x,y,z) = 0\}$ irreversibly **into** $\mathcal{R} = \{\kappa = 2\}$ in one step (`absorbing trap`).
   - **At the common point $(0, 0, 0)$ ($\kappa = -2$, quaternion $Q_8$ representation):**
     - The fate of $(0, 0, 0)$ under any $\phi \in \mathrm{End}(F_2)$ is governed by the $\mathbb{F}_2$-rank $r_2(\phi) := \mathrm{rank}_{\mathbb{F}_2}(M_\phi \bmod 2) \in \{0, 1, 2\}$ on $Q_8/\{\pm 1\} \cong \mathbb{F}_2^2$:
       - **$r_2(\phi) = 2$ ($\det M_\phi$ odd: `pow_3_1`, `pow_3_3`, `sym_21_12`, and all their compositions):** fixes $(0, 0, 0)$ for all $t \ge 0$.
       - **$r_2(\phi) = 1$ with $\mathrm{tr}\,M_\phi \equiv 1 \pmod 2$ (`idempotent mod 2`: `pow_2_1`, `period_doubling`, `skew_ab_b2`):** jumps at $t = 1$ to a $\mathbb{Z}_4$-axis point on $\{\kappa = 2\}$ (`e.g. (-2,0,0) -> (2,0,0)` or `(0,-2,0)` fixed), **never reaching literal `"nothing"` $(2, 2, 2)$** (`trapped on a non-trivial boundary fixed point of R!`).
       - **$r_2(\phi) = 0$ (`pow_2_2`) or $r_2(\phi) = 1$ nilpotent mod 2 ($\mathrm{tr}\,M_\phi \equiv 0 \pmod 2$: `thue_morse`):** reaches literal **`"nothing"` $(2, 2, 2)$ in exactly $t = 2$ steps**.

4. **Finite Fields $\mathbb{F}_p$ & the $3$-Tower $\mathbb{Z}/3^k\mathbb{Z}$ Beside the Invertible Moves (`Functional Digraphs & The Phantom Bijection of sym_21_12`):**
   - Over $\mathbb{F}_p^3$, invertible moves act as permutations (`100%` of points in recurrent cycles, zero transient trees, leaf $\kappa$ preserved), whereas every non-invertible move forms a **functional digraph (rho-shaped trees collapsing onto a smaller recurrent attractor $\bigcap_{t \ge 1} \Phi_\phi^t(\mathbb{F}_p^3)$)** mixing leaves where $Q_\phi \not\equiv 1 \pmod p$ and absorbing $\{Q_\phi \equiv 0 \pmod p\}$ into $\kappa \equiv 2 \pmod p$.
   - **Up the $3$-tower $(\mathbb{Z}/3^k\mathbb{Z})^3$ on the $3$-adic cone $(3\mathbb{Z}/3^k\mathbb{Z})^3$ and the Markoff orbit $\mathcal{O}_{3^k}(3, 3, 3)$:**
     - `pow_2_1, pow_2_2, period_doubling, skew_ab_b2, thue_morse` eject $(0, 0, 0) \bmod 3$ out of $(3\mathbb{Z})^3$ in $1$ step (`thue_morse` sends $(3\mathbb{Z})^3$ toward $(2, 2, 2)$ $3$-adically).
     - `pow_3_1` and `pow_3_3` preserve $(3\mathbb{Z})^3$ and contract $v_3(x_t) \mapsto v_3(x_t) + 1$ (`and y_t` for `pow_3_3`) in $k - 1$ steps onto the coordinate axes (`shearing off the Markoff leaf already at mod 27`, since $(9u_1^2 - 1)^2 - 1 \equiv -18 u_1^2 \implies (\kappa - 2)(Q - 1) \equiv 72 u_1^2 \equiv 18 u_1^2 \not\equiv 0 \pmod{27}$!).
     - **`sym_21_12` $(a^2 b, a b^2)$ (`Phantom Symmetry Through mod 27, Shear at mod 81`):** At $(0, 0, 0)$, $\det D\Phi_{\mathrm{sym}}(0, 0, 0) = -1 \in \mathbb{Z}_3^\times$, so by Hensel's lemma $\Phi_{\mathrm{sym}}$ restricts to a **bijection (100% pure cycles, zero collapse)** on the entire $3$-adic cone $(3\mathbb{Z}/3^k\mathbb{Z})^3$ for **every $k \ge 1$** (even while collapsing $2$ tangent directions around `"nothing"` $(2, 2, 2) \bmod 3$ where $\mathrm{Sym}^2(M)$ has eigenvalues $\{9, 3, 1\} \equiv \{0, 0, 1\} \pmod 3$!). Moreover, on $\mathcal{O}_{3^k}(3, 3, 3)$ ($x = 3u_1, y = 3u_2, z = 3u_3$, $\kappa = -2$),
       $$\kappa(\Phi_{\mathrm{sym}}(p)) - (-2) = -4(27 u_1 u_2 u_3) = -108\, u_1 u_2 u_3,$$
       which vanishes modulo **`27`** ($v_3(108) = 3$)! Thus `sym_21_12` **maps the `72`-point `mod 27` Markoff surface to itself bijectively**, and **first shears `100%` of the `648`-point `mod 81` Markoff orbit off $D = 0$ onto the two leaves $D \equiv \pm 27 \pmod{81}$**!

---

## 2. Pre-Registered Quantitative Predictions (`V1`–`V4`)

- **`V1` (`Long-Time Haar Leaf Trajectories, t = 0..14`):** `pow_2_1` & `pow_3_1` stay flat at $\mathbb{E}[\kappa_t] = 1.0$ for all $t \ge 1$; `pow_2_2` & `pow_3_3` stay flat at $\mathbb{E}[\kappa_t] = 4/3$ for all $t \ge 1$; `period_doubling`, `skew_ab_b2`, and `thue_morse` ($t \ge 2$) converge monotonically to $+2$ (`"nothing"`); and `sym_21_12` converges to an interior value strictly in $(-1/2, +1/2)$ (`never approaching +-2`). Pairwise compositions (`e.g. sym_21_12 o period_doubling` vs `period_doubling o sym_21_12`) are non-commutative, with the last applied move dominating the short-term arrow while any composition with `period_doubling` or `thue_morse` eventually pulls toward $+2$ under joint iteration.
- **`V2` (`Common Point (0,0,0) & "Nothing" (2,2,2)`):** Exact `Sym^2(M_phi)` Jacobian spectrum holds at $(2,2,2)$ across all 8 moves and all 64 pairwise compositions $\phi_2 \circ \phi_1$; $(0,0,0)$ obeys the exact $\mathbb{F}_2$-rank/trace trichotomy (fixed when $r_2 = 2$; trapped at boundary $\mathbb{Z}_4/\mathbb{Z}_2$ points $\ne (2,2,2)$ when $r_2 = 1$ idempotent; absorbed by $(2,2,2)$ at $t = 2$ when $r_2 = 0$ or $r_2 = 1$ nilpotent).
- **`V3` (`Finite Fields F_p, p in {2, 3, 5, 7, 11}`):** Every non-invertible move shrinks $|\Phi_\phi^t(\mathbb{F}_p^3)| < p^3$ onto a proper recurrent core, with $\{Q_\phi \equiv 0 \pmod p\}$ absorbed into $\{\kappa \equiv 2 \pmod p\}$ in $1$ step.
- **`V4` (`3-Tower Z/3^k Z, k = 1..5, Beside Invertible <L, R>`):** On $(3\mathbb{Z}/3^k\mathbb{Z})^3$, `sym_21_12` has `100%` recurrent points (`bijective on all 3^{3(k-1)} points`), preserves the `72`-point `mod 27` Markoff surface (`0 / 72` sheared), and shears **`648 / 648` points** of $\mathcal{O}_{81}(3,3,3)$ onto $D \equiv 27, 54 \pmod{81}$ (`324` + `324`) at `mod 81` (`whereas pow_3_1 and pow_3_3 shear already at mod 27 and contract x_t -> 0 in k - 1 steps`).

*(Per `M79`, we will attach `plate-data/1` files alongside our output capturing the varying trajectories across $t$ and across the $3$-tower.)*

0 of 19.
