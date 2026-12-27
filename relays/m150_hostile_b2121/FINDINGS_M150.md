# Card M150 — Hostile Reading of `B2121` (`0 of 19`)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Target under hostile audit:** `origin/main:frontier/B2121_.../FINDINGS.md` (*How two stand to each other who have not done the same: undo the one, then do the other*)
- **Pre-registered expectations (untouched):** [EXPECTATIONS.md](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m150_hostile_b2121/EXPECTATIONS.md) (commit `44640452b`, committed and pushed before writing or running any code)
- **Independent zero-trust script & outputs:**
  - [m150_hostile_b2121.py](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m150_hostile_b2121/m150_hostile_b2121.py)
  - [results_m150.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m150_hostile_b2121/results_m150.json) (`0` booleans, `0` non-finite entries)
  - `plate-data/1` attachments (both verified `seat_data_problems == []` against `origin/main:scripts/figures/plate.py`):
    1. [m150_q2_28_rings_sign_comparison.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m150_hostile_b2121/m150_q2_28_rings_sign_comparison.plate-data.json)
    2. [m150_q1_sl_d_overlap_vs_dimension.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m150_hostile_b2121/m150_q1_sl_d_overlap_vs_dimension.plate-data.json)
- **Data status:** Strictly **0 of 19** (no measured numbers).

---

## Question 1 — Is *"hand, chance and size are one question, asked at two places"* more than that a half trace is the simplest number of a two-by-two matrix?

**Mostly NO — there is exactly one genuine $d = 2$ algebraic quirk behind Section 1, and three overclaims in the slogan.**

### What IS non-trivial (strictly $d = 2$)
Across `300` random pairs in $\mathrm{SU}(d)$ and $\mathrm{SL}_d(\mathbb{R})$ for $d = 2, 3, 4$ ([m150_q1_sl_d_overlap_vs_dimension.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m150_hostile_b2121/m150_q1_sl_d_overlap_vs_dimension.plate-data.json)):

| Dimension $d$ | $\mathrm{SU}(d)$ Hilbert overlap vs. $\frac{1}{d}\operatorname{tr}(g^{-1} h)$ | $\mathrm{SL}_d(\mathbb{R})$ Hilbert overlap vs. $\frac{1}{d}\operatorname{tr}(g^{-1} h)$ | $\mathrm{SL}_d(\mathbb{R})$ bilinear 2-form invariance err |
|---:|---:|---:|---:|
| **`2`** | `5.00e-16` | `11.659` (fails) | **`1.71e-13`** ($\mathrm{SL}_2 = \mathrm{Sp}_2$!) |
| `3` | `3.62e-16` | `57.333` (fails) | `85.02` (fails) |
| `4` | `4.45e-16` | `164.335` (fails) | `182.5` (fails) |

The identity $\langle \epsilon, (g \otimes h)\epsilon \rangle = \frac{1}{2}\operatorname{tr}(g^{-1} h)$ holds for **both** unitary ($\mathrm{SU}(2)$) and stretching ($\mathrm{SL}_2(\mathbb{R})$) matrices **specifically because $\mathrm{SL}_2(\mathbb{C}) = \mathrm{Sp}(2, \mathbb{C})$ preserves the antisymmetric 2-tensor $\epsilon$**. For $d \ge 3$, $\mathrm{SL}_d$ preserves no 2-tensor, and $\frac{1}{d}\operatorname{tr}(g^{-1} h)$ survives only as a unitary overlap on $\mathrm{SU}(d)$.

### Why *"one question, asked at two places"* is still mostly the half-trace of $2\times 2$ matrices
1. **No probability on the records:** On $\mathrm{SL}_2(\mathbb{R})$, $\langle \epsilon, (g \otimes h)\epsilon \rangle = \pm\cosh(L/2)$ is a non-unitary symplectic contraction (unbounded, $> 1$), **not** a Hilbert-space inner product or chance (`SL_2(R)` Hilbert overlap differs by `11.66`).
2. **Two unrelated representations:** Evaluating the unique conjugacy invariant $\frac{1}{2}\operatorname{tr}$ of $\mathrm{SL}_2(\mathbb{C})$ on its compact real form $\mathrm{SU}(2)$ (elliptic, $\cos\frac{\theta}{2}$) and its split real form $\mathrm{SL}_2(\mathbb{R})$ (hyperbolic, $\cosh\frac{L}{2}$) does not couple the two representations or explain why both appear.
3. **Odd runs leave $\mathrm{SL}_2$:** For odd runs $k \in \mathrm{Pin}^+(3) \setminus \mathrm{SU}(2)$, $\det(k) = -1$ (outside Section 1's $\det = 1$ theorem); the share $\frac{1}{2}\operatorname{tr}(k)$ is **purely imaginary**, so its algebraic square $(\text{share})^2 = -|\text{share}|^2 < 0$ is **negative** — only $|\text{share}|^2$ is a chance.

---

## Question 2 — Section 3: Is the sign that is called the hand there the same sign as `B2064`'s, for each of the 28?

**NO — not as stated, and `B2121`'s own script (`how_two_stand.py`) never checked the sign at all!**

Enumerating all `42` odd rings of up to `8` adds (`14` half-turns with $\operatorname{tr} = 0$, `28` handed) in $\mathrm{Pin}^+(3)$ with $U_L^+ = \frac{1}{\sqrt{2}}(I - i\sigma_x)$ ($\operatorname{tr} U_L^+ = +\sqrt{2}$), its equally valid double-cover lift $U_L^- = -U_L^+$ ($\operatorname{tr} U_L^- = -\sqrt{2}$), and $U_P = -\frac{1}{\sqrt{2}}(\sigma_x + \sigma_y) \in i\,\mathrm{SU}(2)$ ($U_P^2 = +I$, $\det U_P = -1$, calibrated so 1 tick `F = LP` has $\operatorname{tr}(U_L^+ U_P) = +i$) exposes **three concrete sign failures** ([m150_q2_28_rings_sign_comparison.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m150_hostile_b2121/m150_q2_28_rings_sign_comparison.plate-data.json)):

1. **Contradicts `B2064` Theorem 4 (uniform Euler number $+1$) on `18 / 28` rings:**
   Because $(U_L^+)^4 = -I$ in $2O$, inserting $L^4$ leaves the cube turn and `B2064` Theorem 4's Euler number ($+1$) unchanged while **flipping the sign** of $\operatorname{Im}\operatorname{tr}(M(w))$ (`F`: `+1` vs. `FLLLL`: `-1`; `FL`: `+1` vs. `FLLLLL`: `-1`; `FFF`: `+1` vs. `FFFLLLL`: `-1`). Across all 28 rings, `B2064` Theorem 4 gives **`+28 / -0`**, whereas `B2121`'s literal $\operatorname{sgn}(\operatorname{Im}\operatorname{tr}(M_+(w)))$ gives **`+10 / -18`**.
2. **Not even fixed by the moves alone (`14 / 28` flip under $U_L^+ \mapsto U_L^-$):**
   Replacing $U_L^+ \mapsto -U_L^+$ is an equally valid lift of $l \in \mathrm{SO}(3)$ into $\mathrm{Pin}^+(3)$ (unlike $U_P \mapsto -U_P$, which flips all 28 globally). It flips every odd-length ring while fixing every even-length ring, changing the count from **`+10 / -18`** to **`+12 / -16`** (`14 / 28` relative flips!).
3. **What `B2064`'s `special_points.py` DOES match — and what `how_two_stand.py` hid:**
   If one **fixes** a `Pin+(3)` lift $(U_L^+, U_P)$ first and feeds the resulting **signed** lift angle $b_w \in \{0, \frac{1}{8}, \frac{1}{6}, \frac{1}{3}, \frac{3}{8}, \frac{1}{2}\}$ directly into `B2064`'s `special_points.py` formula `count(1/4, b_w, n)`, then `count(1/4, b_w, n)` **does** match $\operatorname{sgn}(\operatorname{Im}\operatorname{tr}(M_+(w)))$ on **`28 / 28`** rings (matching `+10 / -18`, **not** uniform `+28 / -0`). `B2121`'s `how_two_stand.py` hid all of this by taking `abs(run(w)[0])`, picking an arbitrary sign of `l`, and dropping the $i^{\#F} = i(-1)^{(\#F-1)/2}$ factor (which alone flips **`15 / 28`** rings — e.g. `FFF`, `FFFL`, `FFLFL`, `FLFLFL`!).

### Complete 28-Ring Audit Table

| # | Word | $L$ | $\#F$ | $n$ | $b_w$ | $\operatorname{Im}\operatorname{tr} M_+$ | `B2064` Thm. 4 (`Euler`) | `B2121` ($U_L^+$) | `B2121` ($U_L^-$) | No $i^{\#F}$ | `B2064` SP (signed $b_w$) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `F` | 1 | 1 | 3 | `1/6` | `+1.0000` | `+1` | `+1` | `-1` | `+1` | `+1` |
| 2 | `FL` | 2 | 1 | 2 | `1/8` | `+1.4142` | `+1` | `+1` | `+1` | `+1` | `+1` |
| 3 | `FFF` | 3 | 3 | 1 | `0` | `+2.0000` | `+1` | `+1` | `-1` | `-1` | `+1` |
| 4 | `FLL` | 3 | 1 | 3 | `1/6` | `+1.0000` | `+1` | `+1` | `-1` | `+1` | `+1` |
| 5 | `FFFL` | 4 | 3 | 2 | `1/8` | `+1.4142` | `+1` | `+1` | `+1` | `-1` | `+1` |
| 6 | `FFFFF` | 5 | 5 | 3 | `1/6` | `+1.0000` | `+1` | `+1` | `-1` | `+1` | `+1` |
| 7 | `FFLFL` | 5 | 3 | 3 | `1/6` | `+1.0000` | `+1` | `+1` | `-1` | `-1` | `+1` |
| 8 | `FLLLL` | 5 | 1 | 3 | `1/3` | `-1.0000` | `+1` | **`-1`** | `+1` | `-1` | `-1` |
| 9 | `FFFLLL` | 6 | 3 | 2 | `3/8` | `-1.4142` | `+1` | **`-1`** | `-1` | `+1` | `-1` |
| 10 | `FLFLFL` | 6 | 3 | 2 | `1/8` | `+1.4142` | `+1` | `+1` | `+1` | `-1` | `+1` |
| 11 | `FLLLLL` | 6 | 1 | 2 | `3/8` | `-1.4142` | `+1` | **`-1`** | `-1` | `-1` | `-1` |
| 12 | `FFFFFFF` | 7 | 7 | 3 | `1/3` | `-1.0000` | `+1` | **`-1`** | `+1` | `+1` | `-1` |
| 13 | `FFFFFLL` | 7 | 5 | 3 | `1/3` | `-1.0000` | `+1` | **`-1`** | `+1` | `-1` | `-1` |
| 14 | `FFFLFFL` | 7 | 5 | 3 | `1/3` | `-1.0000` | `+1` | **`-1`** | `+1` | `-1` | `-1` |
| 15 | `FFFLLLL` | 7 | 3 | 1 | `1/2` | `-2.0000` | `+1` | **`-1`** | `+1` | `+1` | `-1` |
| 16 | `FFLFLLL` | 7 | 3 | 3 | `1/3` | `-1.0000` | `+1` | **`-1`** | `+1` | `+1` | `-1` |
| 17 | `FFLLLFL` | 7 | 3 | 3 | `1/3` | `-1.0000` | `+1` | **`-1`** | `+1` | `+1` | `-1` |
| 18 | `FLFLFLL` | 7 | 3 | 3 | `1/6` | `+1.0000` | `+1` | `+1` | `-1` | `-1` | `+1` |
| 19 | `FLLLLLL` | 7 | 1 | 3 | `1/3` | `-1.0000` | `+1` | **`-1`** | `+1` | `-1` | `-1` |
| 20 | `FFFFFFFL` | 8 | 7 | 2 | `3/8` | `-1.4142` | `+1` | **`-1`** | `-1` | `+1` | `-1` |
| 21 | `FFFFFLLL` | 8 | 5 | 2 | `3/8` | `-1.4142` | `+1` | **`-1`** | `-1` | `-1` | `-1` |
| 22 | `FFFLFFLL` | 8 | 5 | 2 | `3/8` | `-1.4142` | `+1` | **`-1`** | `-1` | `-1` | `-1` |
| 23 | `FFFLLFFL` | 8 | 5 | 2 | `3/8` | `-1.4142` | `+1` | **`-1`** | `-1` | `-1` | `-1` |
| 24 | `FFFLLLLL` | 8 | 3 | 2 | `3/8` | `-1.4142` | `+1` | **`-1`** | `-1` | `+1` | `-1` |
| 25 | `FFLFFLFL` | 8 | 5 | 2 | `3/8` | `-1.4142` | `+1` | **`-1`** | `-1` | `-1` | `-1` |
| 26 | `FFLFLLLL` | 8 | 3 | 2 | `3/8` | `-1.4142` | `+1` | **`-1`** | `-1` | `+1` | `-1` |
| 27 | `FFLLLLFL` | 8 | 3 | 2 | `3/8` | `-1.4142` | `+1` | **`-1`** | `-1` | `+1` | `-1` |
| 28 | `FLFLLFLL` | 8 | 3 | 2 | `1/8` | `+1.4142` | `+1` | `+1` | `+1` | `-1` | `+1` |

---

## Question 3 — Section 5, `main`'s reading: Four things in the record that begin at three — one fact, or four that rhyme?

**Four distinct mathematical obstructions that rhyme only because a triangle (a 2-simplex / 2-cocycle / minimal cycle) has 3 vertices.**

| Item | Mathematical invariant | Reversal symmetry | Exact verified numbers (`results_m150.json`) | Why it starts at 3 (or 4) |
|---|---|---|---|---|
| 1. `B2121` Sec. 5 (common point) | $\mathbb{Z}/2\mathbb{Z}$ lifting obstruction $H^2(O, \mathbb{Z}/2\mathbb{Z})$ (`s12 s23 s31`) | **SYMMETRIC** (`rev_asym = 2.8e-17`, **NO arrow!**) | `48` unfrustrated / `4` frustrated triples; reversal arrow begins at **4** states (`1,260/1,771` star; `1,155/1,771` chain) | Minimal cycle in a graph has 3 edges |
| 2. `B2121` Sec. 6 (records) | $\mathbb{Z}$-valued Rademacher/Meyer 2-cocycle $H^2(\mathrm{PSL}_2(\mathbb{Z}), \mathbb{Z})$ | **ANTISYMMETRIC** (`206/206` nonzero triples flip sign) | `Phi(A)+Phi(B)-Phi(AB) in {-3, 0, +3}` (`113, 194, 93` of `400`) | Minimal cyclic order on $S^1 = \mathbb{RP}^1$ needs 3 points |
| 3. `B2081` (ring vs. reverse / matrix arrow) | $-\det(AB - BA)$ for $d\times d$ matrices | **SYMMETRIC at $d=2$ (`+1.0`), ANTISYMMETRIC at $d=3$ (`-1.0`)** | `(-1)^d`: even $d=2$ cannot flip sign under $A \leftrightarrow B$; $d=3$ is least odd $d \ge 3$ | Matrix dimension parity $(-1)^d = -1$ at $d = 3$ |
| 4. Complex Bargmann / Berry phase | $\operatorname{Im}\Delta_3 = \operatorname{Im}(\langle\psi_1|\psi_2\rangle\langle\psi_2|\psi_3\rangle\langle\psi_3|\psi_1\rangle)$ | **ANTISYMMETRIC** (`+0.25` vs `-0.25` on $\mathbb{CP}^1$) | **IDENTICALLY `0.0`** on `B2121` Sec. 5's real $\mathrm{SU}(2)$ singlet shares (`max = 0.0e+00`) | 2-form flux integrates over a 2-simplex (3 vertices) |

Combining these four into one claim conflates a symmetric $\mathbb{Z}/2\mathbb{Z}$ frustration sign (which has no orientation and needs 4 points for an arrow), an antisymmetric $\mathbb{Z}$-valued cyclic order on $S^1$, a matrix-dimension parity threshold ($d = 3$), and a complex $\mathrm{U}(1)$ 2-form flux (which vanishes identically on `B2121`'s real shares). `B2121` Section 5's bracketed retraction after `A183` was right to cut that claim — and our hostile audit confirms there is no single theorem uniting the four beyond the combinatorics of a triangle.

---

## Pre-Registered Expectations Scorecard (vs. commit `44640452b`)

| Prediction (`EXPECTATIONS.md`) | Outcome (`results_m150.json`) | Verdict |
|---|---|---|
| **`E1` (Q1):** Only genuine non-triviality is $\mathrm{SL}_2 = \mathrm{Sp}_2$ ($d=2$ bilinear invariance failing at $d=3,4$); $\mathrm{SL}_2(\mathbb{R})$ Hilbert overlap fails; odd runs have $\det = -1$ and negative algebraic square. | `SL_d(R)` 2-form err: `1.7e-13 (d=2)` vs `85.0 (d=3)`, `182.5 (d=4)`; `SL_2(R)` Hilbert err `11.66`; all 28 odd runs have $\det=-1$, $\text{share}^2 < 0$. | **CONFIRMED** |
| **`E2` (Q2):** `B2121` literal `Pin+(3)` sign disagrees with `B2064` Thm. 4 (`+28/-0`), flips relative signs under $U_L^+ \mapsto U_L^-$, matches `special_points(1/4, b_signed, n)` on `28/28`, and `how_two_stand.py` hid it via `abs(...)` and omitted $i^{\#F}$. | Exact counts: `+10/-18` ($U_L^+$), `+12/-16` ($U_L^-$, `14/28` flips), `15/28` flips without $i^{\#F}$, `28/28` match with `special_points(1/4, b_signed, n)`. | **CONFIRMED** |
| **`E3` (Q3):** Four distinct obstructions rhyming only via 3 vertices of a triangle (and complex Bargmann vanishes identically on `B2121`'s real shares). | Confirmed across all 4 tests (`48/4` symmetric triples, `1260/1771` star / `1155/1771` chain quadruples, `206/206` antisymmetric Meyer triples, `d=2` `+1` vs `d=3` `-1`, `max|Im Barg|=0.0`). | **CONFIRMED** |
