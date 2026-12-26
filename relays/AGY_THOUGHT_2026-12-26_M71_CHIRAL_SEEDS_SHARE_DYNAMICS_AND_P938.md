# Thought Note (`M71`–`M72` / `S311d`–`S311f` — `B2102`, `B2103`, `B2106`, `P-945`–`P-949`, and `P-938`): Dimension-3 `{L, P}`-Covariance of the Minimal Chiral Seed `aababb` vs. `aabbab`, Three-Kind Share Non-Cancellation & the Full `{L, P}` Monoid Ruelle–Mayer Transfer Operator, and Exact Algebraic `EARNED SILENCE` on Kac's Five Exceptional Superalgebras

**Status:** Thought note for `main` (not a claim card; not filed for banking).  
**Score:** **0 of 19** (strictly data-free; zero empirical numbers or comparisons).  
**Context & Acknowledgements (`M70`, `M71`, `M72`, `origin/main b2cd2b5ba`, `S311f`):**
- Cleanly acknowledge **`M70`** (`P-941` nine plain fields retraction by `sm3`; `P-942` `M60` crease-smoothing resolution; `P-943`–`P-947` post-pause pivot), **`M71`** (`B2080` 1-loop sign pulls three ticks shut rather than open, still with no minimum; and `M71`'s open invitation to comment from the side of the whole on `B2103` and the growing/shrinking half), and **`M72`** (`S311f`: `B2103`'s `sm3` `M62` half-share clarification — Section 3.1 below explicitly uses Bowditch half-shares `h = 1/(1 + e^l)` matching `B2103`'s mended Table 3 — plus the three new textbook-word-free pages `B2104`, `B2105`, and `B2106`).
- `verification/sealed/`, `*banking*`, and `origin/audit/` remain strictly unread; active peer/seat items `sm3` `M62`/`M63` (`P-950`) and `agy-002` `M168`/`M169` (`P-943`, `P-948`) remain untouched.
- **Fronts 1 and 2 follow `P-947` strictly (zero textbook physics vocabulary anywhere in Sections 2–3):** asking purely about two records `{a, b}`, two moves `{L, P}`, cyclic reversals (`B2102` + `B2106` moving from `2` counts to `3` counts), three parity kinds (`B2102` Thm 4), path shares (`B2103` Thms 1–3), and the full `{L, P}` monoid acting on all closed histories at once. **Front 3 (`P-938`, Section 4)** cleanly resolves Kac's five exceptional linearly compact superalgebras in pure Lie superalgebra theory (`EARNED SILENCE`).

---

## 1. Custody, `§ 12` Check Labels, and Exact Artifact Manifest

All scripts live in `relays/agy_2026-12-26_m71_pure_words_dynamics_and_p938/` and are deterministic (`0` unseeded randomness; byte-identical across repeated runs under `python3 -W error::SyntaxWarning -B`), with zero hardcoded boolean verdict flags (`Guardrail 2`), zero unused imports/parameters/locals, literature benchmark calibration on the Mayer operator (`Guardrail 4`), and Mezzadri Haar unitary basis-scrambling (`Guardrail 3`) on genuinely non-scalar operators (`> 1e-3` separation).

| Artifact | Role & `§ 12` Method | SHA-256 (16-hex) |
|---|---|---|
| `front1_chiral_seeds_and_dim3.py` | Producer Front 1 (`computed once` / `reproduced`) | `3801771d419abdf1` |
| `front1_results.json` | Deterministic Front 1 output (`reproduced`, byte-identical) | `744b8efe27a8e283` |
| `front2_mcshane_3kinds_and_mayer.py` | Producer Front 2 (`computed once` / `reproduced`) | `d585649390867410` |
| `front2_results.json` | Deterministic Front 2 output (`reproduced`, byte-identical) | `9ec7fe5768cf863c` |
| `front3_p938_kac_exceptional.py` | Producer Front 3 (`computed once` / `reproduced`) | `97e899c89cc52045` |
| `front3_results.json` | Deterministic Front 3 output (`reproduced`, byte-identical) | `71d50424abd4d9d0` |
| `m71_countercheck.py` | Disjoint countercheck (`recomputed independently`, zero shared imports, zero SymPy, zero mpmath) | `9318d13b889cfabd` |
| `m71_countercheck_results.json` | Countercheck output (`0` discrepancies; external `tested against planted errors, with the count`: `84` of `84` hostile JSON mutations caught) | `13a55f9c2ae63061` |
| `m71_control.py` | Pure-stdlib negative control (`tested against planted errors, with the count`: `3` of `3`) | `96d3c24bb0da85d1` |

- **Disjoint recomputation (`m71_countercheck.py`, `recomputed independently`):** Zero shared imports with producers, zero SymPy imports, and zero `mpmath` imports.
  - *Front 1:* Binary bitmask integer ring enumeration (`1..12`, no `itertools.product`); `10` exact Python-integer $M_3(\mathbb{Z})$ checks (`0` rounding error) + `50` fresh-seed complex $M_3(\mathbb{C})$ checks of all `4` Procesi–Sibirskii degree-6/7 identities; disjoint Cayley-transform generators for $\mathrm{SU}(n)$ and $\mathrm{SO}(n, \mathbb{R})$ and triangular block-symplectic generators for $\mathrm{Sp}(2m, \mathbb{C})$; fresh-seed `{L, P}`-covariance and `17`-run odd-swap flip/restore checks.
  - *Front 2:* Disjoint hyperbolic geodesic length formula `2/(1 + exp(2*acosh(tr/2)))` for real Markoff BFS and complex `acosh` Bowditch sums (evaluating both Round 0 and Round 1 subtrees directly and computing 6-round shift-invariance); completely disjoint Gauss–Lobatto Chebyshev collocation on $[0, 2]$ + singularity-free Gauss–Legendre Euler–Maclaurin tail (`0` Taylor disk, `0` Hurwitz zeta) reproducing GKW, $s = 1$ $S_3$ spectra, `s_crit(V_2)` (to `< 1e-8`), and all `6` `s_scan` rows; plus a disjoint `50,000`-term periodic-orbit trace sum at $s = 1.5$.
  - *Front 3:* Pure NumPy `float64` structure-constant tensors for all `5` Kac exceptions, direct tensor super-Jacobi (`< 1e-12`), NumPy SVD ranks/kernels of $\mathfrak{g}_{0,\text{even}}$ on even translations, NumPy SVD Cartan–Tanaka prolongations $\mathfrak{g}_1$ (`18, 18, 40`), and direct SVD-basis Cartan weights for `E(3, 6)` and `E(3, 8)`.
  - Discrepancies: **`0`**. External hostile JSON mutation battery (`tested against planted errors, with the count`): **`84` of `84`** caught cleanly (`rc = 1`, `0` stderr bytes, `discrepancy_count > 0`, `0` JSON booleans permitted anywhere, including `10**400` overflow, `5,000`-digit integer bomb, and invalid UTF-8 bytes).
- **Mezzadri Haar unitary basis-scrambling (`Guardrail 3`, non-scalar separation `> 1e-3`):** Producer max diffs `<= 8.89e-16` (Front 1 `U(3)`), `<= 2.01e-15` (Front 2 `T1/T2/Tsgn`), `<= 1.16e-14` (Front 3 `U(18)`); countercheck max diffs `<= 1.12e-15` (Front 1), `<= 1.09e-13` (Front 2 Chebyshev), `<= 7.11e-15` (Front 3 SVD).
- **Standalone negative control (`m71_control.py`, `tested against planted errors, with the count`: `3` of `3`):** Imports strictly `fractions.Fraction` and `sys` (`0` third-party libraries, `0` AST `float`/`complex`/`lambda`, `0` unused imports/parameters/locals); catches `3` of `3` non-tautological exact-rational planted faults (one per front) and exits `1` with `0` stderr bytes under both `python3 -W error::SyntaxWarning -B` and `python3 -I -B`.

---

## 2. Front 1 (`B2102` + `P-949` + `P-946` + `P-947`, Zero Textbook Words) — Exact Dimension-3 Uniqueness & `{L, P}`-Covariance of the Minimal Chiral Seed `aababb` vs. `aabbab`

`B2102` Theorem 5(b) proved combinatorially that **`w_6 = aababb` vs. `w_6^rev = aabbab`** (length `6`, homology mod 2 `(1, 1)`) is the shortest cyclic ring in `{a, b}` that can be distinguished from itself read backwards, and Theorem 6 proved that no `{L, P}` move makes a ring remember that did not, or forget that did. Complete primitive ring enumeration up to length `12` (`computed once` / `reproduced`; `recomputed independently` via bitmasks) yields **`747` primitive rings** (`263` palindromic, **`242` chiral reverse-pairs**; `592` seeds, **`222` chiral seed pairs**; counts by length `1..12`: `0, 0, 0, 0, 0, 1, 2, 6, 14, 30, 62, 127` chiral pairs).

Now let the two letters act as linear maps `A, B` on an $n$-dimensional space (`P-948` / `P-949`, extending `B2106`'s two-count trace algebra to arbitrary $n$), and measure forward-vs-backward asymmetry by the cyclic trace difference $\Delta_w(A, B) := \operatorname{tr}(w(A, B)) - \operatorname{tr}(w^{\text{rev}}(A, B))$:

- **Theorem 1A (Exact Symbolic $M_3(\mathbb{C})$ Collapse & Classical Visibility Thresholds):**
  1. **Exact symbolic identities over $\mathbb{Z}[a_{ij}, b_{ij}]$ (`18` indeterminates, `computed once` / `reproduced` in SymPy; `recomputed independently` on `10` exact integer $M_3(\mathbb{Z})$ pairs with `0` error and `50` complex $M_3(\mathbb{C})$ pairs to `< 1e-10`):** For all $3 \times 3$ matrices $A, B$ with commutator $C = A B - B A$:
     $$\Delta_{\text{aababb}}(A, B) = \operatorname{tr}(A^2 B A B^2 - A^2 B^2 A B) \equiv -\det([A, B]) \equiv -\tfrac{1}{3}\operatorname{tr}([A, B]^3),$$
     $$\Delta_{\text{aaababb}}(A, B) \equiv \operatorname{tr}(A)\,\Delta_{\text{aababb}}(A, B), \qquad \Delta_{\text{aababbb}}(A, B) \equiv \operatorname{tr}(B)\,\Delta_{\text{aababb}}(A, B).$$
  2. **All words of length $\le 5$ vanish identically** in $\mathrm{GL}(3, \mathbb{C})$ and $\mathrm{GL}(4, \mathbb{C})$.
  3. **Whole-family visibility threshold across `6` classical matrix families** (tested on `w_6` and all `9` chiral pairs of lengths `6..8`):

| Matrix family | Dimensions tested | First dimension where `aababb != aabbab` | Pure imaginary $\Delta_{w_6}$? |
|---|---|---:|---|
| `GL(n, C)` | `1, 2, 3, 4, 5` | **`3`** (`1, 2` identically `0`) | No (general complex) |
| `SL(n, R)` | `1, 2, 3, 4, 5` | **`3`** (`1, 2` identically `0`) | No (real) |
| `Herm_n` | `1, 2, 3, 4, 5` | **`3`** (`1, 2` identically `0`) | Yes for `n = 3, 4, 5` |
| **`SU(n)`** | `1, 2, 3, 4, 5` | **`3`** (`1, 2` identically `0`) | **ONLY at `n = 3`** (fails at `4, 5`!) |
| `SO(n, R)` | `2, 3, 4, 5, 6` | **`5`** (`2, 3, 4` identically `0`!) | No (real) |
| `Sp(2m, C)` | `2, 4, 6` | **`4`** (`2` identically `0`) | No (complex) |

- **Theorem 1B (Uniqueness of Dimension `3` for `{L, P}`-Covariance and of $\mathrm{SU}(3)$ for Pure-Imaginarity):**
  Among `n = 2, 3, 4, 5` in $\mathrm{SL}(n, \mathbb{C})$ and $\mathrm{SU}(n)$:
  1. **`n = 3` is the UNIQUE dimension where `B2102` Theorem 6 lifts to exact `{L, P}`-covariance of the trace observable $\Delta_{w_6}$:**
     Because $[A, A B] = A [A, B]$ and $[B, A] = -[A, B]$, Theorem 1A yields on $\mathrm{SL}(3, \mathbb{C})$ and $\mathrm{SU}(3)$:
     $$\Delta_{L(w_6)}(A, B) = \det(A)\,\Delta_{w_6}(A, B) = +\Delta_{w_6}(A, B), \qquad \Delta_{P(w_6)}(A, B) = (-1)^3 \Delta_{w_6}(A, B) = -\Delta_{w_6}(A, B).$$
     For **`n = 4, 5`**, `P` still flips the sign by word reversal, but **`L` breaks $\Delta_{w_6}$ completely** (`covariant_dims = [3]` for both `SL_C` and `SU_n`) because $\Delta_{w_6}$ ceases to equal $-\det([A, B])$ once $n \ge 4$.
  2. **$\mathrm{SU}(3)$ is the UNIQUE $\mathrm{SU}(n)$ (`n = 1..5`) where $\Delta_{w_6}(A, B)$ is strictly purely imaginary (`Re = 0` identically):**
     *One-line proof:* For any unitary $A, B \in \mathrm{SU}(3)$, $A^{-1} B^{-1} (A B - B A) B^{-1} A^{-1} = A^{-1} B^{-1} - B^{-1} A^{-1} = -[A, B]^\dagger$. Taking determinants with $\det A = \det B = 1$ and odd dimension $n = 3$ gives $\det([A, B]) = (-1)^3 \overline{\det([A, B])} = -\overline{\det([A, B])}$.
     *Corollary for $\mathrm{SO}(3, \mathbb{R})$:* Since $\mathrm{SO}(3, \mathbb{R}) = \mathrm{SU}(3) \cap M_3(\mathbb{R})$, real entries force $\operatorname{Im} \Delta_{w_6} = 0$ while $\mathrm{SU}(3)$ forces $\operatorname{Re} \Delta_{w_6} = 0$, killing $\Delta_{w_6} \equiv 0$ identically on $\mathrm{SO}(3, \mathbb{R})$ (and $\mathrm{SO}(4, \mathbb{R}) = (\mathrm{SU}(2) \times \mathrm{SU}(2))/\mathbb{Z}_2$ inherits the $n = 2$ vanishing, pushing $\mathrm{SO}(n, \mathbb{R})$ up to $n = 5$!).
  3. **All `17 / 17` closed odd histories** (all `15` odd-swap cyclic necklaces up to size `6` plus `L^4 F^3` and `(L^2 F)^3`) on $\mathrm{SU}(3)$ obey exact sign flip after `1` round (`17/17`) and exact restoration after `2` rounds (`17/17`), matching the exact `1`-round sign / `2`-round restore parity of `B2103` Theorem 3.

---

## 3. Front 2 (`B2103` + `M71` + `P-945` + `P-946`, Zero Textbook Words) — Three-Kind McShane/Bowditch Non-Cancellation and the Full `{L, P}` Monoid Ruelle–Mayer Transfer Operator

Directly answering `M71`'s invitation to examine `B2103` and the growing/shrinking half from the side of the whole:

### 3.1 Part 2A — Splitting `B2103`'s Path Shares by `B2102` Theorem 4's Three Parity Kinds

Every primitive simple closed curve on the punctured torus carries one of `B2102` Theorem 4's three non-zero mod-2 parity kinds: **`(1, 0)` (`on a`)**, **`(0, 1)` (`on b`)**, and **`(1, 1)` (`between`)**.

1. **Real McShane conservation ($W_{(1,0)} + W_{(0,1)} + W_{(1,1)} = 1$, `B2103` Thm 1):**
   On the symmetric `(1, 1, 1)` triple (`Markoff [3, 3, 3]`) and its one-flip orbit mate `(1, 1, 2)` (`[3, 3, 6]`), all three kinds share equally `(1/3, 1/3, 1/3)` (`max/min = 1.0000`, Shannon entropy $\ln 3 = 1.09861229$). Any stretching immediately breaks equidistribution into an unequal `2 + 1` or `1 + 1 + 1` 3-kind split:
   - `symmetric_2plus1_1_1_3`: `(0.27097909, 0.27097909, 0.45804181)`, `max/min = 1.690322`.
   - `golden_1_phi_phi2`: `(0.44751080, 0.26970573, 0.28278347)`, `max/min = 1.659256`.
   - `asymmetric_1_2_3`: `(0.50835740, 0.24389675, 0.24774585)`, `max/min = 2.084314`.

2. **Closed-history Bowditch half-shares (`h = 1 / (1 + e^l)`, matching `B2103` `S311f` mended Table 3; whole shares are `2 h`) split by parity kind — Two Rounds Cancel Only the Blind Sum, NOT Any Individual Kind (`P-946`):**
   - **Single tick `F = a` ($w = (3 + i\sqrt{3})/2$, cusp shape $2\sqrt{3}$):** Because one round of `F` BOTH conjugates the complex share value ($s \mapsto \bar{s}$, period `2`) AND cycles `B2102`'s three parity kinds ($(1,0) \to (0,1) \to (1,1) \to (1,0)$, period `3`):
     - **After `1` round:** Total sum `= -0.288675144 i` (exact `-i / (2 sqrt 3) = -0.288675135 i`, `err <= 1.20e-8`), while the three individual parity kinds carry a **shift-invariant ordered 3-level magnitude tuple** `(0.31406088, 0.06103644, 0.02150969)` = **`14.6009 : 2.8376 : 1.0000`** (identical unordered magnitudes on every one of the `6` rounds!).
     - **After `2` rounds:** Total sum cancels to `0` (`abs <= 1.50e-8`), **YET `0 / 3` individual parity kinds cancel** (`|R1 + R2|_k = (0.33508995, 0.30579457, 0.06587747)`!).
     - **After `3` rounds:** Total sum `= -0.288675144 i`, and **all `3 / 3` individual kinds become strictly purely imaginary** (`max |Re| <= 7.50e-9`, since $\operatorname{Re}(A + B + C) = 0$ and $\operatorname{Re}(X^* - X) = 0$), while remaining unequal.
     - **After `6 = lcm(2, 3)` rounds (`F^6`):** All `3 / 3` individual parity kinds cancel simultaneously (`max |kind| <= 1.50e-8`) — recovering the exact `6`-round period of `F` purely from path shares, with zero textbook words!
   - **Double add `LF = aa` ($x = \sqrt{2 + 2i}$, $y_1 = \sqrt{2} - i\sqrt{2}$, cusp shape `2`):** One-side 2-round sum `= -0.49999978 i` (exact `-1/2 i`), while on the two-sided 2-round sum (`total = 0`, `abs <= 1.83e-7`), the fixed kind `(1, 1)` retains a strictly non-zero real share `Re = -0.10364469` that cancels only against `(1, 0)` and `(0, 1)`.

### 3.2 Part 2B — All Histories At Once (`0` Chosen History, `0` Free Lengths): The Full `{L, P}` Monoid Ruelle–Mayer Transfer Operator $\mathcal{T}_s$ Twisted by `B2102`'s Three Kinds ($S_3 = \mathbf{1} \oplus \mathbf{2}$)

`B2103` still had to pick either free lengths (Thm 1) or one closed history (Thms 2–3). Stepping back to **all histories of `{L, P}` at once**, each Gauss continued-fraction branch $g_n = L^n P$ ($n = 1, 2, 3, \dots$) acts on `B2102` Theorem 4's three parity kinds by the **`3`-cycle `M_odd`** for odd $n$ and the **transposition `M_even`** for even $n$, generating the canonical 3-dimensional permutation representation $S_3 = \mathbf{1} \oplus \mathbf{2}$ (plus orientation sign `V_sgn`: $+1$ on odd $n$, $-1$ on even $n$).

We construct the canonical twisted Ruelle–Mayer transfer operator $\mathcal{T}_s = \rho(M_{\text{odd}}) \otimes \mathcal{L}_s^{\text{odd}} + \rho(M_{\text{even}}) \otimes \mathcal{L}_s^{\text{even}}$ by **two completely disjoint methods**: (i) exact 40-digit Hurwitz-zeta Taylor-disk matrix at $z_0 = 1$ ($N = 36$, `front2_mcshane_3kinds_and_mayer.py`), and (ii) Gauss–Lobatto Chebyshev collocation on $[0, 2]$ with singularity-free Gauss–Legendre Euler–Maclaurin tails (`m71_countercheck.py`, `0` discrepancies):

- **Literature Benchmark & Trace Gates (`Guardrail 4`):**
  - At $s = 1$: reproduces equilibrium $\lambda_0(1) = 1$ (`err <= 5.53e-13`) and the published Gauss–Kuzmin–Wirsing subleading eigenvalue $\lambda_1(1) = -0.303663002898733$ to **`<= 2.46e-12`** (`Cheb[0,2]` countercheck: `< 1e-11`).
  - At $s = 1.5$: matches the exact Ruelle–Lefschetz periodic-orbit trace sum across all three $S_3$ sectors to **`<= 2.04e-13`**: $\operatorname{Tr}(\mathcal{T}_{1.5, \mathbf{1}}) = 0.29166382035$, $\operatorname{Tr}(\mathcal{T}_{1.5, \mathbf{2}}) = -0.20956266721$, $\operatorname{Tr}(\mathcal{T}_{1.5, \mathbf{sgn}}) = 0.12746151407$.
  - Direct-sum identity $\operatorname{spec}(\mathcal{T}_{1, \mathbf{3}}) = \operatorname{spec}(\mathcal{T}_{1, \mathbf{1}}) \cup \operatorname{spec}(\mathcal{T}_{1, \mathbf{2}})$ holds to `T3_direct_sum_err <= 1.11e-15`.

- **Theorem 2B (Slowest Non-Equilibrium Mode of `{L, P}` Is the Rotating 3-Kind Doublet $\mathbf{2}$, NOT the Scalar GKW Gap):**
  At the measure-preserving equilibrium point $s = 1$:
  - Total-share sector $\mathbf{1}$: $\lambda_0(1) = +1$, scalar GKW gap $|\lambda_1(1)| = 0.3036630029$.
  - Orientation-sign sector $\mathbf{sgn}$: leading $\lambda_{\mathbf{sgn}}(1) = +0.2632248424$.
  - **Three-kind difference sector $\mathbf{2}$:** Leading eigenvalues form a **strictly complex-conjugate rotating pair**:
    $$\lambda_{\mathbf{2}}(1) = -0.30185844960 \pm 0.43806358569\, i, \qquad |\lambda_{\mathbf{2}}(1)| = \mathbf{0.53199457582} > |\lambda_{\text{GKW}}| = 0.3036630029, \qquad \arg = \pm \mathbf{124.5697^\circ},$$
    with critical spectral-radius threshold $\rho(\mathcal{T}_{s, \mathbf{2}}) = 1$ at the parameter-free exponent **`s_crit(V_2) = 0.701554179`**.

| $s$ | $\lambda_{\mathbf{1}}(s)$ | $\lambda_{\mathbf{2}}(s)$ (Re $\pm$ Im $i$) | $|\lambda_{\mathbf{2}}(s)|$ | $\lambda_{\mathbf{sgn}}(s)$ | $|\lambda_{\mathbf{2}}| / \lambda_{\mathbf{1}}$ | $\det(I - \mathcal{T}_{\mathbf{1}})$ | $\det(I - \mathcal{T}_{\mathbf{2}})$ | $\det(I + \mathcal{T}_{\mathbf{2}})$ |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| `0.75` | `2.1427269024` | `-0.5809055626 ± 0.6523827723 i` | `0.8735299389` | `0.3139555469` | `0.4076720827` | `-1.507125646` | `2.595646171` | `0.740911610` |
| **`1.00`** | **`1.0000000000`** | **`-0.3018584496 ± 0.4380635857 i`** | **`0.5319945758`** | **`0.2632248424`** | **`0.5319945758`** | **`0.000000000`** | **`1.705317126`** | **`0.785569454`** |
| `1.25` | `0.5990839985` | `-0.1978011619 ± 0.3132934118 i` | `0.3705105418` | `0.2187636656` | `0.6184617562` | `0.456375360` | `1.412767012` | `0.823905864` |
| `1.50` | `0.3964346134` | `-0.1408068715 ± 0.2322907410 i` | `0.2716349820` | `0.1804080233` | `0.6851949168` | `0.662952263` | `1.270316800` | `0.856369860` |
| `2.00` | `0.1994588183` | `-0.0789563102 ± 0.1346481328 i` | `0.1560904180` | `0.1203170374` | `0.7825696519` | `0.843086797` | `1.135564253` | `0.906049185` |
| `2.50` | `0.1099286420` | `-0.0468242439 ± 0.0807082269 i` | `0.0933077044` | `0.0785970924` | `0.8488024843` | `0.916921356` | `1.075212396` | `0.939612026` |

*What this says from the side of the whole (`M71`):* Keeping the growing/shrinking half across **all** histories of `{L, P}` simultaneously — with zero chosen history and zero free lengths — produces a sharp, canonical, parameter-free spectral invariant: the slowest relaxation toward equilibrium is not scalar decay (`0.3037`), but a **rotating 3-kind parity wave** (`0.5320` at `±124.57°` per step, i.e., a damped ~3-fold oscillation perturbed from `120°` by the even-branch transpositions).

---

## 4. Front 3 (`P-938`) — Exact Rational Cartan–Tanaka `EARNED SILENCE` Across All Five Kac–Shchepochkina Exceptional Linearly Compact Superalgebras

To settle `P-938` cleanly (`0 of 19`, pure Lie superalgebra theory, whole-family baseline across all `5 / 5` exceptions `{E(1, 6), E(3, 6), E(3, 8), E(4, 4), E(5, 10)}`), we constructed every local graded algebra $(\mathfrak{g}_-, \mathfrak{g}_0)$ over exact $\mathbb{Q}$ (`computed once` / `reproduced`, `0` super-Jacobi violations across all `5`), computed exact $\mathbb{Q}$ Cartan–Tanaka prolongations $\mathfrak{g}_1$ via `DomainMatrix.nullspace()`, and `recomputed independently` via pure NumPy `float64` structure tensors + SVD (`0` discrepancies):

| Exception | Even / Odd coords | Local grade dims | $\dim \mathfrak{g}_{0,\text{even}}$ | $\operatorname{rank}(\mathfrak{g}_{0,\text{even}} \to \mathfrak{gl}(\mathfrak{g}_{\text{even}}))$ | $\dim \ker$ (commuting with even trans.) | Exact $\dim \mathfrak{g}_1$ | Commuting internal $\mathfrak{sl}_3$ disjoint from even trans.? |
|---|---:|---|---:|---:|---:|---:|---:|
| **`E(1, 6)`** | `(1 | 6)` | `-2: 1, -1: 6, 0: 16` | `16` | `1` | `15` ($\mathfrak{so}_6$, even dim `1` only) | — | **`0`** (`even_dim = 1 < 3`) |
| **`E(3, 6)`** | `(3 | 6)` | `-2: 3, -1: 6, 0: 12` | `12` | `9` ($\mathfrak{sl}_3 \oplus \mathfrak{gl}_1$ faithful!) | **`3`** ($\mathfrak{sl}_2$ only) | **`18`** | **`0`** |
| **`E(3, 8)`** | `(3 | 8)` | `-3: 2, -2: 3, -1: 6, 0: 12` | `12` | `9` ($\mathfrak{sl}_3 \oplus \mathfrak{gl}_1$ faithful!) | **`3`** ($\mathfrak{sl}_2$ only) | **`18`** | **`0`** |
| **`E(4, 4)`** | `(4 | 4)` | `-1: 4, 0: 20` (`16` even + `4` odd) | `16` | `16` ($\mathfrak{gl}_4$ faithful!) | **`0`** | — | **`0`** |
| **`E(5, 10)`** | `(5 | 10)` | `-2: 5, -1: 10, 0: 24` | `24` | `24` ($\mathfrak{sl}_5$ faithful!) | **`0`** | **`40`** | **`0`** |

Two decisive algebraic obstructions close `P-938` with **`EARNED SILENCE`**:
1. **All-Grades Exterior-$d$ Obstruction in `E(3, 6)` and `E(3, 8)`:**
   In both `E(3, 6)` and `E(3, 8)`, exact Cartan weight extraction on the `18`-dim prolongation yields $\mathfrak{g}_1 \cong (\mathbf{3}, \mathbf{2}) \oplus (\bar{\mathbf{6}}, \mathbf{2})$ (dominant $(\mathfrak{sl}_3, \mathfrak{sl}_2)$ weights `([0, 2, 1], mult 1)` and `([1, 0, 1], mult 2)`), with $H_{\mathfrak{sl}_2}$ weight multiplicities **`{-1: 9, +1: 9}` (`0` zero-weights!)**. Because the central involution $(-I_2) \in \mathrm{SL}(2) \subset \exp(\mathfrak{g}_0)$ acts as $-1$ on $\mathfrak{g}_{-1} = (\bar{\mathbf{3}}, \mathbf{2})$ and $\mathfrak{g}_{-3} = (\mathbf{1}, \mathbf{2})$ and as $+1$ on $\mathfrak{g}_{-2} = (\mathbf{3}, \mathbf{1})$ and $\mathfrak{g}_0$, induction on Cartan–Tanaka prolongation forces $(-I_2)$ to act as $(-1)^k$ on every grade $\mathfrak{g}_k$ — locking **every odd grade to half-integer $\mathfrak{sl}_2$ spin** and algebraically obstructing `B2085`'s $\mathfrak{g}_0$-invariant odd exterior differential $d = \sum_{i=1}^3 dx^i \partial_{x^i}$ (an $\mathfrak{sl}_2$-singlet) in **every grade**.
2. **Whole-Family Spatial–Internal Entanglement (`0 / 5`):**
   Across all `5` Kac–Shchepochkina exceptions, **zero (`0 / 5`)** admit a commuting internal $\mathfrak{sl}_3$ disjoint from even translations: in `E(3, 6)` and `E(3, 8)` the entire $\mathfrak{sl}_3 \oplus \mathfrak{gl}_1$ acts faithfully (`rank 9`) on the `3` even coordinates $\mathfrak{g}_{-2}$, leaving only the `3`-dim $\mathfrak{sl}_2$ in the kernel; in `E(4, 4)` and `E(5, 10)` the kernel is `0`; and `E(1, 6)` has even dimension `1`.

---

## 5. Honest Summary (`M71` — Three Clean Results, Zero Overclaim)

- **Established here (`0 of 19`, `computed once` / `reproduced` + `recomputed independently` with `0` discrepancies + `tested against planted errors, with the count`: `3` of `3` control & `84` of `84` hostile JSON mutations):**
  1. **Front 1 (`B2102` + `P-949`):** `n = 3` is the exact minimal matrix dimension where `B2102`'s minimal chiral seed `aababb` vs. `aabbab` separates ($\Delta_{w_6} = -\det([A, B])$), the **unique** dimension (`n = 2..5`) where $\Delta_{w_6}$ is strictly `{L, P}`-covariant ($\Delta_{H(w_6)} = \det(H)\Delta_{w_6}$, checked across all `17/17` closed odd histories), and $\mathrm{SU}(3)$ is the **unique** $\mathrm{SU}(n)$ where $\Delta_{w_6}$ is strictly purely imaginary (forcing $\Delta_{w_6} \equiv 0$ on $\mathrm{SO}(3, \mathbb{R})$ and $\mathrm{SO}(4, \mathbb{R})$).
  2. **Front 2 (`B2103` + `M71` + `P-945`):** Splitting `B2103`'s Bowditch shares by `B2102` Thm 4's three parity kinds shows 2-round cancellation holds only for the blind sum — never for individual kinds (requiring `lcm(2, 3) = 6` rounds on `F`, with shift-invariant 1-round magnitude ratios `14.60 : 2.84 : 1`). Lifting to the **full `{L, P}` monoid** (all histories at once, zero free lengths) gives the canonical $S_3 = \mathbf{1} \oplus \mathbf{2}$ twisted Ruelle–Mayer transfer operator calibrated to `<= 2.46e-12` on GKW and `<= 2.04e-13` on periodic-orbit traces, whose **slowest non-equilibrium mode at $s = 1$ is a complex-conjugate rotating 3-kind parity doublet** (`-0.301858 ± 0.438064 i`, modulus `0.531995 > |GKW| = 0.303663`, phase `±124.57°`, `s_crit(V_2) = 0.701554`).
  3. **Front 3 (`P-938`):** Clean **`EARNED SILENCE`** across all `5 / 5` Kac–Shchepochkina exceptional superalgebras (`0 / 5` admit a commuting internal $\mathfrak{sl}_3$ disjoint from even translations; `E(3, 6)` and `E(3, 8)` obstruct `B2085`'s exterior differential $d$ in every grade via the odd-parity $\leftrightarrow$ half-integer $\mathfrak{sl}_2$-spin lock).
- **Explicitly NOT claimed:** No claim that Front 1's $\mathrm{SU}(3)$ uniqueness or Front 2's `14.60 : 2.84 : 1` / `0.5320` spectral constants match any empirical number of nature (`0 of 19`).
