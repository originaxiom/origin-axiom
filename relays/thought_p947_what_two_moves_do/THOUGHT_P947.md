# A Thought (P-947) — What Two Moves Do to Two Records in Non-Abelian Groups

- **Status:** A thought in pure mathematics (`P-947`; not a card; strictly data-free, **0 of 19**, zero physics vocabulary).
- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`.
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md), committed and pushed **before** writing or running any code at `f0a9ea55f9e3daae39eceafe0ccaf7ec201cd2b2` (unmodified since commit; `B2102` and `B2103` were not opened).
- **Verification script & plates:** [what_two_moves_do.py](what_two_moves_do.py), [results_p947.json](results_p947.json), and two `plate-data/1` JSON files validated clean (`seat_data_problems == []`): [p947_lp_max_cycle_across_groups.plate-data.json](p947_lp_max_cycle_across_groups.plate-data.json) and [p947_central_extension_multipliers.plate-data.json](p947_central_extension_multipliers.plate-data.json).

---

## 1. The Question

Take two records $x, y$ in any group $G$, and act on the pair $(x, y)$ by two moves:
$$L(x, y) = (x, yx), \qquad P(x, y) = (y, x).$$
Every word $w \in \{L, P\}^*$ defines a bijection $w: G^2 \to G^2$ preserving the generated subgroup $\langle x, y \rangle \le G$. On commuting pairs ($[x, y] = 1$), $w$ is linear — given by its $2 \times 2$ integer matrix $M_w \in \mathrm{GL}_2(\mathbb{Z})$ with $\det(M_w) = (-1)^{\#P}$. On **non-commuting** generating pairs $\Sigma(G) = \{(x, y) \in G^2 : \langle x, y \rangle = G\}$, $w$ is a nonlinear dynamical system.

We ran the **entire natural ensemble** of all `10` canonical cyclic runs up to length `6` (both even and odd) across `14` finite non-abelian groups up to order `168` (`38,448` generating pairs total: $S_3, D_4, Q_8, D_5, A_4, D_6, \mathrm{Dic}_3, D_7, S_4, \mathrm{SL}_2(\mathbb{F}_3), A_5, S_5, \mathrm{SL}_2(\mathbb{F}_5), \mathrm{PSL}_2(\mathbb{F}_7)$), plus all `21` canonical cyclic runs up to length `8` on the infinite dihedral group $D_\infty = \mathbb{Z} \rtimes \mathbb{Z}_2$.

Listening to the raw tables produced **four exact theorems** — two anticipated, and two sharp surprises that jumped straight out of the data.

---

## 2. Four Exact Theorems on What $L$ and $P$ Do

### Theorem 1 — Exact Commutator-Element Law and Fixed-Point Parity
For every pair $(x, y) \in G^2$ in every group $G$, with $[x, y] = x y x^{-1} y^{-1}$:
$$[L(x, y)] = [x, yx] = [x, y], \qquad [P(x, y)] = [y, x] = [x, y]^{-1}.$$
Consequently:
1. Every **even** run ($\#P$ even) fixes the exact commutator element $[x, y] \in G$ on every pair; every **odd** run ($\#P$ odd) sends $[x, y] \mapsto [x, y]^{-1}$ on the nose (`0` violations across `38,448` generating pairs).
2. Whenever $\operatorname{ord}([x, y]) \ge 3$ (so $[x, y] \neq [x, y]^{-1}$), **every odd run has `0` fixed points and exclusively even cycle lengths** (`0` violations across all `14` groups and `10` runs).
3. Every single-swap odd run $L^m P$ ($m \ge 1$) has **`0` non-commuting fixed points** in every group $G$ ($L^m P(x, y) = (yx^m, x) = (x, y) \implies y = x \implies [x, y] = 1$; `0` violations). Multi-swap odd runs do fix non-commuting pairs, exclusively on commutator order `2` — notably `(LP)^3 = \mathrm{id}` on all `24` generating pairs of $Q_8$.

---

### Theorem 2 — The Dihedral Non-Commutative Collapse Theorem (Surprise #1)
On commuting pairs in $\mathbb{Z}^2$ (or $D_n$), every odd run with $\operatorname{tr}(M_w) \ge 1$ is hyperbolic: its linear action $M_w$ grows exponentially ($\lambda^k$, infinite order on $\mathbb{Z}^2$, period $\operatorname{ord}_n(M_w)$ growing unboundedly with $n$ — e.g. `60` for `LP` on $D_5$, `48` on $D_7$).

On **non-commuting** pairs of the **infinite dihedral group** $D_\infty = \langle r, s \mid s^2 = 1, srs = r^{-1} \rangle$ (and hence every finite $D_n$), non-commutativity **annihilates this exponential growth**:

**Theorem 2.** *Let $w \in \{L, P\}^*$ be any **odd** run ($\det M_w = -1$). Every non-commuting pair $(x, y) \in D_\infty^2$ has one of the three non-trivial reflection-parity types $(e_x, e_y) \in \mathbb{F}_2^2 \setminus \{(0, 0)\}$, on which $w$ acts by $M_w \bmod 2 \in \mathrm{GL}_2(\mathbb{F}_2) \cong S_3$.*
1. *On every parity type **fixed** by $w$, $w$ is an **exact involution** ($w^2 = \mathrm{id}$ identically on $D_\infty$).*
2. *Therefore:*
   - *If $M_w \equiv I_2 \pmod 2$ (e.g. `(LP)^3`, `L^3 P L P L P`): **$w^2 = \mathrm{id}$ on all non-commuting pairs of $D_\infty$** (exact period `2` in every $D_n$).*
   - *If $\operatorname{tr}(M_w)$ is **odd** (e.g. `LP`, `L^3 P`, `L^5 P`, `L^7 P`, `L^2 P L^2 P L P`): $w^3$ is still odd and satisfies $M_{w^3} \equiv I_2 \pmod 2$, so **$w^6 = \mathrm{id}$ on all non-commuting pairs of $D_\infty$** (exact period `6` in every $D_n$, regardless of $n$!).*
   - *If $\operatorname{tr}(M_w)$ is **even** and $M_w \not\equiv I_2 \pmod 2$ (e.g. `L^2 P`, `L^4 P`, `L^6 P`, `L^2 P L P L P`): $w$ has exact period `2` on its `1` fixed parity type and infinite linear drift (period `2n` in $D_n$) on its `2` swapped parity types.*
3. *By contrast, an **even** run preserves the commutator sign $\delta' = +\delta$, so its affine shift accumulates linearly to $\infty$ unless its drift constant vanishes (e.g. squares of odd runs like `(LP)^2`, `(L^3 P)^2`).*

**Proof of (1).** On the fixed type $(1, 1)$ ($x = r^a s, y = r^b s$, $\delta = a - b \neq 0$), any word $u(x, y)$ of odd length in $(x, y)$ has the form $r^{a + c\delta} s$. Because $w$ is odd it inverts $[x, y] = r^{2\delta}$, forcing $\delta' = a' - b' = -\delta$, hence $a' = a + c\delta$ and $b' = b + (c + 2)\delta$. Applying $w$ a second time replaces $\delta$ by $-\delta$, canceling both shifts: $a'' = (a + c\delta) + c(-\delta) = a$, $b'' = b$. Conjugating by $L$ or $P$ carries the same involution to the other two parity types $(1, 0)$ and $(0, 1)$. $\square$

Verified across all `21` canonical runs up to length `8` on $D_\infty$ (`11` odd runs, `0` mismatches) and on $D_3, D_4, D_5, D_6, D_7$.

---

### Theorem 3 — Central-Extension Period Tripling and Quadrupling (Surprise #2)
Lifting a generating pair $(x, y) \in \Sigma(G)$ across a **`2`-fold** central extension $1 \to \mathbb{Z}_2 \to \tilde{G} \to G \to 1$ ($\mathrm{SL}_2(\mathbb{F}_3) \to A_4$, $\mathrm{SL}_2(\mathbb{F}_5) \to A_5$) produces `4` lifts $(\varepsilon_1 \tilde{x}, \varepsilon_2 \tilde{y})$ indexed by $\varepsilon \in \mathbb{F}_2^2$. If $(x, y)$ lies on a $w$-cycle of length $L_G$ in $G$, then $w^{L_G}$ acts on the `4` lifts as an affine transformation of $\mathbb{F}_2^2$:
$$\varepsilon \;\longmapsto\; A \varepsilon + \eta \pmod 2, \qquad A = M_w^{L_G} \bmod 2 \in \mathrm{GL}_2(\mathbb{F}_2) \cong S_3.$$

**Theorem 3.** *The cycle-length splitting ratios $\{L_{\tilde{G}} / L_G\}$ across any `2`-fold central cover are completely determined by $A = M_w^{L_G} \bmod 2$:*
- **Case A ($\operatorname{tr} A \equiv 1 \pmod 2$, i.e. $\operatorname{tr} M_w$ odd and $3 \nmid L_G$):** $A$ is a `3`-cycle in $S_3$, so $I - A$ is invertible over $\mathbb{F}_2$. **Regardless of the cocycle $\eta \in \mathbb{F}_2^2$**, the `4` lifts **always** split into **`1` cycle of length $L_G$ and `1` cycle of length $3 L_G$**! A `2`-fold central cover **triples** the cycle length and **never** doubles it.
  - Observed: $\mathrm{SL}_2(\mathbb{F}_3) \to A_4$ (`LP`: `16 -> {16, 48}`; across all `10` runs, **only `1×` (`288` orbits) and `3×` (`72` orbits) occur — zero `2×` orbits!**); $\mathrm{SL}_2(\mathbb{F}_5) \to A_5$ (`LP`: `14 -> {14, 42}`, `50 -> {50, 150}`; `L^3 P`: `50 -> {50, 150}`).
- **Case B ($A \equiv I_2 \pmod 2$):** pure translation $\varepsilon \mapsto \varepsilon + \eta$ gives either **`4` lifts of length $L_G$** ($\eta = 0$, e.g. `LP` on $A_5$: `12 -> 12`) or **`2` lifts of length $2 L_G$** ($\eta \neq 0$, e.g. `LLP` on $A_5$: `10 -> 20`, `20 -> 40`, `30 -> 60`).
- **Case C ($A$ is a transposition in $S_3$, i.e. even trace $M_w \not\equiv I \pmod 2$ and $L_G$ odd):** if $\eta \in \mathrm{im}(A - I)$, ratios are `[1, 1, 2]`; if $\eta \notin \mathrm{im}(A - I)$, the affine map is a **`4`-cycle** on $\mathbb{F}_2^2$, so the `2`-fold central cover **quadruples** the cycle length!
  - Observed directly in $\mathrm{SL}_2(\mathbb{F}_5) \to A_5$: `LLPLP` (`ord5`) lifts `5 -> 20` (`4×`) and `25 -> 100` (`4×`) (`48` quadrupled orbits total!).

Verified across all `10` runs on both $\mathrm{SL}_2(\mathbb{F}_3) \to A_4$ (`0` mismatches) and $\mathrm{SL}_2(\mathbb{F}_5) \to A_5$ (`0` mismatches; observed orbit counts by multiplier: `1×: 2,976`, `2×: 904`, `3×: 864`, `4×: 48`).

---

### Theorem 4 — Non-Abelian Escape of New Primes and Centralizer Factoring in Simple Groups
Because diagonal conjugation by $G$ commutes with both $L$ and $P$, the centralizer quotient $C_G(c)/Z(G)$ acts freely on each commutator fiber $F_c = \{(x, y) \in \Sigma(G) : [x, y] \in \{c, c^{-1}\}\}$ and commutes with $w$, factoring every cycle length as $L_{\text{actual}} = L_{\text{proj}} \cdot \operatorname{ord}(g_{\text{hol}})$ where $L_{\text{proj}}$ is the orbit length on $\Sigma(G)/\mathrm{Inn}(G)$.

On non-solvable groups ($A_5, S_5, \mathrm{SL}_2(\mathbb{F}_5), \mathrm{PSL}_2(\mathbb{F}_7)$), non-abelian dynamics **escapes** both $|G|$ and the abelian matrix order $\operatorname{ord}_{\exp(G)}(M_w)$, producing genuinely new prime factors (`13` run-group pairs):
- In $A_5$ (`|A_5| = 60 = 2^2 \cdot 3 \cdot 5`) and $\mathrm{SL}_2(\mathbb{F}_5)$ (`120`): prime **`7`** appears under `LP` (`14`, `42`), `LPLP` (`7`, `21`), and `LPLPLP` (`14`), dividing neither `|G|` nor $\operatorname{ord}_{\exp(G)}(M_w)$.
- In $\mathrm{PSL}_2(\mathbb{F}_7)$ (`168 = 2^3 \cdot 3 \cdot 7`): prime **`5`** appears under `LP` (`10`), `L^3 P` (`30, 40`), `LPLP` (`5`), `L^4 P` (`10`), `LLPLP` (`5, 15, 20, 35`), and `LLLPLP` (`15, 30, 40`), and prime **`13`** appears under `LLLPLP` (`104 = 8 \times 13`); `LP` also reaches cycle length **`128 = 2^7`** (`128 \nmid 168`).
- Meanwhile, on $S_5$ (`6,840` generating pairs), `LP` shows remarkable projective rigidity: only **three** cycle lengths occur across all `6,840` pairs — one per commutator order: `96` (`ord 2`, transitive on the `24`-element reduced fiber with holonomy order `4`), `54` (`ord 3`), and `30` (`ord 5`, transitive on the `30`-element reduced fiber with trivial holonomy).

---

## 3. Pre-Registered Expectations Scorecard (vs. `f0a9ea55f9e3daae39eceafe0ccaf7ec201cd2b2`)

| Exp | Pre-Registered Prediction | Verified Result | Verdict |
|---|---|---|---|
| **E1** | $L$ preserves $[x, y]$ on the nose, $P$ inverts it; odd runs have `0` fixed points and only even cycles on $\operatorname{ord}([x, y]) \ge 3$. | `0` violations across `14` groups (`38,448` generating pairs) and all `10` canonical runs. | **PASS** |
| **E2** | Nilpotent class-2 ($D_4, Q_8$) tightly locked to $2\,\operatorname{ord}_{\text{ab}}$; dihedral groups small/structured; $A_5$ breaks free with new primes absent from $|G|$ and $\operatorname{ord}_{\text{ab}}$. | **PASS — plus two major unexpected theorems:** (i) $D_n$ and even $D_\infty$ undergo exact **non-commutative collapse** to period `6` for every odd-trace odd run (Theorem 2); (ii) $A_5$ generates prime **`7`** under `LP` (`14`), and $\mathrm{PSL}_2(\mathbb{F}_7)$ generates primes **`5`** and **`13`** (Theorem 4). | **PASS + SURPRISE (Theorems 2 & 4)** |
| **E3** | Single-swap $L^m P$ has `0` non-commuting fixed points in every group; `(LP)^3` fixes $(i, j) \in Q_8$ on commutator order `2`. | `0` single-swap violations across all `14` groups; `(LP)^3` fixes **all `24` generating pairs** of $Q_8$. | **PASS** |
| **E4** | Whole-family comparison across runs and groups without pre-crowning a winner; pursue sharp departures to exact proofs. | Comparing $A_4 \to \mathrm{SL}_2(\mathbb{F}_3)$ and $A_5 \to \mathrm{SL}_2(\mathbb{F}_5)$ side by side revealed **central-extension period tripling (`3×`) and quadrupling (`4×`)** from a `2`-fold cover, proved completely via the affine $\mathbb{F}_2^2$ law (Theorem 3, `0` mismatches). | **PASS + SURPRISE (Theorem 3)** |
