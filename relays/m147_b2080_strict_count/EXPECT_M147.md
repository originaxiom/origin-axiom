# EXPECT_M147 — Pre-Registered Strict Count Expectations for `B2080` §4 (`P-904`, `P-920`)

**Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
**Target:** `B2080`, section 4 (`origin/main` @ `e19b87a7e`) — strict count of the proposed board replacement (*"matter is a change of the history's lengths and the whole is empty space"*).
**Status at time of writing:** **STRICTLY UNREAD** (`origin/main` NOT yet fetched past `0dd8b96b0`; `B2080` NOT opened).
**Current baseline board (`M144`, row 2263):** `16` choices (`E01`–`E10`, `E12`–`E17`) and `1` whole number (`three`, with `E14`).
**Data discipline:** Strictly `0 of 19` (zero empirical data).

---

## Pre-Registered Strict-Accounting Expectations & Hostile Probes

### 1. "Matter Is a Change of the History's Lengths" — Cost & Hidden Whole Numbers
- **Likely multi-choice bundle, NOT one free choice:**
  - Saying "matter is a change" AND specifying *of the history's lengths* (metric/frame/tangent directions $TN$, rather than connection, gauge field, volume form, or topology) already bundles **(a) a metric/lengths structure on the 3D history** (which Frame E previously did NOT put in on the 3D space — only `E06` put lengths in the *further* dimensions!), **(b) matter is a linear perturbation of that structure**, and **(c) bridging bosonic metric perturbations $\delta g_{ij} \in S^2 T^*N$ (`6` real components, 2nd-order Lichnerowicz operator) to fermionic chiral 1st-order fields (`24`-component forms-with-a-direction $\Omega^*(N; TN)$ of `B2076`, or spin-3/2 / Rarita–Schwinger)!**
  - Unless `B2080` proves a genuine canonical isomorphism without extra choices, turning "a change of lengths" into `B2076`'s `(0,1) + (1,2)` chiral 1st-order field still owes `E04` (forms) and `E05` (chiral parity half), OR charges separate choices for *(i) matter is a variation*, *(ii) of the lengths/frame*, and *(iii) carried as chiral forms / 1st-order spinor-vector*.
- **Hidden whole number (`1` vs `2` / representation pick):**
  - Linearization (first variation / tangent vector to the space of metrics) is canonical in differential geometry, *however*, getting the net index **`3`** depends specifically on carrying **one** direction (`TN`, first variation, `24` components) rather than `0` directions ($\Omega^*$, hand `1`) or `2` directions ($\Omega^* \otimes S^2 TN$, hand `6`, or $TN^{\otimes 2}$, hand `9`). I will inspect strictly whether "one change (first-order linear variation)" is genuinely a canonical structural choice (0 whole numbers, 1+ choices) or hides the integer `1` / `3` / `24`.
  - **Reducibility catch (`B2076`, `sm3`):** Even if "a change of lengths" yields $\Omega^*(N; TN) = (0,1) \oplus (1,2)$, its index `3 = 1 + 2` is **reducible** (one conformal/trace generation + two traceless generations — NOT three identical copies!). I will check whether `B2080` actually gets three identical copies or hides a mismatch with `E14`.

### 2. "Empty Space" — Cost, Takeover from `E15`, and Debt to `E06`, `E16`, `E17`
- **Is "empty space" one choice?**
  - **Doubtful — likely at least TWO choices (or one choice + a continuous parameter `0`):**
    1. **Dynamical vacuum equation (Ricci-flatness / Einstein equation $R_{MN} = 0$)** on the 3D+further space (previously Frame E had no gravitational field equation at all!).
    2. **Zero cosmological constant ($\Lambda = 0$):** Pure empty Einstein space with $\Lambda \neq 0$ ($R_{MN} = \Lambda g_{MN}$) admits all **hyperbolic** closed histories ($\Lambda < 0$, infinitely many levels, NOT just flat `F` and `F^3`!). Setting $\Lambda = 0$ (Ricci-flat, forcing flat 3D histories via `B2068`) is a genuine extra condition (a continuous dial fixed to `0`, or a second choice *"no cosmological constant / Ricci-flat"*).
- **Takeover from `E15`:**
  - If Ricci-flatness forces the 3D closed history to be flat (`B2068`), only `F` ($n = 3$) and `F^3` ($n = 1$) survive — both have own level `5`! That *would* take over `E15`'s selection of level `5` (provided $\Lambda = 0$ is paid for AND the 3D space is genuinely forced flat rather than merely a warped/flux/Einstein compactification!).
- **Debt to `E06`, `E16`, `E17`:**
  - **`E06` STILL REQUIRED:** Empty space does not supply further dimensions, Lorentzian signature, or spin in them (`B2075` still needs `E06`).
  - **`E16` STILL REQUIRED (CRITICAL CATCH!):** Classical vacuum ($T_{MN} = 0$, $F_{MN} = 0$) implies **flat** gauge fields (`S01`), **NOT** trivial holonomy (`E16`, $V_T = I_5$)! A non-trivial flat Wilson line ($V_T \neq I_5$, such as the 2D `4+1` solutions of `B2075` §1a or the 6D `P_{3+2}` solution of `B2078`) has **identically zero classical stress-energy $T_{MN} \equiv 0$**, so it IS classically empty space! Therefore "empty space" does **NOT** replace `E16`!
  - **`E17` STILL REQUIRED (CRITICAL CATCH!):** Extra massless fermion species or a Green–Schwarz 2-form $B_2$ set to its vacuum value ($\psi = 0, H_3 = d B_2 = 0$) ALSO have $T_{MN} \equiv 0$ (classically empty space!), yet their existence in the theory changes the quantum anomaly cancellation (`B2078`). Therefore "empty space" does **NOT** replace `E17`!

### 3. "No Axis": Free with Empty Space, or One More Because of the Strands?
- **Strong pre-registered expectation: NOT FREE — AT LEAST `+1` CHOICE (OR DIRECT CONTRADICTION WITH `E12`–`E13`)!**
  - A cone axis of order $n \ge 2$ is a codimension-2 singular line carrying a distributional Ricci-curvature source (cone defect $2\pi(1 - 1/n)$), so pure vacuum $R_{MN} = 0$ everywhere forbids it.
  - **HOWEVER**, `E12`–`E13` (*reading the history up to the half-turn `h`*, `B2074`) creates **1 to 3 codimension-2 singular half-turn lines (the strands of the closed 3-braid; on `F^3`, three singular lines in `Ibca`)** with cone angle $\pi$ ($n = 2$), which carry the **exact same kind of codimension-2 distributional Ricci curvature source!**
  - Therefore "empty space" cannot forbid the closing cone axis for free while keeping `E12`–`E13`'s half-turn strands: either you ban all codim-2 singularities (breaking `E12`–`E13`), or you add an explicit exemption rule (*"empty space upstairs before dividing by $h$"* / *"strands allowed, closing axis forbidden"*), which costs **`+1` choice** (making "no axis" NOT free!).
  - Additionally, note our `M131` quantum catch: even $n = 1$ leaves two isolated $\mathbb{R}^3/\pm 1$ special points (`E03`) that are only classically Ricci-flat (inducing 1-loop 3-brane tension).

### 4. Other Lines Changing Price (Up or Down)
- I will audit every single line `E01`–`E17` for hidden price changes, especially:
  - **Interaction of `E12`–`E13` (half-turn $h$) with "change of lengths" / $\Omega^*(N; TN)$:** Check whether the half-turn $h$ (which acts with eigenvalues `(+1, -1, -1)` on $TN$ near each strand!) preserves the net index `3` or changes it, and whether it acts cleanly on the `(0,1) + (1,2)` pieces.
  - **Moduli / continuous numbers on `F^3`:** Remember `B2064` & `B2073`: on flat `F^3` (`Pbca`), the 3 cell edge lengths are **FREE** (2 continuous dimensionless ratios + overall scale, unlike curved histories in `B2073`/`B2079`)! Check whether selecting flat `F^3` reintroduces continuous free moduli that curved histories didn't have, or how `B2080` prices that.
  - **Whether `E04` / `E05` / `E07`–`E10` / `E14` / `E15` genuinely drop or merely get re-worded.**

### 5. Overall Count Verdict Criterion
- I will compute the strict total `(choices, whole numbers)` without rounding down or crediting trades as savings. If the honest count is $\ge (16, 1)$ (or trades `1` whole number for $\ge 1$ new choice / hidden debt without shortening the board), I will state that plainly.
