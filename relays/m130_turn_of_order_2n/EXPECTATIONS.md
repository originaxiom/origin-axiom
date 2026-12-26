# Pre-Registered Expectations — Card M130: A Turn That Is Nothing Only When Done More Often (Blind, P-936, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M130` (blind, `P-936`, strictly data-free, `0 of 19`; only `B2091` from prior commit `48339bff7` was read; main's sealed answers `985e3cec...` and `36f84eba...` were NOT read)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M130`.

## Setup

At a special point $p_0$ of a closed odd history with an axis of order $n \ge 1$, the turn $T$ acts on the three space directions by the rotoreflection $T_x = -R(2\pi/n)$ with eigenvalues $(-1, -\zeta, -\zeta^{-1})$ ($\zeta = e^{2\pi i / n}$, $\det T_x = -1$, $T_x^{2n} = I_3$), and on the five letters by any diagonalizable unitary $T_\theta = \operatorname{diag}(\lambda_1, \dots, \lambda_5)$ that closes ($T_\theta^{2n} = I_5$, i.e. $\lambda_a \in \mu_{2n}$). The measure $\mathrm{vol}_3 \wedge d^5\theta$ stands on the history itself iff $\det(T_\theta) = \prod_{a=1}^5 \lambda_a = -1$.

On the odd changes of places $\mathcal{L}_K$ at $p_0$, $\Lambda^{\text{even}}(\mathbb{C}^5)$ pairs with odd form degrees (Right-handed) and $\Lambda^{\text{odd}}(\mathbb{C}^5)$ pairs with even form degrees (Left-handed, exact CPT/charge conjugates of the Right sector since $\det T_x = \det T_\theta = -1$). Because `B2085`/`B2091` can be evaluated at the point on three natural space sectors of $T_x$:
- **Sector A (Full point odd place changes, $\Omega^{\text{odd}} \otimes TX_1$ [dim `12` Right] & $\Omega^{\text{even}} \otimes TX_1$ [dim `12` Left]):** $T_x$ Right eigenvalues $\{+1^4, \zeta^3, \zeta^{-3}, \zeta^2, \zeta^{-2}\}$;
- **Sector B (Degree 1/2 standing sector, $\Omega^1 \otimes TX_1$ [dim `9` Right] & $\Omega^2 \otimes TX_1$ [dim `9` Left]):** $T_x$ Right eigenvalues $\{+1^3, \zeta^2, \zeta^{-2}, \zeta^2, \zeta^{-2}\}$;
- **Sector C (Minimal 3-direction sector, $V_1^+ = \Omega^3 \otimes TX_1$ [dim `3` Right] & $V_1^- = \Omega^0 \otimes TX_1$ [dim `3` Left]):** $T_x$ Right eigenvalues $\{+1, \zeta, \zeta^{-1}\}$;

we will solve **all three sectors exhaustively** across $n = 1, \dots, 12$ and prove the general-$n$ classification analytically!

## Pre-Registered Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Q1 & Q2 — Exhaustive 4D anomaly-free ways for each $n$, with force left and multiplicities):**
  - Checking ALL perturbative anomalies ($\operatorname{Tr}(X^3) = 0$ and $\operatorname{Tr}(X) = 0$ for all traceless $X$ in the centralizer $\mathfrak{h} \subset \mathfrak{su}(5)$ of $T_\theta$) plus Witten's global $\mathrm{SU}(2)$ anomaly:
  - **$n = 1$:** Only $T_\theta = (-1)^5$ (force $\mathrm{SU}(5)$), reproducing `B2091` (`12` / `9` / `3` copies of one chiral generation in Sectors A / B / C, or half with reality condition).
  - **$n = 2$ ($\zeta = -1$):** In Sector A (`{+1: 6, -1: 6}`), equal multiplicities for $+1$ and $-1$ allow `(-1)^5` ($\mathrm{SU}(5)$), `(-1,-1,-1,+1,+1)` ($S(\mathrm{U}(3)\times\mathrm{U}(2))$), and `(-1,+1,+1,+1,+1)` ($S(\mathrm{U}(4)\times\mathrm{U}(1))$), each with `6` generations; in Sector B (`{+1: 5, -1: 4}`) and Sector C (`{+1: 1, -1: 2}`), unequal multiplicities kill `(-1,-1,-1,+1,+1)` and `(-1,+1,+1,+1,+1)`, leaving ONLY `(-1)^5` ($\mathrm{SU}(5)$) (plus any vector-like solutions we will check exhaustively!).
  - **$n = 3$ ($\zeta = \omega$):** Because $\omega^2 = \omega^{-1}$, ALL THREE cube roots $\{+1, \omega, \omega^2\}$ have **EXACTLY EQUAL** multiplicity in EVERY sector (`4,4,4` in Sector A; **`3,3,3`** in Sector B; **`1,1,1`** in Sector C)! Thus ALL FOUR $-\mu_3$ partitions with $\det = -1$ survive anomaly-free with complete generations:
    1. `(-1)^5` $\to \mathrm{SU}(5)$,
    2. **`(-\omega, -\omega, -\omega, -1, -1)`** $\to$ **$S(\mathrm{U}(3) \times \mathrm{U}(2))$ (SM force!)**,
    3. `(-\omega, -\omega^2, -1, -1, -1)` $\to S(\mathrm{U}(3) \times \mathrm{U}(1)^2)$,
    4. `(-\omega, -\omega, -\omega^2, -\omega^2, -1)` $\to S(\mathrm{U}(2) \times \mathrm{U}(2) \times \mathrm{U}(1))$.
  - **Pass / Fail for E1:** PASS if exhaustive enumeration of all $T_\theta \in \mu_{2n}^5$ ($\det = -1$) confirms the exact solution lists for $n = 1, 2, 3$ across Sectors A, B, C (and uncovers any additional chiral or vector-like solutions cleanly).

- **E2 (Q3 — General-$n$ theorem for ALL $n \ge 1$):**
  - We predict that for **$n \ge 4$**:
    - In **Sectors A and B**, the `+1` multiplicity strictly exceeds the `\zeta` and `\zeta^2` multiplicities (`4 > 3 > 1` in A; `3 > 2 > 1` in B), killing `(-\zeta, -\zeta^{-1}, -1, -1, -1)` (nonzero $\mathrm{SU}(3)^3$ anomaly $2(b - a) \neq 0$) and killing `(-\omega)^3(-1)^2` even when $3 \mid n$ ($n = 6, 9, \dots$)! Thus we predict **$n = 3$ is UNIQUE among all odd $n$ (and all $n$ in Sectors B & C!) for producing the Standard Model force $S(\mathrm{U}(3) \times \mathrm{U}(2))$ with chiral generations**!
    - In **Sector C** (`+1: 1, \zeta: 1, \zeta^{-1}: 1`), `(-\zeta, -\zeta^{-1}, -1, -1, -1)` ($S(\mathrm{U}(3) \times \mathrm{U}(1)^2)$) survives at EVERY $n \ge 3$ with `1` generation, while `(-\omega)^3 (-1)^2` STILL survives ONLY at $n = 3$!
    - We will test exhaustively for $n = 1 \dots 12$ AND prove the exact general-$n$ theorem for ALL $n \ge 1$!
  - **Pass / Fail for E2:** PASS if exhaustive search for $n = 1 \dots 12$ matches an exact closed-form classification valid for every $n \ge 1$.

- **E3 (Q4 — Sorting of changes and things):**
  - For **odd $n$** and every solution with all 5 letter eigenvalues in $-\mu_n$ (including $n = 1$ and all four $-\mu_3$ solutions at $n = 3$!), `-1 \notin \mu_n` separates parity from $\mu_n$, so **$T$ STILL sorts everything identically to `B2091`**: ONLY odd place changes stand (`0` even place changes), ONLY even letter changes stand (`0` odd letter changes), and **ZERO odd things stand** (no thing can be matter!).
  - For **even $n$** (since $-1 \in \mu_n$) or any solution mixing $+\mu_n$ and $-\mu_n$, this sorting **BREAKS** (even place changes, odd letter changes, and odd things stand!).
  - **Pass / Fail for E3:** PASS if explicit matrix count of standing states in $\Lambda^\bullet \otimes \Lambda^\bullet$, $\Omega^\bullet \otimes TX_1 \otimes \Lambda^\bullet$, and $\Omega^\bullet \otimes S(0|5)$ confirms `0` odd things, `0` even place changes, and `0` odd letter changes for every odd-$n$ $-\mu_n$ solution, and nonzero leakage for even $n$ and mixed-sign solutions.

- **E4 (Q5 — Other numbers of further dimensions $D = 2, 4, 6, 8, 10, 12$):**
  - Every complete-generation chiral solution (such as $n = 1$ $\mathrm{SU}(5)$ and all four $-\mu_3$ solutions at $n = 3$) has anomaly polynomial proportional to $\operatorname{ch}(\Lambda^{\text{even}}(\mathbf{5})) = \frac{1}{2}\prod_{a=1}^5 (1 - e^{x_a})$, which vanishes **ONLY at $D = 4$** (`0` solutions in $D \equiv 2 \pmod 4$ and $D = 8, 12, \dots$). Any vector-like solution (if one exists) can survive in all even $D$ or $D = 4m$.
  - **Pass / Fail for E4:** PASS if exact degree-$(D/2+1)$ Chern-character check across $D = 2, 4, 6, 8, 10, 12$ confirms $D = 4$ uniqueness for all chiral solutions and tabulates any vector-like higher-$D$ survivors.

- **E5 (Q6 — Cost beside `B2091` and `B2093`, and what is lost):**
  - At $n = 3$, one turn $T$ of order `6` unifies `B2091`'s odd/even sorting with `B2093`'s threefold `3+2` split (and keeps zero-triality doublet–triplet splitting on $S(0|5)$ scalars!). What is lost / paid: (i) must choose axis order $n = 3$ (losing all no-axis histories including `(LP)^3` and `LP` and the universal `B2080` `3`-generation theorem!), (ii) must still pick `(3, 2)` among the `4` surviving $-\mu_3$ partitions at $n = 3$, and (iii) in the minimal 3-direction sector (Sector C), multiplicity drops from `3` generations to **`1`**!
  - **Pass / Fail for E5:** PASS if all claims are substantiated directly by E1–E4.

- **E6 (Strict scope — `0 of 19`):** Strictly blind, data-free, zero empirical numbers, sealed files untouched.
