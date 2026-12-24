# Card M88 — The Other Mirrors of the Figure-Eight Knot Complement (P-891, P-892, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed and pushed at `e1b28b2dc` before computing $\mathrm{Isom}(M) \cong D_4$, testing freeness, or evaluating any bundle under the other mirrors; unchanged since).
- **Computation & outputs:** [m88_other_mirrors.py](m88_other_mirrors.py), [m88_other_mirrors_run.json](m88_other_mirrors_run.json), and `plate-data/1` figures [m88_free_mirrors_by_level.plate-data.json](m88_free_mirrors_by_level.plate-data.json) and [m88_rt_cocycle_by_circle.plate-data.json](m88_rt_cocycle_by_circle.plate-data.json) (both validated with `plate.seat_data_problems(d) == []`).
- **Scope:** Strictly data-free (**0 of 19**). No Standard Model generation, gauge group, or empirical parameter is read or matched.

---

## 1. Exact Classification of $\mathrm{Isom}(M) \cong D_4$: Which Orientation-Reversing Symmetries Act Freely

Working in the canonical discrete faithful holonomy $\Gamma_0 = \langle a, b \rangle \subset \mathrm{PSL}_2(\mathcal{O}_{-3})$ of the figure-eight knot complement $M = \mathbb{H}^3 / \Gamma_0$ ($a = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, $b = \begin{pmatrix} 1 & 0 \\ -\omega & 1 \end{pmatrix}$ with $\omega = e^{2\pi i/3}$, cusp longitude $L = b^{-1} a b a^{-2} b a b^{-1} = \begin{pmatrix} -1 & 2i\sqrt{3} \\ 0 & -1 \end{pmatrix}$ acting as $z \mapsto z - 2i\sqrt{3}$), the full hyperbolic isometry group $\mathrm{Isom}(M) = N_{\mathrm{Isom}(\mathbb{H}^3)}(\Gamma_0)/\Gamma_0$ has order **`8`**, isomorphic to $D_4$.

Every coset representative in $\mathrm{Isom}(\mathbb{H}^3)$ fixing $\infty$ takes the upper-half-space form $(z, t) \mapsto (\varepsilon z + c, t)$ (orientation-preserving) or $(z, t) \mapsto (\varepsilon \bar z + c, t)$ (orientation-reversing) with $\varepsilon \in \{\pm 1\}$. All `8` elements, their exact outer automorphisms of $\Gamma_0$, and their freeness proofs / explicit fixed-point witnesses are verified numerically to `< 1e-12` in [m88_other_mirrors.py](m88_other_mirrors.py):

| Element | Orient | Formula on $(z, t)$ | Order in $\mathrm{Isom}(M)$ | $a \mapsto$ | $b \mapsto$ | $L \mapsto$ | Acts Freely on $M$? | Proof / Explicit Fixed-Point Witness in $\mathbb{H}^3$ |
|:---|:---:|:---|---:|:---|:---|:---:|:---:|:---|
| `1` | $+1$ | $(z, t)$ | `1` | $a$ | $b$ | $+L$ | Yes | Trivial action |
| `R` | $+1$ | $(z + i\sqrt{3}, t)$ | `2` | $a$ | $a b A B a^2 B$ | $+L$ | **No** | $R^2 = L^{-1}$; $R \cdot (a B)$ has exact trace `0` and order `2` in $\mathrm{PSL}_2(\mathbb{C})$ (fixes a geodesic in $M$) |
| `H` | $+1$ | $(-z, t)$ | `2` | $A$ | $B$ | $-L$ | **No** | $H$ itself has order `2`, trace `0`, fixing vertical geodesic $(0, t)$ (strong inversion) |
| `HR` | $+1$ | $(-z + i\sqrt{3}, t)$ | `2` | $A$ | $b A^2 b a B A$ | $-L$ | **No** | $HR$ itself has order `2`, trace `0`, fixing $(i\sqrt{3}/2, t)$ (strong inversion) |
| **`T`** | **$-1$** | $(\bar z + \tfrac{1 + i\sqrt{3}}{2}, t)$ | **`2`** | **$a$** | $b a B$ | **$-L$** | **Yes (FREE)** | $T^2 = a$: for every $g \in \Gamma_0$, the abelianization $l : \Gamma_0 \to \mathbb{Z}$ ($l(a) = l(b) = 1$) satisfies $l((T g)^2) = 1 + 2 l(g) \neq 0$, so no lift $T g$ has finite order. |
| **`T_2 = R \circ T`** | **$-1$** | $(\bar z + \tfrac{1 + 3i\sqrt{3}}{2}, t)$ | **`2`** | **$a$** | $R(b)\,a\,R(B)$ | **$-L$** | **Yes (FREE)** | $T_2^2 = a$: identically $l((T_2 g)^2) = 1 + 2 l(g) \neq 0$ for all $g \in \Gamma_0$, so no lift $T_2 g$ has finite order. |
| `S_1 = H \circ T` | $-1$ | $(-\bar z + \tfrac{1 + i\sqrt{3}}{2}, t)$ | `4` | $A$ | $b A B$ | $+L$ | **No** | Mirror followed by half-turn (reverses meridian!). $S_1^2 = R \notin \Gamma_0$, $S_1^4 = L^{-1}$. Explicit fixed point: $S_1 B$ has **exact order `4`** in $\mathrm{Isom}(\mathbb{H}^3)$ with $(S_1 B)^2 = R a B$ (trace `0`) — an **order-`4` rotary reflection** fixing a point in $\mathbb{H}^3$! |
| `S_2 = (HR) \circ T` | $-1$ | $(-\bar z + \tfrac{1 + 3i\sqrt{3}}{2}, t)$ | `4` | $A$ | $R(b)\,A\,R(B)$ | $+L$ | **No** | Other meridian-reversing mirror; $S_2 = S_1^{-1}$, $S_2^2 = R^{-1}$. Explicit fixed point: $b S_2 = (S_1 B)^{-1}$ is the inverse order-`4` rotary reflection fixing the same point in $\mathbb{H}^3$. |

### Headline Answers to M88's First Two Questions

1. **Which orientation-reversing symmetries act freely?**
   - **Exactly `2` of the `4`** orientation-reversing symmetries act freely: the builder's mirror **`T`** and its half-longitude translate **`T_2 = R \circ T`**. **Both preserve the meridian** ($a \mapsto a$, $L \mapsto -L$, $T^2 = T_2^2 = a$).
   - **Neither meridian-reversing mirror acts freely:** both the mirror followed by the half-turn **`S_1 = H \circ T`** and its inverse **`S_2 = (HR) \circ T = S_1^{-1}`** have **order `4`** in $\mathrm{Isom}(M)$, square to the non-free involution $R$, and possess explicit **order-`4` rotary reflections** ($S_1 B$ and $b S_2$) fixing points in $\mathbb{H}^3$. (No free quotient $M / \langle S_1 \rangle$ exists — nor could one exist, by Adams's 1987 minimum-volume theorem $V_{\min} = V_3$, since $\operatorname{Vol}(M)/4 = V_3/2 < V_3$.)
2. **What is each free quotient?**
   - **Both free quotients $M / \langle T \rangle$ and $M / \langle T_2 \rangle$ are isometric to the Gieseking manifold.**
   - This holds by **two independent proofs**:
     1. **Explicit orientation-preserving isometry:** The strong inversion $H \in \mathrm{Isom}^+(M)$ ($z \mapsto -z$) satisfies the exact identity
        $$H \circ T \circ H^{-1} = a^{-1} L \, T_2 \qquad (\text{verified to } < 10^{-12}\text{ in } \mathrm{Isom}(\mathbb{H}^3)),$$
        so $H$ conjugates $\langle \Gamma_0, T \rangle$ directly onto $\langle \Gamma_0, T_2 \rangle$ and descends to an **orientation-preserving isometry** $H : M / \langle T \rangle \xrightarrow{\sim} M / \langle T_2 \rangle$.
     2. **Volume uniqueness:** Both quotients are non-orientable 1-cusped hyperbolic 3-manifolds of volume $V_3$, which by Adams's (1987) theorem is uniquely the Gieseking manifold.

---

## 2. Action of $R$, $H$, $T$, and $T_2$ on All 24 Protected Bundles (Levels 2, 4, and 8)

Across all `24` protected flat unitary bundles (`1` at level `2`, `6` at level `4`, `24` at level `8`), direct matrix computation in [m88_other_mirrors.py](m88_other_mirrors.py) proves four universal structural facts (`24 / 24` verified to `< 1e-5` unitary intertwiner tolerance):

1. **Every protected bundle is $R$-invariant ($R^* E \cong E$):** `24 / 24`.
2. **Every protected bundle is $T_2$-kept with $|S_{T_2}| = 2$ and `at_wall = 0`:** `24 / 24`. Thus $M / \langle T_2 \rangle$ keeps the **exact same `24` protected bundles** at levels `2, 4, 8` as $M / \langle T \rangle$.
3. **The strong inversion $H$ acts as complex conjugation ($H^* E \cong \bar E$) on every protected bundle:** `24 / 24`.
   - Direct matrix check of the $H$-pulled-back mirror lift $Y = a^{-1} L X_{T_2}$ on $H^* F = (a^{-1}, b^{-1})$ verifies $Y a^{-1} = a^{-1} Y$, $Y b^{-1} = T(b^{-1}) Y$, $Y^2 = a^{-1}$, and **$S_T(H^* F, Y) = S_{T_2}(F, X_{T_2})$ identically on all `24 / 24` bundles** (reflecting that $H : M/\langle T \rangle \xrightarrow{\sim} M/\langle T_2 \rangle$ is orientation-preserving).
   - Direct matrix check of the conjugate lift $\bar X_{T_2} = \overline{X_{T_2}}$ on $\bar F = (\bar a, \bar b)$ verifies **$S_{T_2}(\bar F, \bar X_{T_2}) = -S_{T_2}(F, X_{T_2})$ identically on all `24 / 24` bundles**.
   - Consequently, transporting the conjugate-lift family from $M / \langle T \rangle$ to $M / \langle T_2 \rangle$ via $H$ keeps the hand unchanged on all `6` self-conjugate bundles (`H^* E ~= E`) and swaps `R <-> L` within each of the `9` conjugate pairs (`H^* E ~= conj(E)`), preserving **`(1 R, 1 L)` on every conjugate pair**.
4. **Universal $R$–$T$ projective 2-cocycle $\alpha^2 = -1$ on all `24 / 24` protected bundles:**
   - Normalizing the $R$-intertwiner $U_R^2 = E(L)^{-1}$ and mirror intertwiners $X_T^2 = E(a)$, $X_{T_2}^2 = E(a)$ (each unique up to $\pm 1$), the product $U_R X_T$ intertwines the same $T_2$ automorphism as $X_{T_2}$, so $U_R X_T = \alpha X_{T_2}$ for a scalar $\alpha$ whose square $\alpha^2 \in \{\pm 1\}$ is **gauge-invariant** (independent of all three $\pm 1$ lift signs).
   - Numerically, **`cocycle_RT = alpha^2 = -1` on `24 / 24` protected bundles** (`+1` on `0`, `-1` on `24`).
   - **Exact 3-line proof:** In $\mathrm{Isom}(\mathbb{H}^3)$, $R T = L^{-1} T R$, so $U_R X_T = c\, E(L)^{-1} X_T U_R$ with $(U_R X_T)^2 = c\, E(a)$, i.e. $c = \alpha^2$. On the $L = -1$ cusp subspace $\ker(E(L) + I)$, $E(L)^{-1} = -I$, while $E(a)$ has distinct eigenvalues on the protected lines (since $|S| = 2$ with non-antipodal phases). Both $U_R$ and $X_T$ commute with $E(a)$ and preserve $\ker(E(L) + I)$, so they act as scalars on each simultaneous eigenline and therefore **commute** on $\ker(E(L) + I)$: $U_R X_T = + X_T U_R = - E(L)^{-1} X_T U_R$, forcing $c = \alpha^2 = -1$ identically! Thus $X_{T_2} = \pm i\, U_R X_T$ (and since $U_R^2 = -I$ on $\ker(E(L) + I)$, $i U_R$ has real eigenvalues $\pm 1$ on the protected cusp lines).

### 2.1 Complete 24-Row Table Comparing $M / \langle T \rangle$ and $M / \langle T_2 \rangle$ (Conjugate Lift, Levels 2, 4, 8)

All columns from `Card M87` are retained, augmented with the `M88` columns (`R_fix`, `H = Conj`, `c_RT = alpha^2`, `H_cnj(T)` on $M/\langle T \rangle$, and `H_cnj(T_2)` transported via $H : M/\langle T \rangle \xrightarrow{\sim} M/\langle T_2 \rangle$):

| Circle | Size | First Level | Bundle (`2T x G_8`) | `L4` ID | Rank | Turn (`/24`) | Walls (`/24`) | Conjugate Bundle | Self-Conj | `R_fix` | `H = Conj` | $c_{RT} = \alpha^2$ | `H_cnj(T)` | `H_cnj(T_2)` | $\chi_{2T}(a)$ | $\chi_s(a)$ |
|---:|---:|---:|:---|---:|---:|---:|:---|:---|:---:|:---:|:---:|---:|:---:|:---:|:---:|:---:|
| 0 | 3 | 2 | `2 x 0` | `0` | 2 | `+0` | `(-4, +4)` | `2 x 0` | Y | Y | Y | `-1` | L | L | $-1$ | $-1$ |
| 0 | 3 | 4 | `2' x 3` | `3` | 2 | `+2` | `(-6, +2)` | `2'' x 2` | N | Y | Y | `-1` | L | R | $-\omega$ | $+i$ |
| 0 | 3 | 4 | `2'' x 2` | `2` | 2 | `-2` | `(-2, +6)` | `2' x 3` | N | Y | Y | `-1` | R | L | $-\bar\omega$ | $-i$ |
| 1 | 5 | 8 | `1 x 19` | — | 4 | `+0` | `(-6, +6)` | `1 x 19` | Y | Y | Y | `-1` | R | R | $1$ | $+2$ |
| 1 | 5 | 8 | `1' x 8` | — | 4 | `+2` | `(-8, +4)` | `1'' x 13` | N | Y | Y | `-1` | L | R | $\omega$ | $-2i$ |
| 1 | 5 | 8 | `1'' x 13` | — | 4 | `-2` | `(-4, +8)` | `1' x 8` | N | Y | Y | `-1` | R | L | $\bar\omega$ | $+2i$ |
| 1 | 5 | 8 | `1'' x 14` | — | 4 | `+4` | `(-10, +2)` | `1' x 14` | N | Y | Y | `-1` | R | L | $\bar\omega$ | $-2$ |
| 1 | 5 | 8 | `1' x 14` | — | 4 | `-4` | `(-2, +10)` | `1'' x 14` | N | Y | Y | `-1` | L | R | $\omega$ | $-2$ |
| 2 | 3 | 8 | `2 x 23` | — | 10 | `+0` | `(-4, +4)` | `2 x 24` | N | Y | Y | `-1` | L | R | $-1$ | $-1$ |
| 2 | 3 | 8 | `2' x 70` | — | 10 | `+2` | `(-6, +2)` | `2'' x 63` | N | Y | Y | `-1` | R | L | $-\omega$ | $+i$ |
| 2 | 3 | 8 | `2'' x 59` | — | 10 | `-2` | `(-2, +6)` | `2' x 66` | N | Y | Y | `-1` | R | L | $-\bar\omega$ | $-i$ |
| 3 | 3 | 8 | `2 x 24` | — | 10 | `+0` | `(-4, +4)` | `2 x 23` | N | Y | Y | `-1` | R | L | $-1$ | $-1$ |
| 3 | 3 | 8 | `2' x 66` | — | 10 | `+2` | `(-6, +2)` | `2'' x 59` | N | Y | Y | `-1` | L | R | $-\omega$ | $+i$ |
| 3 | 3 | 8 | `2'' x 63` | — | 10 | `-2` | `(-2, +6)` | `2' x 70` | N | Y | Y | `-1` | L | R | $-\bar\omega$ | $-i$ |
| 4 | 3 | 4 | `2 x 25` | `9` | 10 | `+0` | `(-4, +4)` | `2 x 25` | Y | Y | Y | `-1` | L | L | $-1$ | $-1$ |
| 4 | 3 | 4 | `2' x 69` | `18` | 10 | `+2` | `(-6, +2)` | `2'' x 62` | N | Y | Y | `-1` | R | L | $-\omega$ | $+i$ |
| 4 | 3 | 4 | `2'' x 62` | `15` | 10 | `-2` | `(-2, +6)` | `2' x 69` | N | Y | Y | `-1` | L | R | $-\bar\omega$ | $-i$ |
| 5 | 1 | 8 | `3 x 19` | — | 12 | `+0` | `(-2, +2)` | `3 x 19` | Y | Y | Y | `-1` | R | R | $0$ | $+2$ |
| 6 | 5 | 8 | `1 x 163` | — | 20 | `+0` | `(-6, +6)` | `1 x 163` | Y | Y | Y | `-1` | R | R | $1$ | $+2$ |
| 6 | 5 | 8 | `1' x 130` | — | 20 | `+2` | `(-8, +4)` | `1'' x 143` | N | Y | Y | `-1` | R | L | $\omega$ | $-2i$ |
| 6 | 5 | 8 | `1'' x 143` | — | 20 | `-2` | `(-4, +8)` | `1' x 130` | N | Y | Y | `-1` | L | R | $\bar\omega$ | $+2i$ |
| 6 | 5 | 8 | `1'' x 146` | — | 20 | `+4` | `(-10, +2)` | `1' x 146` | N | Y | Y | `-1` | R | L | $\bar\omega$ | $-2$ |
| 6 | 5 | 8 | `1' x 146` | — | 20 | `-4` | `(-2, +10)` | `1'' x 146` | N | Y | Y | `-1` | L | R | $\omega$ | $-2$ |
| 7 | 1 | 8 | `3 x 163` | — | 60 | `+0` | `(-2, +2)` | `3 x 163` | Y | Y | Y | `-1` | R | R | $0$ | $+2$ |

### 2.2 Per-Charge Chirality Summary by Level and by Turn Family

Counting hands **per charge** (a right-handed mode of charge $E$ is a left-handed mode of charge $\bar E$, so a conjugate pair $\{E, \bar E\}$ with opposite hands `(1 R, 1 L)` carries **one charge's worth of one hand** — the **chiral** case — while same hands on $\{E, \bar E\}$ would be vector-like, and a self-conjugate bundle $E \cong \bar E$ carries no such charge-conjugation asymmetry whatever its hand):

| Level | Free Quotients (Isometry Class) | Total Protected (`T` and `T_2`) | Chiral Conjugate Pairs (`1 R + 1 L`, 1 charge's worth of 1 hand each) | Vector-Like Pairs (`2 R` or `2 L`) | Charge-Symmetric Self-Conjugate Bundles | `H_cnj(T)` `(R, L)` | `H_cnj(T_2)` `(R, L)` |
|---:|:---|---:|---:|---:|---:|:---:|:---:|
| `2` | `M/<T> ~= M/<T_2> ~= Gieseking` | `1` | `0` | `0` | `1` | `(0, 1)` | `(0, 1)` |
| `4` | `M/<T> ~= M/<T_2> ~= Gieseking` | `6` | `2` | `0` | `2` | `(2, 4)` | `(2, 4)` |
| `8` | `M/<T> ~= M/<T_2> ~= Gieseking` | `24` | `9` | `0` | `6` | `(13, 11)` | `(13, 11)` |

- **By turn family (`Circles 0..7`):**
  - **Self-conjugate circles (`Circles 0, 1, 4, 5, 6, 7`):** `6` self-conjugate bundles (one per circle, charge-symmetric) + `6` intra-circle chiral conjugate pairs (`1` in Circle `0`, `2` in Circle `1`, `1` in Circle `4`, `2` in Circle `6`), with identical `(R, L)` totals on $M/\langle T \rangle$ and $M/\langle T_2 \rangle$.
  - **Cross-conjugate circles (`Circle 2` $\leftrightarrow$ `Circle 3`):** `3` cross-circle chiral conjugate pairs (`0` self-conjugate bundles); under $H : M/\langle T \rangle \xrightarrow{\sim} M/\langle T_2 \rangle$, Circle `2` `(2 R, 1 L)` and Circle `3` `(1 R, 2 L)` swap to Circle `2` `(1 R, 2 L)` and Circle `3` `(2 R, 1 L)`, preserving all `3` chiral pairs (`1` charge's worth of `1` hand per pair).

---

## 3. Outcome Against Pre-Registered Expectations (`e1b28b2dc`)

- **E1 (Confirmed):** $\mathrm{Isom}(M) \cong D_4$ has `4` orientation-preserving elements (`1, R, H, HR` $\cong V_4$) and `4` orientation-reversing elements: `2` of order `2` (`T`, `T_2 = R \circ T = H T H^{-1}`) and `2` of order `4` (`S_1 = H \circ T`, `S_2 = (HR) \circ T = S_1^{-1}`).
- **E2 (Confirmed and sharpened):** Exactly **`2` of `4`** orientation-reversing symmetries (`T` and `T_2`, both meridian-preserving) act freely, and **both quotients are isometric to the Gieseking manifold** (explicitly via $H \circ T \circ H^{-1} = a^{-1} L T_2$, as well as Adams 1987). Neither meridian-reversing mirror (`S_1`, `S_2`) acts freely: both have explicit order-`4` rotary reflections (`S_1 B`, `b S_2`) fixing points in $\mathbb{H}^3$.
- **E3 (Confirmed with an unexpected universal invariant):** Both `T` and `T_2` keep the exact same `24` protected bundles (`24 / 24` are $R$-invariant, $H^* E \cong \bar E$, and $T_2$-kept with $|S_{T_2}| = 2$). Under the conjugate lift, every conjugate pair carries opposite hands (`9` chiral conjugate pairs, `0` vector-like pairs, `6` charge-symmetric self-conjugate bundles on both $M/\langle T \rangle$ and $M/\langle T_2 \rangle$). **Bonus exact finding:** the gauge-invariant $R$–$T$ projective 2-cocycle $\alpha^2 = -1$ universally on `24 / 24` protected bundles, proved in three lines from $R T = L^{-1} T R$ and simple $a$-spectrum on $\ker(E(L) + I)$.
- **E4 (Upheld):** Strictly `0 of 19`.

---

## 4. What This Table Does Not Say

1. **No Standard Model generation, gauge group, or matter multiplet is read, assigned, or matched (`0 of 19`).** The per-charge chirality distinction (opposite hands on $\{E, \bar E\}$ = chiral, same hands = vector-like, self-conjugate = charge-symmetric) is pure representation theory on a non-orientable 3-manifold.
2. **No new non-Gieseking free quotient exists inside $\mathrm{Isom}(M)$.** Because all `2` free orientation-reversing symmetries of the figure-eight knot complement are conjugate in $\mathrm{Isom}(M) \cong D_4$, any genuinely different non-orientable quotient would have to come from a different 3-manifold or a finite cover of $M$, not from another element of $\mathrm{Isom}(M)$.
3. **The `4` independent $\pm 1$ lift freedoms on the self-conjugate level factors (`s in {0, 25, 19, 163}`) remain unfixed by $\pi_1(M)$ alone** on $M / \langle T_2 \rangle$ just as on $M / \langle T \rangle$, though those `6` self-conjugate bundles carry no charge-conjugation chirality asymmetry regardless of their $\pm 1$ lift signs.
