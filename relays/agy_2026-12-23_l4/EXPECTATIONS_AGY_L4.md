# EXPECTATIONS_AGY_L4 — Pre-Committed Protocol for M48 / P-889 Blind Listening

- **Date:** 2026-12-23
- **Lane / Branch:** `agy` (`agy/cusp-action-2026-11-20`)
- **Assignment:** `M48` (`origin/main` `41c338514`, register row `P-889`), blind pure listening (**0 of 19**, no claim card, data-free).
- **Custody Rule:** This file is committed **before** any Dirac collocation solver for the 42 bundles is written or executed. No parameter, bundle label, tolerance, or acceptance rule below may be altered after running.

---

## 1. Exact Group & Representation Definitions (Pure Group Theory Only)

Let $\Gamma_{m004} = \langle a, b \mid a w = w b \rangle$ with $w = b a^{-1} b^{-1} a$ be the fundamental group of the figure-eight knot complement `m004`, embedded in $\mathrm{SL}(2, \mathbb{Z}[\omega])$ ($\omega = e^{2\pi i/3}$, $\omega^2 + \omega + 1 = 0$) by
$$
a = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}, \qquad
b = \begin{pmatrix} 1 & 0 \\ -\omega & 1 \end{pmatrix}, \qquad
\lambda = w a b^{-1} a^{-1} b = \begin{pmatrix} -1 & -2 - 4\omega \\ 0 & -1 \end{pmatrix} = -\begin{pmatrix} 1 & 2 i \sqrt{3} \\ 0 & 1 \end{pmatrix}.
$$
This fixes the canonical geometric $\mathrm{SL}(2, \mathbb{C})$ spin lift `(s_m = +1, s_l = -1)` (the spin structure of `B2035`, with meridian translation $+1$ and sign $+1$, and longitude translation $2i\sqrt{3}$ and sign $-1$). The opposite spin structure of `m004` is obtained by tensoring with the unique nontrivial 1D character `sign` ($a, b \mapsto -1$), which factors through $D_5 \twoheadleftarrow G_{160}$.

### 1.1 The Level-4 Quotient $G_{160} = 2^4 : D_5$
Reducing $\Gamma_{m004}$ modulo $4$ in $\mathrm{PSL}(2, \mathbb{Z}[\omega]/(4)) = \mathrm{SL}(2, \mathbb{Z}[\omega]/(4)) / \{\pm I\}$ produces a finite group $G_{160}$ of exact order `160` (whereas the unquotiented $\mathrm{SL}(2, \mathbb{Z}[\omega]/(4))$ image has order `320` containing central $-I$). The kernel $N = \ker(G_{160} \twoheadrightarrow D_5)$ is elementary abelian $(\mathbb{Z}/2\mathbb{Z})^4$ of order `16`, and $\lambda \equiv a^2 \pmod 4$ in $G_{160}$.

$G_{160}$ has `10` conjugacy classes, ordered canonically by `(order, size, shortest word)`:

| Class | Order | Size | Representative word |
|---|---:|---:|---|
| `C0` | 1 | 1 | `1` |
| `C1` | 2 | 5 | `aa` ($= \lambda$) |
| `C2` | 2 | 5 | `aabb` |
| `C3` | 2 | 5 | `aabaaB` |
| `C4` | 2 | 20 | `aBABa` |
| `C5` | 4 | 20 | `A` (contains `a, b, A, B`) |
| `C6` | 4 | 20 | `ABA` |
| `C7` | 4 | 20 | `AbaaB` |
| `C8` | 5 | 32 | `AB` |
| `C9` | 5 | 32 | `ABAB` |

Its `10` irreducible representations satisfy $1^2 + 1^2 + 2^2 + 2^2 + 6 \cdot 5^2 = 160$: the `4` irreps lifted from $D_5$ (already surveyed in `B2038`) plus **`6` new irreducible representations of dimension `5`**. All `6` are real orthogonal (`FS = +1`), realized as exact `5 x 5` signed-permutation matrices induced from the `3` $D_5$-orbits on $\widehat{N} \setminus \{0\}$ (`2` sign extensions each), uniquely identified by their exact character rows:

| Label | `C0 (1)` | `C1 (aa)` | `C2 (aabb)` | `C3 (aabaaB)` | `C4 (aBABa)` | `C5 (A)` | `C6 (ABA)` | `C7 (AbaaB)` | `C8 (AB)` | `C9 (ABAB)` | `FS` | Mirror `tau` image |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `5A+` | +5 | -3 | +1 | +1 | +1 | +1 | -1 | -1 | 0 | 0 | +1 | `5A+` |
| `5A-` | +5 | -3 | +1 | +1 | -1 | -1 | +1 | +1 | 0 | 0 | +1 | `5A-` |
| `5B+` | +5 | +1 | -3 | +1 | -1 | +1 | -1 | +1 | 0 | 0 | +1 | `5C+` |
| `5B-` | +5 | +1 | -3 | +1 | +1 | -1 | +1 | -1 | 0 | 0 | +1 | `5C-` |
| `5C+` | +5 | +1 | +1 | -3 | -1 | +1 | +1 | -1 | 0 | 0 | +1 | `5B+` |
| `5C-` | +5 | +1 | +1 | -3 | +1 | -1 | -1 | +1 | 0 | 0 | +1 | `5B-` |

Here `5X- = 5X+ ⊗ sign` flips the meridian sign (`a, b -> -a, -b`), and `tau: (a -> a, b -> b a b^{-1})` is the orientation-reversing amphicheiral outer automorphism of $\Gamma_{m004}$ (`tau(lambda) = lambda^{-1}`).

### 1.2 The `2T` Factor (7 Irreducible Representations)
Reducing $\Gamma_{m004}$ modulo $\sqrt{-3}$ yields $\mathrm{SL}(2, \mathbb{F}_3) \cong 2T$ of order `24` (with `tr(a) = tr(b) = -1` and `lam = -I` in the faithful doublet `2`, matching `B2038`), having `7` irreducible representations ($1^2 + 1^2 + 1^2 + 2^2 + 2^2 + 2^2 + 3^2 = 24$):

| Label | Dim | `tr(a)` | `tr(lam)` | `FS` | Complex conjugate | Mirror `tau` image |
|---|---:|---|---:|---:|---|---|
| `1` | 1 | `1` | +1 | +1 | `1` | `1` |
| `1'` | 1 | `w` | +1 | 0 | `1''` | `1'` |
| `1''` | 1 | `w^2` | +1 | 0 | `1'` | `1''` |
| `2` | 2 | `-1` | -2 | -1 | `2` | `2` |
| `2'` | 2 | `-w` | -2 | 0 | `2''` | `2'` |
| `2''` | 2 | `-w^2` | -2 | 0 | `2'` | `2''` |
| `3` | 3 | `0` | +3 | +1 | `3` | `3` |

---

## 2. Frozen List of All 42 New Flat Bundles (`G160_5D x 2T`)

Every bundle below is $\rho = \rho_5 \otimes \sigma_{2T}$ with `(s_m = +1, s_l = -1)` as the reference spin lift. Note:
- **FS / multiplicity parity:** Since `FS(5X±) = +1`, bundles with `2T in {1, 3}` have `FS = +1` (quaternionic spinor structure, forcing even zero-mode multiplicity `m in {0, 2, 4, ...}`); bundles with `2T = 2` have `FS = -1` (real spinor structure, allowing any integer `m >= 0`); complex-conjugate pairs `(1', 1'')` and `(2', 2'')` must share identical zero-mode counts; mirror pairs `(5B± x r, 5C± x r)` must share identical zero-mode counts. All `42` bundles will still be solved independently with zero symmetry shortcuts.
- **Cusp-periodic channels:** Exactly `10` of the `42` bundles (`{5A+, 5B+, 5B-, 5C+, 5C-} x {2', 2''}`) possess `1` or `2` cusp-periodic peripheral eigencomponent(s) where `(s_m * rho(a), s_l * rho(lam)) = (+1, +1)` (marked `per` below). Because any $k = 0$ constant Dirac mode $\psi(z,t) = t c_0$ has divergent $L^2$ norm $\int_Y^\infty t^2 t^{-3}\,dt = \infty$, the search is strictly over $L^2$-normalizable cuspidal harmonic spinors (`|k| > 0`).

| # | Bundle ID | `G160` | `2T` | Rank | `FS` | Cusp-periodic comps |
|---:|---|---|---|---:|---:|---:|
| 01 | `5A+ x 1` | `5A+` | `1` | 5 | +1 | 0 |
| 02 | `5A+ x 1'` | `5A+` | `1'` | 5 | 0 | 0 |
| 03 | `5A+ x 1''` | `5A+` | `1''` | 5 | 0 | 0 |
| 04 | `5A+ x 2` | `5A+` | `2` | 10 | -1 | 0 |
| 05 | `5A+ x 2'` | `5A+` | `2'` | 10 | 0 | 1 (`per`) |
| 06 | `5A+ x 2''` | `5A+` | `2''` | 10 | 0 | 1 (`per`) |
| 07 | `5A+ x 3` | `5A+` | `3` | 15 | +1 | 0 |
| 08 | `5A- x 1` | `5A-` | `1` | 5 | +1 | 0 |
| 09 | `5A- x 1'` | `5A-` | `1'` | 5 | 0 | 0 |
| 10 | `5A- x 1''` | `5A-` | `1''` | 5 | 0 | 0 |
| 11 | `5A- x 2` | `5A-` | `2` | 10 | -1 | 0 |
| 12 | `5A- x 2'` | `5A-` | `2'` | 10 | 0 | 0 |
| 13 | `5A- x 2''` | `5A-` | `2''` | 10 | 0 | 0 |
| 14 | `5A- x 3` | `5A-` | `3` | 15 | +1 | 0 |
| 15 | `5B+ x 1` | `5B+` | `1` | 5 | +1 | 0 |
| 16 | `5B+ x 1'` | `5B+` | `1'` | 5 | 0 | 0 |
| 17 | `5B+ x 1''` | `5B+` | `1''` | 5 | 0 | 0 |
| 18 | `5B+ x 2` | `5B+` | `2` | 10 | -1 | 0 |
| 19 | `5B+ x 2'` | `5B+` | `2'` | 10 | 0 | 2 (`per`) |
| 20 | `5B+ x 2''` | `5B+` | `2''` | 10 | 0 | 2 (`per`) |
| 21 | `5B+ x 3` | `5B+` | `3` | 15 | +1 | 0 |
| 22 | `5B- x 1` | `5B-` | `1` | 5 | +1 | 0 |
| 23 | `5B- x 1'` | `5B-` | `1'` | 5 | 0 | 0 |
| 24 | `5B- x 1''` | `5B-` | `1''` | 5 | 0 | 0 |
| 25 | `5B- x 2` | `5B-` | `2` | 10 | -1 | 0 |
| 26 | `5B- x 2'` | `5B-` | `2'` | 10 | 0 | 1 (`per`) |
| 27 | `5B- x 2''` | `5B-` | `2''` | 10 | 0 | 1 (`per`) |
| 28 | `5B- x 3` | `5B-` | `3` | 15 | +1 | 0 |
| 29 | `5C+ x 1` | `5C+` | `1` | 5 | +1 | 0 |
| 30 | `5C+ x 1'` | `5C+` | `1'` | 5 | 0 | 0 |
| 31 | `5C+ x 1''` | `5C+` | `1''` | 5 | 0 | 0 |
| 32 | `5C+ x 2` | `5C+` | `2` | 10 | -1 | 0 |
| 33 | `5C+ x 2'` | `5C+` | `2'` | 10 | 0 | 2 (`per`) |
| 34 | `5C+ x 2''` | `5C+` | `2''` | 10 | 0 | 2 (`per`) |
| 35 | `5C+ x 3` | `5C+` | `3` | 15 | +1 | 0 |
| 36 | `5C- x 1` | `5C-` | `1` | 5 | +1 | 0 |
| 37 | `5C- x 1'` | `5C-` | `1'` | 5 | 0 | 0 |
| 38 | `5C- x 1''` | `5C-` | `1''` | 5 | 0 | 0 |
| 39 | `5C- x 2` | `5C-` | `2` | 10 | -1 | 0 |
| 40 | `5C- x 2'` | `5C-` | `2'` | 10 | 0 | 1 (`per`) |
| 41 | `5C- x 2''` | `5C-` | `2''` | 10 | 0 | 1 (`per`) |
| 42 | `5C- x 3` | `5C-` | `3` | 15 | +1 | 0 |

---

## 3. Frozen Calibration Controls, Collocation Settings & Zero-Mode Tolerance

### 3.1 Calibration Controls (must pass before interpreting the 42 bundles)
- `CTRL-1`: `1 x 1` (rank 1, `B2035` trivial bundle): must yield `m = 2` with `sv_1, sv_2 < 1e-6` and `sv_3 > 0.5`.
- `CTRL-2`: `sign x 2` (rank 2, `B2038`/`B2040` doublet with meridian sign): must yield `m = 1` with `sv_1 < 1e-6` and `sv_2 > 0.5`, and match `B2038`/`B2040`'s first five nonzero squared magnitude ratios (`1, 3.2111, 18, 14.1655, 7`) to `< 1e-4`.
- `CTRL-3`: `sign x 1` (rank 1, opposite spin structure): must yield `m = 0` with `sv_1 > 0.5`.

### 3.2 Frozen Two-Resolution Sweep Across All 42 Bundles
Every single one of the `42` bundles is solved at `lambda = 0` using exact exponential cusp modes $\phi_k(z, t) = t \cdot e^{i \operatorname{Re}(z \bar{k}) - |k|(t - Y)} (1, -i k/|k|)^T$ ($K_{1/2}(x) = \sqrt{\pi/(2x)} e^{-x}$, scaled cleanly by $|k|^{-1/2}$ to match the standard cusp-normalized `B2035`/`B2038` Fourier convention) via QR-preconditioned Ford-domain automorphy collocation at **two independent settings**:

| Rank | Stage 1 (`Y_1 = 0.74`) | Stage 2 (`Y_2 = 0.70`) | Stage 3 Confirmation (any candidate with `sv_1 < 0.05` at S1 or S2) |
|---:|---|---|---|
| `5` | `cut_1 = 13.0`, `(nx, ny) = (9, 30)` | `cut_2 = 15.0`, `(nx, ny) = (10, 34)` | `cut_3 = 19.0`, `(nx, ny) = (13, 44)` at both `Y = 0.70` and `Y = 0.78` |
| `10` | `cut_1 = 12.0`, `(nx, ny) = (8, 28)` | `cut_2 = 14.0`, `(nx, ny) = (9, 32)` | `cut_3 = 17.5`, `(nx, ny) = (12, 40)` at both `Y = 0.70` and `Y = 0.78` |
| `15` | `cut_1 = 11.0`, `(nx, ny) = (7, 26)` | `cut_2 = 13.0`, `(nx, ny) = (8, 30)` | `cut_3 = 16.0`, `(nx, ny) = (11, 36)` at both `Y = 0.70` and `Y = 0.78` |

(We record the smallest `6` singular values `sv_1 <= ... <= sv_6` at every stage for every bundle.)

### 3.3 Frozen Zero-Mode Acceptance Criterion
A bundle is declared to carry **`m >= 1` zero-energy Dirac waves** if and only if ALL FOUR criteria hold:
1. **Stage 1 separation:** `sv_1, ..., sv_m < 1e-3`.
2. **Stage 1 -> Stage 2 exponential decay:** every `sv_j` (`1 <= j <= m`) drops by at least a factor of **`5x`** from `(cut_1, Y_1)` to `(cut_2, Y_2)` and satisfies `sv_j < 1e-4`.
3. **Stage 3 multi-height convergence:** at `cut_3`, on BOTH heights `Y = 0.70` and `Y = 0.78`, every `sv_j` (`1 <= j <= m`) is **`< 1e-6`** while the next singular value satisfies **`sv_{m+1} > 0.1`** (spectral gap ratio `sv_{m+1} / sv_m > 10^5`).
4. **Out-of-sample automorphy verification:** the extracted wave(s), evaluated directly as cusp Fourier series on independent interior points `(z, t)` NOT in the collocation grid, satisfy $\Psi(g \cdot P) = (\mathrm{frame}(g, P) \otimes \rho(g)) \Psi(P)$ for both generators $a$ and $b$ (and their inverses) to relative error **`< 1e-6`**.

If no bundle satisfies criteria (1)–(4), the answer is **`None` (`0` of `42`)**, which is recorded without modification or parameter retuning. Any borderline bundle with `sv_1 < 0.05` failing (1)–(4) is reported transparently as an unresolved/non-convergent anomaly, never silently discarded or forced.

### 3.4 Frozen Fourier Coefficient Convention (if any zero mode appears)
For every detected zero mode, we extract its cusp expansion in a fixed simultaneous orthonormal eigenbasis $\{v_0, \dots, v_{d-1}\}$ of $(\rho(a), \rho(\lambda))$ (explicitly printed in the output JSON and report):
$$
\Psi(z, t) = t \sum_{j=0}^{d-1} v_j \sum_{k \in \Lambda_j \setminus \{0\}} c_j(k)\, |k|^{-1/2}\, e^{i \operatorname{Re}(z \bar{k}) - |k| t} \begin{pmatrix} 1 \\ -i k / |k| \end{pmatrix}.
$$
Notice that with this convention, $c_j(k) = x_{\mathrm{coll}, j}(k) \cdot e^{|k| Y}$ matches `B2035`/`B2038`/`B2040`'s coefficient normalization (where `k / (pi/3)` lies in a shifted Eisenstein-type lattice, and $|c(k)|^2$ matches `B2040` directly!). For each detected zero mode we report the **first `20` nonzero coefficients** (`|c_j(k)| / |c_{\mathrm{lead}}| > 1e-5`), ordered canonically by `(round(|k| / (pi/3), 6), j, round(arg(k), 6))`, normalized so the first listed nonzero coefficient equals `1 + 0i`, giving exact `j`, `(eig_a, eig_lam)`, `k / (pi/3)`, `|k / (pi/3)|^2`, `Re(c)`, `Im(c)`, `|c|`, `|c|^2`, and `arg(c) / pi`.

---

## 4. Pure-Listening Declaration
- **0 of 19.** No external data, no target ratios, no physical labels, no comparisons with any model or arithmetic guess.
- What is expected before running: **nothing**. `"None"` is an equally valid outcome to any nonzero count.
