# Card M87 — Hands of the Protected Waves at Levels 2, 4, and 8 (P-891, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed and pushed at `101ffaed4` before opening `B2046/verification/builder_m141/{waves.json, predicted_signs.json}` or running any code; unchanged since).
- **Computation & outputs:** [m87_hands_table.py](m87_hands_table.py), [m87_hands_run.json](m87_hands_run.json), and `plate-data/1` figures [m87_protected_hands_by_level.plate-data.json](m87_protected_hands_by_level.plate-data.json) and [m87_protected_hands_by_circle.plate-data.json](m87_protected_hands_by_circle.plate-data.json).
- **Sources on `origin/main`:** `B2045`, `B2046` (`verification/builder_m141/{waves.json, predicted_signs.json}` and `verification/reps.npz`), and `cld/cool-hamilton-k9eqvo @ 411e020e1` (`THE_CHIRALITY_TEST.md`, `THE_MIRRORS_INDEX.md`).
- **Scope:** Strictly data-free (**0 of 19**). No Standard Model generation, fermion multiplet, or empirical parameter is read or matched.

---

## 1. Complete Table of All 24 Protected Waves Across Levels 2, 4, and 8

All `24` protected flat unitary bundles (`1` at level `2`, `6` at level `4`, `24` at level `8`) were constructed and verified independently in [m87_hands_table.py](m87_hands_table.py): the `6` level-`2`/`4` bundles directly from exact $\mathrm{SL}_2(\mathbb{F}_3) \cong 2T$ (`order 24`) tensored with exact $G_4 \subset \mathrm{SL}_2(\mathcal{O}_{-3}/4\mathcal{O}_{-3})$ (`order 320`); the `17` new level-`8` bundles of rank `4..20` from `B2046/verification/reps.npz`; and the `18`-th new level-`8` bundle `3 x 163` (`rank 60`) directly as $r_3 \otimes s_{163}$ (`s_163` from `1|163` in `reps.npz`).

On every bundle, the mirror intertwiner $X_E$ ($X_E \rho(a) = \rho(a) X_E$, $X_E \rho(b) = \rho(b a b^{-1}) X_E$, $X_E^2 = \rho(a)$) and the trivial-spinor-longitude eigenspace $\ker(\rho(L) + I)$ ($L = B a b A^2 b a B$) were solved directly, reproducing `100%` (`24 / 24`) of the cusp line counts (`2` on all singlet/doublet bundles, `6` on both triplet bundles `3 x 19` and `3 x 163`), `at_wall = 0`, and $|S| = 2$ ($\operatorname{tr}(m) = \text{right} - \text{left} = -S/2 \in \{+1\ (\mathrm{R}), -1\ (\mathrm{L})\}$).

- **Meridian charges:** On $2T = \mathrm{SL}_2(\mathbb{F}_3)$ ($a^3 = +I$, $L = -I$ on doublets, $L = +I$ on singlets/triplet), with $\omega = e^{2\pi i/3}$:
  - `1`: $\chi_{2T}(a) = 1$; `1'`: $\omega$; `1''`: $\bar\omega$;
  - `2`: $\chi_{2T}(a) = -1$ (phases $\{8, 16\}/24$); `2'`: $-\omega$ (phases $\{0, 16\}/24$); `2''`: $-\bar\omega$ (phases $\{0, 8\}/24$);
  - `3`: $\chi_{2T}(a) = 0$ (phases $\{0, 8, 16\}/24$).
- **Three hand columns (showing what depends on the $\pm 1$ Gieseking lift $\chi_{\mathrm{or}}$):**
  - `H_bld`: Hand from `B2046/verification/builder_m141/predicted_signs.json` ($-S_{\mathrm{bld}}/2$).
  - `H_trn`: Hand under **continuous turn transport** $X_{\mathrm{trans}}(x) = e^{i\pi x} X(0)$ from the circle's `turn = 0` center (constant across each wall-free circle).
  - `H_cnj`: Hand under a **conjugation-equivariant Gieseking lift** ($\bar X_E = \overline{X_E}$ on every conjugate pair $\{E, \bar E\}$, forcing exact `1 R + 1 L` per pair).

| Circle | Size | First Level | Bundle (`2T x G_8`) | `L4` ID | Rank | Turn (`/24`) | Walls (`/24`) | Conjugate Bundle | Self-Conj | $S_{\mathrm{bld}}$ | `H_bld` | `H_trn` | `H_cnj` | $\chi_{2T}(a)$ | $\chi_s(a)$ | Level-$s$ Meridian Phases (`/8`) |
|---:|---:|---:|:---|---:|---:|---:|:---|:---|:---:|---:|:---:|:---:|:---:|:---:|:---:|:---|
| 0 | 3 | 2 | `2 x 0` | `0` | 2 | `+0` | `(-4, +4)` | `2 x 0` | Y | `+2` | L | L | L | $-1$ | $-1$ | `[4]` |
| 0 | 3 | 4 | `2' x 3` | `3` | 2 | `+2` | `(-6, +2)` | `2'' x 2` | N | `+2` | L | L | L | $-\omega$ | $+i$ | `[2]` |
| 0 | 3 | 4 | `2'' x 2` | `2` | 2 | `-2` | `(-2, +6)` | `2' x 3` | N | `+2` | L | L | R | $-\bar\omega$ | $-i$ | `[6]` |
| 1 | 5 | 8 | `1 x 19` | — | 4 | `+0` | `(-6, +6)` | `1 x 19` | Y | `-2` | R | R | R | $1$ | $+2$ | `[0, 0, 2, 6]` |
| 1 | 5 | 8 | `1' x 8` | — | 4 | `+2` | `(-8, +4)` | `1'' x 13` | N | `+2` | L | R | L | $\omega$ | $-2i$ | `[0, 4, 6, 6]` |
| 1 | 5 | 8 | `1'' x 13` | — | 4 | `-2` | `(-4, +8)` | `1' x 8` | N | `-2` | R | R | R | $\bar\omega$ | $+2i$ | `[0, 2, 2, 4]` |
| 1 | 5 | 8 | `1'' x 14` | — | 4 | `+4` | `(-10, +2)` | `1' x 14` | N | `-2` | R | R | R | $\bar\omega$ | $-2$ | `[2, 4, 4, 6]` |
| 1 | 5 | 8 | `1' x 14` | — | 4 | `-4` | `(-2, +10)` | `1'' x 14` | N | `+2` | L | R | L | $\omega$ | $-2$ | `[2, 4, 4, 6]` |
| 2 | 3 | 8 | `2 x 23` | — | 10 | `+0` | `(-4, +4)` | `2 x 24` | N | `+2` | L | L | L | $-1$ | $-1$ | `[1, 1, 4, 5, 5]` |
| 2 | 3 | 8 | `2' x 70` | — | 10 | `+2` | `(-6, +2)` | `2'' x 63` | N | `-2` | R | L | R | $-\omega$ | $+i$ | `[2, 3, 3, 7, 7]` |
| 2 | 3 | 8 | `2'' x 59` | — | 10 | `-2` | `(-2, +6)` | `2' x 66` | N | `-2` | R | L | R | $-\bar\omega$ | $-i$ | `[3, 3, 6, 7, 7]` |
| 3 | 3 | 8 | `2 x 24` | — | 10 | `+0` | `(-4, +4)` | `2 x 23` | N | `+2` | L | L | R | $-1$ | $-1$ | `[3, 3, 4, 7, 7]` |
| 3 | 3 | 8 | `2' x 66` | — | 10 | `+2` | `(-6, +2)` | `2'' x 59` | N | `+2` | L | L | L | $-\omega$ | $+i$ | `[1, 1, 2, 5, 5]` |
| 3 | 3 | 8 | `2'' x 63` | — | 10 | `-2` | `(-2, +6)` | `2' x 70` | N | `-2` | R | L | L | $-\bar\omega$ | $-i$ | `[1, 1, 5, 5, 6]` |
| 4 | 3 | 4 | `2 x 25` | `9` | 10 | `+0` | `(-4, +4)` | `2 x 25` | Y | `+2` | L | L | L | $-1$ | $-1$ | `[2, 2, 4, 6, 6]` |
| 4 | 3 | 4 | `2' x 69` | `18` | 10 | `+2` | `(-6, +2)` | `2'' x 62` | N | `-2` | R | L | R | $-\omega$ | $+i$ | `[0, 0, 2, 4, 4]` |
| 4 | 3 | 4 | `2'' x 62` | `15` | 10 | `-2` | `(-2, +6)` | `2' x 69` | N | `+2` | L | L | L | $-\bar\omega$ | $-i$ | `[0, 0, 4, 4, 6]` |
| 5 | 1 | 8 | `3 x 19` | — | 12 | `+0` | `(-2, +2)` | `3 x 19` | Y | `-2` | R | R | R | $0$ | $+2$ | `[0, 0, 2, 6]` |
| 6 | 5 | 8 | `1 x 163` | — | 20 | `+0` | `(-6, +6)` | `1 x 163` | Y | `-2` | R | R | R | $1$ | $+2$ | `[0,0,1^4,2,3^4,5^4,6,7^4]` |
| 6 | 5 | 8 | `1' x 130` | — | 20 | `+2` | `(-8, +4)` | `1'' x 143` | N | `-2` | R | R | R | $\omega$ | $-2i$ | `[0,1^4,3^4,4,5^4,6^2,7^4]` |
| 6 | 5 | 8 | `1'' x 143` | — | 20 | `-2` | `(-4, +8)` | `1' x 130` | N | `+2` | L | R | L | $\bar\omega$ | $+2i$ | `[0,1^4,2^2,3^4,4,5^4,7^4]` |
| 6 | 5 | 8 | `1'' x 146` | — | 20 | `+4` | `(-10, +2)` | `1' x 146` | N | `-2` | R | R | R | $\bar\omega$ | $-2$ | `[1^4,2,3^4,4^2,5^4,6,7^4]` |
| 6 | 5 | 8 | `1' x 146` | — | 20 | `-4` | `(-2, +10)` | `1'' x 146` | N | `+2` | L | R | L | $\omega$ | $-2$ | `[1^4,2,3^4,4^2,5^4,6,7^4]` |
| 7 | 1 | 8 | `3 x 163` | — | 60 | `+0` | `(-2, +2)` | `3 x 163` | Y | `-2` | R | R | R | $0$ | $+2$ | `[0,0,1^4,2,3^4,5^4,6,7^4]` |

Note on family sizes from the $L = -1$ meridian phases alone:
- **Singlet circles (`Circles 1, 6`):** $L = -1$ lines at $\{6, 18\}/24 \implies$ walls at $\pm 6/24 = \pm 1/4 \implies$ `5` discrete turns $\{-4, -2, 0, +2, +4\}/24$ fit strictly inside.
- **Doublet circles (`Circles 0, 2, 3, 4`):** $L = -1$ lines at $\{4, 20\}/24 \implies$ walls at $\pm 4/24 = \pm 1/6 \implies$ `3` discrete turns $\{-2, 0, +2\}/24$ fit strictly inside.
- **Triplet circles (`Circles 5, 7`):** $L = -1$ lines at $\{2, 6, 10, 14, 18, 22\}/24 \implies$ walls at $\pm 2/24 = \pm 1/12 \implies$ `1` discrete turn $\{0\}$ fits strictly inside.

---

## 2. Grouping by Level and by Turn Family — and What the Group Alone Fixes

### 2.1 Cumulative Counts by Level

| Level | Total Protected (Group-Fixed) | Self-Conjugate (Group-Fixed) | Conjugate Pairs (Group-Fixed) | Builder `(R, L)` | Continuous Turn `(R, L)` | Conj-Equivariant `(R, L)` | Allowed Conj-Equivariant $n_R - n_L$ |
|---:|---:|---:|---:|:---:|:---:|:---:|:---|
| `2` | `1` | `1` | `0` | `(0, 1)` | `(0, 1)` | `(0, 1)` | `{-1, +1}` |
| `4` | `6` | `2` | `2` | `(1, 5)` | `(0, 6)` | `(2, 4)` | `{-2, 0, +2}` |
| `8` | `24` | `6` | `9` | `(12, 12)` | `(12, 12)` | `(13, 11)` | `{-6, -4, -2, 0, +2, +4, +6}` (always even) |

### 2.2 Counts by Turn Family (`Circles 0..7`)

| Circle | First Level | `2T` Sector | Rank | Size | Self-Conj | Conj Structure | Builder `(R, L)` | Continuous Turn `(R, L)` | Conj-Equivariant `(R, L)` |
|---:|---:|:---|---:|---:|---:|:---|:---:|:---:|:---:|
| `0` | `2` (`+2` at `4`) | Doublets (`2, 2', 2''`) | `2` | `3` | `1` | `1` SC + `1` intra-circle pair | `(0, 3)` | `(0, 3)` | `(1, 2)` |
| `1` | `8` | Singlets (`1, 1', 1''`) | `4` | `5` | `1` | `1` SC + `2` intra-circle pairs | `(3, 2)` | `(5, 0)` | `(3, 2)` |
| `2` | `8` | Doublets (`2, 2', 2''`) | `10` | `3` | `0` | Conjugate to **Circle 3** (`3` cross-pairs) | `(2, 1)` | `(0, 3)` | `(2, 1)` |
| `3` | `8` | Doublets (`2, 2', 2''`) | `10` | `3` | `0` | Conjugate to **Circle 2** (`3` cross-pairs) | `(1, 2)` | `(0, 3)` | `(1, 2)` |
| `4` | `4` | Doublets (`2, 2', 2''`) | `10` | `3` | `1` | `1` SC + `1` intra-circle pair | `(1, 2)` | `(0, 3)` | `(1, 2)` |
| `5` | `8` | Triplet (`3`) | `12` | `1` | `1` | `1` SC (shares `s = 19` with Circle 1) | `(1, 0)` | `(1, 0)` | `(1, 0)` |
| `6` | `8` | Singlets (`1, 1', 1''`) | `20` | `5` | `1` | `1` SC + `2` intra-circle pairs | `(3, 2)` | `(5, 0)` | `(3, 2)` |
| `7` | `8` | Triplet (`3`) | `60` | `1` | `1` | `1` SC (shares `s = 163` with Circle 6) | `(1, 0)` | `(1, 0)` | `(1, 0)` |

### 2.3 Exact Theorem: Which Counts the Group Alone Fixes

The Gieseking group $\Gamma_{\mathrm{Gies}} = \langle \pi_1(M), T \mid T^2 = a,\ T b T^{-1} = b a b^{-1} \rangle$ is an index-`2` extension of the figure-eight knot group $\pi_1(M) = \langle a, b \rangle$. Every mirror-kept irreducible representation $E = r \otimes s$ of $\pi_1(M)$ admits **exactly two** non-isomorphic extensions $(E, +X_E)$ and $(E, -X_E)$ to $\Gamma_{\mathrm{Gies}}$, related by the orientation character $\chi_{\mathrm{or}} : \Gamma_{\mathrm{Gies}} \twoheadrightarrow \{\pm 1\}$ ($\chi_{\mathrm{or}}|_{\pi_1(M)} = +1$, $\chi_{\mathrm{or}}(T) = -1$). Twisting by $\chi_{\mathrm{or}}$ negates $X_E \mapsto -X_E$, negates $S \mapsto -S$, and swaps **Right $\leftrightarrow$ Left**.

1. **Fixed by $\pi_1(M)$ alone (invariant under every $\pm 1$ Gieseking lift choice):**
   - The set of mirror-kept bundles, their cusp line counts (`2` or `6`), walls, and magnitudes $|S|/2 = 1$: hence the cumulative protected counts **`1, 6, 24`**, the `8` turn-circle sizes **`[3, 5, 3, 3, 3, 1, 5, 1]`**, and the $2T$-sector counts **`12` doublets, `10` singlets, `2` triplets**.
   - The exact conjugation partition **`(self-conjugate, conjugate pairs)`**: **`(1, 0)`** at level `2`, **`(2, 2)`** at level `4`, and **`(6, 9)`** at level `8` — including the discovery that **Circle 2 and Circle 3 are complex conjugates of each other** (`3` cross-circle pairs, `0` self-conjugate members in either circle).
   - Every meridian character $\chi_{2T}(a)$ and $\chi_s(a) \in \{-1, \pm i, \pm 2, \pm 2i\}$ and full meridian phase spectrum.
   - **Opposite hands on every conjugate pair** $\{E, \bar E\}$ once $\bar E$ carries the conjugate Gieseking lift $\bar X_E = \overline{X_E}$: all `9` conjugate pairs contribute **`(9 R, 9 L)`** (`net R - L = 0`), as proved in `THE_CHIRALITY_TEST.md`. (In `predicted_signs.json`, `bundles.mirror(s)` chose an independent numerical phase for each `s`, which is why `{2' x 3, 2'' x 2}` and `{2' x 70, 2'' x 63}` printed equal signs in `H_bld` rather than opposite signs.)
   - **Equal hands on `(1 x s, 3 x s)` for `s in {19, 163}`** under the unique proper $\det(X_r) = +1$ intertwiners $X_1 \in \mathrm{SO}(1)$ and $X_3 \in \mathrm{SO}(3)$: $S(1 \otimes s) / S(3 \otimes s) = +1$ identically for both `s = 19` and `s = 163`, independent of the $\pm 1$ sign of $X_s$.
   - **Opposite hands on `(1' x s, 1'' x s)` for `s in {14, 146}`** (self-conjugate `s`, conjugate $2T$ characters with $X_{1''} = \overline{X_{1'}}$): $S(1' \otimes s) / S(1'' \otimes s) = -1$, independent of the $\pm 1$ sign of $X_s$.
   - **Constant hand along continuous turn transport** $X_{\mathrm{trans}}(x) = e^{i\pi x} X(0)$ inside each wall-free circle (all `3` or `5` members share their center's hand; on self-conjugate circles this differs from conjugate lifting on the negative-turn half by $\chi_{\mathrm{or}} = -1$ because $J \overline{X(0)} J^{-1} = -X(0)$ whenever $S(0) \neq 0$).
2. **NOT fixed by $\pi_1(M)$ alone (free $\pm 1$ Gieseking lift choices):**
   - The absolute Right-vs-Left sign on each of the `4` independent self-conjugate level factors (`s = 0`, `s = 25`, `s = 19` locking `{1 x 19, 3 x 19}`, and `s = 163` locking `{1 x 163, 3 x 163}`). Thus at level `8`, even with conjugation-equivariant lifting on all `9` pairs AND proper $\mathrm{SO}(1)/\mathrm{SO}(3)$ lifting on `2T`, the net chirality $n_R - n_L$ can be any even integer in `{-6, -4, -2, 0, +2, +4, +6}` (its parity is fixed to **odd** at level `2` and **even** at levels `4` and `8`, but its value is not fixed by $\pi_1(M)$ without a global lift of $T$ into the level-$N$ representations).

### 2.4 Outcome Against Pre-Registered Expectations (`101ffaed4`)

- **E1 (Confirmed):** `24 / 24` protected bundles have $|S| = 2$, `at_wall = 0`, and $\operatorname{tr}(m) = -S/2 \in \{\pm 1\}$.
- **E2 (Confirmed, with builder convention note):** Complex conjugation pairs `18` of the `24` bundles into `9` exact conjugate pairs with opposite hands under $\bar X_E = \overline{X_E}$; `predicted_signs.json` chooses $X_s$ independently per `s`, breaking $\bar X_E = \overline{X_E}$ on `{2' x 3, 2'' x 2}`, `{2' x 70, 2'' x 63}`, `{2'' x 59, 2' x 66}`, and `{2 x 23, 2 x 24}`.
- **E3 (Refined / Surprise):** Expected `8` self-conjugate bundles (one per odd circle); found **`6` self-conjugate + `9` conjugate pairs**, because **Circle 2 and Circle 3 are complex conjugates of each other** (`0` self-conjugate members in either circle). Parity of $n_R - n_L$ is still odd (`±1`) at level `2` and even at levels `4` (`|n_R - n_L| <= 2`) and `8` (`|n_R - n_L| <= 6`, tightened from `<= 8`).
- **E4 (Confirmed and sharpened):** The exact `4` independent $\pm 1$ Gieseking lift freedoms (`s in {0, 25, 19, 163}`) vs the locked relative signs on `{1 x 19, 3 x 19}`, `{1 x 163, 3 x 163}`, `{1' x 14, 1'' x 14}`, and `{1' x 146, 1'' x 146}` are proved directly.
- **E5 (Upheld):** Strictly `0 of 19`.

---

## 3. What This Table Does Not Say

1. **No Standard Model generation or matter multiplet is read, assigned, or matched.** Nothing in this table identifies any `2T` label (`1, 1', 1'', 2, 2', 2'', 3`), any level-$N$ representation (`s`), any meridian character $\chi_s(a)$, or any Gieseking hand (`R` or `L`) with a quark, lepton, neutrino, gauge boson, hypercharge, or generation count.
2. **No empirical number is compared (`0 of 19`).**
3. **The table does not prove completeness beyond the `B2046` census or resolve level `16`.** The protection counts (`1, 6, 24`) and the `18`-th rank-`60` bundle `3 x 163` are read from `B2046`'s copied census outputs (`waves.json`, `predicted_signs.json`) and verified here for all `24` bundles' mirror intertwiners $X_E$, cusp signs $S$, meridian charges, conjugation pairings, and turn-circle isomorphisms; `B2046`'s level-`16` stand-or-fall test remains open.
4. **The table does not select a canonical global lift of $T$ across independent self-conjugate level-$N$ irreps.** Whether a canonical ambient representation of $\Gamma_{\mathrm{Gies}}$ fixes the `4` remaining $\pm 1$ signs on `s in {0, 25, 19, 163}` is left open.
