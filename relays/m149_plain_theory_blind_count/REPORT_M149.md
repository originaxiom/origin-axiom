# REPORT_M149 — Blind Strict Count of the Plain Theory Beside Frame E (`P-923`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M149` (strictly blind; `main` seal `200b0984...` and `sm3` unread; `origin/main` not fetched past `21363dc9a`).
- **Pre-registration:** [`EXPECT_M149.md`](./EXPECT_M149.md) committed first at `7c40cbc4b` (SHA-256 `fb02d1b0286a1b2e393d6724e3a497c2b90b05801ef071f354dbac0794857a23`).
- **Standalone verification:** [`m149_audit.py`](./m149_audit.py) / [`m149_audit_run.txt`](./m149_audit_run.txt) (exit code `0`, exact weight/Cartan/symbolic checks to `< 1e-12`).
- **Baseline Frame E board (`M144`, row `2263`):** **`16` choices** (`E01`–`E10`, `E12`–`E17`) and **`1` whole number** (`three`, with `E14`).
- **Data discipline:** Strictly **`0 of 19`** (zero empirical data).

---

## Executive Verdict (Saying What Is Unwelcome)

By the **exact same rules** used to count Frame E (`16` choices + `1` whole number `three`):

| Road to Frame E's exact end (SM group, right charges, one hand, $D = 4$, `3` copies, no masses) | Choices | Whole numbers | Extra rationals | Delta vs. Frame E (`16 + 1`) |
|---|---|---|---|---|
| **Plain $SU(N)$ + `B2075` (no history)** | **`10`** *(or `11` splitting $SU(N)$/gauged)* | **`1`** (`three`) | `0` | **`-6` choices** *(or `-5`)*, same `1` whole number |
| **Plain $\mathrm{Spin}(2N)$ + `B2075` (no history)** | **`10`** *(or `11`)* | **`1`** (`three`) | `0` | **`-6` choices** *(or `-5`)*, same `1` whole number |
| **Plain $SU(5)$ (textbook, no `B2075`)** | **`8`** *(or `9`)* | **`3`** (`5, 4, 3`) | `0` | `-8` choices, `+2` whole numbers |
| **Raw SM + anomaly rule + `E17` (15 Weyl)** | **`12`–`13`** | **`3`** (`3, 2, 3`) | `0` | `-3` to `-4` choices, `+2` whole numbers *(16 Weyl w/ $\nu^c$: `14`–`15` + `3`)* |
| **Raw SM (textbook table, no anomaly derivations)** | **`10`–`11`** | **`4`** (`4, 3, 2, 3`) | **`4`** *(5 w/ $\nu^c$)* | `-5` to `-6` choices, `+3` whole numbers, `+4` rationals |
| **Frame E (current board, `M144`)** | **`16`** | **`1`** (`three`) | `0` | baseline |

**The unwelcome bottom line:**
1. **Plain 4D $SU(N)$ (and plain $\mathrm{Spin}(2N)$) reaches Frame E's exact end in `10` choices and `1` whole number (`three`)** — **`6` choices shorter than Frame E** (or `5` shorter if splitting "$SU(N)$ family" from "gauged"), with **no** singular codim-2 braid strands and **no** doubled decoupled matter.
2. **The history apparatus (`E01`–`E04`, `E08`, `E16` — `6` choices) currently pays for ZERO lines of the plain theory.** Every single genuine reduction on Frame E's board (`B2075`'s elimination of `four` and `five`, and $SU(5)$ charge unification) is **100% history-independent** — in fact, `B2075`'s theorem selects $N = 5, D = 4$ uniquely across **all** positive integers $N \ge 1$ directly (`m149_audit.py`), needing no history's "own level" at all.

---

## 1. Plain $SU(N)$ (and $\mathrm{Spin}(2N)$) Line by Line by Frame E's Rules

### 1a. Crucial history-free fact (`[M149-1]` & `[M149-2]` verified in `m149_audit.py`)
We verified directly from the $2^{N-1}$ explicit weights of $\Lambda^{\text{even}}(\mathbb{C}^N)$ for **every** integer $N = 1, \dots, 11$ (not restricted to history levels $\{1, 5, 13, 17, \dots\}$!) across even dimensions $D = 2, 4, \dots, 16$ (no extra fields, no Green–Schwarz form fields):
- Every $D = 4k + 2$ fails pure gravitational anomaly ($\dim = 2^{N-1} \neq 0$).
- $N = 1$ and every **even** $N$ ($2, 4, 6, 8, 10, \dots$): $\Lambda^{\text{even}}(\mathbb{C}^N)$ is trivial or self-conjugate $\implies$ $\operatorname{ch}_{2k+1} \equiv 0$ for all $k \ge 1$ $\implies$ **infinitely many** passing dimensions ($D = 4, 8, 12, \dots$).
- $N = 3$: $\operatorname{ch}_3(\Lambda^{\text{even}}) \neq 0$ (4D $SU(3)^3$ anomaly) $\implies$ **`0`** passing dimensions.
- **$N = 5$: $\operatorname{ch}_3 = 0$ (`< 1e-14`), $\operatorname{ch}_5 \neq 0$ $\implies$ EXACTLY `1` passing dimension ($D = 4$)!**
- Odd $N \ge 7$: passes in $D \in \{4, 8, \dots, 2(N-3)\}$ $\implies$ **$(N - 3)/2 \ge 2$** passing dimensions.

**Therefore, `B2075`'s selection criterion (*"the rank leaves exactly one number of dimensions"*) selects $N = 5$ and $D = 4$ UNIQUELY over all positive integers $N \ge 1$ with ZERO history.** The exact same theorem holds for $\mathrm{Spin}(2N)$ with chiral spinor $S_+(2N)$ (`[M149-2]`: `Spin(2)` and `Spin(6)` have `0` passing $D$; even $N$ have $\infty$; **`Spin(10)` uniquely has `1`, $D = 4$**).

### 1b. Line-by-line count of Plain $SU(N)$ (cheapest plain road, matching Frame E's exact granularity)

| id | Plain $SU(N)$ line | Cost | Frame E twin |
|---|---|---|---|
| `P01` | Spacetime with lengths and a time, in which matter has a spin | `1` choice | `E06` |
| `P02` | One hand (chiral Weyl fermion) | `1` choice | `E05` |
| `P03` | A gauged special unitary group $SU(N)$ *(note: Frame E bundles $SU$ + gauged into `E09`; splitting "$SU(N)$ family" from "gauged" makes this `2`)* | `1` choice *(or `2`)* | `E09` *(+ `E08`? see §2)* |
| `P04` | Matter is the exterior algebra of the fundamental ($\Lambda^* \mathbb{C}^N$) | `1` choice | `E10` |
| `P05` | One copy: the even half of the exterior algebra, and not both | `1` choice | `E07` |
| `P06` | Nothing else is there: no further field of matter or forms | `1` choice | `E17` |
| `P07` | The rank $N$ is one for which what stands leaves exactly one number of dimensions (forces $N = 5$ and $D = 4$ by `B2075`, `[M149-1]`) | `1` choice | `E15` |
| `P08` | $SU(5)$ is split by a non-trivial $\mathbb{Z}_2$ involution (or adjoint scalar breaking) | `1` choice | `E12` |
| `P09` | The `3 + 2` class rather than `1 + 4` *(proved in `[M149-2]`: ONLY two non-trivial $\det=+1$ involutions exist in $SU(5)$, `3+2` and `1+4`; pure binary choice, `0` whole numbers)* | `1` choice | `E13` |
| `P10` + `three` | There are three copies | `1` choice + `1` whole number (`three`) | `E14` + `three` |
| **TOTAL** | **Plain $SU(N)$ (with `B2075`, no history)** | **`10` choices + `1` whole number (`three`)** *(or **`11 + 1`** if `P03` is split)* | |

*(Cross-check — **Plain $\mathrm{Spin}(2N)$**: replacing `P03` with gauged $\mathrm{Spin}(2N)$ [`1`] and replacing `P04 + P05` [`2`] with "one chiral spinor $S_+(2N)$" [`1`] saves `1` choice, while breaking $\mathrm{Spin}(10) \to SU(5) \to G_{\text{SM}}$ adds `+1` choice [picking a complex structure $J$ breaking $\mathrm{Spin}(10) \to U(5) \to SU(5)$ before `P08 + P09`], yielding the **exact same `10` choices + `1` whole number (`three`)**! Without `B2075`, dropping `P06 + P07` and putting in `five` and `four` directly gives **`8` choices + `3` whole numbers** [`5, 4, 3`].)*

---

## 2. Twin Map Against Frame E (`16` choices + `1` whole number)

### Lines of Frame E WITH a direct twin in Plain $SU(N)$ (`10` choices + `1` whole number)
- `E05` $\leftrightarrow$ `P02` (one hand / chiral)
- `E06` $\leftrightarrow$ `P01` (spacetime with lengths, time, spin)
- `E07` $\leftrightarrow$ `P05` (even half of exterior algebra, not both)
- `E09` $\leftrightarrow$ `P03` (gauged $SU(N)$)
- `E10` $\leftrightarrow$ `P04` (exterior algebra)
- `E12` $\leftrightarrow$ `P08` ($\mathbb{Z}_2$ split / half-turn)
- `E13` $\leftrightarrow$ `P09` (selecting `3 + 2` over `1 + 4`)
- `E14` + `three` $\leftrightarrow$ `P10` + `three` (three copies)
- `E15` $\leftrightarrow$ `P07` (exactly one passing dimension $\implies 5$ and $4$)
- `E17` $\leftrightarrow$ `P06` (nothing else is there)

### Lines of Frame E with NO twin in Plain $SU(N)$ (`6` choices — ALL history apparatus!)
- `E01`: the tick is an act (GM5c)
- `E02`: a closed history is read as a space
- `E03`: an odd history closes along `T T`, and two special points stay
- `E04`: matter is the forms on that space
- `E08`: matter's index is the run's own level *(no twin needed once `B2075` runs over all integers $N \ge 1$; at most a half-twin if one charges `SU(N)` family choice separately from `E09`, which would make the gap `5` choices instead of `6`)*
- `E16`: nothing runs along the history *(purely exists to turn off the extra 3D gauge/Wilson-line degrees of freedom that the history itself introduced!)*

---

## 3. Does the History Pay for Anything?

**No — ZERO lines of the plain $SU(N)$ list follow from the `6` history-only lines (`E01`–`E04`, `E08`, `E16`).**

Checking every single line of Plain $SU(N)$ against `E01`–`E04`, `E08`, `E16`:
1. **`P01`–`P06`, `P10` + `three` (`E05`, `E06`, `E07`, `E09`, `E10`, `E14`+`three`, `E17`):** Every one of these is still put in by hand on Frame E's board verbatim. None follows from the history.
2. **`P07` (`E15`: $N = 5, D = 4$):** Does NOT need the history. As proved in `[M149-1]`, `B2075`'s anomaly count selects $N = 5, D = 4$ uniquely over **all** integers $N \ge 1$ directly; restricting $N$ to history levels (`E08`) was never needed to rule out $N = 2, 3, 4, 6, 7, \dots$.
3. **`P08` + `P09` (`E12` + `E13`: the `3 + 2` split):** This is the **only** place where the history offers a qualitative narrative — `E13` gets `3 + 2` rather than `1 + 4` from the Weil parity $j \mapsto -j$ on $\mathbb{F}_5$ rather than picking `3 + 2` directly out of $\{3+2, 1+4\}$. **Even here, the history saves `0` choices:** Frame E pays **`2` choices** (`E12` + `E13`), Plain $SU(5)$ pays **`2` choices** (`P08` + `P09`), and Plain $SU(5)$ avoids the extra liabilities of `E12`–`E13` (1–3 singular codim-2 braid strands requiring 4-brane sources, and forced doubled decoupled matter $\Psi_+ \oplus \Psi_-$ on `Pbca` / `P a -3`).
4. **What `E01`–`E04` + `E16` actually do:** They build a 3D orbifold compactification (`E01`–`E03`), put differential forms on it so the orbifold Euler number returns `1` chiral zero mode (`E04`), and shut off all 3D gauge fields (`E16`) — spending **`5` to `6` extra choices** solely to get back to the single chiral 4D Weyl multiplet that plain 4D $SU(N)$ starts with for free.

*(Honest framing for the program: the history can only earn back those `5`–`6` choices if it delivers something plain 4D $SU(N)$ does **not** — namely `three` (`P-904`) at a net saving, and/or masses, mixings, or couplings beyond `0 of 19`.)*

---

## 4. Plainest of All: The Standard Model Put in As It Stands

Counting the raw Standard Model (no GUT, no history, no masses) by Frame E's rules yields two natural baselines depending on whether we grant it the **same anomaly-cancellation + `E17` rule** allowed to Frame E:

### 4a. Raw SM *with* the same anomaly-cancellation + `E17` rule (`[M149-3]` verified)
1. Spacetime with lengths, time, spin (`E06`): **`1` choice**
2. Chiral Weyl fermions, one hand (`E05`): **`1` choice**
3. Nothing else is there (`E17`): **`1` choice**
   - **Proved in `[M149-3]`:** On a single SM generation (`15` or `16` Weyl), every $D = 4k + 2$ fails pure grav anomaly, $D = 4$ passes all anomalies, and for **every** $D = 4k \ge 8$, $\sum Y^{2k+1} > 1 - 3(2/3)^5 - 2(1/2)^5 = \frac{703}{1296} \approx 0.5424 > 0$! So `E17` **uniquely selects $D = 4$** without inputting the whole number `four`!
4. Gauge group $SU(N_c) \times SU(N_w) \times U(1)$, gauged: **`2`–`3` choices** (`SU \times SU \times U(1)` + gauged, or `1` per factor) + **`2` whole numbers (`3`, `2`)**.
5. Matter table of `5` chiral $(SU(3), SU(2))$ multiplets — $(3,2), (\bar 3,1), (\bar 3,1), (1,2), (1,1)$: **`5` choices** (one per multiplet).
6. Hypercharges of the `5` multiplets: by **Geng–Marshak** (verified symbolically in `[M149-3]`), 4D anomaly cancellation fixes **all 5 hypercharge ratios uniquely** up to normalization and $u^c \leftrightarrow d^c$ swap, leaving only one degenerate branch ($Y_Q = Y_L = Y_e = 0, Y_u = -Y_d$), excluded by **`1` choice** (*"everything charged / non-degenerate $U(1)$"*).
   - **Important `15` vs. `16` catch (`[M149-3]`):** For the `16`-fermion SM (adding $\nu^c \sim (1,1)$ to match Frame E's exact spectrum), adding the 6th multiplet costs **`+1` choice**, AND 4D anomalies then leave a **1-parameter continuous family** $Y_{\text{SM}} + \alpha T_{3R}$ (`Yu = 2 YQ - Yn`, `Yd = -4 YQ + Yn`, `Ye = 6 YQ - Yn`), so setting $Y(\nu^c) = 0$ costs **`+1` more choice (or `1` continuous ratio fixed to `0`)**!
7. Three copies (`E14` + `three`): **`1` choice + `1` whole number (`three`)**.

- **Total (Raw SM with anomaly rule + `E17`):**
  - `15` Weyl (standard SM without $\nu^c$): **`12`–`13` choices and `3` whole numbers (`3, 2, 3`)**, `0` hypercharge rationals!
  - `16` Weyl (matching Frame E's $\nu^c$): **`14`–`15` choices and `3` whole numbers (`3, 2, 3`)** (with `Y(nu^c) = 0` priced as `1` choice).

### 4b. Raw SM *literally* as a textbook table (no anomaly derivations of $D = 4$ or hypercharges)
- Spacetime (`1` + **`four`**) + chiral (`1`) + gauged $SU(3)\times SU(2)\times U(1)$ (`2`–`3` + **`three`**, **`two`**) + `5` multiplets (`5`) + `4` independent rational hypercharge ratios (`-4, 2, -3, 6` relative to $Y_Q = 1$) + `3` copies (`1` + **`three`**):
  - **`10`–`11` choices + `4` whole numbers (`4, 3, 2, 3`) + `4` rational hypercharges** *(with $\nu^c$: `11`–`12` choices + `4` whole numbers + `5` rationals)*.

### Summary of what the four-way comparison shows
- **Plain $SU(N)$ + `B2075` (`10` choices + `1` whole number)** strictly beats **both** the raw Standard Model (saves `2` whole numbers and `2`–`5` choices via $SU(5)$ unification!) **and** Frame E (same `1` whole number `three`, **`5`–`6` fewer choices**!).
- **Frame E (`16` choices + `1` whole number)** currently beats the raw SM on whole numbers (`1` vs `3`–`4`) — **solely because of plain $SU(5)$ + `B2075`, NOT because of the history** — while losing to plain $SU(N)$ by **`5`–`6` choices** because the history apparatus currently contributes `0` reductions toward Frame E's stated end.
