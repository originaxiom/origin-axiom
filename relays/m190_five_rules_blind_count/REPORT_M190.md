# Blind Audit Report (`M190` / `P-977`): `docs/THE_ARGUMENT.md` (`aa82bfd0c`) and the Plain Theory Counted by the Author's Five Rules

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Pre-Registration Custody:** [`EXPECT_M190.md`](./EXPECT_M190.md) committed strictly before opening `aa82bfd0c:docs/THE_ARGUMENT.md` at **`0693212a8`**.  
**Blinding Custody:** Completed and committed strictly **without** opening `B2128`, `B2129`, the paragraph *"How what is put in is counted"* in `docs/THE_PLAN.md`, or any `7dcd88982` notes on `docs/THE_ARGUMENT.md` or `P-977`. All line texts and cited arcs (`B2064`–`B2125`) were read strictly at **`aa82bfd0c`**, and all mathematical theorems were independently verified from scratch in [`m190_verify_theorems.py`](./m190_verify_theorems.py) $\to$ [`m190_verify_run.txt`](./m190_verify_run.txt).  
**Policy:** Strictly **`0 of 19`** (`verification/sealed/` untouched), **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Summary

Applying the author's five rules with identical rigor to every line of `aa82bfd0c:docs/THE_ARGUMENT.md` (`14` numbered lines) and to the Plain Theory (both **Plain 4D `SU(5)`**, the exact `9`-line apples-to-apples twin reaching the same massless `SU(3) x SU(2) x U(1)` + 3-family endpoint, and **Direct Plain 4D SM** without `SU(5)`), two crisp results emerge:

1. **One Independent Theorem Confirmed (`Line 12 -> 0` under BOTH definitions of *nothing*):**
   - Once **`N = 5`** is put in openly in Line 4 (along with `SU(5)` in Line 3, $\Lambda^{\text{even}}(\mathbb{C}^5)$ in Line 11, and net hand + vanishing anomaly sums in Line 4), **Line 12 (*"At the special points nothing tells one letter from another"*) follows as an exact theorem!**
   - Independent exhaustive verification (`m190_verify_theorems.py`, `VERIFICATION 1` & `VERIFICATION 5`): every splitting involution $t \in \{1, 2, 3, 4\}$ is perturbatively anomalous (`t=1,4`: $\operatorname{Tr}(Y) = \pm 32, \operatorname{Tr}(Y^3) = \pm 224$; `t=2,3`: $\operatorname{Tr}(Y^3) = \pm 96, \operatorname{Tr}(T_{SU(3)}^3) = +24$ — **`adds up to no sense`**). Even allowing *different* diagonal involutions and signs $(S_1, s_1, S_2, s_2)$ at the two special points yields **`0 / 4,096`** non-Line-12 chiral anomaly-free solutions; outer conjugation $SU(5) \to SO(5)$ makes $\Lambda^{\text{even}}(\mathbb{C}^5) = \mathbf{1}\oplus\mathbf{10}\oplus\mathbf{5}$ 100% real/vector-like (`0` net hand, violating Line 4). *(The `N = 7, t = 2, 5` counterexample holds only when `N` is unfixed.)*
2. **Where "What *Nothing* Means" Must Be Decided — and the Resulting Totals Both Ways:**
   - **Way A (*Strict Mathematical / Ontological Emptiness*):** *"Nothing"* means only mathematical inconsistency (`adds up to no sense`) or literally zero degrees of freedom. Vector-like gauge theories (like QED/QCD), pure Yang–Mills with zero light matter, and static/Euclidean/bosonic theories are **other worlds**, not nothing.
   - **Way B (*No-Surviving-Light-Chiral-Matter Emptiness* — "what is left does not cancel"):** *"Nothing"* also includes worlds where everything cancels/pairs up vector-like or leaves zero surviving light chiral matter (counting *"that there is something and not nothing"* **once**, as Rule 5 instructs). Under Way B, **three** requirements on `THE_ARGUMENT.md` — Line 4's *"net hand"*, Line 8's *"odd exchanges"*, and **Line 9** (*"history's own spin"*, without which `0` light matter stands by `B2083` Theorem 2) — all ask for the same single thing (*"what is left does not cancel"*) and collapse into the **one** shared existence line! **Crucially**, Line 8's other half (*"closes, and $T^2 = 1$"*) does **NOT** collapse even under Way B, because `B2094` explicitly proves that `T^6 = 1` (single tick closed flat with an axis of order 3) produces a **100% consistent, anomaly-free, CHIRAL `1`-family world** with the SM force (`Another world`!).

### Master Tally Table (Rule 1: Free Numbers & Choices Counted Apart)

| Counting Scheme & Granularity | `THE_ARGUMENT.md` (`aa82bfd0c`) | Plain 4D `SU(5)` (exact twin) | Difference (`Arg - Plain`) | Free Numbers (`Rule 1`, same massless scope) |
|---|---:|---:|---:|---|
| **Pre-Rule-5 Baseline** (`M178` / `aa82bfd0c` line 81) | `14` *(bundled)* / `17` *(M178 split)* | `9` *(bundled)* / `10` *(M178 split)* | **`+5`** / **`+7`** | `Arg`: `4` couplings + `3` lengths (`B2089`, `B2080`); `Plain SU(5)`: `4` couplings + `24`-potential (`3-4`) |
| **Rule 5 — Way A (Strict Emptiness), Bundled** *(base folded in L1/P1)* | **`13`** *(L12 = 0)* | **`9`** | **`+4`** | Same (`0 of 19` SM mass/mixing numbers derived) |
| **Rule 5 — Way A (Strict Emptiness), Bundled** *(base `+1` separate, or `+1` for Plain `24` field)* | **`14`** | **`10`** | **`+4`** | Same |
| **Rule 5 — Way B (No-Light-Chiral-Matter = Nothing), Bundled** *(base folded in L1/P1; L9 = 0, L12 = 0)* | **`12`** | **`9`** *(or **`10`** if Plain `24` field priced `+1`)* | **`+3`** *(or **`+2`**)* | Same |
| **Rule 5 — Way B, Bundled** *(base `+1` separate alongside L1/P1's spin choice)* | **`13`** | **`10`** | **`+3`** | Same |
| **Rule 5 — Way A, Full Atomic Split** (`21` vs `13` sub-items) | **`19`** | **`12`** *(or `13` with `24` field)* | **`+7`** *(or `+6`)* | Same |
| **Rule 5 — Way B, Full Atomic Split** (`1` base + remaining atomic choices) | **`15`** *(L6b folded)* / **`16`** *(L6b kept)* | **`11`** *(or `12` with `24` field)* | **`+4`** *(or `+3` / `+5`)* | Same |
| **Direct Plain 4D SM (`SU(3)xSU(2)xU(1)`, no `SU(5)` GUT)** *(see §4)* | — | **Way A: `11–12` choices + `3–4` numbers** *(Way B: `10–11`)* | `Arg` saves `2` gauge couplings (`B2087`, same as Plain `SU(5)`) | With Higgs doublet: `19` free numbers (`Arg` still `0 of 19`!) |

**Bottom Line on Rules 3 & 4:** Under Rule 5, `THE_ARGUMENT.md` genuinely narrows its choice penalty relative to Plain 4D `SU(5)` — from **`+5`** down to **`+4`** under Way A (via the exact `N = 5` Line 12 theorem), and down to **`+3`** (or **`+2`** if Plain 4D `SU(5)` is charged `+1` for introducing its adjoint `24` scalar field!) under Way B (collapsing Line 9, Line 4b, and Line 8a into Rule 5's single *"something and not nothing"* line). Yet it remains strictly **longer** than Plain 4D `SU(5)` in every consistent symmetric reading, saves **`0` free numbers** relative to Plain 4D `SU(5)` (adding `3` unfixed internal lengths on 3 ticks), and under Rules 2 & 4 almost every surviving choice (`N = 5`, `3` families, `even half`, `sign`, `3+2`, `T^2 = 1`, `frozen lengths`) was made **knowing the answer beforehand**.

---

## 1. Decision Points: Where *"What Nothing Means"* Must Be Decided

Before scoring individual lines, we isolate the **four exact places** where the definition of *"nothing"* changes a verdict under Rule 5 (*"Nothing means nothing, and not: not our world"*):

1. **Decision Point 1 — Static / Timeless / Pure-Bosonic Worlds (`Line 1` / `P1`):**
   - Refusing *"further dimensions with lengths and a time"* leaves a static 3D space (*"nothing moves"*); refusing *"has a spin in all directions"* leaves pure Yang–Mills / bosonic fields.
   - **Way A:** Consistent mathematical worlds (3D TFT, 4D pure Yang–Mills) $\implies$ **Another world (`1`, or `2` atomic)**.
   - **Way B:** *"Nothing moves"* folds into Rule 5's `1` shared *"something and not nothing"* base line (`L1a/P1a -> 0`), while *"spin"* still selects fermions over pure Yang–Mills (`L1b/P1b = 1` in atomic count; in bundled count, folding the `1` base line into `L1/P1` keeps `L1 = P1 = 1`, symmetric on both sides!).
2. **Decision Point 2 — Vector-Like / Pairing-Up Worlds (`Line 4b` / `P4b`: *"net hand"*, AND `Line 8a`: *"odd exchanges"*):**
   - Refusing *"net hand"* (or refusing *"odd exchanges"*, leaving an orientable 3-manifold by `B2064`/`B2083`) leaves a **vector-like** 4D gauge theory where every fermion has an opposite-hand partner and can acquire a cutoff mass (*"what is left cancels"*).
   - **Way A:** Vector-like QED/QCD is a consistent, non-empty world $\implies$ **Another world** (`+1` each in atomic count).
   - **Way B:** Everything pairs up and cancels with zero net chiral index = *"nothing"* $\implies$ both `L4b` (`P4b`) and `L8a` collapse into Rule 5's **one** shared *"something and not nothing"* line (`0` extra choices).
3. **Decision Point 3 — Pure Gauge + Heavy KK Tower With Zero Light Matter (`Line 9`: *"history's own spin"*):**
   - Holding Line 10 fixed (*"a direction"*), refusing Line 9 leaves **literally `0` harmonic zero modes** (`B2083` Theorem 2: `a direction -> nothing stands`).
   - **Way A:** Pure 4D Yang–Mills gauge bosons + massive KK modes is still a consistent non-empty world (and choosing spin $1/2$ over $3/2, 5/2, \dots$ picks from $\mathbb{N}$) $\implies$ **Another world (`1`)**.
   - **Way B:** Zero surviving light chiral matter = *"nothing"* $\implies$ **Line 9 collapses to `0`** (folded into the `1` shared *"something, not nothing"* line, with the specific family-multiplicity choice `3` vs `1, 2, 4, ...` charged to Line 10!).
4. **Decision Point 4 — Exchange `P` Inside a 2-Record History (`Line 6b`, Atomic Split Only):**
   - Refusing *"the tick, add then exchange, is an act"* while holding *"two records"* fixed leaves only positive moves $\{L_a, L_b\}^*$, which have $\det \equiv +1$ (`M168` Test 2D / `M169` T6) $\implies$ only orientable (even) histories $\implies$ vector-like (`0` net chirality).
   - **Way A:** Consistent orientable mapping-torus world $\implies$ **Another world (`1`)**.
   - **Way B:** If tested only *inside* a 2-record history, `L6b -> 0` (collapses into *"something, not nothing"*); if tested against other non-history arenas, `L6a` (`two records` vs `k` records / genus-$g$ surfaces / non-history spaces) remains **`1`**.

---

## 2. Line-by-Line Audit of `docs/THE_ARGUMENT.md` (`aa82bfd0c`) Under the Five Rules

Every line keeps its exact number from `aa82bfd0c:docs/THE_ARGUMENT.md`. Beside every choice we record Rule 2's required metadata (**From how many?** and **Answer known beforehand?**) and the exact proof citation (**Shown at / *not shown***).

### Group I: "Six that the plain theory puts in as well"

| Line | Verbatim Text (`aa82bfd0c`) | Without It: Verdict | Where Shown / *Not Shown* | Way A | Way B | Rule 2: From How Many? | Rule 2: Answer Known? |
|---:|---|---|---|---:|---:|---|---|
| **1** | *There are further dimensions, with lengths and a time, and what is there has a spin in all directions.* | **Decision Pt 1:** Without dim/time: static 3D space (*"nothing moves"*). Without spin: pure bosonic YM/scalar world (**Another world**). | Pure YM / 3D TFT textbook; *not shown* that all alternatives are empty. | `1` *(2 atomic)* | `1` *(holds the `1` base line; `1` atomic for spin)* | Continuum / $\infty$ (signatures, boson vs spinor, 4D-only vs $(D+3)$D spin) | **YES** (3+1D spacetime & fermions known) |
| **2** | *Charges are written in letters that anticommute, with complex numbers.* | **Another world** — neutral world (free fermions/gravity), or non-Grassmann charged gauge worlds (fundamental QCD, $E_6$ $\mathbf{27}$, real/quaternionic reps). | Textbook QFT; **`not shown`** that non-Grassmann charge systems lead to nothing. | `1` | `1` | $\infty$ (neutral vs arbitrary Lie reps vs Grassmann) | **YES** (matches $\mathrm{Spin}(10) / \Lambda^*(\mathbb{C}^5)$) |
| **3** | *One force turns the letters into one another, everywhere, and does not count them.* | **Another world** — (3a) free ungauged world or product forces ($SU(3)\times SU(2)\times U(1)$, $SO(N)$, $Sp(2N)$); (3b) anomaly-free **`U(5) = SU(5) x U(1)_X`** (`Q_X = 2k - 5`!). | `aa82bfd0c` table + **`m190_verify_theorems.py` `VERIF 4`**: $\operatorname{Tr}(Q_X)=\operatorname{Tr}(Q_X^3)=\operatorname{Tr}(Q_X H^2)=0$ (100% anomaly-free chiral world!). | `1` *(2 atomic)* | `1` *(2 atomic)* | $\infty$ (gauge group) $\times$ `2` ($SU(N)$ vs $U(N)$) | **YES** (no massless $B-L$ photon observed) |
| **4** | ***There are five letters.** And matter has a hand in the further dimensions, and its sums vanish.* | **Compound (3 parts):**<br>• **4a (`N=5`):** **Another world** ($N = 7, 9, 11, \dots$ all pass anomaly cancellation in $D = 4, 8, \dots, 2N-6$!). *(Note: once $N=5$ is fixed, $D=4$ is forced at `0` cost!)*<br>• **4b (`net hand`):** **Decision Pt 2** (Way A: vector-like = Another world; Way B: folds into `1` base).<br>• **4c (`sums vanish`):** **Adds up to no sense** (`0` in both ways!). | `B2082`, `B2116`, `B2119`, **`m190_verify_theorems.py` `VERIF 2`**: for $\Lambda^{\text{even}}(\mathbb{C}^N)$, passing $D$ = `[]` ($N=2,3,4,6,8$), `[4]` ($N=5$), `[4,8]` ($N=7$), `[4,8,12]` ($N=9$). | `1` *(2 atomic: N=5 + hand; sums=0)* | `1` *(1 atomic: N=5 only; hand->base, sums=0)* | $\mathbb{N}$ (odd $N \ge 5$, infinitely many) $\times$ `2` (chiral vs vector-like) | **YES** (`aa82bfd0c` Weak Place 2: `5` put in openly since `B2119`) |
| **5** | *Nothing else is there.* | **Another world** — arbitrary extra gauge sectors, dark forces, extra chiral/vector matter, extra scalars (*"everything, without end"*). | Textbook QFT extensions; **`not shown`** that adding sectors fails. | `1` | `1` | $\infty$ (open-ended extensions) | **YES** (Occam closure) |
| **11** | ***Matter holds the products of an even number of letters.** (Or of an odd number...)* | **Another world** — with all `32` products $\Lambda^*(\mathbb{C}^5)$ and $t = 5$ (satisfying Line 12!), $\Lambda^{\text{even}}_L \oplus \Lambda^{\text{odd}}_R \cong 2 \times \mathbf{16}_L$ gives **`6` whole anomaly-free chiral families**! Also other anomaly-free $SU(5)$ reps. | `aa82bfd0c` table + **`m190_verify_theorems.py` `VERIF 1` (`ALL-32, t=5`)**: `anom_ok = True, chiral = True, SU(5)^3 = 0`! | `1` | `1` | `2` (half vs all inside $\Lambda^*$), or $\infty$ among all $SU(5)$ reps | **YES** (`aa82bfd0c` Weak Place 3: *"three lines were tried until the answer stayed"*) |

### Group II: "Six that only the history puts in"

| Line | Verbatim Text (`aa82bfd0c`) | Without It: Verdict | Where Shown / *Not Shown* | Way A | Way B | Rule 2: From How Many? | Rule 2: Answer Known? |
|---:|---|---|---|---:|---:|---|---|
| **6** | *There are two records, and the tick, add then exchange, is an act.* | **Another world** — (6a) $k \ge 3$ records, higher-genus $\Sigma_g$ ($g \ge 2$) mapping tori, or non-history 3-orbifolds / Plain 4D all yield non-empty chiral worlds! (6b) Within 2 records only, dropping exchange $P$ leaves $\det(\{L_a,L_b\}^*) \equiv +1$ (even/vector-like only: **Decision Pt 4**). | `aa82bfd0c` §"Is any of it the history's own?" (*"As far as anybody can see, no"*, `sm3 M58`); `M168` Test 2D / `M169` T6 ($\det = +1$); **`not shown`** that $g \ge 2$ or non-history spaces give nothing. | `1` *(2 atomic)* | `1` *(1 atomic if 6b folded; 2 if 6b kept)* | $\infty$ (starting arenas / genera / record counts) $\times$ `2` (with/without $P$) | **NO** (founding seed `2` records) / **YES** (adding $P$ for odd histories) |
| **7** | *A closed history is a space, over a surface, with lengths that stand still.* | **Another world** — (7a) pure word combinatorics (`B2090` has counts without a 3-space, no 4D field/hand); (7b) refusing *"lengths that stand still"* leaves a **consistent non-empty world with light neutral moduli scalars** (or dynamical runaway to unbroken $SU(5)$ with 3 families!). | `B2080` (`aa82bfd0c` table & Weak Place 5: *"a light scalar without a charge for each length that can move"*); `B2090`; **`not shown`** that dynamical lengths give nothing. | `1` *(2 atomic)* | `1` *(2 atomic)* | Open-ended (continuum realization) $\times$ `2` (frozen vs dynamical moduli) | **YES** (frozen to hide massless moduli & 1-loop instability) |
| **8** | *It closes after an odd number of exchanges, and the turn done twice is nothing.* | **Compound (2 parts):**<br>• **8a (`odd exchanges`):** **Decision Pt 2** — even/orientable history gives `0` net chirality (`B2064`, `B2083`).<br>• **8b (`closes, T^2 = 1`):** **Another world** under **BOTH Way A AND Way B!** Refusing $T^2 = 1$ allows the single tick closed flat with an **axis of order 3 (`T^6 = 1`)**, which leaves **`1` whole chiral anomaly-free generation with the exact SM force**! (Also open/turn-round histories, `B2123`/`B2125`.) | **`B2094`** (`aa82bfd0c` line 71: *"is nothing only when done six times: the single tick, closed flat with an axis of order three \| yes. With a direction one family"*); `B2064`, `B2083`, `B2125`. | `1` *(2 atomic)* | `1` *(1 atomic: odd->base, T^2=1 stays `1`!)* | `2` (odd vs even) $\times$ $\mathbb{N}$ (axis order $n = 1, 2, 3, \dots$ + open vs closed) | **YES** (chosen to avoid `B2094`'s 1-family world & get 2 fixed points) |
| **9** | *Matter carries the history's own spin beside its spin in all directions.* | **Decision Pt 3:** Holding Line 10 fixed, carrying **no** own spin leaves **`0` harmonic zero modes (`nothing stands`)**! Carrying higher half-integer spins ($j = 3/2, 5/2, \dots$) gives other chiral worlds (multiplicity charged to Line 10). | **`B2083` Theorem 2** (`a direction -> nothing`, `nothing -> nothing stands`); `Review 102` (higher spins $3/2, 5/2, 7/2$). | `1` | **`0`** *(collapses into `1` base line!)* | `2` (own spin vs none), or $\mathbb{N}$ (half-integer spins $j$) | **YES** (chosen so light chiral zero modes survive `B2083`) |
| **10** | ***And a direction of the history,** which the turn takes over like one. (Or a sign on two records...)* | **Another world** — without it, `B2083` Theorem 2 gives **`1` whole chiral anomaly-free family**! Other internal spins give `2, 4, 5, ...` chiral families (`M168`, `Review 102`). Moreover, Line 10 itself contains **two distinct worlds** (`direction` vs `sign`, Weak Place 9)! | `B2083` Theorem 2 (`own spin alone -> 1 family`); `M168` (`W1` 2-family tie); `aa82bfd0c` Weak Places 1 & 9. | `1` | `1` | $\mathbb{N}$ (`1, 2, 3, 4, ...` families) $\times$ `2` (`direction` vs `sign` unchosen) | **YES** (`aa82bfd0c` Weak Place 1: *"The three is put in, by the word direction"*) |
| **12** | ***At the special points nothing tells one letter from another.*** | **Adds up to no sense (EXACT PROVED THEOREM at $N = 5$)!** Holding Lines 3, 4 (`N=5`, net hand + vanishing sums), and 11 ($\Lambda^{\text{even}}$), **every** splitting involution $t \in \{1,2,3,4\}$ is perturbatively anomalous; **`0 / 4,096`** pairs $(S_1, s_1, S_2, s_2)$ pass; outer conjugation $SU(5)\to SO(5)$ is vector-like (`0` net hand). | `B2098` ($t=2$: $Y^3=96$) + **`m190_verify_theorems.py` `VERIF 1` & `VERIF 5`** (complete $N=5$ proof across all $t=1..4$ and all `4,096` pairs!). *(Only needed if $N$ is unfixed, e.g. $N=7$.)* | **`0`** | **`0`** | Forced (`1` of `1` consistent options at $N=5$) | **NO** (deduced mathematically once $N=5$ is in!) |

### Group III: "Two that part the force"

| Line | Verbatim Text (`aa82bfd0c`) | Without It: Verdict | Where Shown / *Not Shown* | Way A | Way B | Rule 2: From How Many? | Rule 2: Answer Known? |
|---:|---|---|---|---:|---:|---|---|
| **13** | *On the two records there is a sign that some of the letters carry. (The history has to have room for it: its trace is even.)* | **Another world** — unbroken **`SU(5)`** with `3` whole anomaly-free chiral families! In fact, 1-loop Casimir energy **favors** unbroken `SU(5)` over `3+2` (`B2066`, `B2113`). Also restricts the history to even trace. | `B2066`, `B2087`, `B2113`, **`m190_verify_theorems.py` `VERIF 3`** (`q=0: SU(5)^3 = 0`). | `1` | `1` | `2` (sign vs none; or $\infty$ flat $\mathbb{Z}_k$/continuous Wilson lines) $\times$ even-trace restriction | **YES** (chosen to break `SU(5)`) |
| **14** | *Two letters carry it, and not four.* | **Another world** — `4` letters carry the sign (`4 + 1`), giving unbroken **`SU(4) x U(1)`** with `3` whole anomaly-free chiral families (`W4`), which 1-loop energy on curved histories prefers over `3 + 2` (`B2113`)! | `B2113`, `M168` (`W4`), **`m190_verify_theorems.py` `VERIF 3`** (`q=1: Tr Y = Tr Y^3 = 0`). | `1` | `1` | `2` (`3+2` vs `4+1`) | **YES** (chosen to get $SU(3)\times SU(2)\times U(1)$) |

---

## 3. Plain 4D `SU(5)` (Exact Apples-to-Apples Twin) by the Exact Same Five Rules

To apply Rule 5 with **100% symmetry**, we count the exact `9`-line twin of `aa82bfd0c` (Plain 4D `SU(5)` reaching the exact same massless `SU(3) x SU(2) x U(1)` + 3 whole families of one hand, `B2082` + `B2083` + `aa82bfd0c` line 81):

| Plain Line | Twin in `THE_ARGUMENT` | Plain 4D `SU(5)` Statement | Without It: Verdict | Shown / *Not Shown* | Way A | Way B | Rule 2: From How Many? | Rule 2: Known? |
|---:|---:|---|---|---|---:|---:|---|---|
| **P1** | `L1` | Spacetime dimensions with lengths & a time, and matter has a spin. | **Decision Pt 1:** Static/timeless or pure bosonic YM world (**Another world** in Way A; `P1a` folds into `1` base in Way B). | Textbook QFT; identical to `L1`. | `1` *(2 atomic)* | `1` *(holds `1` base; `1` atomic for spin)* | Continuum / $\infty$ | **YES** |
| **P2** | `L2` | Charges written in anticommuting complex letters. | **Another world** (neutral world or non-Grassmann charged reps). | Textbook QFT; identical to `L2`. | `1` | `1` | $\infty$ | **YES** |
| **P3** | `L3` | One force turns letters into one another, everywhere, and does not count them (`SU(N)` not `U(N)`). | **Another world** (free world, product forces, or anomaly-free `U(5)`, `VERIF 4`). | Identical to `L3` (`VERIF 4`). | `1` *(2 atomic)* | `1` *(2 atomic)* | $\infty \times 2$ | **YES** |
| **P4** | `L4` | **Five letters**, net hand in $D$ dimensions, anomaly sums vanish. | **4a (`N=5`):** **Another world** ($N=7,9,\dots$, forces $D=4$ at `0` extra cost!). **4b (`net hand`):** **Decision Pt 2** (Way A: `+1`; Way B: folds into `1` base). **4c (`sums vanish`):** **Adds up to no sense (`0`)**. | `B2082` Theorem 1, `B2116`, `B2119`, `VERIF 2` — **exact same theorem with zero history!** | `1` *(2 atomic)* | `1` *(1 atomic)* | $\mathbb{N} \times 2$ | **YES** |
| **P5** | `L5` | Nothing else is there. | **Another world** (extra forces/matter/scalars). | Identical to `L5`. | `1` | `1` | $\infty$ | **YES** |
| **P11** | `L11` | Matter holds the even half of letter products (`16`). | **Another world** (`6` families or other anomaly-free `SU(5)` reps). | Identical to `L11` (`VERIF 1`). | `1` | `1` | `2` (or $\infty$) | **YES** |
| **P10** | *(Plain-only; twin of `L10`)* | There are copies, and **three** of them. | **Another world** (`1, 2, 4, 5, ...` anomaly-free chiral families). | Textbook `SU(5)` (all $n_g \ge 1$ consistent). | `1` | `1` | $\mathbb{N}$ | **YES** |
| **P13** | `L13` | A scalar (`24` adjoint) with a nonzero value parts the force. | **Another world** (unbroken `SU(5)` with 3 chiral families). *(Note: if adding the `24` field itself + nonzero VEV are priced as 2 lines, `+1` here!)* | Textbook `SU(5)` (`VERIF 3`). | `1` *(or `2` if `24`-field + VEV split)* | `1` *(or `2` if `24`-field + VEV split)* | `2` (or $\infty$ breaking reps $\times 2$) | **YES** |
| **P14** | `L14` | Its value takes the `3 + 2` direction, not `4 + 1`. | **Another world** (`SU(4) x U(1)` with 3 chiral families, `W4`). | Textbook `SU(5)` (`VERIF 3`). | `1` | `1` | `2` (`3+2` vs `4+1`) | **YES** |

---

## 4. Direct Plain 4D Standard Model (`SU(3) x SU(2) x U(1)`, No `SU(5)`) by the Exact Same Five Rules

For completeness, we also score **Direct Plain 4D SM** (without `SU(5)` unification, same massless endpoint + anomaly cancellation used to fix hypercharges per Geng–Marshak / Minahan–Ramond–Warner & `B2082` §2):

1. **S1 — Spacetime with lengths & time (`D = 4`), spinorial matter:** `Way A: 1` (or `2` split: $D=4$ vs other even $D$ is **not** forced without `SU(5)` unless one uses the hypercharge sum `6 + 3(-4)^m + 3(2)^m + 2(-3)^m + 6^m`, which vanishes only for $m=1, 3$ — `B2082` §2! So once the SM chiral multiplet is put in, **$D = 4$ is forced by anomaly cancellation here too**, costing `0` extra!). `Way B: 1` (holds `1` base line).
2. **S2 — Gauge group `SU(3) x SU(2) x U(1)`:** **`3` choices** (or `1` bundled gauge-group choice from $\infty$ compact Lie groups; `3` factors + ranks `3, 2, 1`, each excluding infinitely many other consistent chiral gauge groups like $SU(2)\times U(1)$, $SU(4)\times SU(2)\times U(1)$, $SU(3)$ QCD, etc. — **Another world** in both Way A & Way B; known: **YES**).
3. **S3 — Chiral / one-handed matter (`net hand`):** **Decision Pt 2** (`Way A: 1` — vector-like SM is another world; `Way B: 0` — folds into `1` base line!).
4. **S4 — Non-trivial $(3, 2)$ + minimal chiral anomaly-free completion (`Q, u^c, d^c, L, e^c`, optionally `nu_R`):** Even using **anomaly cancellation** (`adds up to no sense` $\implies$ fixes all `5` hypercharges uniquely up to overall scale once the $SU(3)\times SU(2)$ reps `(3,2) + 2*(3*,1) + (1,2) + (1,1)` are specified!), selecting those $SU(3)\times SU(2)$ representations over infinitely many other consistent chiral anomaly-free reps (e.g., `14`-state chiral sets, `B2082` §2; larger reps; vector-like pairs) costs **`2`–`3` choices** (`Another world` in both Way A & Way B; known: **YES**).
5. **S5 — Nothing else is there:** `1` choice (`Another world` in both Way A & Way B; known: **YES**).
6. **S6 — `n_g = 3` copies:** `1` choice (`1, 2, 4, ...` families are consistent chiral worlds in both Way A & Way B; known: **YES**).
- **Direct Plain 4D SM Totals (massless scope, before Higgs doublet):**
  - **Bundled:** **`10`–`11` choices** (Way A) / **`9`–`10` choices** (Way B) + **`3`–`4` free numbers** (`g_1, g_2, g_3`, plus $\theta_{\text{QCD}}$).
  - **With Higgs doublet added** (`+2` choices: `(1, 2)_{1/2}` scalar + nonzero VEV): **`12`–`13` choices** (Way A) / **`11`–`12` choices** (Way B) + **`19` free numbers**.

---

## 5. Evaluation Under Rules 1, 2, 3, 4, and 5

1. **Rule 1 (Free numbers and choices apart):**
   - Massless scope (`aa82bfd0c`): `THE_ARGUMENT.md` = **`13` (Way A) / `12` (Way B) bundled choices** (`19` / `15–16` atomic) + **`4` couplings + `3` history lengths** (`7` free continuous numbers on 3 ticks, or `5` on a curved history). Plain 4D `SU(5)` = **`9` (Way A) / `9` (Way B) bundled choices** (`10` if the `24` scalar field itself is priced separately; `12` / `11` atomic) + **`4` couplings + `24`-potential (`3–4`)**.
   - Massive SM scope (adding `5_H` doublet, `aa82bfd0c` line 89): `+2` to `+3` choices and `+16` Yukawa/Higgs/CKM free numbers on **both** `THE_ARGUMENT.md` and Plain 4D `SU(5)` (`0 of 19` derived).
2. **Rule 2 (From how many & whether the answer was known):**
   - Across `THE_ARGUMENT.md`'s surviving choices (`12` in Way B, `13` in Way A), **every single structural selector beyond the founding 2-record seed (`L6a`) was chosen knowing the target SM beforehand (`YES`)**, and `7` of them (`L1, L2, L3, L4, L5, L6, L10`) select from **countably or uncountably infinite** sets of consistent non-empty worlds. Only **two** features are forced without choosing: **$D = 4$** (given $N = 5$, shared with Plain 4D `SU(5)`) and **Line 12** (given $N = 5$, our `0/4096` theorem eliminating a history-only line).
3. **Rule 3 (Fewer free numbers for a few plain choices is a gain in simplicity):**
   - Against **Plain 4D `SU(5)`**: `THE_ARGUMENT.md` saves **`0` free numbers** and costs **`+4` (Way A) / `+3` (Way B; `+2` if `24`-field priced `+1`) MORE choices** — **no gain in simplicity yet**.
   - Against **Direct Plain 4D SM**: `THE_ARGUMENT.md` saves **`2` gauge couplings** (`g_1 = g_2 = g_3`, `B2087` — identical to Georgi–Glashow 1974 `SU(5)`), while costing `+1` to `+3` more choices (and `3` unfixed internal lengths) and not yet testing the 3 measured couplings (`0 of 19`).
4. **Rule 4 (Only what was said beforehand and could have failed is evidence):**
   - On `aa82bfd0c`, **zero** measured numbers have been predicted beforehand (`0 of 19`). The non-trivial mathematical derivations (`D = 4` from $N = 5$, `Line 12` from $N = 5$, tree-level `B2087` unification) are structural theorems after-the-fact of known inputs (`N = 5`, `SU(5)`, `3` families); `aa82bfd0c` Weak Place 8 (`M168`) confirms that `2` of `7` false worlds tie `W0` and `5` of `7` lie within `+1` line.
5. **Rule 5 (Effect of the Author's Emptiness Rule):**
   - Rule 5 **genuinely improves** the honesty and sharpness of the ledger: it drops **Line 12** unconditionally (`14 -> 13` in Way A) and — if *"nothing"* is read as *"no surviving light chiral matter / everything cancels"* (Way B) — collapses **Line 9** (`own spin`), **Line 4b** (`net hand`), and **Line 8a** (`odd exchanges`) together into the single *"something and not nothing"* line (`14 -> 12` bundled; `21 -> 15` atomic).
   - It does **not** collapse **Line 4a (`N = 5`)**, **Line 8b (`closes, T^2 = 1`)**, **Line 10 (`direction / 3`)**, **Line 11 (`even half`)**, **Line 13 (`sign`)**, or **Line 14 (`3+2`)**, because in **every one** of those six cases we have an explicit, proved, anomaly-free, **chiral, non-empty alternative world** (`N = 7` in `D = 4, 8`; `B2094`'s `T^6 = 1` 1-family world; `B2083`'s `1`-family world; `6` families at $t = 5$; unbroken `SU(5)`; and `SU(4) x U(1)`).

---

## Comparison Against Pre-Registered Expectations (`EXPECT_M190.md` @ `0693212a8`)
- **E1 (Theorem deduction & Way A vs Way B drop):** Predicted `1–2` theorem/inconsistency drops in Way A (`12–15`) and `2–4` drops in Way B (`10–13`). **Observed:** Exact `1` theorem drop (`Line 12 -> 0`, giving **`13`** in Way A) and `2` bundled / `4–5` atomic drops in Way B (giving **`12`** bundled / **`15–16`** atomic).
- **E2 (`Another world` & *not shown*):** Predicted $N \ge 7$, `1`-family, `6`-family, `SU(4)xU(1)`, and alternative arenas would block collapse. **Observed:** Confirmed, **plus** we caught the sharper `B2094` (`T^6 = 1` chiral 1-family world) obstruction specifically blocking Line 8b from collapsing even under Way B!
- **E3 & E4 (Symmetric Plain 4D & Rule 3/4):** Predicted `THE_ARGUMENT.md` stays `+1` to `+5` choices longer than Plain 4D with `0 of 19` free SM numbers derived. **Observed:** **`+4`** (Way A) / **`+3`** (`+2` with `24`-field priced) (Way B) bundled vs. Plain 4D `SU(5)` (`+7` / `+4` atomic), `0 of 19`.

0 of 19.
