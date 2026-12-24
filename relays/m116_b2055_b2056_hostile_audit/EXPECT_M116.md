# EXPECT_M116 — Pre-Registered Hostile Referee Expectations for `B2055` (Unbounded $\partial_A \eta$ Proof) and `B2056`

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M116` (`origin/main` @ `9edecff28`; `P-895` untouched)  
**Blindness Declaration:** Written and committed **before** opening `B2055`'s new proof or `B2056` on `9edecff28`.

---

## 1. Pre-Registered Attack Plan on `B2055` ("The derivative of $\eta$ when the change is unbounded")
Four steps to try to break:
1. **$y$ is bounded by $D$ in the cusp (`||y \psi|| \le C ||D \psi||`):**
   - Check the exact Bochner / transverse spectral-gap estimate on the hyperbolic cusp $ds^2 = (dx^2 + dy^2)/y^2$!
   - Since $D_{\text{cusp}} = i(y \gamma^1 \partial_x + y \gamma^2 \partial_y - \frac{1}{2}\gamma^2)$ (check the spin-connection term $-\frac{1}{2}\gamma^2$!) and $D_{\text{cusp}}^2$ contains $(y \partial_x)^2 \ge y^2 \delta_A^2$ (Wait: check whether the cross-term between $y \partial_x$ and $y \partial_y$ cancels or contributes a boundary/commutator term, and whether $y^2 \partial_y^2$ + spin connection stays positive!).
   - Also check the **relative bound constant $a$**: for Kato–Rellich / Kato type A, $D(A + \delta A) = D(A) + \delta A \cdot D'$ is analytic of **type A** for $|\delta A| < 1/a$ (which only requires $a < \infty$, NOT $a < 1$, because $\delta A$ can be taken arbitrarily small!).
2. **Kato analytic family of type A:**
   - Check whether the **domain $\mathcal{D}(D(A))$ is genuinely independent of $A$** after the unitary conjugation $g(x, y)$ (making sure $g(x, y)$ maps the orbifold-smooth $H^1_{\text{loc}}$ domain at the $\pi/2$ corner onto itself — guaranteed if $e = \text{const}$ near both corners!), and whether $D(A + z)$ is actually **linear in $z$** or has higher-order $z^2, z^3, \dots$ terms in $g^{-1} D g$ (if $g = \exp(\frac{i}{2} z\, e \cdot \sigma)$ has $z$-dependence, $g^{-1} \partial_a g$ is analytic in $z$ with uniformly $D$-bounded Taylor coefficients!).
3. **Term-by-term differentiation of the eigenvalue sum $\eta(A, s) = \sum_n \operatorname{sgn}(\lambda_n) |\lambda_n|^{-s}$:**
   - **RED FLAG TO CHECK:** Even when every individual eigenvalue $\lambda_n(A)$ is real-analytic (Kato type A), differentiating an **infinite sum** $\sum_n \operatorname{sgn}(\lambda_n) |\lambda_n|^{-s}$ (or $\operatorname{Tr}(D e^{-t D^2})$) term-by-term requires **uniform convergence** of the differentiated series $\sum_n \lambda_n'(A) |\lambda_n|^{-s-1}$ (for $\operatorname{Re} s \gg 1$) or uniform trace-norm bound on $D' e^{-t D^2}$ (using $\sum_n |\lambda_n'| e^{-t \lambda_n^2} \le C \sum_n |\lambda_n| e^{-t \lambda_n^2} < \infty$ via Weyl's law!). Check whether `B2055` actually proves that uniform bound!
4. **Integration by parts (`\int_0^\infty t^{s/2 - 1/2} \partial_A \operatorname{Tr}(D e^{-t D^2}) dt`):**
   - Check BOTH boundary terms at **$t \to \infty$** (exponentially small since $\ker D = 0 \implies \lambda_1^2 > 0$) AND **$t \to 0^+$** (requires $\operatorname{Re} s > 2$ so $t^{s/2} \cdot t^{-1/2} \to 0$, and then analytic continuation to $s = 0$, picking up the exact $-\frac{2}{\sqrt{\pi}} \operatorname{Coeff}_{t^{-1/2}} \operatorname{Tr}(D' e^{-t D^2})$ residue!). Check whether `B2055` skips the $\operatorname{Re} s \gg 1$ to $s = 0$ analytic continuation / Mellin pole check!

## 2. Pre-Registered Attack Plan on `B2056` (The Swap's Hand on the Older Road's 32 States)
1. **Section 2 (*a state and its conjugate are one and the same field, so no half is chosen*):**
   - Attack under our three premises (`M108` / `M112` / `M113`):
     - In 4D, a single complex Weyl fermion in representation $R$ IS equivalent by CPT to its conjugate in $\bar R$ — **SO** if a 7D/3D space gives **one** Weyl field in $R$ (say Left-handed) and **zero** in $\bar R$, that is 1 Weyl field; if it gives **both** a Left-handed field in $R$ AND a Right-handed field in $\bar R$ **independently** (without a reality condition identifying them!), that is **TWO** Weyl fields of the same hand in $R$ (just like `B2051` Item 5's $E_8$ adjoint giving **two** $\mathbf{16}$'s!).
     - Under our **7D symplectic-Majorana reality condition** (`M112`), identifying a state in $R$ with its conjugate in $\bar R$ as *one and the same field* **IS** valid on a conjugate pair $R \oplus \bar R$ with the **conjugate lift** ($\eta = +1$) — **CHECK** whether `B2056`'s 32 states actually carry a **conjugate lift** on every pair $(R, \bar R)$ AND whether `B2056` applies that reality condition to a **real** representation (where 7D symplectic reality fails!) or to **conjugate pairs** (where it succeeds!).
2. **Section 4 (*the set in the range is one generation, no more and no less*):**
   - **Zero modes that come in pairs:** `T-MIRRORS-INDEX` (`B2050`) gives ONLY a **lower bound and parity** ($\operatorname{tr}(m|_{\ker D}) = -S/2$): it NEVER forbids extra vector-like $(+1, -1)$ pairs of zero modes! Does `B2056` prove $\dim \ker D = |S|/2$ (no extra pairs), or only assume it?
   - **$\nu$ on the wall:** On a wall (`n_zero > 0`), `T-MIRRORS-INDEX` **DOES NOT APPLY** (as we proved in `M107`, where wall bundles had half-integer $-S/2 = \pm 0.5$ and `dim = 0` — plus continuous spectrum fills $\mathbb{R}$!). Check how `B2056` treats $\nu$ (the neutrino state) on the wall!
