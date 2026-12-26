# Pre-Registered Expectations — Card M137: How Many Numbers Stay Free If All Five Letters Are Turned (Blind, B2098, P-933, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M137` (blind, `B2098, P-933`, strictly data-free, `0 of 19`; main's sealed count `57e448b1...` was **not** read, and `B2098` itself has not been opened yet)
- **Pre-registration rule:** Committed and pushed **before** reading `B2098` or writing/running any code for `M137`.

## Field List Stated in `Card M137` (`B2091` Third Way: All Five Letters Turned)

- **Force:** $\mathrm{SU}(5)$ (`g_5, \theta_5` = `2` raw gauge parameters).
- **Matter:** `3 × (1 + 10 + 5bar)` (`48` Weyl states, one hand, Majorana-identified from all `32` products).
- **Scalars ("what moves a letter", `129` states, NO neutral scalars `1`!):**
  - Real: `1 × 24` (`24` real dof, on the constant).
  - Complex: `1 × 40bar` (on the constant) + `1 × 5bar`, `1 × 45`, `1 × 15bar` (on the volume) = `105` complex (`210` real dof); total $\dim V_{\mathbb{R}} = 234$.
  - **Zero** neutral scalars (`0` tadpoles, no real-vs-complex neutral ambiguity!).

## Pre-Registered Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Q1 — Exact 4D $\mathrm{SU}(5)$ book parameter count under `M126` / `B2089` rules):**
  - Fermion masses: `6` complex (`12` real) for `3 × 1` ($\nu^c$).
  - Yukawas (`2` of matter + `1` scalar): dramatically **fewer** than `M126`'s `126` / `168` because every scalar species has multiplicity `1` (no `3`-copy or `4`-copy multiplicities): specifically `24` (`5bar`) + `12` (`45`) + `6` (`15bar`) + `0` (`24`) + `0` (`40bar`) = **`42` complex (`84` real)**!
  - Renaming group $G_F = \mathrm{U}(3)^3 \times \mathrm{O}(1)_{24} \times \mathrm{U}(1)^4$ has `dim = 27 + 0 + 4 = 31`, with **`0` unbroken** continuous symmetries (`names = 31` broken; $\theta_5$ stays physical).
  - Because `pot[1] = 0` and every scalar species has multiplicity `1` (eliminating `3^4 = 81` multiplicity blow-up on `5, 10bar`), the total free parameter count will be **substantially LOWER than `M126`'s `1,693` and `2,618`** — still in the **hundreds** (likely `~300`–`1,200`, dominated by quartics of `40bar, 45, 24, 15bar, 5bar`), verified by exact Weyl-$S_5$ Polya–Molien integration AND independent multinomial species-by-species cross-check!
  - **Pass / Fail for E1:** PASS if calibration reproduces `B2089`'s `[23, 4, 1693, 2546, 2618, 3726]` identically, multinomial cross-check matches to the exact integer, `fmass = 6c`, `yuk = 42c`, `pot[1] = 0`, `names = 31`, and total free numbers are strictly below `1,693`.

- **E2 (Q2 — Laws $d + X$ beside $d$ left invariant by $T = (-I_3;\; -I_5)$, on both constant and volume):**
  - Because $T$ flips **every** odd generator (`dx_1, dx_2, dx_3` AND `\theta_1, \dots, \theta_5`), on any letter derivation $\omega_{\text{deg}} \otimes \theta^k \partial_a$, the $T$-eigenvalue equals $(-1)^{\text{deg} + k - 1} = (-1)^{\text{total parity}}$ (`B2091` Theorem 2!).
  - Therefore **EVERY odd letter derivation** has $T = -1$ and is **killed**:
    - On the **constant** ($S_0 \oplus S_2 \oplus S_4$, `65` dim): **`0`** survive!
    - On the **volume** ($\mathrm{vol}_3 \otimes (S_1 \oplus S_3)$, `64` dim): **`0`** survive!
  - Hence **$d$ stands completely alone**: **`0` laws beside $d$, `0` numbers** — both keeping the degree and without keeping the degree, both on the constant and on the volume!
  - **Pass / Fail for E2:** PASS if exact mod-$P$ check confirms `dim(T-invariant odd letter derivations on constant) == 0` and `dim(T-invariant odd letter derivations on volume) == 0`.

- **E3 (Q3 — Effect of a sign on the two records carried by two of the five letters):**
  - **On Q2 (history's own language):** **NO CHANGE — still `0` laws beside $d$ and `0` numbers!** Since $T = (-I_3; -I_5)$ already leaves `0` odd letter derivations (on both constant and volume), adding a commuting $\mathbb{Z}_2$ sign on the two records cannot create any new $T$-invariant law beside $d$ (`0` remains `0`!).
  - **On Q1 (language of books):** **YES, IT CHANGES THE BOOK COUNT DRAMATICALLY** — because parting the force from $\mathrm{SU}(5)$ (`24`) to $G_{\text{SM}} = \mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)_Y$ (`12`) shatters the `5` $\mathrm{SU}(5)$ scalar multiplets into separate $G_{\text{SM}}$ irreps (and increases gauge parameters from `2` to `5`):
    - If **all `129` scalars** remain as 4D fields under $G_{\text{SM}}$ (`22` SM species), the count **explodes** into the **tens of thousands** (far above Q1's $\mathrm{SU}(5)$ count)!
    - If **only the `65` record-even scalars** (`12` force adjoints + `53` others; `12` SM species) stand on the constant/volume while the `64` record-odd scalars (including all Higgs-charge doublets `(1,2)_{\pm 3}`) are projected out/heavy on the records, the count is a distinct intermediate $G_{\text{SM}}$ number (computed exactly for both `65` and `53` scalars, plus checking `B2098`'s exact rule on which scalars/matter survive the record sign!).
  - **Pass / Fail for E3:** PASS if Q2 stays exactly `0`, and Q1 under $G_{\text{SM}}$ (both all-`129` and record-even-`65` / `B2098`'s exact surviving list) is computed to the exact integer with multinomial cross-check and differs sharply from Q1's $\mathrm{SU}(5)$ count.

- **E4 (Strict blindness & scope — `0 of 19`):** Strictly data-free, zero empirical inputs, sealed `57e448b1...` untouched.
