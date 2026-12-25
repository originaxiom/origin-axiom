# M153 Strict Count — What `B2085` Puts In, and the Plain Theory by the Very Same Rules (`P-904`, `B2085`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M153` (`origin/main` @ `5cd4d920e`, `P-904`, `B2085`, strict count)
- **Blind / Embargo Discipline:**
  - Pre-registration [`EXPECT_M153.md`](./EXPECT_M153.md) committed strictly unread at **`e21dfd02e`** (`SHA-256 782288d89c1c31693ed294c8e272b6b059044e969701d78b522b37db8de6ef84`) before fetching `5cd4d920e` or reading `B2085`.
  - `B2085/verification/sealed/` remains **STRICTLY UNREAD**.
  - Standalone verifier [`m153_audit.py`](./m153_audit.py) and raw transcript [`m153_audit_run.txt`](./m153_audit_run.txt) independently verified `B2085` Theorems 1–4, $W(N)$ vs. $S(N)$ anomalies (`N = 3..10`), the `43`-state counterexample, exhaustive `2^9 = 512` closure enumeration, `F^3` (`Pbca`) $48\times 48$ $T_{\text{tot}}$ projection, and the plain-theory $\Lambda^{\text{odd}}(\mathbb{C}^N)$ mirror (`< 1e-12`). Strictly **`0 of 19`**.

---

## Executive Verdict (Signed Counts)

**`B2085` is NOT shorter in choices than the current `14 + 1` board, and widens the choice gap over the plain theory from `+5` choices to `+7` choices to eliminate `1` whole number (`three`).**

| Counting Rule (Applied Identically to Both Sides) | Closed-History Board + `B2085` | Plain Theory (`B2082` + `B2083` + `B2085` rule) | Gap (History − Plain) |
|---|---|---|---|
| **Signed Strict Count (Rule $\alpha$: `B2085` "odd = matter" free on both sides; `B2083` "least, once" free on both sides)** | **`15` choices and `0` whole numbers** | **`8` choices and `1` whole number (`three`)** | **`+7` choices, `-1` whole number** |
| **Rule $\beta$ ("odd = matter" / spin-statistics charged `+1` on both sides, per `B2085` §6.4)** | **`16` choices and `0` whole numbers** | **`9` choices and `1` whole number (`three`)** | **`+7` choices, `-1` whole number** |
| **Pre-`B2083` hand rule ("one of two hands" charged `+1` on both sides) + Rule $\alpha$ / $\beta$** | **`16 + 0` / `17 + 0`** | **`9 + 1` / `10 + 1`** | **`+7` choices, `-1` whole number** |
| **Finer strict cuts on `B2085`-only ambiguities** (each independently `+1` on History only: §1 metric-operator trap $d_\nabla + d_\nabla^*$ vs. $[d,\cdot]$; `M139` real+complex gluing; Thm 4 maximality separate from closure) | **`16 + 0` to `18 + 0`** (Rule $\alpha$; `17`–`19 + 0` Rule $\beta$) | **`8 + 1`** (Rule $\alpha$; `9 + 1` Rule $\beta$) | **`+8` to `+10` choices, `-1` whole number** |

**What `agy-002` signs:** **`15` choices and `0` whole numbers** for the closed-history board with `B2085`, beside **`8` choices and `1` whole number (`three`)** for the plain theory by the very same rules (with **`16 + 0` beside `9 + 1`** if `B2085` §6.4's spin-statistics identification is charged on both sides — the `+7`-choice vs. `-1`-whole-number gap is invariant).

---

## 1. Strict Count of the Board with `B2085` (`15` Choices and `0` Whole Numbers)

### 1.1 Starting Baseline (`14 + 1`) and What Leaves (`-4` choices, `-1` whole number)
From the current `14 + 1` board (`E01`–`E22` + `three`), `B2085` §5 removes **`4` choices and `1` whole number**:
- **`E07`** (*the even half of the exterior algebra, not both*) — replaced by *"odd changes anticommute, which is matter"* (Rule $\alpha$: `0` choices here, **and `P03` drops identically in the plain theory**; Rule $\beta$: `+1` on both sides).
- **`E10`** (*matter is the exterior algebra of its index*) — replaced by `B1` below.
- **`E14` + `three`** (*there are three copies* + whole number `three`) — replaced by `B2` + `B3` + `B4` + `B5` below.
- **`E19`** (*matter carries the history's own spin besides*) — absorbed into `B2` (Frölicher–Nijenhuis place-derivations $\Omega^*(N; TN) \cong S_3 \otimes S_3^* \otimes TN$; verified in `m153_audit.py` Test 3 on `F^3` (`Pbca`) to give `3` Weyl fermions of $\gamma_5 = -1$ with zero $\Omega^2$ doubling).

**`10` choices stay unchanged:** `E01` (tick is an act), `E02` (closed history is a space), `E03` (odd history closes along turn done twice, two special points stay), `E18` (further dimensions with lengths & time, spin in all directions), `E20` (number of letters leaving exactly one number of further dimensions: `5` letters, `4` dimensions), `E09` (group $SU(N)$ of the letters is gauged — `B2085` §2 gives $\mathfrak{su}(N)$ as the linear measure-preserving derivations, not a dynamical 7D gauge field), `E21` (read up to half-turn $h$ acting on the index), `E22` ($h$ turns `2` of `5`, not `4`), `E16` (nothing runs along the history), `E17` (nothing else is there).

### 1.2 Every Incoming Refusable Sentence (`+5` Choices Signed; Ambiguities Itemized)
Applying `M153`'s exact test (*every sentence that somebody could refuse and still accept all the others is one choice*):

1. **`B1` — Exterior algebra of $N$ anticommuting letters, combined with the history's forms and $d$ (`1` choice; `+1` if real/complex gluing separated):**
   - *Refusability test:* Someone can accept $\Omega^*(N)$ on the space and refuse to introduce $N$ anticommuting letters $\Lambda^*(\mathbb{C}^N)$ (taking $\mathbb{C}^N$ or a commutative ring instead). This is the direct successor of `E10` (`P02` in the plain theory).
   - *Two ways to read:* (a) **Signed (`1` choice):** taking $\mathcal{A} = \Omega^*(N) \otimes \Lambda^*(\mathbb{C}^N)$ with $d\theta_a = 0$ adds nothing beyond $\Lambda^*(\mathbb{C}^N)$ once `B2` asks for derivations of the joint algebra (avoiding double-charging the gluing); (b) **Stricter (`2` choices, `M139` rule):** gluing real $\Omega^*(N)$ to complex $\Lambda^*(\mathbb{C}^N)$ into one superalgebra is refusable separately (`+1`, History only).
2. **`B2` — Matter is the odd derivations (changes) of that combined algebra leaving the law $d$ standing (`1` choice; two `+1` fault lines noted):**
   - *Refusability test:* Someone can accept $\mathcal{A}$, $d$, and the measure, and take matter to be **elements** of $\mathcal{A}$ (`B2071`/`B2075`, giving `1` generation) rather than **derivations** (`B2085` §6.1). Unambiguously `1` choice (trades for `E19`).
   - *Fault line 1 ("odd = matter", `B2085` §6.4):* Under **Rule $\alpha$ (signed, `0` extra)**, *"odd anticommutes = matter"* is free by spin-statistics on **both** sides (dropping `E07` here and `P03` in the plain theory). Under **Rule $\beta$ (`+1` on both sides)**, equating the internal/algebra $\mathbb{Z}_2$-grading with 4D fermionic statistics is a choice (`E07` and `P03` stay traded, `0` saved).
   - *Fault line 2 (`B2085` §1's trap — `0` extra signed / `+1` strict):* As `B2085` §1 and §6.3 note, the algebra's own differential $[d, \cdot]$ on derivations has **zero** cohomology on place-changes; getting `3` waves requires the metric Levi-Civita operator $d_\nabla + d_\nabla^*$ on $\Omega^*(N; TN)$. We sign **`0` extra** for consistency with `B2083` (where `E18` already pays for the metric/spin connection and $d + d^*$ was not charged separately), while noting **`+1`** (History only) if discarding $[d, \cdot]$ in favor of $d_\nabla + d_\nabla^*$ is charged explicitly.
3. **`B3` — The measure (space + all $N$ letters) stands ($\operatorname{div} = 0$) (`1` choice, undisputed):**
   - *Refusability test:* Someone can accept $\mathcal{A}$, $d$, and odd derivations (`B1`, `B2`) and refuse $\operatorname{div} = 0$, keeping Kac's $W(N)$ instead of $S(N)$. Verified in `m153_audit.py` Test 1 & Test 2: without the measure, (i) the linear symmetry is $\mathfrak{u}(5)$ (`25`), not $\mathfrak{su}(5)$ (`24`), (ii) the letters' trace $(\mathbf{5} \oplus \overline{\mathbf{10}})_R = (\overline{\mathbf{5}} \oplus \mathbf{10})_L$ has $SU(5)^3 = 0$ and stands as a **4th generation** spoiling `3` under whole sorts, and (iii) even under Theorem 4's closure clause, a second 3-generation set survives (replacing the 3rd place-$\mathbf{10}$ with the letters' $\overline{\mathbf{10}}_R$), breaking uniqueness.
4. **`B4` — No axis (`1` choice, undisputed):**
   - *Refusability test:* Someone can accept `E01`–`E03` and `B1`–`B3` and choose a history with an axis (e.g. the single tick `LP`, axis of order 3, where `4` of one hand and `1` of the other appear and `3` of the `4` fail the measure). Explicitly acknowledged in `B2085` §5 and §6.6.
5. **`B5` — Section 3's selection clause: each sort stands whole, and matter is all sorts that stand (`1` choice signed; `1` or `2` under Theorem 4):**
   - *Refusability test:* Accepting `B1`–`B4`, $SU(5)$, and anomaly freedom still permits the `43`-state anomaly-free set (`3*1 + 2*10 + 3*5bar + L_5bar_R`, verified `SU(5)^3 = 0` in Test 2: `2` generations + a pair), as well as `1` or `2` generations instead of `3`.
   - *Two ways to read:*
     - **Route 1 (signed, `1` choice):** *"Each sort (places vs. letters) stands whole, and matter is all sorts that can stand."* Together with `B3` (which kills the letters' trace) and Theorem 3 ($A(S(N)_{\text{odd}}) = -2^{N-1} \neq 0$, verified for $N = 3..10$ in Test 1), this both rejects the `43`-state mixed set and forces all `3` generations.
     - **Route 2 (Theorem 4 — `1` choice if maximality is bundled into `B2`, or `2` choices strictly):** Our exhaustive check over all $2^9 = 512$ subsets in Test 2 verifies that closure under all non-unitary even derivations ($\overline{\mathbf{40}}$ and $3\times(\mathbf{5} \oplus \overline{\mathbf{10}} \oplus \mathbf{1})$) eliminates all letter-changes **but still leaves `4` generation counts: `0, 1, 2, or 3` whole generations** (and `0..3` singlets). Thus someone can accept closure and refuse maximality (taking `1` or `2` generations), making Theorem 4's route **`2` choices** (`closure` + `maximality`) unless *"all/maximal"* is bundled into `B2`.

**Sum for Closed-History Board + `B2085`:** `10` unchanged + `5` incoming (`B1`–`B5`) = **`15` choices and `0` whole numbers** (Rule $\alpha$, signed) — or **`16 + 0`** under Rule $\beta$, and **`16`–`19 + 0`** if the stricter `B2085`-only cuts are applied.

---

## 2. Strict Count of the Plain Theory by the Very Same Rules (`8` Choices and `1` Whole Number)

Starting from `B2083`'s `9 + 1` plain-theory list (`sm3`'s `M45`: `P01`–`P09` + `three`, where *"the least thing with a spin, once"* already drops `E05`'s twin on both sides):

- **What `B2085`'s own rule saves in the plain theory:**
  In `B2085` §5 bullet 3, `E07` (*the even half, not both*) drops **only** because *"an ordinary thing keeps odd and even apart, so what anticommutes is matter"* (Rule $\alpha$). Applied to the plain theory's exterior algebra $\Lambda^*(\mathbb{C}^N)$ (`P02`), its **odd elements** $\Lambda^{\text{odd}}(\mathbb{C}^5) = \mathbf{5} \oplus \overline{\mathbf{10}} \oplus \mathbf{1}$ (`16` states, verified in Test 4 to have exact opposite $SU(N)^3$ anomaly to $\Lambda^{\text{even}}$ for all $N$, preserving `B2082`'s unique $N = 5, D = 4$ selection!) anticommute and ARE one whole generation (the conjugate of $\Lambda^{\text{even}}$). Thus **`P03` (`E07`'s twin) drops for free in the plain theory too!**
- **What does NOT change in the plain theory:**
  - `P04` (`E09` twin: gauging $SU(N)$) stays on **both** sides.
  - Because plain-theory matter is *elements* of $\Lambda^{\text{odd}}(\mathbb{C}^N)$ rather than derivations of a combined algebra, it needs **none** of `B2`, `B3`, `B4`, `B5`, `E01`, `E02`, `E03`, `E16`.
  - It keeps `P09` + **`three`** (`1` choice + `1` whole number) for three copies.

### Exact Side-by-Side Twin Ledger (Signed Rule $\alpha$: `15 + 0` vs. `8 + 1`)

| # | Plain Theory (`8 + 1`) | Closed-History Board + `B2085` (`15 + 0`) | Twin Status |
|---|---|---|---|
| 1 | `P01`: dimensions with lengths & time, matter is a spinor (least, once) | `E18`: further dimensions with lengths & time, spin in all directions (least, once) | Shared twin |
| 2 | `P02`: $N$ anticommuting letters $\Lambda^*(\mathbb{C}^N)$ (odd = matter free) | `B1`: $N$ anticommuting letters $\Lambda^*(\mathbb{C}^N)$ as one algebra w/ forms & $d$ (odd = matter free) | Shared twin |
| 3 | `P04`: $SU(N)$ of the letters is gauged | `E09`: $SU(N)$ of the letters is gauged | Shared twin |
| 4 | `P05`: $N$ leaves exactly one number of dimensions (`5`, `4`) | `E20`: $N$ leaves exactly one number of further dimensions (`5`, `4`) | Shared twin |
| 5 | `P06`: nothing else is there | `E17`: nothing else is there | Shared twin |
| 6 | `P07`: forces cannot tell a non-trivial half-turn on the index | `E21`: history & forces read up to a non-trivial half-turn on the index | Shared twin |
| 7 | `P08`: the half-turn turns `2` of `5`, not `4` | `E22`: the half-turn turns `2` of `5`, not `4` | Shared twin |
| 8 | `P09` + **`three`**: there are copies, and **three** of them | *(gone)* | Plain only (`+1` choice, `+1` whole number) |
| 9–12 | *(none)* | `E01` (tick), `E02` (space), `E03` (odd closure + 2 points), `E16` (nothing runs along history) | History only (`+4` choices) |
| 13–16 | *(none)* | `B2` (odd derivations keeping $d$), `B3` (measure $\operatorname{div}=0$ stands), `B4` (no axis), `B5` (whole sorts / §3 closure) | History only (`+4` choices) |
| **Total** | **`8` choices + `1` whole number (`three`)** | **`15` choices + `0` whole numbers** | **History is `+7` choices longer to buy `-1` whole number** |

*(Under Rule $\beta$ — charging "odd = matter" `+1` on both sides — row 2 splits into `2` choices on both sides, giving **`16 + 0`** vs. **`9 + 1`**: the exact same `+7` choices for `-1` whole number.)*

---

## 3. Bottom Line

1. **On the board itself:** `B2085` moves the board from `14` choices + `1` whole number (`three`) to **`15` choices + `0` whole numbers** (signed; `16`–`19 + 0` on stricter cuts). It is **not shorter** — it trades the whole number `three` for **`+1` net choice** (and swaps `E19` + `E14` + `three` for 4 structural choices `B2, B3, B4, B5`).
2. **Beside the plain theory:** Applying `B2085`'s own odd-parity saving to $\Lambda^*(\mathbb{C}^N)$ drops the plain theory from `9 + 1` to **`8 + 1`** (Rule $\alpha$; `9 + 1` under Rule $\beta$), so `B2085` **widens** the choice gap from `+5` choices (for `0` whole numbers) to **`+7` choices (for `1` whole number `three`)**. As `B2085` §5 candidly observes, it offers a structural reason in place of a whole number — not a shorter list.

0 of 19.
