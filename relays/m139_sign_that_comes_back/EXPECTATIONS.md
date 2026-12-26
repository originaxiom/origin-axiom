# Pre-Registered Expectations — Card M139: A Sign That Comes Back (Blind, P-941, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M139` (blind, `P-941`, strictly data-free, `0 of 19`; main's sealed note `75d0ed8c...` was **not** read, and `sm3`'s `M59` has been kept strictly closed as instructed!)
- **Pre-registration rule:** Committed and pushed **before** checking `B2080`/`B2087` details or writing/running any code for `M139`.

## Pre-Registered Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Q1 — Return period $k$ of the three non-trivial signs $\mathbb{F}_2^2 \setminus \{0\} = \{(1,0), (0,1), (1,1)\}$ across all closed odd runs $M_w \in \mathrm{GL}_2(\mathbb{Z})$, $\det M_w = -1$):**
  - The action on the `3` signs factors through $\mathrm{GL}_2(\mathbb{Z}) \to \mathrm{GL}_2(\mathbb{F}_2) \cong S_3$, whose three conjugacy classes are completely separated by $\operatorname{tr}(M_w) \pmod 2$ and $M_w \equiv I_2 \pmod 2$:
    1. **$M_w \equiv I_2 \pmod 2$ ($\operatorname{tr}$ even, order `1` in $S_3$, e.g. `(LP)^3`):** **all `3` signs stand alone** (return after **`1`** run).
    2. **$M_w \not\equiv I_2 \pmod 2$, $\operatorname{tr}(M_w)$ even (order `2` transposition in $S_3$, e.g. $P$, $L^2 P$):** **`1` sign stands alone** (returns after **`1`** run), while the other **`2` signs swap** and come back after **`2`** runs (note: `2` runs is an **even** run, $\det(M_w^2) = +1$, so those `2` signs never return on an odd multiple of runs!).
    3. **$\operatorname{tr}(M_w)$ odd (order `3` `3`-cycle in $S_3$, e.g. the single tick $LP$):** **`0` signs stand alone**; all `3` signs form one `3`-cycle and come back after **`3`** runs (still an **odd** run, $\det(M_w^3) = -1$!).
  - **Pass / Fail for E1:** PASS if exhaustive verification over all closed odd runs up to $N = 14$ confirms the exact partition by $\mathrm{GL}_2(\mathbb{F}_2)$ conjugacy class (`k in {1, 2, 3}`, with `k = 1` iff $\operatorname{tr}$ even and `k = 3` iff $\operatorname{tr}$ odd).

- **E2 (Q2 — Axis order $d'$ and exact net whole families of one hand when closing at return period $k$, including the single tick $LP$):**
  - The homomorphism $\mathrm{GL}_2(\mathbb{Z}) \to O \cong S_4$ factors onto $\mathrm{GL}_2(\mathbb{F}_2) \cong S_3 = S_4 / V_4$, so the `5` conjugacy classes of $S_4$ (`d in {1, 2_{V_4}, 2_{\text{tr}}, 3, 4}`) map to the `3` classes of $S_3$ as:
    - $d = 1 \implies k = 1$, closing axis **$d' = 1$ (no axis)** $\implies$ **`3` net whole families**!
    - $d = 3$ (including **the single tick $LP$**!) $\implies k = 3$, and $U(w)^3 = \pm I_2 \implies$ closing axis **$d' = 1$ (no axis!!)** (closing at `(LP)^3` = three ticks!) $\implies$ **exact `3` net whole families on the single tick!**
    - $d = 4$ (e.g. $L^2 P$) $\implies$ for the `1` fixed sign (`k = 1`), closing axis **$d' = 4$ (axis of order `4`)** $\implies$ **`1` net whole family** (from $\frac{1}{2}(4\operatorname{sgn}\cos(\pi/d') + 2\operatorname{sgn}\cos(3\pi/d'))$ — we will verify the exact index both with and without the sign on the records!); for the `2` swapped signs (`k = 2`), $\det(M_w^2) = +1$ (even run) and $d' = 2$.
    - $d = 2$ (both $V_4$ and transpositions) $\implies$ at `k = 1`, closing axis **$d' = 2$ (axis of order `2`)** $\implies$ **`0` net families** (on the wall, $\cos(\pi/2) = 0$!).
  - **Pass / Fail for E2:** PASS if exact `2O` / $S_4$ + spectral/index verification over all closed odd runs confirms the exact table of $(d, k) \mapsto (d', N_{\text{fam}})$, specifically `k = 3`, `d' = 1` (no axis), and `3` net families on the single tick `LP`.

- **E3 (Q3 — Can the letters turn with the axis there, and does matter hear it?):**
  - At **$d' = 1$** (`d = 1` at `k = 1`, and **`d = 3` [including the single tick `LP`] at `k = 3`**): there is **no axis** (`d' = 1`), so there is no axis for the letters to turn with (only the order-`2` turn $T$, which acts as $-I_5$ on all `5` letters).
  - At **$d' = 4$** (`d = 4` at `k = 1`, axis of order `4`): we will test every possible order-`4` (and order-`2`) action of the axis on the `5` letters; we expect that because `4` is even (unlike `B2094`'s odd order `3`!), turning letters with an order-`4` axis either breaks chiral anomaly cancellation / introduces mirror images (`B2098` §4) or, if acting trivially/centrally on the letters, reduces to `d' = 4` (`1` family, with matter hearing the sign/phase!).
  - **Pass / Fail for E3:** PASS if exact anomaly and chirality-sum verification across all axis actions at $d' = 1, 2, 4$ (and checking `k = 3` deck shift on `LP`) settles both parts of Q3 cleanly.

- **E4 (Q4 — Is there a closed odd run for which it does not work?):**
  - **YES!** Every closed odd run of **order `d = 2` in $S_4$** (both double transpositions in $V_4$, e.g. $L^2 (LP)^3$, and single transpositions, e.g. $P$) fails: at `k = 1` (fixed sign) it has axis order $d' = 2$ giving **`0` net families** (on the wall, $S = 0$), and for transpositions at `k = 2` (swapped pair) $w^2$ is an **even** run ($\det M_w^2 = +1$, no odd turn!).
  - **Pass / Fail for E4:** PASS if explicit enumeration of all closed odd runs up to $N = 14$ confirms that precisely the `d = 2` runs in $S_4$ fail (`0` net families on every odd return).

- **E5 (Strict blindness & scope — `0 of 19`):** Strictly data-free, zero empirical inputs, sealed `75d0ed8c...` untouched, and `sm3`'s `M59` untouched.
