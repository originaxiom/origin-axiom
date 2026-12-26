# Card M134 (Blind, P-939, 0 of 19): What Does a Turn Do to the Letters, If All Directions Have One Spin?

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M134` (blind, `P-939`, strictly data-free, `0 of 19`; main's sealed thought `b9de0706...` was **not** read; **`B2091` section 3 was kept strictly closed** until Questions 1 and 2 were fully derived and verified by explicit $256 \times 256$ Clifford/Majorana matrices)
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) committed and pushed at `cbb060bf0` before writing any code or opening `B2091`.
- **Verification script & machine output:**
  - [m134_one_spin_turn_on_letters.py](m134_one_spin_turn_on_letters.py)
  - [m134_one_spin_turn_on_letters_run.json](m134_one_spin_turn_on_letters_run.json)
  - Plate data (both validated with `plate.seat_data_problems == []`):
    - [m134_pin_square_and_measure_by_m.plate-data.json](m134_pin_square_and_measure_by_m.plate-data.json)
    - [m134_majorana_bott_grid_dn.plate-data.json](m134_majorana_bott_grid_dn.plate-data.json)

---

## Executive Summary

| Question | Exact Result (Verified on $256 \times 256$ Clifford/Majorana Matrices & Exact Fraction Anomalies) |
|---|---|
| **Q1 — One spin in $D + 3 + 2N$ dims, turn leaves all `2N` letter directions alone** | For **$D$ even** ($M = D + 3 + 2N$ odd), the unique Pin lift $P_3 = \gamma_1\gamma_2\gamma_3 = i\,\tilde\Gamma_D \otimes I_2 \otimes (-1)^{\hat{N}}$ **automatically multiplies a product of $k$ letters by $(-1)^k$** (turning **all $N$ letters** to their opposites, $\theta_j \mapsto -\theta_j$). On ONE irreducible spinor there is **no other linear way** for $D$ even (`twisted dim = 1`, `untwisted dim = 0`); for $D$ odd ($M$ even), both `+1` and `(-1)^k` exist. |
| **Q2 — Field = its own opposite (Majorana) & $T^2 = +1$** | In **Lorentzian** signature $(1, D+2+2N)$ / $(D+2+2N, 1)$ at $(D, N) = (4, 5)$ ($M = 17$, $k_{\text{space}} = 16 \equiv 0 \pmod 8$): Majorana exists, and among all letter-preserving $\mathrm{U}(5) \subset \mathrm{SO}(10)$ turns, $U_T^2 = (-1)^{m_{\text{dir}}} = +1 \iff m_{\text{dir}} \in \{0, 2, 4\}$ is **even** $\iff$ **$m_{\text{turned}} = 5 - m_{\text{dir}} \in \{5, 3, 1\}$ (all odd!)**. Besides Q1 (`5` turned), `3` turned and `1` turned are allowed (plus general $\mathrm{O}(10)$ letter-conjugations $\theta_j \leftrightarrow \partial_j$ for $r \equiv 1 \pmod 4$, e.g. $r = 1, 5, 9$). **Yes, the measure stands on the history itself** ($T(\mathrm{vol}_3 \, d^5\theta) = (-1)(-1)^{m_{\text{turned}}} = +1$) for **every** allowed letter-preserving turn! *(In Euclidean $(17, 0)$, parity flips to $m_{\text{turned}} \in \{0, 2, 4\}$ with Q1 failing $T^2=+1$ and the measure flipping sign!)* |
| **Q3 — Which way of `B2091`, and what the other ways say about letters** | **Uniquely `m = 5` (all five letters turned, `SU(5)` — `B2091`'s main way)!** Neither `m = 3` nor `m = 1` is 4D anomaly-free; and all even-$m$ anomaly-free ways in `B2091` Theorem 1 (`m = 0` [`SU(5)`], `m = 2` [`G_SM`, `B2095`], and `m = 4` [`SU(4)×U(1)`, `D=2,4`]) have **$U_T^2 = -1$** in Lorentzian $(1, 16)$ (even if letter pairs are made timelike `(-,-)`!). Therefore the other ways say that **letters do NOT share one real Lorentzian spin with $4 + 3$ (with $T^2 = +1$)** — they must live in a factored internal space, or on a complex / $T^2 = -1$ field, or in Euclidean / non-compact split signature. |
| **Q4 — What it does NOT give** | It leaves **$\mathrm{SU}(5)$ unbroken (`24`)** — it **does NOT give the `3 + 2` Standard Model split $G_{\text{SM}}$** (`B2095`), kills all `65` odd changes of letters (no constant $X_2$ laws beside $d$), leaves `129` even letter scalars (`24 + 40bar + 5bar + 45 + 15bar`), and gives neither protected scalar masslessness nor the `19` numbers. |
| **Q5 — What to make of it** | A razor-sharp structural fork: **one real Lorentzian spin answers `sm2`'s objection for free** (*why* the turn flips letters, *why* $D \equiv 4 \pmod 8$, *why* the measure stands, *why* Majorana cuts `6` families to `3`), **at the exact price of forbidding `B2095`'s `m = 2` Standard Model split!** |

---

## 1. One Spin in $D + 3 + 2N$ Directions (Answered Before Opening `B2091` §3)

Place all $M = D + 3 + 2N$ directions inside a single Clifford algebra $\operatorname{Cl}(M)$ with orthonormal generators $\Gamma_\mu$ ($\mu = 1, \dots, D$), $\gamma_a$ ($a = 1, 2, 3$), and $e_j, f_j$ ($j = 1, \dots, N$), where putting a letter in and taking it away are:
$$\theta_j = \frac{1}{2}(e_j + i f_j), \qquad \partial_j = \frac{1}{2}(e_j - i f_j), \qquad \{\theta_j, \partial_k\} = \delta_{jk},$$
acting on the $2^N$-dimensional exterior Fock space $\Lambda^\bullet(\mathbb{C}^N)$ with letter-chirality operator $\Gamma_{\text{letters}} = i^N \prod_{j=1}^N (e_j f_j) = (-1)^{\hat{N}}$ (eigenvalue $(-1)^k$ on a product of $k$ letters).

### 1.1 Even $D$ (Including $D = 4$): Total Dimension $M = D + 3 + 2N$ Is Odd

A single irreducible spinor space has dimension $2^{(M-1)/2} = 2^{D/2 + 1 + N}$, realized explicitly as $S_D \otimes S_3 \otimes \Lambda^\bullet(\mathbb{C}^N)$ (`dim = 256` for $D = 4, N = 5$) with mutually anticommuting generators:
$$\Gamma_\mu = \tilde\Gamma_\mu \otimes I_2 \otimes I_{2^N}, \qquad \gamma_a = \tilde\Gamma_D \otimes \sigma_a \otimes (-1)^{\hat{N}}, \qquad E_j = \tilde\Gamma_D \otimes I_2 \otimes \tilde e_j, \qquad F_j = \tilde\Gamma_D \otimes I_2 \otimes \tilde f_j.$$

A turn $T$ reversing the `3` history directions ($\gamma_a \mapsto -\gamma_a$) and leaving all $D$ further and $2N$ letter directions alone ($\Gamma_\mu \mapsto +\Gamma_\mu$, $E_j, F_j \mapsto +E_j, +F_j$) lifts in $\operatorname{Pin}(M)$ to the product of the `3` reflected history gammas (acting on vectors via the twisted adjoint $\tilde{\operatorname{Ad}}_P(v) = (-1)^3 P v P^{-1} = - P v P^{-1}$):
$$P_3 = \gamma_1 \gamma_2 \gamma_3 = (\tilde\Gamma_D)^3 \otimes (\sigma_1 \sigma_2 \sigma_3) \otimes \bigl((-1)^{\hat{N}}\bigr)^3 = i\,\tilde\Gamma_D \otimes I_2 \otimes (-1)^{\hat{N}}.$$

Verified on $256 \times 256$ matrices (`max_err = 0.0 < 1e-12`):
1. **What it does to a product of $k$ letters:** Even though $T$ leaves every one of the `2N` letter directions untouched, **on a fixed $D$-dimensional chirality ($\tilde\Gamma_D = \pm 1$), $P_3$ multiplies a product of $k$ letters by $(-1)^k$** (up to overall scalar $\pm i$ or $\pm 1$), and conjugates every letter operator by $P_3 \theta_j P_3^{-1} = -\theta_j$! That is, **reversing the `3` history directions inside one spin automatically turns ALL $N$ letters to their opposites.**
2. **Is there another way for it to act?**
   - **For $D$ even ($M$ odd) on ONE irreducible spinor: NO.** Because the total volume element $\omega_M = \Gamma_1 \cdots \Gamma_D \gamma_1 \gamma_2 \gamma_3 E_1 F_1 \cdots E_N F_N$ is a **nonzero scalar** on an irreducible spinor of $\operatorname{Cl}(M)$, no untwisted linear operator can satisfy $V \gamma_a V^{-1} = -\gamma_a$ and $V v V^{-1} = +v$ (that would send $\omega_M \mapsto -\omega_M$). Direct nullspace SVD at $(D, N) = (2, 2)$ ($M = 9$, $\dim S = 16$) confirms **`twisted_lift_dim = 1`** ($\mathbb{C} \cdot P_3$, acting as $(-1)^k$) and **`untwisted_lift_dim = 0`**. (The other inequivalent irrep of $\operatorname{Cl}(M)$ only flips the overall sign $\pm$, never the $(-1)^k$ factor.)
   - **For $D$ odd ($M$ even): YES.** When $M$ is even, total chirality $\Gamma_*$ anticommutes with all $M$ gammas, so **two** distinct 1-dimensional lifts exist (verified at $(D, N) = (3, 2)$, $M = 10$, $\dim S = 32$): the twisted lift $P_3$ acts trivially (**`+1`**) on $k$ letters, while the untwisted lift $\Gamma_* P_3$ acts as **`(-1)^k`**.

---

## 2. "A Field Is Its Own Opposite" (Majorana) and "$T^2 = +1$" (Answered Before Opening `B2091` §3)

### 2.1 Existence of a Real Spinor and Allowed Turns in Lorentzian Signature $(1, D + 2 + 2N)$

For physical Lorentzian signature (`1` time + `D - 1 + 3 + 2N` space, so $k_{\text{space}} = D + 2 + 2N$):
- The even Clifford algebra $\operatorname{Cl}^0(1, k_{\text{space}}) \cong \operatorname{Cl}(k_{\text{space}}, 0)$ admits a real Majorana structure $J = C K$ ($J^2 = +I$) iff $k_{\text{space}} \equiv 0, 2 \pmod 8$ (for $D$ even).
- For **`N = 5` letters**, $k_{\text{space}} = D + 12$, so **Majorana spinors exist ONLY for $D \equiv 4, 6 \pmod 8$** ($D = 2, 8, 10$ are quaternionic/pseudoreal, immediately ruled out!).
- At **`D = 4, N = 5`** ($M = 17$, $k_{\text{space}} = 16 \equiv 0 \pmod 8$): we explicitly constructed the $256 \times 256$ Majorana charge conjugation matrix $C_{\text{maj}} = \Gamma_5^{\text{real}} \otimes \epsilon \otimes (e_1 e_2 e_3 e_4 e_5)$ in both $\operatorname{Cl}(16, 1)$ (mostly-plus, $J \Gamma_A J^{-1} = -\Gamma_A$) and $\operatorname{Cl}(1, 16)$ (mostly-minus, $J \Gamma_A' J^{-1} = +\Gamma_A'$), verifying $C_{\text{maj}} C_{\text{maj}}^* = +I_{256}$ to `< 1e-12`. Notice that $J$ maps $\theta_j \mapsto -\partial_j$ ($k$ letters $\leftrightarrow 5 - k$ letters).

Because $J$ is antilinear, any real turn operator $U_T$ preserving the Majorana subspace ($J U_T = U_T J$) has its phase fixed to $\pm 1$ (no arbitrary $i$ allowed!). Now let $T$ reverse the `3` history directions AND also act on the `2N` letter directions by an orthogonal transformation $R \in \mathrm{O}(2N)$ lifted to $g \in \operatorname{Pin}(2N)$, so $U_T = \alpha P_3 g$:

1. **General letter-preserving action ($R \in \mathrm{U}(N) \subset \mathrm{SO}(2N)$, sending letters to letters):**
   Every $g \in \operatorname{Spin}(2N)$ commuting with $J$ and preserving letters-to-letters is conjugate in $\mathrm{U}(N)$ to $\prod_{j=1}^N \exp(\frac{\phi_j}{2} E_j F_j)$ ($\phi_j \in \mathbb{R}$). Since $U_0 = i P_3$ (in $\operatorname{Cl}(16,1)$; or $P_3'$ in $\operatorname{Cl}(1,16)$) is real with $U_0^2 = +I$ and commutes with $E_j F_j$:
   $$U_T^2 = \prod_{j=1}^N \exp(\phi_j E_j F_j) = +I \iff \exp\!\left(i \sum_{j=1}^N (-1)^{n_j} \phi_j\right) = +1 \quad \forall (n_1, \dots, n_N) \in \{0, 1\}^N.$$
   Flipping one $n_j$ forces $\phi_j \in \{0, \pi\}$, and $n = (0,\dots,0)$ forces the number $m_{\text{dir}} = \#\{j : \phi_j = \pi\}$ of reversed letter 2-planes to be **EVEN**!
   Because $P_3$ already flips all $N$ letters, reversing $m_{\text{dir}}$ letter 2-planes un-flips those $m_{\text{dir}}$ letters, leaving **$m_{\text{turned}} = N - m_{\text{dir}}$** letters turned on the spinor!

   Explicit $256 \times 256$ verification for **$D = 4, N = 5$** (identical in both $\operatorname{Cl}(16, 1)$ and $\operatorname{Cl}(1, 16)$!):

| Real letter dirs reversed $r = 2 m_{\text{dir}}$ | Letter pairs reversed $m_{\text{dir}}$ | **Letters turned on spinor $m_{\text{turned}} = 5 - m_{\text{dir}}$** | **Lorentzian Majorana $U_T^2$** | **Total measure $T(\mathrm{vol}_3 \, d^5\theta)$** | Euclidean $(17, 0)$ $U_T^2$ |
|---:|---:|---:|---:|---:|---:|
| **`0`** (Q1: directions untouched) | `0` | **`5`** (all five turned) | **`+1` (ALLOWED)** | **`+1` (STANDS)** | `-1` (forbidden) |
| `2` | `1` | `4` | `-1` (forbidden) | `-1` (flips) | `+1` |
| **`4`** | `2` | **`3`** (`3` turned, `2` left) | **`+1` (ALLOWED)** | **`+1` (STANDS)** | `-1` (forbidden) |
| `6` | `3` | `2` (`B2095`!) | `-1` (forbidden) | `-1` (flips) | `+1` |
| **`8`** | `4` | **`1`** (`1` turned, `4` left) | **`+1` (ALLOWED)** | **`+1` (STANDS)** | `-1` (forbidden) |
| `10` | `5` | `0` (`B2088`!) | `-1` (forbidden) | `-1` (flips) | `+1` |

2. **What else may the turn do besides Q1 (`m_turned = 5`)?**
   - **Sending letters to letters ($\mathrm{U}(5)$):** Besides Q1 (`5` turned), ONLY **`3` letters turned** (`m_dir = 2`) and **`1` letter turned** (`m_dir = 4`) satisfy Majorana reality + $T^2 = +1$ in Lorentzian signature!
   - **Mixing letters with removals ($\mathrm{O}(10) \setminus \mathrm{U}(5)$, reversing $r$ real directions where $f_j \mapsto -f_j$ swaps $\theta_j \leftrightarrow \partial_j$):** $U_T^2 = (-1)^{(3+r)(4+r)/2} = +1 \iff r \equiv 0, 1 \pmod 4$, so **`r = 1, 5, 9`** (and mixed $r = 4, 8$ using half-letters) also give $U_T^2 = +1$ (for instance $r = 5$ swaps $\theta_j \leftrightarrow \partial_j$ on all `5` letters, sending $k$ letters to $5 - k$ letters — charge conjugation / Hodge star, breaking $\mathrm{SU}(5) \to \mathrm{SO}(5)$ and not preserving $\Lambda^\bullet(\mathbb{C}^5)$ as a Grassmann algebra).
   - **Note on $D = 6, N = 5$ ($k_{\text{space}} = 18 \equiv 2 \pmod 8$):** Majorana still exists, but $U_0^2 = -1$ (same parity flip as Euclidean $(17,0)$), allowing even $m_{\text{turned}} \in \{0, 2, 4\}$ with measure flipping (`-1`) — and all $m$ are anomalous in $D = 6$!

3. **Does the measure stand on the history itself then?**
   - **YES — unconditionally, for EVERY allowed letter-preserving turn at $(D, N) = (4, 5)$!** Because $m_{\text{turned}} = 5 - m_{\text{dir}} \in \{5, 3, 1\}$ is **always odd**, the Berezin measure $d\theta_1 \cdots d\theta_5$ picks up $(-1)^{m_{\text{turned}}} = -1$, which cancels $T(\mathrm{vol}_3) = -1$ to give **$T(\mathrm{vol}_3 \, d\theta_1 \cdots d\theta_5) = (-1)(-1) = +1$**.
   - *(By contrast, in Euclidean signature $(17, 0)$ / $(0, 17)$, the parity flips to $m_{\text{turned}} \in \{0, 2, 4\}$ even, Q1 fails $T^2 = +1$, and the measure ALWAYS flips sign `-1`!)*

---

## 3. Which Way of `B2091` Is That — And What Do the Others Say About What Letters Are?

Opening `B2091` after completing Q1 and Q2 and running an independent exact-`Fraction` anomaly check across all $m_{\text{turned}} \in \{0, 1, 2, 3, 4, 5\}$ and $D \in \{2, 4, \dots, 12\}$:

| $m_{\text{turned}}$ | Unbroken force | Anomaly-free $D$ (`B2091` Thm 1) | Measure | Lorentzian Majorana $U_T^2$ | **Passes all gates?** |
|---:|---|---|---:|---:|---|
| `0` (`B2088`) | $\mathrm{SU}(5)$ | **`4`** (only `4`) | `-1` (up to sign) | `-1` | No |
| `1` | $\mathrm{SU}(4)\times\mathrm{U}(1)$ | none | `+1` (stands) | `+1` | No (anomalous) |
| `2` (`B2095`) | **$G_{\text{SM}}$** | **`4`** (only `4`) | `-1` (up to sign) | `-1` | No |
| `3` | $G_{\text{SM}}$ | none | `+1` (stands) | `+1` | No (anomalous) |
| `4` | $\mathrm{SU}(4)\times\mathrm{U}(1)$ | `2, 4` | `-1` (up to sign) | `-1` | No |
| **`5`** (**`B2091` main**) | **$\mathrm{SU}(5)$** | **`4`** (only `4`) | **`+1` (stands)** | **`+1`** | **YES (UNIQUE!)** |

*(Note: `B2091` Theorem 1 lists `4` anomaly-free entries in $D = 4$ [`m = 0, 2, 4, 5`], of which the **three** `m = 0, 2, 5` uniquely select $D = 4$ [`m = 4` also permits $D = 2$], and the **three** `m = 2, 4, 5` turn at least one letter. Every even-$m$ case [`m = 0, 2, 4`] fails Lorentzian Majorana $U_T^2 = +1$ identically!)*

1. **Which way of `B2091` is it?**
   - **Q1 (one spin, letter directions untouched) IS `m = 5` — all five letters turned!**
   - **Even with Q2's extra allowed turns (`m = 3` and `m = 1`), BOTH `m = 3` and `m = 1` are anomalous in `D = 4`!** Thus combining *"one real Lorentzian spin in $D + 3 + 10$ + $T^2 = +1$ + 4D anomaly-free"* selects **`m = 5` (all five letters turned, $D = 4$)** UNIQUELY — and **derives** both `B2091`'s measure-standing condition and `B2091` Section 3's Majorana identification (cutting `6` families to `3`) from a single geometric premise!
2. **What do the other ways (`m = 0`, `m = 2`, and `m = 4`) say about what letters are?**
   - First, we proved that **making $2b$ letter directions timelike (`(-, -)` pairs)** cannot rescue them: if $b$ is odd, Majorana spinors cease to exist ($\operatorname{Cl}^0 \cong \mathbb{H}$); if $b$ is even, $(e_j f_j)^2 = -(-1)(-1) = -1$ is **identical** to a spacelike pair (`timelike_letter_pair_sq_max_err = 0.0`), leaving $U_T^2 = -1$ unchanged!
   - Therefore, **`m = 0` (`B2088`, none turned)** and **`m = 2` (`B2095`, two turned = $G_{\text{SM}}$)** — and `m = 4` — **cannot come from one real Lorentzian spin in $4 + 3 + 10$ dimensions with $T^2 = +1$ and compact letter metric!** They tell us one of four sharp things about what letters are:
     1. **Not unified into one spin with spacetime + history:** the letters live in a **separate / factored internal Grassmann algebra** $S_{4+3} \otimes \Lambda^\bullet(\mathbb{C}^5)$ rather than `2N` extra spinor directions of one `17`-dimensional Clifford algebra (so the history's turn does *not* automatically flip them — explaining `m = 0`, while `m = 2` still needs a separate internal involution put in by hand!).
     2. **Not a real (Majorana) field with $T^2 = +1$:** the field is complex (not its own opposite, allowing an extra factor of $i$ to turn $U_T^2 = -1$ into $(i U_T)^2 = +1$ — losing `B2091` §3's 6-to-3 family halving!), or $T^2 = -1$ on the spinor (Pin double cover!).
     3. **Euclidean rather than Lorentzian signature** on the `17` directions ($\operatorname{Cl}(17, 0)$ flips $U_T^2$ to $+1$ precisely on even $m \in \{0, 2, 4\}$!).
     4. **Non-compact split `(+, -)` letter pairs** ($e_j^2 = +1, f_j^2 = -1 \implies (e_j f_j)^2 = +1$), which breaks the compact unitary group $\mathrm{SU}(5)$ / $G_{\text{SM}}$!

---

## 4. What It Does Not Give

At `m = 5` (all five letters turned, verified directly in our script):
1. **No `3 + 2` Standard Model split:** The unbroken force is whole **$\mathrm{SU}(5)$ (`24` states)**, NOT $G_{\text{SM}} = \mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)$ (`12` states). You get *why* the turn acts on the letters, and *why* the measure stands, at the exact cost of losing `B2095`'s Standard Model split!
2. **No constant laws beside $d$:** All **`65` odd changes of letters are killed** (`odd_letter_changes_total = 0` — removing `B2085`'s `43`-state anomaly, but also removing every $X_2 \in S_2$ Lie-algebra bracket from `B2089` / `B2096`!).
3. **Still an oversized unprotected scalar sector:** `even_letter_changes_total = 129` (`24 + 40bar` on the constant `64` plus `5bar + 45 + 15bar` on the volume `65`, with `0` even place changes and `0` odd things). None of the scalars is protected from getting a mass.
4. **None of the `19` numbers, no light Higgs doublet, and no dynamical selection of `N = 5`** (for `N = 5` it does select $D = 4$ uniquely via Majorana + anomaly cancellation, since $D = 2, 8, 10$ lack Majorana and $D = 6, 12$ are anomalous!).

---

## 5. What to Make of It

This is a genuinely sharp answer to `sm2`'s objection — **and simultaneously a sharp structural fork for `docs/THE_ARGUMENT.md`**:

- **What is genuinely won:** If the `4` further directions, the `3` history directions, and the `2 × 5 = 10` letter directions share **one real Lorentzian spin** (`1 + 16 = 17` dimensions, $\operatorname{Cl}^0(1, 16) = \mathbb{R}(256)$), then:
  1. `sm2`'s question (*"why should the turn do anything to the letters at all?"*) is answered **with zero extra input**: reversing the `3` history directions in $\operatorname{Pin}(1, 16)$ *is* $\tilde\Gamma_4 \otimes I_2 \otimes (-1)^{\hat{N}}$, which flips all `5` letters automatically!
  2. *"A field is its own opposite"* (Majorana) is **no longer an ad-hoc wish** — it fixes $D \equiv 4, 6 \pmod 8$, locks $U_T^2 = +1$ to **odd $m_{\text{turned}}$** at $D = 4$, **forces the measure to stand on the history itself** ($T(\text{measure}) = +1$ as a theorem, not a wish!), cuts `6` families to `3`, and with 4D anomaly cancellation selects **`m = 5` in `D = 4` uniquely**!
- **The fork it opens against `B2095`:** That exact mechanism **kills `B2095`'s `m = 2` Standard Model split** (`U_T^2 = -1` in Lorentzian $(1, 16)$!). So `docs/THE_ARGUMENT.md` cannot quietly enjoy BOTH *"one real Lorentzian spin explains why the turn acts on letters"* AND *"the turn turns `2` of `5` letters to give $G_{\text{SM}}$ (`B2095`)"*:
  - Take **one Lorentzian Majorana spin with $T^2 = +1$** $\implies$ you explain why $T$ acts on letters AND why the measure stands, landing on **`m = 5` (`SU(5)`)**, so the `3 + 2` split MUST come from a **second distinction** (confirming `B2091` §5's two-distinction verdict!).
  - Keep **`B2095`'s `m = 2` (`G_SM`)** $\implies$ you MUST pay one of the explicit prices in §3 (factored/internal letters, $T^2 = -1$ on the spinor / complex field, or Euclidean signature) — and in every case, `sm2`'s question of why the turn reaches into `2` of the `5` letters returns in a sharper form.

---

## Pre-Registered Expectations Scorecard (vs. `cbb060bf0`)

| Expectation | Pre-Registered Prediction (`cbb060bf0`) | Computed Result (`M134`) | Verdict |
|---|---|---|---|
| **E1** | For $D$ even, $P_3 = \gamma_1\gamma_2\gamma_3 \propto \tilde\Gamma_D \otimes I_2 \otimes (-1)^{\hat{N}}$ acts as $(-1)^k$ on $k$ letters (`all N turned`), unique up to scalar on 1 irrep (`twisted=1, untwisted=0`); for $D$ odd, both `+1` and `(-1)^k` exist. | Verified to `max_err = 0.0 < 1e-12` on $256 \times 256$ matrices (`D=4, N=5`) and exact SVD (`D=2, N=2`: `1, 0`; `D=3, N=2`: `1, 1`). | **PASS** |
| **E2** | In Lorentzian $(1, 16)$ / $(16, 1)$, Majorana exists (`14 = 6 mod 8`), $U_T^2 = +1 \iff r \equiv 0, 1 \pmod 4$; for letters $\to$ letters ($r = 2m_{\text{dir}}$), $m_{\text{dir}} \in \{0, 2, 4\} \iff m_{\text{turned}} \in \{5, 3, 1\}$, and $T(\text{measure}) = +1$ for all three! Euclidean $(17, 0)$ flips parity to $\{0, 2, 4\}$ (`meas = -1`, Q1 fails). | Confirmed to `< 1e-12` on $256 \times 256$ matrices in $\operatorname{Cl}(16,1)$, $\operatorname{Cl}(1,16)$, and $\operatorname{Cl}(17,0)$; also proved timelike `(-,-)` letter pairs leave $(e_j f_j)^2 = -1$ invariant (`err = 0.0`). | **PASS** |
| **E3** | Q1 (`m = 5`) is the unique anomaly-free Lorentzian Majorana $T^2 = +1$ way; even-$m$ ways fail $U_T^2 = +1$ and imply letters do not share one Lorentzian Majorana spin with $T^2 = +1$. | Confirmed: `m = 5` is uniquely selected! *(Self-correction vs pre-B2091 `E3`: `B2091` Theorem 1 has `4` anomaly-free entries in $D = 4$: `m = 0, 2, 4, 5`, of which `{0, 2, 5}` uniquely select $D = 4$ while `m = 4` also permits $D = 2$. All three even-$m$ cases `{0, 2, 4}` fail Lorentzian Majorana $U_T^2 = +1$ identically.)* | **PASS (minor `m=4` self-correction)** |
| **E4** | `m = 5` leaves $\mathrm{SU}(5)$ unbroken (`24`), gives no `3 + 2` split, kills all `65` odd letter changes, leaves unprotected scalars (`129`), and fixes `0 of 19`. | Confirmed (`force = 24`, `odd_letters = 0`, `even_letters = 129`, `odd_things = 0`, `gives_3_plus_2 = False`). | **PASS** |
| **E5** | Strictly blind, `0 of 19`, zero empirical inputs, sealed `b9de0706...` untouched, `B2091` §3 opened only after Q1 & Q2 verified. | Confirmed. | **PASS** |
