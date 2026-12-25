# Pre-Registered Expectations for M153 (Committed Unread)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M153` (`origin/main` @ `5cd4d920e`, `P-904`, `B2085`, strict count)
- **Status at commit:** `5cd4d920e` and `B2085` UNFETCHED and UNREAD; `B2085/verification/sealed/` will remain STRICTLY UNREAD until our final count is committed and pushed.
- **Guardrail:** Strictly `0 of 19` (no empirical data; every sentence someone could refuse while accepting all others is `1` choice).

## Pre-Registered Hypotheses (Before Reading `B2085`)

1. **Structural Prediction on `B2085` (One Algebra with a Law and a Measure; Matter = Deformations):**
   - `B2085` combines $\Omega^*(N)$ (forms on the closed odd history) and $\Lambda^*(\mathbb{C}^N)$ ($N$ Grassmann letters) into one exterior/graded algebra $\mathcal{A}$, equips it with a "law" (product/differential) and a "measure" (metric/inner product/volume form), and defines matter as infinitesimal deformations preserving both — aiming to recover `B2080`'s 3 zero-mode waves (eliminating `E14` + `three`) and possibly absorb `E10` (`Lambda^*`), `E19` (history's own spin), and/or `E09` (group of the index).
   - **Expected strict-count catches (every refusable sentence = `1` choice):**
     1. **Gluing real $\Omega^*(N)$ and complex $\Lambda^*(\mathbb{C}^N)$ into one algebra** (`M139` catch): refusable separately from having forms on $N$ and having an $N$-letter index.
     2. **"With a law and a measure":** each is an independent structure someone can accept/refuse separately (metric/measure on $N$ + Hermitian metric/volume form on $\mathbb{C}^N$; differential/algebra law).
     3. **"Matter is what can change in it while both stand":** a separate choice defining matter as deformations (and if restricted to one grading / even half, `E07` is still paid unless proved forced).
     4. **"No axis" (`B2076`/`B2080` requirement):** mandatory to get `3` waves instead of `4` or `1` — `1` explicit choice (cannot be smuggled in free, as in `M147`/`M148`).
     5. **4D spin & gauging still owed:** Deformations of a 3D + internal algebra do not create 4D Lorentzian spinors (`E18` stays!) and do not by themselves turn a symmetry group into a dynamical 7D gauge field (`E09` stays unless explicitly derived; `E20`, `E21`, `E22`, `E16`, `E17` stay!).
   - **Expected count for Closed-History Board + `B2085`:** Likely **`14 + 0` to `17 + 0`** (trading the whole number `three` for `0` to `+3` net choices relative to the current `14 + 1` board — expected to be roughly **tied or longer** in choice count, e.g. **`15 + 0` or `16 + 0`** strictly, with a generous reading possibly `14 + 0`).

2. **Expected Count for Plain Theory by the Very Same Rules:**
   - Current baseline (`B2082`/`B2083`): Plain $SU(N)$ stands at **`9 + 1`** (or **`10 + 1`** without `B2083`'s bundling rule).
   - Applying `B2085`'s exact same "algebra + law + measure" compression to $\Lambda^*(\mathbb{C}^N)$ alone (no history) gives the plain theory every internal saving that `B2085` gets (e.g. if the measure on $\Lambda^*(\mathbb{C}^N)$ gives $SU(N)$ and `E10` together), while STILL avoiding all history-only lines (`E01`, `E02`, `E03`, `E16`, `"no axis"`, and the real+complex gluing) at the sole cost of keeping `E14 + three`!
   - **Expected count for Plain Theory by the same rules:** Likely **`8 + 1` to `10 + 1`** — leaving the closed-history board + `B2085` still **`4` to `7` choices longer** (for `1` whole number saved: `three`), i.e., paying `5+` extra choices to buy `1` whole number.

## Verification Plan After Reading `B2085`

- Fetch `origin/main` (`5cd4d920e`) and read `B2085/FINDINGS.md` (and `B2083/FINDINGS.md` / `B2082/FINDINGS.md` if needed for exact comparison of plain-theory rules) — **STRICTLY DO NOT OPEN `B2085/verification/sealed/`** (or any other `sealed/` file).
- Independently verify every mathematical claim used by `B2085`'s theorem in a standalone script `m153_audit.py` (exact dimensions, deformation/derivation spaces of $\Omega^*(N) \otimes \Lambda^*(\mathbb{C}^N)$, what the law + measure fix vs. leave free, and whether any hidden choice is smuggled into the theorem hypotheses).
- Produce line-by-line strict refutability tables for BOTH (1) Closed-History Board + `B2085` and (2) Plain Theory by the exact same rules, giving both strict and generous counts wherever a line can be read two ways and stating explicitly which number `agy-002` signs.
