# M127 Hostile Referee Report — `B2065` (`P-909`) (`origin/main @ acb664f6e`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Pre-registration:** [`EXPECT_M127.md`](./EXPECT_M127.md) committed prior to fetching/opening `B2065` at `43f65fc06` (`sha256: f5f2610ab511fb709ae5d8433ba0eae88a4c689f7fb0a6c650d3ec49c10b2f45`).
- **Independent verifier:** [`m127_audit.py`](./m127_audit.py) and raw output [`m127_audit_run.txt`](./m127_audit_run.txt) (zero `main` code or data imported).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Executive Verdict (All Six Items of `M127`)

### 1. Section 1 — $V^{2n} = I_5$, anomalies at special points, and completeness of the list
- **Gauge field vs matter on $T^{2n} = 1$:**
  - For the **gauge field alone** (adjoint of $SU(5)$), closing around an order-$n$ axis requires only $V^{2n} \in Z(SU(5)) = \mathbb{Z}_5$ (`15, 70, 210` classes for $n = 1, 2, 3$ — **5× larger** than `3, 14, 42`!).
  - For **matter in $\overline{\mathbf{5}} \oplus \mathbf{10}$** with the doublet fixed at the quarter ($\theta = 1/4$), closing requires $\Lambda^1(V)^{2n} = V^{2n} = +I_5$ (since shifting the doublet phase $\theta$ shifts $\Lambda^1$ and $\Lambda^2$ equally, it cannot absorb a non-trivial $Z(SU(5))$ fifth root $e^{2\pi i k/5}$ on both $\Lambda^1$ and $\Lambda^2$). So §1's counts `3, 14, 42` and unique anomaly-free solution `V = I_5` (verified independently in `m127_audit.py` `[1]`, along with the $3n$ extra solution `(0, 0, 0, 1/6, 5/6)`!) are **exact for matter in $\overline{\mathbf{5}} \oplus \mathbf{10}$**, **but** §1 should say *"for matter in $\overline{\mathbf{5}} \oplus \mathbf{10}$"* rather than *"a field $T$ of $SU(5)$"*.
- **Is anomaly freedom the right test when half a generation sits at each special point?**
  - **Yes for perturbative & $SU(2)$ anomalies, with one global-anomaly nuance:** Because $\frac{1}{2}(\overline{\mathbf{5}} \oplus \mathbf{10})$ already has zero perturbative 4D gauge anomalies ($\frac{1}{2} \cdot 0 = 0$) and an **even** number of $SU(2)$ doublets ($\frac{1}{2} \cdot 4 = 2$), there is no localized perturbative or Witten-$SU(2)$ anomaly at either fixed point separately. The only fractional piece is the $\mathbb{Z}_{16}$ / $\mathrm{Pin}^+$ count (`8` Weyl states per special point), which cancels globally (`8 + 8 = 16 = 0 mod 16`).
- **Is the list whole?** Whole for diagonal/abelian $V_T \in SU(5)$ with trivial fibre holonomy (`B2065` §"Not claimed" explicitly notes non-commuting $SU(5)$ fields are excluded).

### 2. Section 2 — What is left out by "in `SU(2)`"?
Three concrete classes are excluded by restricting doublets to `SU(2)`:
1. **Non-unitary `SL(2, C)` doublets (including the hyperbolic holonomy itself!):** In `SL(2, C)`, $\operatorname{tr}[A, B] = -2$ does **not** force $[A, B] = -I_2$ — it admits parabolic commutators (verified explicitly in `[2]`: $A = \bigl(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\bigr)$, $B = \bigl(\begin{smallmatrix}1&0\\2i&1\end{smallmatrix}\bigr)$ gives $\operatorname{tr}[A, B] = -2$ with $\|[A, B] + I_2\| = 6.00$). Unitarity (`SU(2)`) is what forces $\operatorname{tr} = -2 \implies -I_2$.
2. **`U(2)` doublets:** While every commutator in `U(2)` still lies in `SU(2)` (so $[A, B] = -I_2$ still forces the underlying $Q_8$ projectively), `U(2)` allows extra $U(1)$ determinant phases on $A, B$ kept by the run (trivial on `LP`, $\chi_{ab}$ on `LLP`, $\mathbb{Z}_2^2$ on `F^3`).
3. **Higher-rank bundles (`SU(N)`, $N \ge 3$):** In $SU(N)$ ($N \ge 3$), $R(l)$ can have $-1$ as an eigenvalue (giving a non-zero hand) without $R(l) = -I_N$ and without being the common point $Q_8$.

### 3. Section 3 — "Every odd run brings its own level": is this `SE3` again in other words?
- **YES — IT IS LITERALLY `SE3` GENERALIZED TO EVERY ODD RUN, NOT A DERIVATION THAT REMOVES A CHOICE.**
- The number-theoretic fact ($r^2 = tr + 1$ has $r^2 \equiv -1 \pmod N \iff N \mid (t^2 + 4)$ for odd $N$) is exact (`m127_audit.py` `[3]`).
- **However**, nothing in the math forces the gauge group's rank/level to equal the odd part of $t^2 + 4$ — especially here, where §1 and §4 just proved the moves do **NOT** act on the `5`! Calling this *"the level need not be chosen beside the run"* repackages `GENESIS` `SE3` (**POSTULATED**) as if the choice disappeared (and §6 itself admits *"that the matter's index is the run's own level still has to be said"*).

### 4. Section 5 — "No room for the split on the tick": is what may sit on the fibre put too narrowly?
- **Actually STRONGER than `B2065` realizes — holds even for non-abelian flat `SU(5)` bundles on crystal 205 (`P a -3`), with two narrow caveats:**
  - If $V_T = I_5$, the crystal relations $T A T^{-1} = B A$, $T B T^{-1} = A$ force $V_B = V_A = I_5$ **even for non-abelian `SU(5)`** (no abelian assumption needed!).
  - Even if $V_T \neq I_5$ in a **non-abelian** representation of `P a -3` into `SU(5)` (e.g. $T \mapsto$ 3-cycle in $A_4 \subset SU(3) \subset SU(5)$), the stabilizer of each special point is $\langle T \rangle \cong \mathbb{Z}_6$, so the local index at the special points depends **only** on the eigenvalues of $V_T$ (which satisfy $V_T^6 = I_5$ and are already among the 41 non-trivial classes killed by §1's anomaly check!).
  - **What IS genuinely left out:** (i) **non-flat** (curved) `SU(5)` gauge fields on the crystal, and (ii) relaxing the least axis $n = 3$ to $n = 9$ (where §1 noted a second anomaly-free field appears).

### 5. The count (`14`) — traded and called saved? And is "picking three ticks would not lower it" right?
- **THREE TRADES CALLED SAVINGS IN THE COUNT OF `14`:**
  1. **Dropping `5` (`SE3` trade):** Dropping the whole number `5` by adopting the postulated rule *"gauge level = odd part of discriminant (`SE3`)"* (or *"least level with $-1$ a square"*) is a **trade**, not a free saving — §6's own next sentence admits *"that the matter's index is the run's own level still has to be said"*, yet does not count it in the `14`!
  2. **Dropping Row 7 by adding "the least axis" (1-for-1 trade):** §1 explicitly proves Row 7 (*"field on the five is still"*) vanishes **only** if you add the new premise **"take the least axis"** (at $3n$, a second anomaly-free field appears!). Dropping Row 7 (`-1`) while adding *"least axis"* (`+1`) is a **net `0` trade**, not `-1`.
  3. **Compressing Row 3 (`4 -> 2`):** §2 itself quotes the SM seat's warning (*"It is a trade, and not a gift"*), yet §6 still takes a net `-2` credit for replacing *"common point + two sign choices"* with *"an `SU(2)` doublet + has a hand"* (which still requires rank 2, unitarity `SU(2)` over `SL(2, C)`/`U(2)`, and non-zero hand).
- **Is "picking three ticks would not lower it" right? — YES:** Dropping *"least axis"* and *"axis yes/no"* is offset by picking one specific run (`F^3`) out of infinitely many odd runs, while still needing `SE3`.

### 6. "Named and not chosen": does the page keep that promise in every sentence?
- **Mostly yes, with two clear slips:**
  1. **§3 & §6** (*"So the level need not be chosen beside the run"* / *"the five comes with the run"*): treats `SE3` (a postulated rule) as if it were not a choice.
  2. **§1 vs "Not claimed":** "Not claimed" states *"anything asks for the least (GENESIS ranks nothing least or first)"*, yet §1 uses *"the axis has to be the least"* as a load-bearing premise to kill the extra anomaly-free field at $3n$ (so "least" IS chosen in §1!).
