# REPORT_M147 — Strict Scoreboard Count of `B2080` §4 (`P-904`, `P-920`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Target:** `B2080`, section 4 (`origin/main` @ `e19b87a7e`) — strict count of the proposed board if *"matter is a change of the history's lengths and the whole is empty space"*.
- **Pre-registration:** [`EXPECT_M147.md`](./EXPECT_M147.md) committed **strictly unread** at `2b5cfd1cd` (SHA-256 `f8ba029f24a8e140d75d8586a987ee403316b6cd9f836b0914046bae93f4a1f9`) prior to fetching `e19b87a7e` or opening `B2080`.
- **Standalone verification:** [`m147_audit.py`](./m147_audit.py) / [`m147_audit_run.txt`](./m147_audit_run.txt) (exit code `0`, `< 1e-14`).
- **Baseline board (`M144`, row `2263`):** **`16` choices** (`E01`–`E10`, `E12`–`E17`) and **`1` whole number** (`three`, with `E14`).
- **Data discipline:** Strictly **`0 of 19`** (zero empirical data).

---

## Executive Verdict (Question 5)

**The proposed list is NO SHORTER than the current board — by a strict count it is LONGER:**

- **Current board (`M144`):** **`16` choices and `1` whole number (`three`)**.
- **`B2080` §4 proposal (strict count):** **`18` choices and `0` whole numbers** (or **`17` choices, `0` whole numbers, and `1` continuous parameter** fixed to zero, $\Lambda = 0$; **`19` choices** if unbundling all four exterior-form degrees from the rod-change choice).
- **Even on the most generous reading** (giving *"matter is the full change-complex of the rods"* only `1` choice despite line 99's own rods-vs-lengths distinction), the count is still **`17` choices and `0` whole numbers** — **never `15` or `16`**.
- **Summary of the `3` hidden subsidies that made `main` hope for `15` or `16`:**
  1. Counting *"matter is a change of the history's lengths"* as `1` choice hides the choice of **rods (frames) over lengths alone** (admitted on line 99) and keeps all four exterior-form degrees of `E04` inside it (`+1` to `+2` missed).
  2. Counting *"the whole is empty space"* as `1` choice hides **zero cosmological constant ($\Lambda = 0$, Ricci-flatness)** beside Einstein's gravity equation (`+1` choice or `+1` continuous number fixed to `0` missed).
  3. Hoping *"no axis"* is free with empty space fails directly against `E12`–`E13`'s **three codimension-2 half-turn strands** (`+1` missed).

Per Question 5: **our count is no shorter than the board's, and that is the answer — do NOT replace the board with `B2080` §4's list.**

---

## 1. Line-by-Line Cost of `"matter is a change of the history's lengths"` & Hidden Whole Numbers

1. **It is NOT "the lengths" — line 99 itself admits it is the _rods_ (coframe/orthonormal frame) AND all four exterior-form degrees:**
   - Lengths alone (metric perturbations $\delta g_{ij} \in S^2 T^*N$) form the **Calabi complex** ($3 + 6 + 6 + 3 = \mathbf{18}$ components, **second-order** linearized-curvature operator in the middle), NOT a first-order `B2076` field (verified in `m147_audit.py`).
   - To obtain the `24`-component first-order chiral field $\Omega^*(N; TN)$ ($3 + 9 + 9 + 3 = 24$, verified via explicit $SO(3)$ Casimir $J^2$ decomposition into `(0,1)` [dim 8] $\oplus$ `(1,2)` [dim 16]), you must put in **oriented frames ("rods", including local rotations)** — NOT lengths alone — **and** keep the entire 4-degree exterior-form deformation complex (`deg 0` shifts + `deg 1` rod-changes + `deg 2` torsion/compatibility obstructions + `deg 3` top-form duals), NOT merely the `9`-component rod-change $\Omega^1(TN)$.
   - Moreover, as line 116 itself admits, `E16` sets every gauge field along the history to zero, so unlike string theory's standard embedding $\omega = A$, nothing forces matter to be a geometric variation of the history.
2. **Strict price (avoiding double-counting the 3D metric already paid by "empty space"):**
   - **At least `2` choices** (`+2` replacing `E04` + `E14` + `three`):
     - **New A1 (`1` choice):** *Matter is the full 4-degree deformation complex of a linear change of the space* (keeping `E04`'s four exterior degrees + postulating matter = geometric variation).
     - **New A2 (`1` choice):** *Of the full rods (coframe)* — rather than of the lengths alone (`18`, 2nd-order), of the volume form alone (`8`, hand `1`), or of volume-preserving unimodular rods (`16`, hand `2`).
   - *(Unbundled strict variant: **`3` choices** if separating `E04` [all four exterior degrees], `matter is a change`, and `of the full rods`.)*
3. **Is a whole number hidden in `"one change, and not two"`?**
   - **No extra whole number on top of New A1–A2 — with two sharp qualifications:**
     - In differential geometry, taking a **first-order (linear) variation** (the tangent complex = `1` factor of $TN$) is canonical (differentiation, not an arbitrary integer $k$ picked from $\{1,2,3,\dots\}$). Calling $\Omega^*(N; TN)$ *"the first-order change-complex of the rods"* genuinely earns `0` whole numbers **provided** you honestly pay Choice **New A2** for picking *which* geometric object to vary (*full rods* rather than volume [`1`], unimodular rods [`2`], lengths [`18`, 2nd-order], or symmetric 2-tensor valued forms [`6`]).
     - **Qualification (`1 + 2` reducibility):** Even on `F^3` (`Pbca`), our explicit `24 x 24` matrix check (`m147_audit.py`) confirms that the 3 zero modes ($dx\otimes\partial_x, dy\otimes\partial_y, dz\otimes\partial_z$, all in degree `1`) have $SO(3)$ Casimir $J^2$ eigenvalues **`[0, 6, 6]`** — i.e., **`1` in `(0, 1)` (conformal trace/scale) + `2` in `(1, 2)` (traceless shear)**. They are geometrically alike *only* at the symmetric cubic point $L_x = L_y = L_z$ (which requires invoking 1-loop Casimir energy, §6 #5, while the overall volume runs away), and never alike on `L F F F` or any curved history.

---

## 2. `"the whole is empty space"`: Cost, Takeover from `E15`, and Debt to `E06`, `E16`, `E17`

1. **Is `"the whole is empty space"` ONE choice? NO — it is `2` choices (or `1` choice + `1` continuous parameter $\Lambda = 0$):**
   - **New B1 (`1` choice): Einstein's vacuum gravity law on the whole $(D+3)$-dimensional space** ($G_{MN} + \Lambda g_{MN} = 8\pi G\, T_{MN}$ with $T_{MN} = 0$, introducing both a metric on the 3D history and General Relativity — as §6 #3 admits, *"Gravity has not been on this line. Its law is a premise"*).
   - **New B2 (`1` choice, or `1` continuous parameter fixed to `0`): Zero cosmological constant ($\Lambda = 0$, Ricci-flatness $R_{MN} = 0$):**
     - **Explicit counterexample verified to `< 1e-14` (`m147_audit.py`):** In 7D, the product $\mathrm{AdS}_4(L_4) \times (H^3/\Gamma)(L_3)$ with $L_4 = \sqrt{3/2}\,L_3$ satisfies $R_{\mu\nu} = -\frac{3}{L_4^2} g_{\mu\nu} = -\frac{2}{L_3^2} g_{\mu\nu}$ and $R_{ij} = -\frac{2}{L_3^2} g_{ij}$, solving the vacuum Einstein equation $G_{MN} + \Lambda g_{MN} = 0$ ($T_{MN} = 0$) **identically** with $\Lambda = -5/L_3^2$!
     - Thus **every single hyperbolic closed history** (infinitely many levels, not just level `5`!) is an exact vacuum Einstein solution for $\Lambda < 0$. Empty space ($T_{MN} = 0$) forces flatness (`B2068`) **only** when you separately fix the continuous parameter $\Lambda = 0$ (Ricci-flat)!
2. **What does it take over from `E15`?**
   - **Once both New B1 (Einstein vacuum) and New B2 ($\Lambda = 0$) are paid**, compact 3D Ricci-flatness forces flatness, so `B2068` leaves only `F` ($n = 3$) and `F^3` ($n = 1$), both of **own level `5`** — which *does* take over `E15`'s selection of level `5` (and then `B2075` derives $D = 4$). That replaces `E15` (`1` choice) with `New B1 + New B2` (**`2` choices**, or `1` choice + `1` continuous parameter $\Lambda = 0$ — a net **increase**, not a saving!).
3. **What does it OWE to `E06`, `E16`, and `E17`? ALL THREE — NONE of them can be dropped:**
   - **Owes `E06`:** Empty space supplies neither further dimensions, nor Lorentzian signature, nor spin in them (`B2075` still needs `E06`).
   - **Owes `E16` (*nothing runs along the history*):** A **flat** non-trivial gauge connection ($F_{MN} \equiv 0$ with non-trivial Wilson line $V_T \neq I_5$, such as the 2D `4 + 1` fields of `B2075` §1a or the 6D `P_{3+2}` field of `B2078`) has **identically zero stress-energy $T_{MN} \equiv 0$** — it IS classically empty space! So empty space implies only `S01` ($F = 0$), **NOT** `E16` ($V_T = I_5$). Without `E16`, level `5` (`F^3`) still admits $D = 2$ and $D = 6$ (`B2078`).
   - **Owes `E17` (*nothing else is there*):** Extra massless fermions ($\psi = 0$) or a 6D Green–Schwarz 2-form ($H_3 = d B_2 = 0$) in their vacuum configuration ALSO have **$T_{MN} \equiv 0$** (exact classical empty space!), yet their presence in the spectrum alters the anomaly polynomial and re-opens $D = 6, 8, 12, \dots$. Thus `E17` must stay in full.

---

## 3. `"no axis"`: Free with Empty Space, or One More Because of the Strands?

**Verdict: NOT FREE — `+1` CHOICE (`New C1`), because of `E12`–`E13`'s half-turn strands.**

- On `F` (`P a -3`), the closing axis ($n = 3$) is a codimension-2 singular line with cone deficit angle $4\pi/3$, carrying a distributional Ricci curvature source $\frac{4\pi}{3}\,\delta^{(2)}_{\text{axis}}$ (a 4-brane / cosmic string).
- On `F^3` (`Pbca -> Ibca`), reading the history up to the half-turn `h` (`E12`–`E13`, `B2074`) produces **three codimension-2 singular half-turn strands** ($n = 2$), each with cone deficit angle $\pi$ and distributional Ricci curvature source $\pi\,\delta^{(2)}_{\text{strand}}$ — the **exact same kind** of codimension-2 source!
- Therefore, *"empty space forbids codim-2 creases because they need a source"* **cannot** kill `F`'s closing axis for free while keeping `E12`–`E13`'s three strands on `F^3`. You must explicitly exempt the half-turn strands (i.e., enforce *"empty space upstairs before dividing by $h$"*, banning the closing axis while permitting the strands) — which is unequivocally **`+1` choice (`no axis`)**.
- *(Quantum note, `M131` / `B2080` §6 #3:* even upstairs on `Pbca`, the two isolated $\mathbb{R}^3/\pm 1$ special points are only *classically* Ricci-flat and induce localized 1-loop 3-brane tension — the very same 1-loop level invoked in §6 #5 to prefer equal edges $L_x = L_y = L_z$!)*

---

## 4. Does Any Other Line of the Board Change Its Price (Up or Down)?

- **Zero other lines go down:**
  - `E01` (tick is an act), `E02` (closed history read as a space), `E03` (odd history closes along `T T`, two special points stay), `E05` (one half: hand = parity of degree — still required to cut `24` components into chiral halves!), `E06`, `E07`–`E10` (`SU(5)` exterior algebra & own level), `E12`–`E13` (half-turn split), `E16`, and `E17` ALL stay at `1` choice each (`13` choices total).
- **Two structural side-costs to note on `F^3` (not double-counted into the integer tally below, but real regressions relative to the current board):**
  1. **`E12`–`E13` + `F^3` still forces `B2074` matter doubling (and rules out `P-912`'s rank-2 escape):** Our explicit `24 x 24` check (`m147_audit.py`) verifies that all `3` zero modes of $\Omega^*(T^3; TN)$ on `Pbca` have half-turn eigenvalue **`h = +1`** (`3` $h$-even, `0` $h$-odd). Hence $(Q, L)$ still requires `B2074`'s decoupled doubled matter $\Psi_+ \oplus \Psi_-$ — and because $\operatorname{tr}(F^3) = 4$ has no odd factor, `B2074` §4's irreducible rank-2 bundle (`P-912`, `M140`) does not even exist on `F^3`. (Twisting instead by a `B2071` §5 parity character $\chi_z$ yields `2` shears in deg 1 + `1` top-form in deg 3, which are not edge-length changes.)
  2. **Continuous moduli on flat `F^3`:** Fixing `F^3` reintroduces `3` classical free continuous moduli (the 3 edge lengths = `2` dimensionless shape ratios + overall size), with §6 #5 relying on 1-loop Casimir energy to stabilize the `2` shape ratios while the overall volume runs away — even though 1-loop energy simultaneously breaks classical *"empty space"* at the two special points (`M131`).

---

## 5. Final Line-by-Line Ledger Comparison

| Item | Current board (`M144`) | `B2080` §4 (main's hope) | **Strict count (`agy-002`)** | Why |
|---|---|---|---|---|
| Unchanged (`E01`–`E03`, `E05`–`E10`, `E12`–`E13`, `E16`–`E17`) | `13` | `13` | **`13`** | None of `E05`, `E06`, `E16`, `E17` can drop (see §§2, 4). |
| `E04` + `E14` + `three` $\to$ *"matter is a change of the history's lengths [rods]"* | `2` choices + `1` number | `1` choice + `0` numbers | **`2` choices** (`3` unbundled) + `0` numbers | `1` for full 4-degree deformation complex (`E04` + "is a change") + `1` for *full rods* over lengths (`18`, 2nd-order, line 99), volume (`1`), or unimodular rods (`2`). |
| `E15` $\to$ *"the whole is empty space"* | `1` choice | `1` choice | **`2` choices** (or `1` choice + `1` continuous `0`) | `1` for Einstein gravity + `1` for $\Lambda = 0$ (Ricci-flat; without $\Lambda = 0$, $\mathrm{AdS}_4 \times H^3/\Gamma$ admits all hyperbolic histories!). |
| *"no axis"* | `0` | `0` or `1` | **`1` choice** | Not free with empty space because `E12`–`E13` creates `3` codim-2 half-turn strands (deficit $\pi$ each) on `F^3`. |
| **TOTAL** | **`16` choices + `1` whole number** | `15` or `16` choices + `0` numbers | **`18` choices + `0` whole numbers** *(or `17` + `1` cont. $\Lambda=0$; `19` unbundled)* | **No shorter than the current board (`+2` choices for `-1` whole number, plus strands clash & flat moduli).** |
