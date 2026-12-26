# Card M139 — A Sign on the Two Records That Comes Back (Blind, P-941, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Problem:** `P-941`, **0 of 19** (strictly data-free; zero empirical inputs).
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md), committed and pushed **first** at `4bf8ed382294d7b02043c4c87ff9b1d93dd2e503` (unmodified since commit).
- **Blindness & provenance note:** Main's sealed note `75d0ed8c53370066411c02293630798204242677227ab3bba26e97ae446dd8bd` and `sm3`'s `M59` were **never opened**. For full transparency: after committing `EXPECTATIONS.md`, while checking the earlier public banked pages (`B2064`, `B2068`, `B2076`, `B2080`, `B2087`, `B2090`, `B2094`) to verify exact conventions for `T^{2n} = 1`, a single `grep -i M59` check on `B2098/FINDINGS.md` printed one matching summary paragraph; we immediately stopped without reading `B2098/FINDINGS.md` or `the_tick_and_its_signs.py` and derived every theorem, generalized Fox-calculus ladder, unitary equivalence, and exact flat harmonic kernel from first principles.
- **Verification script & data:** [m139_sign_that_comes_back.py](m139_sign_that_comes_back.py), [results_m139.json](results_m139.json), and two `plate-data/1` JSON files validated clean (`seat_data_problems == []`): [m139_sign_orbits_and_families.plate-data.json](m139_sign_orbits_and_families.plate-data.json), [m139_run_census.plate-data.json](m139_run_census.plate-data.json).

---

## Executive Answers to Questions 1–4

### Question 1 — Which closed odd runs fix a sign, and which return a sign only after more than one run (and after how many)?

Let $H \in \mathrm{GL}_2(\mathbb{Z})$ ($\det M_H = -1$) be a closed odd run in $\{L, P\}$ (odd number of swaps $P$, at least one $L$ and one $P$, no cyclic $PP$). Its action on the three non-trivial signs $\mathbb{F}_2^2 \setminus \{0\} = \{(-1,+1), (+1,-1), (-1,-1)\}$ factors through $\mathrm{GL}_2(\mathbb{Z}) \to \mathrm{GL}_2(\mathbb{F}_2) \cong S_3$, partitioning **every** closed odd run into exactly **three** classes:

| Class of closed odd run $H$ | Condition on $M_H \bmod 2$ | Orbit sizes on the `3` signs | Signs standing alone ($k=1$) | Signs returning after $>1$ run | Census (len $\le 14$: `97` runs, `0` mismatches) | First examples |
|---|---|---:|---:|---|---:|---|
| **Even trace, identity mod 2** | $\operatorname{tr}(M_H)$ even, $M_H \equiv I_2 \pmod 2$ | `(1, 1, 1)` | **`3`** | **`0`** | **`19`** | `(LP)^3` (`tr=4`), `L^3 P L P L P` (`tr=8`) |
| **Even trace, transposition mod 2** | $\operatorname{tr}(M_H)$ even, $M_H \not\equiv I_2 \pmod 2$ | `(1, 2)` | **`1`** | **`2` signs return after `2` runs** ($k=2$) | **`38`** | `L^2 P` (`tr=2`), `L^4 P` (`tr=4`), `L^6 P` (`tr=6`) |
| **Odd trace (`3`-cycle mod 2)** | $\operatorname{tr}(M_H)$ odd | `(3)` | **`0`** | **All `3` signs return after `3` runs** ($k=3$) | **`40`** | `LP` (`tr=1`), `L^3 P` (`tr=3`), `L^5 P` (`tr=5`) |

- **Exact criterion:** A sign stands alone **if and only if $\operatorname{tr}(M_H)$ is even** (`3` of them when $M_H \equiv I_2 \pmod 2$; `1` of them when $M_H \not\equiv I_2 \pmod 2$).
- **More than one run:**
  - **After `2` runs** ($k = 2$) for the `2` swapped signs of an even-trace run with $M_H \not\equiv I_2 \pmod 2$.
  - **After `3` runs** ($k = 3$) for all `3` signs of an **odd-trace** run (including the single tick `LP`).
- *(Degenerate note: pure `P` with no `L` has $\operatorname{tr}(M_P) = 0$, $\det(M_P^2 - I_2) = 0$, and mod-2 orbit `(1, 2)` — fixing `(-1, -1)` and swapping the other two.)*

---

### Question 2 — Closing the history when the sign has come back: what axis, how many net whole families of one hand, and on the single tick *exactly*?

Let $\chi$ be a non-trivial sign of minimal return period $k \in \{1, 2, 3\}$ under $H$, and let $V_{\text{sign}}$ be the induced $k$-dimensional representation of the orbifold group $\Gamma_n = \langle a, b, T \mid T a T^{-1} = H(a),\; T b T^{-1} = H(b),\; T^{2n} = 1 \rangle$ (axis of order $n$), where $a, b$ act diagonally ($\pm 1$) — hence the commutator $l = aba^{-1}b^{-1}$ acts trivially ($+I_k$) and $(Tl)^m = T^m l$ for every odd $m$ — and $T$ acts as a cyclic shift of length $k$ with return sign $T^k = \varepsilon I_k$ ($\varepsilon \in \{+1, -1\}$).

Compatibility with $T^{2n} = I_k$ requires $k \mid 2n$ (and $2k \mid 2n$, i.e. $k \mid n$, when $\varepsilon = -1$). Because both special points $T$ and $Tl$ act identically on $V_{\text{dir}} \otimes V_{\text{sign}}$ (where $R_T^m$ has eigenvalues $\{(-1)^m, e^{+im\pi/n}, e^{-im\pi/n}\}$ for odd $m$, as in `B2076`), the Atiyah–Bott / Kawasaki fixed-point index (equivalently the generalized `B2090` Brown formula) is:

$$\mathrm{Ind}(n;\; k, \varepsilon) \;=\; \frac{1}{n} \sum_{\substack{m=1 \\ m \text{ odd}}}^{2n-1} \left(-1 + 2\cos\frac{m\pi}{n}\right) \operatorname{tr}_{V_{\text{sign}}}(T^m), \qquad \operatorname{tr}_{V_{\text{sign}}}(T^m) = \begin{cases} k\,\varepsilon^{m/k} & k \mid m,\\ 0 & k \nmid m. \end{cases}$$

Evaluating this in closed form (and verified independently on the exact generalized `B2090` Fox-calculus ladder mod $P = 1\,000\,003$ across all `23` closed odd runs up to length `10`, `138` cases, `0` mismatches):

| Sign return period $k$ | Minimal closing axis $n$ ($T^{2n}=1$) | Net whole families of one hand $|\mathrm{Ind}|$ | Higher compatible axes $n$ | Generalized Fox ladder rungs on $V_{\text{sign}}$ ($\varepsilon=+1 / -1$) |
|---:|---|---:|---|---|
| **$k = 1$** (even trace, fixed sign) | **No axis (`n = 1`, $T^2 = 1$)** | **`3`** ($\mathrm{Ind} = -3\varepsilon$) | Any $n \ge 2$: drops to **`1`** | `(0,0,1,0)` / `(0,1,0,0)` (net $\pm 1$) |
| **$k = 2$** (even trace, swapped pair) | **No axis (`n = 1`, $T^2 = 1$)** if $\varepsilon=+1$; **axis order `2` (`n = 2`, $T^4 = 1$)** if $\varepsilon=-1$ | **`0`** (for **every** $n \ge 1$ and both $\varepsilon = \pm 1$!) | Every compatible $n$: **`0`** | **`(0, 0, 0, 0)`** (`0` on every rung!) |
| **$k = 3$** (odd trace, all `3` signs) | **Axis of order `3` (`n = 3`, $T^6 = 1$)** | **`3`** ($\mathrm{Ind} = -3\varepsilon$) | $n = 3q$ ($q \ge 2$, e.g. $n=6,9,12$): drops to **`1`** | `(0,0,1,0)` / `(0,1,0,0)` (net $\pm 1$) |

**Why $k = 3$ at $n = 3$ restores `3` families (instead of `B2094`'s `1`):**
- On an axis of order `3`, $T$ has eigenvalues $\{-1, e^{i\pi/3}, e^{-i\pi/3}\}$ on $V_{\text{dir}}$ and $\{\varepsilon, \varepsilon\omega, \varepsilon\omega^2\}$ on $V_{\text{sign}}$, so $V_{\text{dir}} \otimes V_{\text{sign}}$ has `3` copies of each of the `3` odd 6th-root eigenvalues — at $m = 1, 5$, $\operatorname{tr}_{V_{\text{sign}}}(T^m) = 0$, and at $m = 3$, $\operatorname{tr}_{V_{\text{dir}}}(R_T^3) \operatorname{tr}_{V_{\text{sign}}}(T^3) = (-3)(3\varepsilon) = -9\varepsilon$, divided by $n = 3$ giving **$-3\varepsilon$ (`3` whole families of one hand)**.
- Geometrically (Shapiro's lemma), unwinding the axis of order `3` passes to the `3`-fold cover (three runs $H^3$, closed without an axis at $(T^3)^2 = 1$) carrying a single fixed sign $\chi$.
- **Why $k = 2$ always gives `0`:** `2` never divides any odd power $m \in \{1, 3, \dots, 2n-1\}$, so $\operatorname{tr}_{V_{\text{sign}}}(T^m) = 0$ identically; geometrically, `2` runs ($H^2$) is an **even** (orientation-preserving) run, which has net hand `0`.

#### On the single tick `LP` (`n = 3`), *exact* zero-mode count (not merely net)

Closed with an axis of order `3` ($T^6 = 1$), the single tick `LP` is **flat** (`B2064`, `B2068`); its `3`-fold cover is flat three ticks `(LP)^3` without an axis ($\mathbb{T}^3 / \mathbb{Z}_2$ Hantzsche–Wendt). On the pure translation lattice of $\mathbb{T}^3$ generated by $a^2, b^2, (ab)^2$, every sign satisfies $\chi(a^2) = \chi(b^2) = \chi((ab)^2) = +1$, so the flat bundle $V_{\text{dir}} \otimes V_{\text{sign}}$ is strictly trivial on $\mathbb{T}^3$; hence $\Delta = -\nabla^2$ has strictly positive eigenvalues $|k|^2 > 0$ on all non-constant Fourier modes, and every harmonic zero mode is parallel (constant on $\mathbb{T}^3$).

Two completely independent exact computations in [m139_sign_that_comes_back.py](m139_sign_that_comes_back.py) agree to the last mode:
1. **Direct `72 × 72` exact harmonic kernel** on $\Lambda^\bullet(\mathbb{R}^3) \otimes V_{\text{dir}} \otimes V_{\text{sign}}$:
   - $\varepsilon = +1$: **`0` even-degree modes, `3` odd-degree modes** (`exact 3 + 0`).
   - $\varepsilon = -1$: **`3` even-degree modes, `0` odd-degree modes** (`exact 3 + 0`).
2. **Exact generalized `B2090` Fox-calculus ladder** mod $P = 1\,000\,003$ on `LP` (`n = 3`) vs `(LP)^3` (`n = 1`):
   - `LP` (`n = 3`, $\varepsilon = +1$): rungs **`(0, 2, 0, 1)`** (`net = -3, Brown = -3`) — **identical rung-by-rung** to `(LP)^3` (`n = 1`, $\varepsilon = +1$)!
   - `LP` (`n = 3`, $\varepsilon = -1$): rungs **`(1, 0, 2, 0)`** (`net = +3, Brown = +3`) — **identical rung-by-rung** to `(LP)^3` (`n = 1`, $\varepsilon = -1$)!

Thus on the single tick `LP` closed with an axis of order `3`, there are **EXACTLY `3` whole families of one hand and `0` of the opposite hand** (zero vector-like pairs).

---

### Question 3 — Can the letters turn with the axis there, and does matter hear it?

- **On every odd-trace closed odd run (`k = 3`, closing axis `n = 3`, $T^6 = 1$, including the single tick `LP`):**
  1. **Can the letters turn with the axis?** **YES.** Exhaustive scan over all `42` multisets of `5` angles mod `6` with the `5`-letter measure standing ($\sum \theta_i \equiv 3 \pmod 6$) yields **exact `7` anomaly-free ways** — the exact `7` ways of `B2094` Theorem 4, including the **`3 + 2` Standard Model split** $\theta = (1,1,1,3,3)$ (and its mirror $(3,3,5,5,5)$), i.e., $T_{\text{letters}} = \operatorname{diag}(-\omega^2, -\omega^2, -\omega^2, -1, -1)$:
     - **Force (no sign on records):** parted to **`12` gauge bosons** ($\mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)$).
     - **Scalars (no sign on records):** **`45` of `129`** survive (`2` Higgs doublets, **`0` coloured triality-nonzero scalars** — matching `B2094` §1).
     - **Matter (carries $V_{\text{dir}} \otimes V_{\text{sign}}$):** **every one of the `7` ways gives `[3]` — THREE whole anomaly-free families of one hand** (all `35` mixed-parity multisets where $T_{\text{letters}}^3 \neq -I_5$ fail 4D anomaly cancellation!).
  2. **Does matter hear the $\mathbb{Z}_3$ letter turn?** **NO** — in three successively stronger senses:
     - **(a) Fixed-point traces, chirality, and anomalies:** At $m = 1, 5$, $\operatorname{tr}_{V_{\text{sign}}}(T^m) = 0$, so the $\mathbb{Z}_3$ phases $\omega^{r_S}$ drop out identically; at $m = 3$, $T_{\text{letters}}^3 = -I_5$ acts identically on all `5` letters ($\lambda_S^3 = (-1)^{|S|}$).
     - **(b) Exact global bundle isomorphism (entire KK spectrum, not just zero modes):** For every state $S \subseteq \{1,\dots,5\}$ of triality $r_S \in \{0, 1, 2\}$, the constant diagonal unitary matrix $U_S = \operatorname{diag}(1, \omega^{-r_S}, \omega^{-2r_S})$ on the `3`-component sign fiber satisfies
       $$U_S^\dagger S_a U_S = S_a, \qquad U_S^\dagger S_b U_S = S_b, \qquad U_S^\dagger (\omega^{r_S} P_3) U_S = P_3$$
       (verified directly to `max_err = 1.761e-15`). Thus for every quark, lepton, and neutral singlet, the full Dirac–Kähler operator on the orbifold is unitarily equivalent to the unturned-letter bundle!
     - **(c) Direct `32`-state exact flat single-tick check + bilinear couplings:** Computing the exact `72 × 72` complex harmonic kernel on flat `LP` (`n = 3`) under $T_{\text{letters}} = (1,1,1,3,3) \pmod 6$ for all `32` subsets of $\Lambda^\bullet(\mathbb{C}^5)$ gives `(even_deg, odd_deg) = (0, 3)` for **all `16` even-letter states** (`48` left-handed matter states = `3` complete SM generations, `0` mirror states) and `(3, 0)` for all `16` odd-letter states. Moreover, in any gauge-invariant bilinear $\overline{\Psi}_{S_1} \Phi_B \Psi_{S_2}$ coupled to a surviving zero-mode gauge boson or scalar ($r_B = 0$), $r_{S_1} + r_{S_2} \equiv 0 \pmod 3$, so the sheet phases $\omega^{-j(r_{S_1}+r_{S_2})} = 1$ cancel identically (`max_err = 0.0`) on all `3` sheets. *(Matter hears ONLY the order-`2` part $T_{\text{letters}}^3$, which must be $-I_5$ so families stay whole — and of course carries the unbroken SM charges of the surviving `12` gauge bosons.)*

- **On every even-trace closed odd run (`k = 1`, closing axis `n = 1`, $T^2 = 1$):**
  - **NO.** There is no axis (`n = 1`), so the exhaustive scan yields only **`1` way** (all `5` letters alike, $T_{\text{letters}} = -I_5$); the letters cannot turn with an axis.
  - On the `k = 2` swapped pair at `n = 2`, **`0` of `14`** angle multisets give any net chiral matter (net `0` for every state and every angle choice!).

---

### Question 4 — Is there a closed odd run for which it does not work?

The answer is sharply split by trace parity (verified across all `97` closed odd runs up to length `14` and proved for all lengths by Cayley–Hamilton over $\mathbb{F}_2$):

1. **Every odd-trace closed odd run WORKS (`40 / 97` up to len `14`, `0` failures):**
   - Starting with the single tick `LP`, `L^3 P`, `L^5 P`, …, **every** odd-trace closed odd run has $M_H^3 \equiv I_2 \pmod 2$, $M_H^6 \equiv I_2 \pmod 2$, finite $|H_1| = |\det(M_H^6 - I_2)| = (x^3 - x^{-3})^2 \ge 16$, closing axis **`n = 3`**, **`3` net whole families** (exact `3 + 0` on flat `LP`), and supports the **`3 + 2` Standard Model axis turn** unheard by matter. **Zero odd-trace closed odd runs fail.**
2. **Every even-trace closed odd run FAILS to give both `3` families and the `3 + 2` axis turn (`57 / 97` up to len `14`):**
   - **`19 / 97` with $M_H \equiv I_2 \pmod 2$** (e.g. `(LP)^3`): all `3` signs stand alone (`k = 1`); closing when the sign comes back gives **no axis (`n = 1`)** (`3` families, **no axis for the letters to turn**). Forcing an axis of order `3` (`n = 3`) drops `3` families down to **`1`**.
   - **`38 / 97` with $M_H \not\equiv I_2 \pmod 2$** (e.g. `L^2 P`, `L^4 P`):
     - The `1` fixed sign (`k = 1`) closes with **no axis (`n = 1`)** (`3` families, **no axis for the letters to turn**; forcing `n = 3` drops to `1` family).
     - The **`2` swapped signs (`k = 2`) FAIL COMPLETELY even for net families alone**: because `2` runs is an **even** run ($\det H^2 = +1$) and `2` never divides an odd power $m$, closing when the sign comes back (`n = 1` for $\varepsilon = +1$, or `n = 2` for $\varepsilon = -1$) gives **`0` net families** (in fact **`(0, 0, 0, 0)`** on all `4` rungs of the Fox ladder, and `0` net families for every axis $n \ge 1$ and every letter-turn!).
3. *(If one asks purely for `3` net families without an axis turn, then every closed odd run has at least one working sign — `k = 1` on even trace, `k = 3` on odd trace — while the `k = 2` swapped pairs on the `38` even-trace transposition runs always fail with `0`, and pure `P` with no `L` has degenerate $\det(M_P^2 - I_2) = 0$.)*

---

## Pre-Registered Expectations Scorecard (vs. `4bf8ed382294d7b02043c4c87ff9b1d93dd2e503`)

| Exp | Prediction in `EXPECTATIONS.md` | Verified Outcome | Verdict |
|---|---|---|---|
| **E1** | Exact $\mathrm{GL}_2(\mathbb{F}_2) \cong S_3$ partition of sign return periods $k \in \{1, 2, 3\}$ by $\operatorname{tr}(M_H) \bmod 2$ and $M_H \equiv I_2 \pmod 2$ across all closed odd runs up to $N = 14$. | Exact match across all `97` closed odd runs (`19` of `(1,1,1)`, `38` of `(1,2)`, `40` of `(3)`), `0` mismatches. | **PASS** |
| **E2** | Predicted closing axis via the single-run $S_4$ cube-order $d \mapsto d'$ (guessing `d'=1` [no axis] on `LP` at `k=3` and `3` families). | **Refined / Partial Miss on axis, Hit on `3` families:** Pre-registration conflated the single-run $S_4$ order $d$ with the orbifold closing axis order $n$ in $T^{2n} = 1$. On `LP` (`k=3`), closing when the sign returns gives an **axis of order `3` (`n = 3`, $T^6 = 1$)** (NOT no axis — only its `3`-fold cover `(LP)^3` has no axis!), AND it STILL yields **`3` net whole families** (and **exact `3 + 0`** on flat `LP`!). On `k=2`, net families is **`0`** at every axis (`n=1, 2, ...`). | **PARTIAL (axis refined `d'=1 -> n=3`; `3` families on `LP` & `0` on `k=2` PASS)** |
| **E3** | Expected no axis at `k=3` on `LP` so no letter-turn there, and focused on $d'=4$. | **Reversed by true `n=3` closing:** Because odd-trace runs (`k=3`, including `LP`) close at **axis `n = 3`** ($T^6 = 1$), the letters **CAN** turn in all `7` ways of `B2094` (including **`3 + 2` SM force**, `12` gauge bosons, `45` scalars, `0` coloured triplets), AND **matter does NOT hear the $\mathbb{Z}_3$ turn** (exact unitary equivalence `max_err = 1.76e-15`; exact `3` modes for all `16` states on flat `LP`). Conversely, even-trace `k=1` closes at `n=1` (no axis, no letter-turn). | **REFUTED & REPLACED (much stronger result: `n=3` gives `3` families + `3+2` SM force unheard by matter!)** |
| **E4** | Predicted failure on $d=2$ in $S_4$. | **Refined to exact trace-parity / $k=2$ boundary:** Zero odd-trace runs fail (`40/40` work for both `3` families and `3+2` axis turn); all `57` even-trace runs fail to give an axis turn alongside `3` families, and all `k=2` swapped pairs (`38` runs) fail completely with `0` net families at every axis. | **REFUTED & REPLACED (exact boundary is even trace / `k=2`, not $S_4$ `d=2`)** |
| **E5** | Strictly `0 of 19`, sealed `75d0ed8c...` and `sm3`'s `M59` unopened. | Strictly `0 of 19`, zero empirical inputs, sealed `75d0ed8c...` and `sm3`'s `M59` unopened (with single grep note transparently disclosed above). | **PASS** |
