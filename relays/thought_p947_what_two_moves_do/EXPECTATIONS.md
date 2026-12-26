# Pre-Registered Expectations — P-947: What Two Moves Do to Two Records in Finite Groups

- **Status:** A thought in pure mathematics (`P-947`, strictly data-free, **0 of 19**; zero physics vocabulary).
- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`.
- **Pre-registration rule:** Committed and pushed **before** writing or running any code, and **without** reading `B2102` or `B2103`.

## The Question (About What They Do, Not What They Are)

Take two records $x, y$ drawn from any finite group $G$, and apply two moves:
$$L(x, y) = (x, yx), \qquad P(x, y) = (y, x).$$
Every finite word $w \in \{L, P\}^*$ defines a bijection $w: G^2 \to G^2$ that preserves the subgroup $\langle x, y \rangle \le G$. On commuting pairs ($[x, y] = 1$), $w$ is linear (its abelianization matrix $M_w \in \mathrm{GL}_2(\mathbb{Z})$). On **non-commuting** pairs ($[x, y] \neq 1$), $w$ is a nonlinear permutation of the generating pairs $\Sigma(G) = \{(x, y) \in G^2 : \langle x, y \rangle = G\}$.

**What is the map of cycle lengths and fixed points of every short run $w$ (both even and odd, up to length `6`) across the whole family of small non-abelian finite groups up to order `60` ($S_3, D_4, Q_8, D_5, A_4, D_6, \mathrm{Dic}_3, D_7, S_4, \mathrm{SL}_2(\mathbb{F}_3), A_5$), sliced by commutator order $\operatorname{ord}([x, y])$?**

## Pre-Registered Expectations (Before Running Code)

- **E1 (Exact commutator-element law & odd-run parity lock):**
  - $L$ fixes the exact commutator element $[x, y] = xyx^{-1}y^{-1} \in G$ on the nose ($[x, yx] = [x, y]$), and $P$ inverts it on the nose ($[y, x] = [x, y]^{-1}$).
  - Therefore:
    1. Every **even** run ($\#P$ even) preserves the exact commutator element $[x, y]$ on every pair.
    2. Every **odd** run ($\#P$ odd) sends $[x, y] \mapsto [x, y]^{-1}$ on every pair.
    3. Consequently, on every commutator slice with $\operatorname{ord}([x, y]) \ge 3$ (so $[x, y] \neq [x, y]^{-1}$), **every odd run has `0` fixed points and exclusively even cycle lengths**!

- **E2 (Non-abelian period growth: nilpotent vs solvable vs simple):**
  - On **nilpotent class-2 groups** ($D_4, Q_8$, where $[x, y]$ is central of order `2`), every non-commuting cycle length of $w$ will divide $2 \cdot \operatorname{ord}_{\text{ab}}(M_w)$ (tightly locked to the abelianization matrix $M_w$).
  - On **metabelian / dihedral groups** ($S_3, D_5, D_6, D_7, \mathrm{Dic}_3$), cycle lengths will remain small and structured (strongly constrained by the abelian commutator subgroup).
  - On the **first non-abelian simple group $A_5$** (`|A_5| = 60`), we expect **non-abelian orbit explosion**: cycle lengths of short runs on $\Sigma(A_5)$ will break free from the abelian matrix order $\operatorname{ord}_{30}(M_w)$ and exhibit large cycles (with prime factors not dividing `60` or $\operatorname{ord}_{30}(M_w)$).

- **E3 (Fixed points of single-swap vs multi-swap odd runs on non-commuting pairs):**
  - Every single-swap odd run $L^m P$ ($m \ge 1$) fixes **zero** non-commuting pairs in **every** group $G$ (since $L^m P(x, y) = (yx^m, x) = (x, y) \implies y = x \implies [x, y] = 1$).
  - Multi-swap odd runs (starting with `(LP)^3`) **do** fix non-commuting pairs — specifically $(i, j)$ in $Q_8$ is fixed by `(LP)^3` — and **exclusively** on commutator order `2` ($[x, y]^2 = 1$).

- **E4 (Ensemble comparison across runs — no pre-crowned winner):**
  - We will tabulate the full distribution of cycle lengths, maximum cycle length, orbit count, and fixed-point count across **all** canonical cyclic runs up to length `6` (even and odd alike) on all `11` groups side by side.
  - We expect sharp algebraic departures from random-permutation baselines on solvable groups, and we will test whether any run or parity class stands out sharply on $S_4$, $\mathrm{SL}_2(\mathbb{F}_3)$, and $A_5$ — pursuing only genuine un-tweaked structural departures until we prove the exact mathematical reason behind them.
