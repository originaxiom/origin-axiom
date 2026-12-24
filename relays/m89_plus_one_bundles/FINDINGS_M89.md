# Card M89 — The Bundles With the Sign +1 at Levels 2, 4, and 8 (P-892, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed and pushed at `83156eb17` before reading `B2051` or computing any level-`2`/`4`/`8` irreps; unchanged since).
- **Computation & outputs:** [m89_plus_one_bundles.py](m89_plus_one_bundles.py), [m89_plus_one_bundles_run.json](m89_plus_one_bundles_run.json) (contains all `168` `(T, R)`-kept bundles and the full `88 x 24` net-hand matrix), and `plate-data/1` figures [m89_plus_one_by_level.plate-data.json](m89_plus_one_by_level.plate-data.json) and [m89_partner_visibility_hist.plate-data.json](m89_partner_visibility_hist.plate-data.json) (both validated with `plate.seat_data_problems(d) == []`).
- **Scope:** Strictly data-free (**0 of 19**). No Standard Model gauge group, matter multiplet, or empirical parameter is read or matched.

---

## 1. Headline Answer: Is the Trivial Bundle the Only Partner That Sees the Waves' Hands, or the First of Many?

**The trivial bundle is the first of many.**

Across all irreducible representations of $2T \times G_8$ at levels `1, 2, 4, 8`:
- Every $T$-kept irrep is **automatically** $R$-kept (`24 / 164` irreps of $G_8$, `7 / 7` irreps of $2T$), giving **exact cumulative `(T, R)`-kept totals**:
  - **Level `1`:** `7` (`4` with $c = +1$, `3` with $c = -1$)
  - **Level `2`:** `14` (`8` with $c = +1$, `6` with $c = -1$)
  - **Level `4`:** `56` (`32` with $c = +1$, `24` with $c = -1$)
  - **Level `8`:** `168` (**`88` with $c = +1$**, **`80` with $c = -1$**)
- **Exact $R$–$T$ selection rule verified on `168 / 168` bundles (`0` exceptions):**
  - Every **`c = -1`** bundle (`80 / 80`) has **zero leftover sign on $U = \ker(L - I)$ at every meridian angle** ($U_{\mathrm{net}}(\beta) = 0$ for all $\beta$).
  - Every **`c = +1`** bundle (`88 / 88`) has **zero leftover sign on $W = \ker(L + I)$ at every meridian angle** ($S = 0$) — and **all `88 / 88` (`100%`) have non-empty $U_{\mathrm{net}}(\beta)$**!
- **Net hand between the `24` protected waves ($c = -1$, $|S| = 2$, off-wall) and all `88` bundles with $c = +1$ (via `B2051`'s cusp-linking formula, cross-checked directly on $E_i \otimes F^*$ for `768 / 768` pairs with product rank $\le 48$, `0` mismatches):**
  - **`74` of `88`** ($84.1\%$) $c = +1$ bundles see a **nonzero off-wall net hand** against at least `1` of the `24` protected waves!
  - **`2` of `88`** see **ALL `24 / 24`** protected waves with **`0` walls and uniform $|H| = 1$** on every wave:
    1. **`1 x s#0`** (`rank 1`, level `1` — the **trivial bundle**, $U_{\mathrm{net}} = \{0/24: +1\}$), and
    2. **`1 x s#7`** (`rank 5`, level `4` — $\chi_s(a) = +1$, $\chi_s(L) = -3$, $\dim W = 4$, $\dim U = 1$, $U_{\mathrm{net}} = \{0/24: +1\}$)!
  - **`2` more** at level `8` (**`1 x s#18`** and **`1 x s#19`**, both `rank 5`, $\chi_s(a) = +1$, $\chi_s(L) = +1$, $U_{\mathrm{net}} = \{0/24: \pm 1\}$) see **`20 / 24`** protected waves with $|H| = 1$ and only `4` walls (caused by non-$\pm 1$ longitude eigenvalues hitting joint $(L, a)$ walls).
  - **`14` of `88`** see **`0 / 24`** protected waves (all zero off-wall or on a wall), with a sharp geometric explanation: every one of their single-$U$-line angles lies in the **middle window $[10/24, 14/24]$** (starting with `1 x s#1` at level `2`, $U_{\mathrm{net}} = \{12/24: +1\}$), which sits strictly between the symmetric cusp pairs $(\alpha_1, \alpha_2)$ of every protected wave so $\operatorname{sgn}(\alpha_1 - \beta) + \operatorname{sgn}(\alpha_2 - \beta) = -1 + 1 = 0$ identically!

---

## 2. Complete Building Blocks of All `168` `(T, R)`-Kept Irreducible Bundles (`2T x G_8`)

Because $\Gamma_0 \twoheadrightarrow 2T \times G_8$ is surjective ($\gcd(3, 8) = 1$), every `(T, R)`-kept irreducible bundle factors uniquely as $E = r \otimes s$ with $c(r \otimes s) = c(r)\, c(s)$.

### 2.1 All `7` Irreps of $2T = \mathrm{SL}_2(\mathbb{F}_3)$ (All `7` Kept by Both $T$ and $R$)

| Irrep $r \in \widehat{2T}$ | Dim | $L$ Eigenvalues | $c(r)$ | Meridian Phases (`/24`) |
|:---|---:|:---|---:|:---|
| `1`, `1'`, `1''` | `1` | `[+1]` | **`+1`** | `[0]`, `[8]`, `[16]` |
| `3` | `3` | `[+1, +1, +1]` | **`+1`** | `[0, 8, 16]` |
| `2`, `2'`, `2''` | `2` | `[-1, -1]` | **`-1`** | `[8, 16]`, `[0, 16]`, `[0, 8]` |

### 2.2 All `24` `(T, R)`-Kept Irreps of $G_8$ (Order `20,480`, `164` Irreps Total)

Every $T$-kept irrep of $G_8$ (`24 / 164`, matching `B2046/verification/builder_m141/census.json` exactly) is also $R$-kept: `2` at level $\le 2$, `8` at level $\le 4$, `24` at level $\le 8$:

| `s` ID | Min Level | Dim | $c(s)$ | $\chi_s(a)$ | $\chi_s(L)$ | $\dim W$ | $S(s)$ | $\dim U$ | Leftover $U_{\mathrm{net}}$ (`/24`) |
|:---|---:|---:|---:|:---:|---:|---:|---:|---:|:---|
| `s#0` | `1` | `1` | **`+1`** | $+1$ | $+1$ | `0` | `0` | `1` | `{0: +1}` |
| `s#1` | `2` | `1` | **`+1`** | $-1$ | $+1$ | `0` | `0` | `1` | `{12: +1}` |
| `s#2` | `4` | `1` | **`+1`** | $-i$ | $+1$ | `0` | `0` | `1` | `{18: -1}` |
| `s#3` | `4` | `1` | **`+1`** | $+i$ | $+1$ | `0` | `0` | `1` | `{6: +1}` |
| `s#4` | `4` | `5` | **`+1`** | $-1$ | $-3$ | `4` | `0` | `1` | `{12: -1}` |
| `s#5` | `4` | `5` | **`+1`** | $-i$ | $-3$ | `4` | `0` | `1` | `{18: -1}` |
| `s#6` | `4` | `5` | **`+1`** | $+i$ | $-3$ | `4` | `0` | `1` | `{6: -1}` |
| `s#7` | `4` | `5` | **`+1`** | $+1$ | $-3$ | `4` | `0` | `1` | `{0: +1}` |
| `s#8` | `8` | `4` | **`-1`** | $-2$ | $0$ | `2` | `0` | `2` | `{}` |
| `s#9` | `8` | `4` | **`-1`** | $-2i$ | $0$ | `2` | `-2` | `2` | `{}` |
| `s#10` | `8` | `4` | **`-1`** | $+2i$ | $0$ | `2` | `0` | `2` | `{}` |
| `s#11` | `8` | `4` | **`-1`** | $+2$ | $0$ | `2` | `-2` | `2` | `{}` |
| `s#12` | `8` | `5` | **`+1`** | $-1$ | $+1$ | `0` | `0` | `1` | `{12: +1}` |
| `s#13` | `8` | `5` | **`+1`** | $-1$ | $+1$ | `0` | `0` | `1` | `{12: -1}` |
| `s#14` | `8` | `5` | **`+1`** | $-i$ | $+1$ | `0` | `0` | `1` | `{18: -1}` |
| `s#15` | `8` | `5` | **`+1`** | $-i$ | $+1$ | `0` | `0` | `1` | `{18: -1}` |
| `s#16` | `8` | `5` | **`+1`** | $+i$ | $+1$ | `0` | `0` | `1` | `{6: +1}` |
| `s#17` | `8` | `5` | **`+1`** | $+i$ | $+1$ | `0` | `0` | `1` | `{6: +1}` |
| `s#18` | `8` | `5` | **`+1`** | $+1$ | $+1$ | `0` | `0` | `1` | `{0: +1}` |
| `s#19` | `8` | `5` | **`+1`** | $+1$ | $+1$ | `0` | `0` | `1` | `{0: -1}` |
| `s#20` | `8` | `20` | **`-1`** | $-2$ | $0$ | `2` | `0` | `2` | `{}` |
| `s#21` | `8` | `20` | **`-1`** | $-2i$ | $0$ | `2` | `+2` | `2` | `{}` |
| `s#22` | `8` | `20` | **`-1`** | $+2i$ | $0$ | `2` | `0` | `2` | `{}` |
| `s#23` | `8` | `20` | **`-1`** | $+2$ | $0$ | `2` | `+2` | `2` | `{}` |

*(Note: Signs of $S(s)$ and $U_{\mathrm{net}}$ depend on the $\pm 1$ lift choice $X_s \mapsto -X_s$; their magnitudes, angle supports, and $c(s)$ are gauge-invariant. The `16` irreps with $c(s) = +1$ combine with `1, 1', 1'', 3` to give `64` bundles with $c = +1$, while the `8` irreps with $c(s) = -1$ combine with `2, 2', 2''` to give `24` more bundles with $c = +1$, totaling `64 + 24 = 88` bundles with $c = +1$. The remaining `16 * 3 + 8 * 4 = 80` bundles have $c = -1$: `24` are the off-wall protected waves with $|S| = 2$, `8` have $|S| = 2$ but sit on a wall line $\alpha = 0$ in $W$, and `48` have $S = 0$.)*

---

## 3. Net Hand Between the `24` Protected Waves and the `88` Bundles With $c = +1$

### 3.1 All `32` Bundles With $c = +1$ at Levels `1`, `2`, and `4`

| Bundle | Min Level | Rank | $\dim U$ | Leftover $U_{\mathrm{net}}$ (`/24`) | Protected Waves Seen (of `24`) | Walls (of `24`) | Zero Off-Wall | Net-Hand Magnitudes $|H|$ |
|:---|---:|---:|---:|:---|---:|---:|---:|:---|
| **`1 x s#0` (trivial)** | `1` | `1` | `1` | `{0: +1}` | **`24`** | `0` | `0` | **`{1}`** |
| `1' x s#0` | `1` | `1` | `1` | `{8: +1}` | `4` | `2` | `18` | `{0, 1}` |
| `1'' x s#0` | `1` | `1` | `1` | `{16: -1}` | `4` | `2` | `18` | `{0, 1}` |
| `3 x s#0` | `1` | `3` | `3` | `{0: +1, 8: -1, 16: +1}` | `16` | `4` | `4` | `{0, 1, 3}` |
| `1 x s#1` | `2` | `1` | `1` | `{12: +1}` | `0` | `0` | `24` | `{0}` |
| `1' x s#1` | `2` | `1` | `1` | `{20: +1}` | `10` | `6` | `8` | `{0, 1}` |
| `1'' x s#1` | `2` | `1` | `1` | `{4: +1}` | `10` | `6` | `8` | `{0, 1}` |
| `3 x s#1` | `2` | `3` | `3` | `{4: -1, 12: +1, 20: -1}` | `12` | `8` | `4` | `{0, 1}` |
| `1 x s#2` | `4` | `1` | `1` | `{18: -1}` | `4` | `8` | `12` | `{0, 1}` |
| `1' x s#2` | `4` | `1` | `1` | `{2: +1}` | `16` | `8` | `0` | `{1}` |
| `1'' x s#2` | `4` | `1` | `1` | `{10: -1}` | `0` | `4` | `20` | `{0}` |
| `3 x s#2` | `4` | `3` | `3` | `{2: -1, 10: +1, 18: -1}` | `10` | `12` | `2` | `{0, 1}` |
| `1 x s#3` | `4` | `1` | `1` | `{6: +1}` | `4` | `8` | `12` | `{0, 1}` |
| `1' x s#3` | `4` | `1` | `1` | `{14: +1}` | `0` | `4` | `20` | `{0}` |
| `1'' x s#3` | `4` | `1` | `1` | `{22: -1}` | `16` | `8` | `0` | `{1}` |
| `3 x s#3` | `4` | `3` | `3` | `{6: +1, 14: -1, 22: +1}` | `10` | `12` | `2` | `{0, 1}` |
| `1 x s#4` | `4` | `5` | `1` | `{12: -1}` | `0` | `0` | `24` | `{0}` |
| `1' x s#4` | `4` | `5` | `1` | `{20: -1}` | `10` | `6` | `8` | `{0, 1}` |
| `1'' x s#4` | `4` | `5` | `1` | `{4: -1}` | `10` | `6` | `8` | `{0, 1}` |
| `3 x s#4` | `4` | `15` | `3` | `{4: +1, 12: -1, 20: +1}` | `12` | `8` | `4` | `{0, 1}` |
| `1 x s#5` | `4` | `5` | `1` | `{18: -1}` | `4` | `9` | `11` | `{0, 1}` |
| `1' x s#5` | `4` | `5` | `1` | `{2: +1}` | `16` | `8` | `0` | `{1}` |
| `1'' x s#5` | `4` | `5` | `1` | `{10: -1}` | `0` | `5` | `19` | `{0}` |
| `3 x s#5` | `4` | `15` | `3` | `{2: -1, 10: +1, 18: -1}` | `9` | `13` | `2` | `{0, 1}` |
| `1 x s#6` | `4` | `5` | `1` | `{6: -1}` | `4` | `9` | `11` | `{0, 1}` |
| `1' x s#6` | `4` | `5` | `1` | `{14: -1}` | `0` | `5` | `19` | `{0}` |
| `1'' x s#6` | `4` | `5` | `1` | `{22: +1}` | `16` | `8` | `0` | `{1}` |
| `3 x s#6` | `4` | `15` | `3` | `{6: -1, 14: +1, 22: -1}` | `9` | `13` | `2` | `{0, 1}` |
| **`1 x s#7`** | `4` | `5` | `1` | `{0: +1}` | **`24`** | `0` | `0` | **`{1}`** |
| `1' x s#7` | `4` | `5` | `1` | `{8: +1}` | `4` | `3` | `17` | `{0, 1}` |
| `1'' x s#7` | `4` | `5` | `1` | `{16: -1}` | `4` | `3` | `17` | `{0, 1}` |
| `3 x s#7` | `4` | `15` | `3` | `{0: +1, 8: -1, 16: +1}` | `15` | `5` | `4` | `{0, 1, 3}` |

### 3.2 Summary Across All `88` Bundles With $c = +1$ (Levels `1, 2, 4, 8`)

| Cumulative Level | Total `(T, R)`-Kept | $c = +1$ Bundles | See $\ge 1$ Wave | See All `24 / 24` Waves (`0` walls) | See `0 / 24` Waves | Max $|H|$ Observed |
|---:|---:|---:|---:|---:|---:|---:|
| `1` | `7` | `4` | `4` | `1` (`1 x s#0`) | `0` | `3` (`3 x s#0`) |
| `2` | `14` | `8` | `7` | `1` | `1` (`1 x s#1`) | `3` |
| `4` | `56` | `32` | `26` | **`2`** (`1 x s#0`, `1 x s#7`) | `6` | `3` (`3 x s#0`, `3 x s#7`) |
| `8` | `168` | **`88`** | **`74`** | **`2`** (`1 x s#0`, `1 x s#7`) | **`14`** | **`3`** (`3 x s#0`, `3 x s#7`, `3 x s#18`, `3 x s#19`) |

Notable level-`8` new $c = +1$ partners (full `56`-row level-`8` breakdown and `88 x 24` net-hand matrix are in [m89_plus_one_bundles_run.json](m89_plus_one_bundles_run.json)):
- **`1 x s#18`, `1 x s#19`** (`rank 5`, $U_{\mathrm{net}} = \{0: \pm 1\}$): see **`20 / 24`** waves with $|H| = 1$ and `4` walls.
- **`2'' x s#9`, `2' x s#10`** (`rank 8`, $\dim U = 4$, $c(2) c(s) = (-1)(-1) = +1$): see **`16 / 24`** waves with $|H| \in \{0, 1, 2\}$ and `6` walls.
- **`1' x s#14, 1' x s#15, 1'' x s#16, 1'' x s#17`** (`rank 5`, $U_{\mathrm{net}} = \{2/24\text{ or }22/24: \pm 1\}$): see **`14 / 24`** waves with $|H| = 1$ and `10` walls.
- **`3 x s#18`, `3 x s#19`** (`rank 15`, $\dim U = 3$, $U_{\mathrm{net}} = \{0: \pm 1, 8: \mp 1, 16: \pm 1\}$): see **`11 / 24`** waves with $|H| \in \{0, 1, 3\}$ and `11` walls.
- **`2 x s#11`** (`rank 8`) and **`2 x s#23`** (`rank 40`) have `4`-line balanced $U_{\mathrm{net}} = \{2: \mp 1, 10: \pm 1, 14: \pm 1, 22: \mp 1\}$ that cancel on every off-wall wave (`0 / 24` waves seen, `14` and `18` walls respectively).

---

## 4. Outcome Against Pre-Registered Expectations (`83156eb17`)

- **E1 (Confirmed 100%):** The $R$–$T$ cocycle selection rule holds across all `168 / 168` `(T, R)`-kept bundles (`80 / 80` $c = -1$ bundles have $U_{\mathrm{net}} = 0$ at every angle; `88 / 88` $c = +1$ bundles have $S = 0$ and $W_{\mathrm{net}} = 0$ at every angle). `768 / 768` direct tensor-product cross-checks confirm `B2051`'s cusp-linking formula with `0` mismatches.
- **E2 (Confirmed and sharpened):** The trivial bundle is the **first of many** (`74 / 88` $c = +1$ partners see at least `1` protected wave). Two unexpected exact structures emerged:
  1. **Every $T$-kept irrep of $2T \times G_8$ is automatically $R$-kept** (`24 / 24` in $G_8$, `168 / 168` in $2T \times G_8$), and **every $c = +1$ bundle (`88 / 88`) has non-empty $U_{\mathrm{net}}$**.
  2. **A non-trivial rank-`5` level-`4` partner (`1 x s#7`) sees ALL `24 / 24` protected waves with `0` walls and uniform $|H| = 1$**, identically to the trivial bundle; and **`|H| = 3`** appears on triplet partners (`3 x s#0`, `3 x s#7`, `3 x s#18`, `3 x s#19`) while **`|H| = 2`** appears on level-`8` doublet partners (`2 x s#9`, `2'' x s#9`, `2' x s#10`, etc.).
- **E3 (Upheld):** Strictly `0 of 19`.

---

## 5. What This Table Does Not Say

1. **No Standard Model gauge group, matter multiplet, or empirical parameter is read, assigned, or matched (`0 of 19`).**
2. **No gauge-anomaly cancellation test is performed here.** This card computes the pure representation-theoretic census of all `(T, R)`-kept bundles at levels `1, 2, 4, 8` and their exact cusp-linking net hands against the `24` protected waves; whether any non-trivial $c = +1$ partner enters a consistent anomaly-free background (as in `B2051`) is a separate question.
3. **Level `16` is not computed here.** The complete `168`-bundle table closes levels `1, 2, 4, 8` exhaustively.
