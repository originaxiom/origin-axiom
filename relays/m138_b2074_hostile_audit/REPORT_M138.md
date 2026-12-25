# M138 Hostile Referee Report — `B2074` (`P-914` & `P-910`, `origin/main @ d6a6ab2b1`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Pre-registration:** [`EXPECT_M138.md`](./EXPECT_M138.md) committed prior to fetching/opening `B2074` at `d3d5594f0` (`sha256: 38b469fc22f2279bc3cb791d4fd1ae39d5989acf9850c306104973dd039afa31`).
- **Independent verifier:** [`m138_audit.py`](./m138_audit.py) and raw output [`m138_audit_run.txt`](./m138_audit_run.txt) (zero `main`/builder/SM code or data imported).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Executive Verdict (All Four Questions of `M138`)

### 1. Section 1, point 4 — Is a closed odd history read up to $h$ really $S^3$ with that closed braid, for every run and every axis, turned over by $T$? What happens to the braid's axis?
- **Core $S^3$ + closed 3-braid construction VERIFIED (`m138_audit.py` `[M138-1]`):**
  - Free-group identities $e = (b a) h \implies e^2 = l^{-1}$ and the 3 order-2 strand meridians $x_1 = h, x_2 = h a, x_3 = h b$ with $(x_3 x_2 x_1)^2 \sim l$ are **exact**.
  - Because $H = w(L, R) P$ is orientation-reversing, the braid exponent sum $\operatorname{exp}(H^2) = \operatorname{exp}(w) - \operatorname{exp}(w) = 0$ identically for **every** odd-swap run $H$ (zero boundary Dehn-twist framing!), so killing the 3 strand meridians collapses $\pi_1^{\text{orb}}(N_{\text{or, closed}}/\langle h \rangle)$ to $\mathbb{Z}_n$ (trivial at $n = 1$): the two-sided closed space $N_{\text{or, closed}}/\langle h \rangle$ IS topologically $S^3$ containing the closed 3-braid $\widehat{\beta(H^2)}$ of cone order `2` (alternating for every positive word in $\{L, R\} P$, hence every hyperbolic odd-swap conjugacy class).
- **What happens to the braid's axis, and two sharp catches on turning $S^3$ over by $T$:**
  1. **The braid's axis:** Upstairs on $N_{\text{or, closed}}/\langle h \rangle$, the braid's axis is a smooth unknotted circle if $n = 1$ (e.g. `F^3` / Borromean rings), and a **singular cone circle of order $n$** linked with the 3-braid if $n \ge 2$ (e.g. tick `LP` at $n = 3$). Pushing $T'(\theta, z) = (-\theta, e^{i\pi/n} z)$ down to the smooth $S^3$ coordinate $w = z^n$ gives $T'(\theta, w) = (-\theta, -w)$ for **every** $n \ge 1$ (`(e^{i pi/n})^n = -1.000000`) — pure inversion $(-1,-1,-1)$ at **two isolated fixed points** ($T'$ and $e T'$) on the braid axis! Thus $T$ **folds the braid's axis circle in half into a cone arc $[p_1, p_2]$ of order $n$** joining the two $\mathbb{Z}_{2n}$ special points (a smooth arc for $n = 1$; a singular order-$n$ arc with endpoints for $n \ge 2$), while acting **freely** on the closed 3-braid (confirming *"its lines have no ends"*).
  2. **Catch on line counts downstairs (`N_closed/<h>` vs `N_or/<h>`):** Even when the closed 3-braid upstairs in $S^3$ has **3** components (`LLP`, `LLPLPLP`, `LLLLP`, `P`), downstairs in $N_{\text{closed}}/\langle h \rangle = S^3/\langle T \rangle$ the involution $T$ **swaps** two of the three rings whenever $H \bmod 2$ is a transposition, leaving only **2** singular half-turn lines (and only **1** on `LP`, `LLLP`; **3** only on unturned runs like `F^3`!).

### 2. Section 2 — Does Theorem (P-914) use anything not said ("try its nouns in the plural")?
- **Table counts independently confirmed (`m138_audit.py` `[M138-2]`):** Exact match to every single number in `B2074` §2 (`T` alone: `1/3, 1/14, 8/42, 7/99, 38/201, 32/364`; `(S, T)`: `5/14, 9/99, 94/364, 149/969`; and at $n = 1$ the 5 pairs give splits `[5]`, `[3, 2]` (×2), `[4, 1]` (×2)).
- **DIRECT COUNTEREXAMPLE TO *"and one whole generation stands"* — THE 16TH STATE ($\nu^c \in \Lambda^0$) FAILS FOR $n \ge 3$:**
  - Theorem (P-914) checks only the **15 charged states**, ignoring the neutral singlet $\nu^c = (+1, 1) \in \Lambda^0$:
    - At **$n = 3$**: **`4 / 94`** passing `(S, T)` pairs (e.g. `((1,2), (-1,1)^4)`) give **`nu^c = 0`** (only 15 Weyl states, NO $\nu^c$!).
    - At **$n = 4$**: **`4 / 7`** passing $T$-alone fields (e.g. `T = (1, 1, 1, 1, 4)` mod 8) and **`16 / 149`** `(S, T)` pairs give **`nu^c = -1` (OPPOSITE HAND to all 15 charged states — and UNFIXABLE in *any* number of versions because `z = -1` in `5-bar` forces `hand(nu^c) = -N` identically!)**, while **`32 / 149`** give `nu^c = 0`!
    - At **$n = 5$**: `4 / 38` $T$-alone (incl. `T = zeta_5 I_5`) give `nu^c = 0`, and `4 / 38` give `nu^c = -1` (`4 / 32` and `8 / 32` at $n = 6$)!
    - *(At $n = 1, 2$, all `5/5` and `9/9` pairs do happen to give $\nu^c = +1$.)*
  - So *"and one whole generation stands"* should be narrowed to *"all fifteen charged states of one generation stand"* (or else include $\nu^c = (+1, 1)$ in the theorem's no-opposite-$z$ hypothesis, which drops `n = 4` `T` from `7` to `3` and `(S, T)` from `149` to `133` [or `101` with $\nu^c \neq 0$]!).
- **Trying its nouns in the plural — four unstated assumptions in §2:**
  1. **Representations (plural):** Assumes every version carries the **same** $SU(5)$ representation $\Lambda^{\text{even}}(\mathbb{C}^5)$ (mixing different reps across versions can cancel anomalies without forcing equal hands on one copy).
  2. **Fields (plural) on the records:** Explicitly assumes $V_A = V_B = I_5$ and $ST = TS$ — excluding non-abelian fibre backgrounds (which break $U(1)^4$ and have $V_l \neq I_5$, breaking the two-special-point formula $(\delta(z) + \delta(sz))/2$ via $e T' e^{-1} = l^{-1} T'$).
  3. **Versions (plural) with non-abelian / fibre twists:** Restricts versions to 1D characters $(s, \omega)$ of $(h, T)$ (1D fibre parities $\chi$ just shift $s \to -s$ via $\chi(ba) = -1$; non-abelian versions with $\rho(l) \neq I$ break $(\delta(z) + \delta(sz))/2$). *(Note: allowing opposite-handed versions $m \in \mathbb{Z}$ or multiple generations $N > 1$ does NOT evade $N = -N \implies N = 0$.)*
  4. **Matter vs gauge closing:** $T^{2n} = I_5$ is matter closing (not gauge-only closing $T^{2n} \in Z(SU(5))$).

### 3. Section 3 — "Consistency lets the one stand and not the other": answer to our objection, or a way round it? (Plus `agy-exp`'s Weil reading)
- **A clean WAY ROUND (a consistency filter), NOT a derivation/answer — AND `agy-exp`'s Weil reading exposes how reading-dependent it is (`m138_audit.py` `[M138-3]`):**
  1. **Consistency does NOT single out `S = P_{3+2}, T = I_5`:** Even at $n = 1$ (no axis), **`S = I_5` (`5 + 0`, 24 forces)** and **`S = diag(+1,-1,-1,-1,-1)` (`4 + 1`, 16 forces)** — plus the `T = S` twins **`(S, T) = (P_{3+2}, P_{3+2})`** and **`(P_{1+4}, P_{1+4})`** (where $T$ *does* act on the `5`, relabelling $T' \leftrightarrow e T'$) — are equally consistent! (`B2074` §6 #2 honestly admits *"It is not derived: $SU(5)$'s field along either is a choice, and $S = 1$ stands as well."*)
  2. **Permutation reading vs `agy-exp`'s Weil reading (`[M138-3]`):**
     - Verified the permutation action $P_r$ (`j -> 2j mod 5`, $\det = -1$; rescaled $-P_r \in SU(5)$): always has `{+1, -1}` in `5-bar`, so `P-914` kills it unconditionally on every axis.
     - Verified the exact 120-element $\mathrm{SL}(2, \mathbb{F}_5)$ Weil representation (`W(-I_2) == P_h`, zero cocycle error `< 1e-11`) in **both** extensions to $\det H = -1$:
       - Under **`W(3 H)` in $\mathrm{SL}(2, \mathbb{F}_5)$**: `LP` (`ord 10`, closes at $5 \mid n$), `LLP` (`ord 6`, closes at **$3 \mid n$** — not only $5 \mid n$!), and `LLPLPLP` (`ord 10`) all PASS `(S, T)` leaving `U(1)^4` (`dim = 4`), while `LLLP` (`ord 3`, closes at **$3 \mid n$**) and `LPLPLP` (`ord 5`) even PASS `T` alone (`dim = 8` alone, `4` with `S`)!
       - Under **`W_ext(H) = U_i W(3 H)`** (the $\mathbf{3}_{\text{even}} \oplus \mathbf{2}_{\text{odd}}$ extension satisfying $W_{\text{ext}}(H)^2 = W(H^2)$ strictly, `< 1e-11`): all 5 tested runs (`LP`, `LLP`, `LLLP`, `F^3`, `LLPLPLP`, `ord = 20, 60`) **FAIL** `P-914` (`T_ok = False`, `(S,T)_ok = False`)!
     - Thus *"consistency lets $h$ stand and not the run"* holds for the permutation reading (and for `W_ext`), **fails** on `W(3H)` (even at $n = 3$ on `LLP`/`LLLP`!), and in all cases only filters candidates rather than forcing $S = P_{3+2}$ over $S = I_5$.

### 4. Section 5 saves nothing — does it still claim too much where it says what is gained?
- §5 is scrupulously honest on the count (*"Strictly counted nothing is saved"*), **with two places where "What is gained" still leans too warm:**
  1. ***"The three and the two come with the five. And both of what this line puts in without a reason, the split and the three, are now about the same thing: the half-turn turns two of five, and has three points."***
     - `3 + 2` comes with the `5` only after putting in the second choice (*"$h$ acts on the `5` as on the level"*, rather than $S = I_5$ or `4 + 1`).
     - Calling the split and the three *"about the same thing"* links two structurally unrelated properties of $h$ (`j -> -j` on $\mathbb{F}_5$ vs 3 fixed points on $T^2 \setminus \{0\}$) — and §1 itself proves *"the half-turn's three is not a place where three generations could sit"* (plus downstairs in $N_{\text{closed}}/\langle h \rangle$, `LP`/`LLLP` have `1` line and `LLP` has `2`, not `3`!).
  2. **Omitted cost side of the trade in §5 (mostly deferred to §6):** Dropping the fibre sign (`B2066`) trades away dynamical symmetry breaking for a hard-wired orbifold boundary condition, introduces 1–3 codim-2 singular lines requiring 4-brane sources (turning even line-free `Pbca` into `Ibca` with 3 singular lines), and doubles bulk matter into two separately-anomalous $X, Y$-decoupled sectors $\Psi_+ \oplus \Psi_-$.
