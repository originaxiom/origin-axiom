# Cold Pre-Registration & Expectations: Card `M207` (Matter Waves, Monopole Flux, and Family Structure on `L F` = $\mathbb{RP}^3 \# \mathbb{RP}^3 = (S^2 \times \mathbb{R})/\mathbb{Z}_2$)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `f4e805c25` (`Card M207`, `row 2636`, `P-991`)  
**Strict Blinding Custody:** Committed **strictly before** fetching `f4e805c25`, opening any new file on `main`, or running any `M207` code. **`M176` will NEVER be opened.**  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Pre-Registered Expectations (Pure Geometry & Representation Theory, Cold)

### 0. Manifold Geometry, Deck Group, $\mathbb{Z}_2$ Characters, and Folding $T$
- The closed manifold for `L F` done twice (`b++LFLF` with `(0, 1)` filling) is the spherical-product quotient
  $$M = \mathbb{RP}^3 \# \mathbb{RP}^3 = (S^2 \times \mathbb{R}) / \langle \alpha, \beta \rangle,$$
  with round product metric $ds_3^2 = R^2 d\Omega_{S^2}^2 + dt^2$ ($\mathrm{Ric}_3 = \mathrm{diag}(1/R^2, 1/R^2, 0) \ge 0$, scalar curvature $R_3 = +2/R^2 > 0$, evading `B2134` with zero negative energy once a magnetic flux $F_2$ on $S^2$ + $\Lambda_7 > 0$ stabilizes $R$ via $V(u) = a u^3 - b u^5 + c u^7$).
- Deck group $\pi_1(M) = \mathbb{Z}_2 * \mathbb{Z}_2 = \langle \alpha, \beta \mid \alpha^2 = \beta^2 = 1 \rangle$:
  $$\alpha(\vec{n}, t) = (-\vec{n}, -t), \qquad \beta(\vec{n}, t) = (-\vec{n}, L - t), \qquad \gamma = \beta\alpha: (\vec{n}, t) \mapsto (\vec{n}, t + L).$$
- Abelianization $H_1(M; \mathbb{Z}) = \mathbb{Z}_2 \oplus \mathbb{Z}_2$ gives four $\mathbb{Z}_2$ characters $\chi(\alpha), \chi(\beta) \in \{\pm 1\}$:
  - Because $\alpha^*(dt) = \beta^*(dt) = -dt$, there is a **unique** character $\chi_{\text{sym}} = (-1, -1)$ with $b_1(\chi) = 1$ (spanned by $dt$, whose Hodge dual $\star_3 dt = \mathrm{vol}_{S^2}$ is the unique $\chi$-twisted harmonic 2-form!).
- The canonical orientation-reversing folding involution with **two isolated fixed points** $x_1, x_2$ (and zero fixed 2-surfaces) is
  $$T(\vec{n}, t) = (R_z(\pi)\vec{n}, -t + L/2),$$
  fixing $x_1 = [+\hat{z}, L/4]$ and $x_2 = [-\hat{z}, L/4]$ (local action $dT|_{x_p} = -I_3$) and swapping $\alpha \leftrightarrow \beta$ (so both $\chi = (+1,+1)$ and $\chi = (-1,-1)$ are $T$-invariant, with equal signs at $x_1$ and $x_2$).

### 1. Question (1): Light Waves of $S \otimes S' \otimes TM^3$ (With and Without $\chi$, Zero Flux)
- Because $S^2 \times \mathbb{R}$ is a metric product, $\not{D}_3^2 = -\partial_t^2 + \not{D}_{S^2}^2 \ge 0$, so **every** zero mode of $\not{D}_3$ is strictly $t$-independent ($\partial_t \psi \equiv 0$) and satisfies $\not{D}_{S^2}\psi = 0$.
- On $S^2$, the Levi-Civita bundle $S' \otimes TM^3 = S' \otimes (TS^2 \oplus \underline{\mathbb{R}}_t)$ splits into $\mathrm{U}(1)$ line bundles:
  $$S' \otimes TM^3 = \mathcal{O}(+3) \;\oplus\; 2\,\mathcal{O}(+1) \;\oplus\; 2\,\mathcal{O}(-1) \;\oplus\; \mathcal{O}(-3).$$
- By Atiyah–Singer + Lichnerowicz vanishing on round $S^2$, $\not{D}_{S^2} \otimes \mathcal{O}(k)$ has $|k|$ zero modes of $S^2$-chirality $\operatorname{sgn}(k)$ (spin $j = (|k|-1)/2$) and $0$ of the opposite $S^2$-chirality.
- Therefore on the double cover $S^2 \times S^1$ we expect **exactly 10 zero modes**: $3_+ \oplus 2_+ \oplus 2_- \oplus 3_-$ (an $\mathrm{SO}(3)$ triplet $j=1$ and two singlets $j=0$ of each $S^2$-chirality).
- Since $\alpha$ and $\beta$ act identically on $t$-independent modes and swap $\mathcal{O}(+k) \leftrightarrow \mathcal{O}(-k)$:
  - **Untwisted ($\chi = (+1,+1)$):** we expect **5 zero modes** of $\not{D}_3$ ($3$ from $j=1$ + $2$ from $j=0$).
  - **Twisted ($\chi = (-1,-1)$):** we expect **5 zero modes** of $\not{D}_3$ ($3$ from $j=1$ + $2$ from $j=0$).
  - *(Other characters $(+1,-1), (-1,+1)$: 0 zero modes.)*
- **4D Handedness (under folding $T$):** By the Atiyah–Bott fixed-point theorem at the two isolated fixed points $x_1, x_2$ ($dT = -I_3$, $\operatorname{tr}_{S'\otimes TM^3} = 2(-3) = -6$, $\times \frac{1}{4}$ per point $\times 2$ points $= -3$), we expect **3 net families**, which combined with `5` total zero modes predicts:
  $$(N_L, N_R) = (4, 1) \quad (\text{or } (1, 4)) \quad \text{— i.e., **3 net families PLUS 1 vector-like pair }(1_L + 1_R)\text{**}$$
  for both $\chi = (+1,+1)$ and $\chi = (-1,-1)$!
- **Key question to resolve by exact computation:** Can the extra $(1_L + 1_R)$ pair be lifted (parted) by allowed $T$-even metric/bundle deformations or Yukawas, OR is it protected by a conserved charge (which would trigger Kill A: *"pairs that nothing can part"*)?

### 2. Question (2): Magnetic Monopole Flux $F = \frac{m}{2}\mathrm{vol}_{S^2}$ ($m = 1, 2, 3, \dots$) Changing Sign With the Records
- Because $\alpha^*(\mathrm{vol}_{S^2}) = \beta^*(\mathrm{vol}_{S^2}) = -\mathrm{vol}_{S^2}$, a magnetic flux $F = \frac{m}{2}\mathrm{vol}_{S^2}$ on $S^2$ **must** flip sign under $\alpha, \beta$ (an $O(2) = U(1) \rtimes \mathbb{Z}_2$ bundle twisting charge $+q \leftrightarrow -q$).
- For a field of effective flux integer $N = q m \ge 0$, twisting $S' \otimes TM^3$ by $\mathcal{O}(+N)$ shifts the 6 line-bundle degrees to $(N+3, N+1, N+1, N-1, N-1, N-3)$, giving exact zero-mode counts $(N_+, N_-)$ on $S^2$:
  - $N = 0$: $(5, 5)$ (total `10` on $S^2$, `5` on $M$)
  - $N = 1$: $(8, 2)$ (total `10` on $S^2$, `5` on $M$ — two $\mathcal{O}(-1)$ modes hit degree $0$ and vanish!)
  - $N = 2$: $(13, 1)$ (total `14` on $S^2$, `7` on $M$)
  - $N = 3$: $(18, 0)$ (total `18` on $S^2$, `9` on $M$ — single $S^2$-chirality!)
  - $N \ge 3$: $(6N, 0)$ (total $6N$ on $S^2$, $3N$ on $M$).
- **Expected surprise / potential kill to verify explicitly:** Under $T(\vec{n}, t) = (R_z(\pi)\vec{n}, -t + L/2)$, $R_z(\pi)$ rotates $\mathcal{O}(N)$ at the North vs South poles by $e^{\pm i\pi N/2}$ (ratio $(-1)^N$)! We therefore expect:
  - **Odd $N = 1, 3, \dots$:** half-integer spins $j \in \frac{1}{2} + \mathbb{Z}$ have equal numbers of opposite $T$-eigenvalues (or opposite fixed-point signs at $x_1, x_2$), which may force **$N_L - N_R = 0$** (pure vector-like pairs — **Kill B** if $T$ preserves $A$, OR shifted if $T$ flips $A \mapsto -A$!).
  - **Even $N = 2, 4, \dots$:** integer spins $j \in \mathbb{Z}$ preserve $|N_L - N_R| = 3$ (potentially flipping overall chirality sign $(-1)^{N/2}$), while adding $(3N - 3)/2$ extra vector-like pairs for $N \ge 4$ (and `(5, 2)` = 3 net + 2 pairs at $N = 2$!).
  We will compute BOTH $T$-even ($T^*A = +A$) and $T$-odd ($T^*A = -A$, i.e. $O(2)$ charge-conjugating under $T$) lifts explicitly in exact matrix algebra!

### 3. Question (3): What Tells the Three Apart? ("One and Two" / "A Charge")
- On round $\mathbb{RP}^3 \# \mathbb{RP}^3$, the continuous isometry group is **$\mathrm{SO}(3)$** (rotations of $S^2$, commuting with $\alpha, \beta$).
- The folding involution $T$ picks the axis $\hat{z}$ through $x_1, x_2$, breaking $\mathrm{SO}(3) \to \mathrm{O}(2) = \mathrm{U}(1)_z \rtimes \mathbb{Z}_2$!
- Therefore, **BOTH** exist naturally on `L F`:
  - **A conserved $\mathrm{U}(1)_z$ charge** ($J_z$, axial angular momentum around the $x_1$–$x_2$ axis — a genuine continuous KK $\mathrm{U}(1)$ gauge/global charge!).
  - **A `1 + 2` split**: the $j = 1$ triplet splits under $\mathrm{O}(2)$ into **`1`** neutral mode ($J_z = 0$) and **`2`** charged conjugate modes ($J_z = \pm 1$), while the $j = 0$ singlets carry $J_z = 0$!
- **Potential physics catch to check:** If the 3 net families carry $J_z = (0, +1, -1)$ while the Higgs $H$ (from $dt$, which is an $\mathrm{SO}(3)$ singlet with $J_z = 0$!) carries $J_z = 0$, then $\mathrm{U}(1)_z$ would make the Yukawa matrix **strictly diagonal** (zero CKM mixing!) unless either $H$ carries $J_z \neq 0$ or $\mathrm{U}(1)_z$ is broken (e.g. by squashing $S^2$ or by $T$-fixed-point terms).

0 of 19.
