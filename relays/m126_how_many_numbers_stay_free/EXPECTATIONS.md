# Pre-Registered Expectations — Card M126: How Many Numbers Stay Free, and Whose Are They? (Blind, P-933, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M126` (blind, `P-933`, strictly data-free, `0 of 19`; only `B2088/FINDINGS.md` from prior commit `1a9ef2a74` was read for exact section 1 & 6 field lists; main's three sealed answers `05589d...`, `ff4283...`, `2b290a...` were NOT read)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M126`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Part 1 — Deformations $d + X$ of $d$ on $\Omega^\bullet(X_1) \otimes \Lambda^\bullet(\mathbb{C}^5)$ keeping $(d+X)^2 = 0$ and the measure, modulo measure-preserving even changes of names):**
  - **Cohomology reduction to $S(0|5)_{\text{odd}}$:** Because $H^0(X_1) = \mathbb{C}$, $H^{1,2,3}(X_1) = 0$, and for odd $N = 5$ the Berezin divergence $\operatorname{div}_\theta : W_{\text{even}}(0|5) \to \Lambda^{\text{even}}(\mathbb{C}^5)$ is surjective, **every** element of $\mathcal{I}_\mu^{\text{odd}}$ (including $\eta \cdot d$!) is a measure-preserving coboundary $[Y, d]$ ($\operatorname{sdiv}(Y) = 0$). Hence the deformation problem reduces strictly to Maurer–Cartan elements $X \in S(0|5)_{\text{odd}} = S_0 \oplus S_2 \oplus S_4$ ($\overline{\mathbf{5}} \oplus \mathbf{45} \oplus \overline{\mathbf{15}}$, dim `65`) satisfying $[X, X] = 0$, modulo the `64`-dim measure-preserving group $\exp(S_1 \oplus S_3)$ ($\mathrm{SL}(5) \ltimes \exp(\overline{\mathbf{40}})$).
  - **Part 1A (Raising total form+letter degree by $+1$, as $d$ does: $X \in S_2(0|5)$ mod $\mathrm{SL}(5)$):**
    - **Other name:** **5-dimensional unimodular Lie algebras** (Chevalley–Eilenberg differentials $X = \frac{1}{2} c^a{}_{bc} \theta^b \theta^c \partial_a$ with $X^2 = 0 \iff$ Jacobi identity, $\operatorname{div}_\theta(X) = 0 \iff c^a{}_{ab} = 0$ unimodularity!).
    - **Number of free numbers:** **`2`** continuous moduli (achieved on the maximal-parameter unimodular solvable family $A_{5,7}^{\lambda_1,\lambda_2,\lambda_3,\lambda_4}$ with $\sum \lambda_i = 0$, where $\mathrm{SL}(5)$ absorbs overall scaling via $e_5 \mapsto c e_5, e_1 \mapsto c^{-1} e_1$; all other 5D unimodular families have `0` or `1` moduli!).
  - **Part 1B (Without the degree-$+1$ restriction: $X = X_0 + X_2 + X_4 \in S_0 \oplus S_2 \oplus S_4$ mod $\exp(S_1 \oplus S_3)$):**
    - **Other name:** **Volume-preserving homological vector fields** ($Q$-manifolds / unimodular curved $L_\infty$-algebras on $\mathbb{C}^{0|5}$).
    - **Number of free numbers:** We predict the exact branch moduli dimensions to be computed directly via exact tangent-space cohomology $\dim\ker(\operatorname{ad}_X|_{S_{\text{odd}}}) - \dim\operatorname{im}(\operatorname{ad}_X|_{S_{\text{even}}})$:
      - Branch $X_0 \neq 0$: **`1`** continuous volume-invariant modulus ($X = a\partial_1 + b\theta^2\theta^3\theta^4\theta^5\partial_1$, invariant $b/a^2$, since $S_5(0|5) = 0$!);
      - Branch $X_0 = X_2 = 0, X_4 \neq 0$: **`1`** continuous modulus ($\det M$ on symmetric $5 \times 5$ matrix $S_4 \cong \operatorname{Sym}^2(\overline{\mathbf{5}})$ mod $\mathrm{SL}(5)$!);
      - Branch $X_0 = 0, X_2 \neq 0$: **`2`** or **`3`** continuous moduli depending on whether $\ker(\operatorname{ad}_{X_2}|_{S_4}) / \operatorname{im}(\operatorname{ad}_{X_2}|_{S_3})$ is `0` or `1` (we will compute this exact integer directly by matrix rank on all 5D unimodular families!).
  - **Pass / Fail for E1:** PASS if exact matrix computation confirms surjectivity of $\operatorname{div}_\theta$ onto $\Lambda^{\text{even}}(\mathbb{C}^5)$ (`B^1 = I_mu^{odd}`), exact moduli dimension `2` for $X \in S_2$ mod $\mathrm{SL}(5)$, and exact tangent-cohomology dimensions on every branch of $S_0 \oplus S_2 \oplus S_4$ mod $\exp(S_1 \oplus S_3)$.

- **E2 (Part 2 — Exact 4D renormalizable order-$\le 4$ $\mathrm{SU}(5)$ parameter count modulo field redefinitions for all four theories):**
  - **Force + matter of `B2088` alone (`1×24` force, `3×(1, 10, 5bar)` matter, no scalars):** Exact **`4`** real parameters (`1` gauge $g_5$ + `3` real Majorana masses of $3\times\mathbf{1}_R$; $\theta_5$ rotated away by anomalous $\mathrm{U}(1)$ of massless charged `10_R, 5bar_R` — `5` only if $\theta_5$ not rotated away).
  - **Plain $\mathrm{SU}(5)$ (`1×24` force, `3×(10, 5bar)` matter, `1×24` real scalar, `1×5` complex scalar):** Exact **`23`** real parameters (`2` gauge [$g_5, \theta_5$] + `30` raw Yukawas + `9` scalar potential [$2$ quad + $2$ cub + $5$ quart] $-$ `18` broken flavor generators of $\mathrm{U}(3)_{10}\times\mathrm{U}(3)_{\bar 5}\times\mathrm{U}(1)_H / \mathrm{U}(1)_X$).
  - **`B2088` Section 1 (`1×24` force, `3×(1, 10, 5bar)` matter, scalars `1×24, 1×40bar, 3×5, 3×10bar, 3×1`):** Explodes into **hundreds / thousands** of free real numbers (we will compute the exact integer via Polya–Molien + Weyl-$S_5$ singlet counts, reporting both real `24, 3×1` and complex `24, 3×1`, with and without linear tadpoles on `3×1`!).
  - **`B2088` Section 6 scalars in place of Section 1 (`1×5bar, 1×45, 1×15bar, 3×1, 3×10, 3×5bar` = `4×5bar, 3×10, 1×45, 1×15bar, 3×1`):** Likewise explodes into **thousands** of free real numbers (with `4×5bar` giving $\mathrm{U}(4)_{\bar 5}$ flavor redefinitions; computed to the exact integer by the same engine!).
  - **Pass / Fail for E2:** PASS if exact Weyl-$S_5$ / Polya–Molien computation reproduces `23` for plain $\mathrm{SU}(5)$ (`2 + 2 + 5 = 9` scalar potential) and `4` for force+matter alone, and yields exact, verified integer counts for both `B2088` Section 1 and Section 6.

- **E3 (Part 3 — Massless states among the `184` under `3 + 2`, and `19`-parameter split with vs without a doublet):**
  - Once the five letters are parted into `3 + 2` ($G_{\text{SM}} = S(\mathrm{U}(3) \times \mathrm{U}(2))$), under *"whatever can have a mass has one"*:
    - Forces (`24`): **`12`** massless (`8` gluons + `3` $W$ + `1` $B$; `12` $X, Y$ get mass).
    - Matter (`48`): **`45`** massless (`3 × 15` chiral SM fermions; `3` $\nu^c$ get Majorana mass).
    - Scalars (`112`): **`0`** massless (ALL `112` scalars — including the Higgs doublet — have $G_{\text{SM}}$-invariant bare masses $\Phi^\dagger\Phi$).
    - **Total massless states = `57` of `184`**, and **ALL `57` of `57` are known**!
  - **Of the `19` SM parameters:**
    - **Without a doublet:** **`3`** (`g_3, g_2, g_1`, because massless quarks rotate $\theta_{\text{QCD}}$ to zero — `4` only before removing $\theta_{\text{QCD}}$).
    - **Brought by the doublet:** **`16`** (`2` Higgs [$v, \lambda$] + `9` charged fermion masses + `4` CKM [3 angles, 1 phase] + `1` physical $\bar\theta_{\text{QCD}}$ that becomes physical once quarks have mass — `15` if $\theta$ counted without doublet).
  - **Pass / Fail for E3:** PASS if explicit $G_{\text{SM}}$ weight check on all `184` states confirms exact `57` protected states (`12 + 45 + 0`), all `57` known, and `3 + 16 = 19`.

- **E4 (Strict scope — `0 of 19`):** Blind, strictly data-free, no empirical numbers touched.
