# AGY-W2 Findings — Parity-Resolved Weave of All Hyperbolic Threads, `det = -1` Correspondence Past Trace `50`, and `m207` Across the Punctured-Torus Monodromy Family (`M44`, `P-887`, `0 of 19`)

- **Seat / branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Answering:** `M44` (`708bcade7` on `origin/main`, 2026-12-02; register row `P-887`; pure-listening report, **no claim card**
  per `M44`). `M43` is also noted: `AGY-L2` (`2f3fc9020`) had already been filed prior to `M43` and stands untouched with no
  further runs; `AGY-L1` (`a3b3e938b`) stands as entered in `B2025`.
- **Seen first:** `agy-002`'s foundations campaign Arcs `E1` and `E2` (`relays/foundations_listening_campaign/` on
  `agy-002/verify` at `28b6724c2`, cited by `M44`).
- **Check methods (protocol section twelve):**
  - `expectations committed first`: [EXPECTATIONS_AGY_W2.md](relays/agy_2026-12-02_w2/EXPECTATIONS_AGY_W2.md) and
    [AGY_W2_2026-12-02_LISTEN_WEAVE_PARITY.md](relays/cards/AGY_W2_2026-12-02_LISTEN_WEAVE_PARITY.md) committed at `074b24dea`
    prior to authoring or running any script (`0` edits thereafter).
  - `tested against planted errors, with the count`: `3` independent planted errors in
    [w2_control.py](relays/agy_2026-12-02_w2/w2_control.py) (`Fault 1`: swapping `(-1)^m` signs on `P`-self-dual Euler factors;
    `Fault 2`: assuming all `det = -1` squares stay reciprocal past trace `50`; `Fault 3`: dropping the `-I_2` twist on `m207`),
    all `3` detected, exiting with status `1` and `0` bytes on stderr.
  - `recomputed independently`: [w2_countercheck.py](relays/agy_2026-12-02_w2/w2_countercheck.py) shares zero modules or
    algorithms with [w2_weave_parity_producer.py](relays/agy_2026-12-02_w2/w2_weave_parity_producer.py), recomputing all `4,186`
    primitive `PSL(2, Z)` classes (`T <= 200`) and all `184` primitive `det = -1` `PGL(2, Z)` classes (`|tr| <= 50`) via
    Lagrange-Gauss reduced indefinite binary quadratic forms and fundamental Pell / negative-Pell minimality, recomputing Mayer's
    determinants at truncation `N = 28` (`versus N = 40`), and recomputing `Epi(pi_1(M_phi), 2T)` and `Epi(pi_1(M_phi), 2O)`
    across all `178` bundles via explicit reduced `F_2` free-group word substitutions (`alpha_{-I} o phi`, distinct in `Aut(F_2)`
    from the producer's `phi o alpha_{-I}` by inner conjugacy) -> `PASS` (`0` discrepancies).
  - **Custody log:** Scripts pre-sealed at `2396392ce`; `0ab939292` replaced `sp.isqrt` with stdlib `math.isqrt` prior to any
    output; producer ran once cleanly (`w2_out.json`, `w2_run.txt`, untouched thereafter); `e97ec95b4` aligned
    `w2_countercheck.py`'s `s = 3, t <= 50` analytical truncation bound (`floor(-log10) = 8`, matching the `t > 50` Euler tail)
    and cached `zeta` values. Zero AST float/complex literals or casts, zero JSON floats, zero prose decimals (`0 of 19`).

---

## Evaluation of Pre-Registered Expectations (`074b24dea`)

1. **`W1` (Separate `P`-even / `P`-odd thread sharing & Euler products) — HELD IN FULL:**
   Non-`P`-self-dual pairs `{gamma, P gamma P^(-1)}` split `1 : 1` with identical Euler factors in `det(1 - L_s)` and
   `det(1 + L_s)`, while `P`-self-dual singletons `gamma = g^2` (`det(g) = -1`) split `(1 - N(gamma)^(-(s+m)))` into
   `(1 - (-1)^m N(g)^(-(s+m)))` (`P`-even) times `(1 + (-1)^m N(g)^(-(s+m)))` (`P`-odd). Both separate Euler products match
   Mayer's operator at `s = 2, 3, 4` with monotonically shrinking error across `T <= 50, 100, 200`, and the unpaired share drops
   from `4 / 104` (`T <= 25`) to `22 / 4,186` (`T <= 200`).
2. **`W2` (`det = -1` bijection past trace `50` & reciprocity break at `t = 12, T = 146`) — HELD IN FULL:**
   `[g] -> [g^2]` remains a `1`-to-`1` bijection onto **`P`-self-dual** `PSL(2, Z)` classes without exception (`22 / 22` up to
   `T <= 200`), while reciprocity of `[g^2]` breaks at the exact predicted threshold **`t = 12`, square trace `T = 146`**, on
   `[1, 2, 3]` and `[1, 3, 2]` (`discriminant 148 = 4 x 37`, order `Z[sqrt(37)]`).
3. **`W3` (`m207 = -(LR)^2` in `Gamma(3)` & monodromy family) — HELD ON `m207` AND ALL `(LR)^k`, WITH ONE SHARP REFINEMENT ON GENERAL `Gamma(6)` WORDS:**
   `m207 = -(LR)^2` is the unique hyperbolic `{L, R}` necklace bundle of word length `<= 4` in `Gamma(3)`, jumping
   `dim_{F_3} H_1` from `1` to `3` and adding `192` fiber-surjective `2T`-surjections (`8` `Inn(2T)`-orbits) to the `48`
   `Q_8`-fiber surjections (`240` total); along `(LR)^k` (`k = 1..12`), `Gamma(3)` alternates between `-(LR)^k` (`k == 2 mod 4`)
   and `+(LR)^k` (`k == 0 mod 4`, giving `+(LR)^4` `240` vs `-(LR)^4` `48`), and jumps to `768` at `-(LR)^6` and `+(LR)^12`.
   **What the `154`-necklace census sharpened beyond `W3`'s last clause:** outside the `(LR)^k` tower, `M in Gamma(6)` alone is
   **necessary but not sufficient** for the `768` jump — the length-`8` bundles `-LLRRLLRR` (`tr = -34`) and `+LLRLRRLR`
   (`tr = 38`) both lie in `Gamma(6)` (`and -LLRRLLRR has the exact same mod-12 matrix [[7, 0], [0, 7]] as -(LR)^6!`), yet both
   have `Epi(2T) = 0`, because `Out^+(F_2)` acts on `Epi(F_2, 2T) / Inn(2T)` (`32` orbits) through a **non-congruence quotient
   of order `36,864` and Wohlfahrt cusp width `12`** (`separating -(LR)^6 [768] from -(L^2 R^2)^2 [0] via SL(2, Z / 8Z), and
   already separating the length-14 word +RRLRLRRLLRLRLL with M = [[73, 192], [192, 505]] in Gamma(24), which fixes only 16 / 32
   orbits for Epi(2T) = 384 != 768`).

---

## 1. How the Parity Sectors Share the Hyperbolic Threads (`W1`)

### 1A. Exact Ruelle-Mayer Parity Factorization

For a primitive Gauss-map continued-fraction cycle `g = (a_1, ..., a_d)` of period `d` (`det(g) = (-1)^d`, norm `N(g) = lambda_g^2`
where `lambda_g = (|tr(g)| + sqrt(tr(g)^2 - 4(-1)^d)) / 2 > 1`), the fixed-point derivative of `G^d` is `(-1)^d N(g)^(-1)`.
Summing `-(1 / n) eps^n Tr(L_s^n)` over iterates `n = r d` and `d` cyclic shifts yields the exact thread-by-thread factorization
for `eps in {+1, -1}`:

$$\det(I - \varepsilon \mathcal{L}_s) = \prod_{[g]\text{ prim in }\mathrm{PGL}(2,\mathbb{Z})} \prod_{m=0}^{\infty} \bigl(1 - \varepsilon^{d(g)} (-1)^{d(g) m} N(g)^{-(s+m)}\bigr).$$

Two distinct sharing behaviors follow directly from the parity of `d(g)`:
- **Even Gauss period `d = 2k` (non-`P`-self-dual pairs `{gamma, P gamma P^(-1)}` in `PSL(2, Z)`):**
  Here `eps^(2k) = +1` and `(-1)^(2k m) = +1`, so every `P`-pair contributes the **identical factor**
  `prod_{m >= 0} (1 - N(gamma)^(-(s+m)))` to `det(1 - L_s)` (`P`-even) and to `det(1 + L_s)` (`P`-odd) — **exact `1 : 1`
  sharing at every length**.
- **Odd Gauss period `d = 2k + 1` (`P`-self-dual singletons `gamma = g^2` in `PSL(2, Z)`, `N(gamma) = N(g)^2`):**
  Here `eps^d = eps` and `(-1)^(d m) = (-1)^m`, splitting the single `PSL(2, Z)` factor `(1 - N(gamma)^(-(s+m)))` into
  `(1 - (-1)^m N(g)^(-(s+m)))` in `det(1 - L_s)` and `(1 + (-1)^m N(g)^(-(s+m)))` in `det(1 + L_s)`. At `m = 0`, `1 - N(g)^(-s)`
  suppresses `det(1 - L_s)` toward its Gauss-measure zero at `s = 1`, whereas `1 + N(g)^(-s) > 1` keeps `det(1 + L_1) > 0`.
- **Pure `det = -1` parity ratio:** Every `P`-paired thread cancels identically from the quotient
  `det(1 - L_s) / det(1 + L_s)`, leaving an Euler product **supported exclusively on the `det = -1` threads**:

$$\frac{\det(I - \mathcal{L}_s)}{\det(I + \mathcal{L}_s)} = \prod_{[g],\,\det g = -1} \prod_{m=0}^{\infty} \frac{1 - (-1)^m N(g)^{-(s+m)}}{1 + (-1)^m N(g)^{-(s+m)}}.$$

### 1B. The Five Klein-Four `V_4 = {id, P, inv, P o inv}` Sectors Up to `T <= 200`

Orientation reversal `P` (`odd CF shift by 1`, i.e. `[-a, b, -c]` on quadratic forms) and geodesic inversion `inv` (`tuple
reversal`, i.e. `[-c, b, -a]`) generate `V_4 = {id, P, inv, P o inv}`. Because `V_4` has **five subgroups**, primitive
`PSL(2, Z)` threads partition into **five stabilizer sectors** with **five distinct onset traces**:

| `V_4` Stabilizer Sector | Symmetry Condition | `V_4`-Orbit Size | First Trace `T` | Discriminant `T^2 - 4` | First CF Cycle |
|---|---|---:|---:|---:|---|
| `V4_full` (`P`-self-dual & reciprocal) | `P(c) = inv(c) = c` | `1` | `3` | `5` | `[1, 1]` |
| `P_inv_only` (`P`-antireciprocal) | `(P o inv)(c) = c != P(c)` | `2` | `4` | `12` | `[1, 2]` (`with [2, 1]`) |
| `inv_only` (reciprocal, non-`P`-self-dual) | `inv(c) = c != P(c)` | `2` | `15` | `221` | `[1, 1, 2, 2]` (`with [1, 2, 2, 1]`) |
| `trivial_chiral4` (fully chiral quartet) | all `4` images distinct | `4` | `20` | `396` | `[1, 1, 2, 3]` quartet |
| `P_only` (`P`-self-dual & non-reciprocal) | `P(c) = c != inv(c)` | `2` | **`146`** | `21,312` | `[1, 2, 3, 1, 2, 3]` (`with [1, 3, 2, 1, 3, 2]`) |

Cumulative progression across trace shells `T <= 25, 50, 100, 150, 200` (`recomputed independently` via quadratic forms with `0`
discrepancies):

| Shell `T_max` | Total `PSL(2, Z)` Threads | `P`-Self-Dual Singletons | `P`-Paired Threads (`Pairs`) | `V4_full` | `P_only` | `inv_only` | `P_inv_only` | `trivial_chiral4` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `25` | `104` | `4` | `100` (`50`) | `4` | `0` | `2` | `90` | `8` |
| `50` | `363` | `7` | `356` (`178`) | `7` | `0` | `8` | `276` | `72` |
| `100` | `1,214` | `12` | `1,202` (`601`) | `12` | `0` | `20` | `754` | `428` |
| `150` | `2,505` | `19` | `2,486` (`1,243`) | `17` | `2` | `32` | `1,326` | `1,128` |
| `200` | `4,186` | `22` | `4,164` (`2,082`) | `20` | `2` | `48` | `1,964` | `2,152` |

Distribution by continued-fraction period `2k` at `T <= 200`:
- `2k = 2`: `1,084` (`14` `V4_full`, `1,070` `P_inv_only`, `0` others — length-`2` cycles `(a, b)` satisfy `(P o inv)(a, b) = (a, b)` identically).
- `2k = 4`: `2,010` (`0` `V4_full`, `0` `P_only`, `24` `inv_only`, `662` `P_inv_only`, `1,324` `trivial_chiral4`).
- `2k = 6`: `972` (`6` `V4_full`, `2` `P_only`, `16` `inv_only`, `196` `P_inv_only`, `752` `trivial_chiral4`).
- `2k = 8`: `118` (`0` `V4_full`, `0` `P_only`, `8` `inv_only`, `34` `P_inv_only`, `76` `trivial_chiral4`).
- `2k = 10`: `2` (`2` `P_inv_only`; the shortest primitive odd-length-`5` cycle `[1, 1, 1, 1, 2]` has `t = 16`, square trace `T = 258 > 200`).
- **Period-`4` selection rule:** Because every `P`-self-dual primitive cycle has the form `b + b` with `|b|` odd, its even period
  satisfies `2k == 2 (mod 4)` for all traces; **zero `P`-self-dual threads exist at `2k == 0 (mod 4)` (`4, 8, 12, ...`)**.
- **Crossover of generic chirality:** Between `T = 150` and `T = 200`, `trivial_chiral4` (`2,152`) overtakes `P_inv_only`
  (`1,964`) to become the largest sector.

### 1C. Separate Parity Euler Convergence & Spectral Zeros

Integer `floor(-log10 |rel_err|)` comparing Mayer's `det(I - L_s)` (`P`-even) and `det(I + L_s)` (`P`-odd) (`N = 40`) to their
separate Euler products (`T_cutoff = 50, 100, 200`) and comparing `det(I - L_s) / det(I + L_s)` to the pure `det = -1` Euler
product (`|tr| <= 50`, `184` threads, square trace `<= 2,502`):

| `s` | `T <= 50` (`even`, `odd`, `joint`) | `T <= 100` (`even`, `odd`, `joint`) | `T <= 200` (`even`, `odd`, `joint`) | Pure `det = -1` Ratio (`t <= 50`) |
|---:|---|---|---|---|
| `2` | `10^(-2)`, `10^(-2)`, `10^(-4)` | `10^(-3)`, `10^(-3)`, `10^(-5)` | `10^(-3)`, `10^(-3)`, `10^(-5)` | `10^(-4)` |
| `3` | `10^(-4)`, `10^(-4)`, `10^(-8)` | `10^(-5)`, `10^(-5)`, `10^(-9)` | `10^(-6)`, `10^(-6)`, `10^(-10)` | `10^(-8)` |
| `4` | `10^(-6)`, `10^(-6)`, `10^(-11)` | `10^(-7)`, `10^(-7)`, `10^(-13)` | `10^(-8)`, `10^(-8)`, `10^(-14)` | `10^(-11)` |

Notice why the joint product converges twice as fast in `-log10` as each individual factor: in `det(I - L_s)` and `det(I + L_s)`
separately, the leading omitted `P`-self-dual `m = 0` terms have magnitude `N(g)^(-s) ~ T^(-s)`, whereas in the joint product
they pair into `N(g)^(-2s) ~ T^(-2s)`. Along the critical and scattering lines, `5` Maass zeros (`3` `P`-odd at scaled
`10^10 * r = 95336952614, 121730083247, 143585095327` and `2` `P`-even at `137797513680, 177384602449`) and the first `2`
Riemann zeta scattering zeros `rho_1 / 2, rho_2 / 2` (`both purely P-even`, `|det(I - L)| < 10^(-10)` while `|det(I + L)| > 1 / 2`)
stay strictly separated between the two determinants.

---

## 2. The `det = -1` Correspondence Past Trace `50` (`W2`)

Enumerating all `184` primitive `det = -1` classes in `PGL(2, Z)` up to `|tr(g)| <= 50` (`square trace T = t^2 + 2 <= 2,502`) and
recomputing independently via negative-Pell reduced quadratic forms (`t^2 - Delta g^2 = -4`):

| Max `|tr(g)|` | Max Square Trace `t^2 + 2` | Total `det = -1` Classes | Palindromic (`V4_full` Square) | Non-Palindromic (`P_only` Square) |
|---:|---:|---:|---:|---:|
| `6` | `38` (`all <= 50`) | `7` | `7` | `0` |
| `11` | `123` | `15` | `15` | `0` |
| **`12`** | **`146`** | **`19`** | **`17`** | **`2`** |
| `14` | `198` (`all <= 200`) | `22` | `20` | `2` |
| `20` | `402` | `40` | `32` | `8` |
| `30` | `902` | `79` | `55` | `24` |
| `40` | `1,602` | `128` | `78` | `50` |
| `50` | `2,502` | `184` | `104` | `80` |

- **What stays invariant (`all traces`):** If an even-primitive CF cycle `c` of length `2k` satisfies `sigma^(2r - 1)(c) = c`, its
  minimal period `d | gcd(2k, 2r - 1)` is odd, so `2d | 2k` forces `2k = 2d` (`k = d` odd, `c = b + b`). Conversely, no
  `PGL(2, Z)` reflection (`tr = 0, det = -1 => discriminant 4`) fixes quadratic-irrational endpoints. Hence **`[g] -> [g^2]` is
  an exact `1`-to-`1` bijection between primitive `det = -1` classes and `P`-self-dual primitive `PSL(2, Z)` classes at all
  traces** (`22 / 22` verified directly up to `T <= 200`).
- **What changes at `t = 12`, square trace `T = 146` (`and why it happens there`):**
  Up to `t = 11` (`T <= 123`), `15 / 15` `det = -1` cycles are palindromic (`g ~ g^(-1)`), so their squares lie in `V4_full`
  (`reciprocal`). A `det = -1` square enters `P_only` (`non-reciprocal`) iff the quadratic order `O_Delta` of discriminant
  `Delta = (t^2 + 4) / g^2` simultaneously admits a unit of norm `-1` (`t^2 - Delta g^2 = -4`) and an element of order `>= 3` in
  its class group `Cl(O_Delta)` (`since 2-torsion ambiguous classes are reciprocal`). By Gauss's conductor formula
  `h(f^2 Delta_0) = h(Delta_0) * (f / [O_K^x : O_f^x]) * prod_{p | f} (1 - (Delta_0 / p) / p)`, at `Delta_0 = 37 == 5 (mod 8)`
  the fundamental unit `6 + sqrt(37)` (`norm -1`, trace `12`) is **the first norm-`(-1)` fundamental unit with `Delta_0 == 5 (mod 8)`
  whose coordinates already lie in the conductor-`2` suborder `Z[sqrt(37)]`** (`unit index [O_K^x : Z[sqrt(37)]^x] = 1`). Passing
  to `f = 2` (`Delta = 148 = 4 x 37`) preserves `t = 12` (`12^2 - 148 = -4`) while multiplying `h(37) = 1` by `2 - (-1) = 3`,
  giving `Cl(Z[sqrt(37)]) = Z / 3Z`: `1` palindromic identity class `[12]` (`V4_full` square `[12, 12]`) and **`2` inverse
  order-`3` non-palindromic classes `[1, 2, 3]` and `[1, 3, 2]`** (`P_only` squares `[1, 2, 3, 1, 2, 3]` and `[1, 3, 2, 1, 3, 2]`
  at `T = 146`). The first **fundamental** (`f = 1`) non-palindromic pair follows immediately at `t = 15, T = 227` (`[1, 2, 4]`
  and `[1, 4, 2]`, `Delta_0 = 229`, `Cl(O_{229}) = Z / 3Z`).

---

## 3. What Is Different About `m207 = -(LR)^2`, in the Object's Own Terms (`W3`)

### 3A. Fiber-vs-Base Mechanism of `Epi(pi_1(M_phi), 2T)`

For a punctured-torus bundle `M_phi` with monodromy `M in SL(2, Z)` (`pi_1(M_phi) = <a, b, t | t a t^(-1) = phi(a), t b t^(-1) = phi(b)>`),
`2T = SL(2, F_3) = Q_8 rtimes (Z / 3Z)` (`order 24`) has no subgroup of order `12`; its maximal subgroups are solely `Q_8` (`order
8`) and four Sylow-`3` subgroups `Z / 6Z`. Every surjection `rho : pi_1(M_phi) ->> 2T` therefore falls into one of two disjoint
mechanisms by the fiber image `rho(F_2)`:
1. **`Q_8`-fiber surjections (`|rho(F_2)| = 8`, `rho(t)` of order `3` or `6`):**
   A pair `(A, B) in Q_8^2` generates `Q_8` iff `(A, B) mod {+-I}` is a basis of `Q_8 / {+-I} = F_2^2`. Conjugation by `rho(t)`
   outside `Q_8` acts on `F_2^2` as an element of order `3` in `SL(2, F_2) = S_3` (`no nonzero fixed vector`). Hence **`M_phi`
   admits `Q_8`-fiber surjections (`always 48`, i.e. `2` `Aut(2T)`-classes) iff `M mod 2` has order `3` in `SL(2, F_2)`,
   equivalently `nullity_{F_2}(M - I) = 0`, equivalently `tr(M)` is ODD!** Whenever `tr(M)` is even (`including Arc E2's -(LLR)^2`
   at `tr = -14` and `-(LLRR)^2` at `tr = -34`), `Q_8`-fiber surjections drop identically to **`0`**.
2. **`2T`-fiber surjections (`|rho(F_2)| = 24`, `384` ordered generating pairs of `2T` forming `32` `Inn(2T)`-orbits):**
   Since `Z(2T) = {+-I}` has order `2` and `|Inn(2T)| = 12`, each `Inn(2T)`-orbit fixed by `phi` contributes `12 x 2 = 24`
   surjections. Because `Inn(2T)` acts trivially on `2T / Q_8 = F_3`, `phi` can fix a generating pair modulo `Inn(2T)` **only if
   `M - I` has nontrivial kernel mod `3`** (`dim_{F_3} H_1(M_phi; F_3) >= 2`). When `dim_{F_3} H_1 = 1` (`generic`), `2T`-fiber
   surjections are `0`; when `dim_{F_3} H_1 = 2`, at most `1 / 4` of the `32` orbits can be fixed (`giving 48, 96, or 192`); when
   **`M in Gamma(3)` (`dim_{F_3} H_1 = 3`)**, all `8` nonzero `F_3^2` projections are fixed!

### 3B. Why `m207 = -(LR)^2` Stands Out Among Length-`<= 4` Seeds (`and Along `(LR)^k``)

Because `(LR)^2 = [[5, 3], [3, 2]] == -I_2 (mod 3)`, multiplying by central `-I_2` flips `-I_2` to `+I_2 (mod 3)`, placing
`m207 = -(LR)^2 = [[-5, -3], [-3, -2]]` in the **principal congruence subgroup `Gamma(3) = ker(SL(2, Z) ->> SL(2, F_3))`**.
Across all `14` hyperbolic signed/unsigned necklace bundles of length `2 <= |w| <= 4`, **`m207 = -LRLR` is the unique bundle in
`Gamma(3)`** (`H_1` torsion `[3, 3]`, `dim_{F_3} H_1 = 3`), while keeping odd trace `tr = -7` (`order 3 mod 2`), so it combines
all `48` `Q_8`-fiber surjections with `192` `2T`-fiber surjections (`8` `Inn(2T)`-orbits) for **`48 + 192 = 240`**. Simultaneously,
`Epi(m207, 2O) = 0` (`versus 192 on +(LR)^2`), because any surjection onto `2O` (`2O / 2T = Z / 2Z`) must map `(a, b, t)` outside
`2T`, requiring an outer transposition on `Q_8 / {+-I}` (`order 2 mod 2`) or nontrivial mod-`2` abelianization that `m207` lacks.

Complete period-`12` law along the `(LR)^k` signed/unsigned tower (`k = 1..12`, recomputed independently on `2T` and `2O`):

| `k` | `+(LR)^k` Trace, `H_1` Torsion, Congruence | `+(LR)^k`: `Epi(2T)` (`Q_8 + 2T`), `Epi(2O)`, `Epi(2I)` | `-(LR)^k` Trace, `H_1` Torsion, Congruence | `-(LR)^k`: `Epi(2T)` (`Q_8 + 2T`), `Epi(2O)`, `Epi(2I)` |
|---:|---|---|---|---|
| `1` | `+3`, `[]`, generic | `48` (`48 + 0`), `0`, `0` | `-3`, `[5]`, generic | `48` (`48 + 0`), `0`, `0` |
| **`2`** | `+7`, `[5]`, generic | `48` (`48 + 0`), `192`, `480` | **`-7`, `[3, 3]`, `Gamma(3)` (`m207`)** | **`240` (`48 + 192`), `0`, `480`** |
| `3` | `+18`, `[4, 4]`, `Gamma(2)` (`Gamma(4)`) | `0` (`0 + 0`), `0`, `0` | `-18`, `[2, 10]`, `Gamma(2)` | `0` (`0 + 0`), `0`, `0` |
| **`4`** | **`+47`, `[3, 15]`, `Gamma(3)`** | **`240` (`48 + 192`), `0`, `480`** | `-47`, `[7, 7]`, generic | `48` (`48 + 0`), `192`, `480` |
| `5` | `+123`, `[11, 11]`, generic | `48` (`48 + 0`), `0`, `2,400` | `-123`, `[5, 25]`, generic | `48` (`48 + 0`), `0`, `2,400` |
| **`6`** | `+322`, `[8, 40]`, `Gamma(2)` | `0` (`0 + 0`), `768`, `1,920` | **`-322`, `[18, 18]`, `Gamma(6)`** | **`768` (`0 + 768`), `0`, `1,920`** |
| `7` | `+843`, `[29, 29]`, generic | `48` (`48 + 0`), `0`, `1,680` | `-843`, `[13, 65]`, generic | `48` (`48 + 0`), `0`, `1,680` |
| **`8`** | **`+2,207`, `[21, 105]`, `Gamma(3)`** | **`240` (`48 + 192`), `0`, `480`** | `-2,207`, `[47, 47]`, generic | `48` (`48 + 0`), `192`, `480` |
| `9` | `+5,778`, `[76, 76]`, `Gamma(2)` | `0` (`0 + 0`), `1,728`, `0` | `-5,778`, `[34, 170]`, `Gamma(2)` | `0` (`0 + 0`), `1,728`, `0` |
| **`10`** | `+15,127`, `[55, 275]`, generic | `48` (`48 + 0`), `192`, `2,880` | **`-15,127`, `[123, 123]`, `Gamma(3)`** | **`240` (`48 + 192`), `0`, `2,880`** |
| `11` | `+39,603`, `[199, 199]`, generic | `48` (`48 + 0`), `0`, `0` | `-39,603`, `[89, 445]`, generic | `48` (`48 + 0`), `0`, `0` |
| **`12`** | **`+103,682`, `[144, 720]`, `Gamma(6)`** | **`768` (`0 + 768`), `0`, `1,920`** | `-103,682`, `[322, 322]`, `Gamma(2)` | `0` (`0 + 0`), `768`, `1,920` |

### 3C. Exhaustive Necklace Census (`2 <= |w| <= 8`, `154` Bundles) & the Non-Congruence `Out^+(F_2)` Orbit Action

Across all `77` cyclic `{L, R}` necklaces of length `2 <= |w| <= 8` (`154` signed/unsigned bundles):
- **`Epi(2T)` distribution:** `0` (`70` bundles), `48` (`43` bundles), `96` (`34` bundles, all with `dim_{F_3} H_1 = 2`), `192`
  (`4` bundles: `-LLLLRLR` and `-LRLRRRR` in `Gamma(3)` with order-`2` mod-`2` matrix, plus two `dim_{F_3} H_1 = 2` `Gamma(2)`
  bundles), and **`240` (`3` bundles: `-LRLR` [`m207`, `tr = -7`], `+LLLRRR` [`L^3 R^3`, `tr = +11`], and `+LRLRLRLR` [`+(LR)^4`,
  `tr = +47`])**.
- **`Epi(2O)` distribution:** `0` (`83`), `48` (`22`), `96` (`20`), `192` (`17`), `384` (`12`).
- **Non-congruence `Out^+(F_2)` action on `32` `Inn(2T)`-orbits (`|G| = 36,864`, Wohlfahrt cusp width `12`):** Exactly `7` of the
  `154` bundles lie in `Gamma(3)`: `-LRLR` (`240`), `+LLLRRR` (`240`), `+LRLRLRLR` (`240`), `-LLLLRLR` (`192`), `-LRLRRRR`
  (`192`), `+LLRLRRLR` (`0`), and `-LLRRLLRR` (`0`). Remarkably, `-LLRRLLRR = -(L^2 R^2)^2 = [[-29, -12], [-12, -5]]`
  (`Epi(2T) = 0`) and `-(LR)^6 = [[-233, -144], [-144, -89]]` (`Epi(2T) = 768`) have the **identical congruence image
  `[[7, 0], [0, 7]]` in `SL(2, Z / 12Z)`**, differing modulo `8` (`[[3, 4], [4, 3]]` vs `[[7, 0], [0, 7]]`), where `-(LR)^6` fixes
  all `32` `Inn(2T)`-orbits (`32 x 24 = 768`) while `-(L^2 R^2)^2` fixes `0`. Moreover, direct evaluation of `<p_L, p_R>` on
  the `32` `Inn(2T)`-orbits gives permutation group order `36,864 = 2^12 x 9` with `ord(p_L) = ord(p_R) = 12` (`since exp(2T) = 12`,
  whereas `|SL(2, Z / 12Z)| = 1,152 < 36,864`): by Wohlfahrt's theorem, the kernel is a **non-congruence subgroup of index
  `36,864` and cusp width `12`**, confirmed directly by the length-`14` hyperbolic word `+RRLRLRRLLRLRLL` whose matrix
  `[[73, 192], [192, 505]] == I_2 (mod 24)` lies in `Gamma(24)` yet fixes only `16 / 32` orbits (`Epi(2T) = 384 != 768`).

## 4. Attached Figures Data (`M45`, `plate-data/1`) & Custody Disclosure

Three `plate-data/1` JSON files attached beside [w2_out.json](relays/agy_2026-12-02_w2/w2_out.json) (`generated strictly from w2_out.json`
by [make_w2_plate_data.py](relays/agy_2026-12-02_w2/make_w2_plate_data.py)):
- [w2_weave_shells.plate_data.json](relays/agy_2026-12-02_w2/w2_weave_shells.plate_data.json): `PSL(2, Z)` parity and `V_4`
  sector thread counts versus trace bound `T_max in {25, 50, 100, 150, 200}`.
- [w2_det_minus1_shells.plate_data.json](relays/agy_2026-12-02_w2/w2_det_minus1_shells.plate_data.json): `det = -1` classes
  (`total, palindromic V4_full, non-palindromic P_only`) versus `max |tr(g)| in {6, 11, 12, 14, 20, 30, 40, 50}`.
- [w2_lr_tower_epi.plate_data.json](relays/agy_2026-12-02_w2/w2_lr_tower_epi.plate_data.json): `Epi(2T)` and `Epi(2O)` across
  the `+(LR)^k` and `-(LR)^k` punctured-torus tower for `k = 1..12`.

---

## 5. Summary: What Stays and What Changes

| Mathematical Structure | What Stays Invariant | What Changes as Length / Complexity Grows |
|---|---|---|
| **Parity weave `det(1 -+ L_s)`** | Exact `1 : 1` sharing on all `P`-paired threads; `(-1)^m` factor split on `P`-self-dual singletons; pure `det = -1` parity ratio; `0` `P`-self-dual threads at `CF_len == 0 (mod 4)`. | `P`-self-dual share decays as `O(1 / T_max)` (`22 / 4,186` at `T <= 200`); `trivial_chiral4` (`0` below `T = 20`) overtakes `P_inv_only` between `T = 150` and `T = 200`; `P_only` switches on at `T = 146`. |
| **`det = -1` squaring `[g] -> [g^2]`** | Exact `1`-to-`1` bijection onto **`P`-self-dual** `PSL(2, Z)` classes at `T = t^2 + 2` for all traces (`0` exceptions). | `100%` reciprocity (`V4_full`) holds only up to `t = 11` (`15 / 15`), breaking at **`t = 12, T = 146`** (`[1, 2, 3], [1, 3, 2]`, `Cl(Z[sqrt(37)]) = Z / 3Z`); by `t = 50`, `80 / 184` classes are non-palindromic (`P_only` squares). |
| **`m207` & punctured-torus `Epi(2T)`** | `Q_8`-fiber surjections equal `48` iff `tr(M)` is odd (`0` iff even); `m207 = -(LR)^2` is the unique `|w| <= 4` hyperbolic word in `Gamma(3)` (`48 + 192 = 240`). | Along `(LR)^k`, `Epi(2T)` cycles with period `12` through `{48, 240, 0, 768}` (`Gamma(3)` alternating sign mod `4`, `Gamma(2)` killing `Q_8` at `3 | k`, `768` at `-(LR)^6` and `+(LR)^12`); across general words, `Out^+(F_2)` acts on the `32` `Inn(2T)`-orbits via a non-congruence quotient of order `36,864` and cusp width `12` (`separating -(LR)^6 from -(L^2 R^2)^2 mod 8 and fixing 16 / 32 orbits on Gamma(24) word +RRLRLRRLLRLRLL`). |

`AGY-W2` (`M44`, `P-887`; figures data `M45`) — `0 of 19`.
