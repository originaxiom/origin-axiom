# Card M91 — Two Roads on One Run (Blind, P-894, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed and pushed at `dc0b28a3f` with explicit pass/fail criteria before writing or running any code; unchanged since).
- **Blind rule upheld:** `main`'s sealed expectation (`24fd5c44...`) was not searched for or inspected; no other seat was consulted.
- **Computation & outputs:** [m91_two_roads_on_one_run.py](m91_two_roads_on_one_run.py), [m91_two_roads_on_one_run_run.json](m91_two_roads_on_one_run_run.json), and `plate-data/1` figures [m91_swap_primes.plate-data.json](m91_swap_primes.plate-data.json) and [m91_center_6y_alignment.plate-data.json](m91_center_6y_alignment.plate-data.json) (both validated with `plate.seat_data_problems(d) == []`).
- **Scope:** Strictly data-free (**0 of 19**). Every closed run / class is tested; none picked.

---

## 1. Does the Swap Act on $\mathbb{C}^5$ at Level 5 as $L$ and $R$ Do, in How Many Ways, and at Which Odd Primes?

- **Which odd primes:** Because the swap $\sigma = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \in \mathrm{GL}_2(\mathbb{F}_p)$ has $\det(\sigma) = -1$, conjugating $\mathrm{SL}_2(\mathbb{F}_p)$ by $\sigma$ sends $\mathrm{Weil}_p(r) \mapsto \mathrm{Weil}_p(-r)$. Therefore, a linear/unitary intertwiner $V_\sigma$ ($V_\sigma L = R V_\sigma$, $V_\sigma R = L V_\sigma$) exists on $\mathbb{C}^p$ **if and only if $-1$ is a quadratic residue mod $p$, i.e. $p \equiv 1 \pmod 4$**.
- Verified directly by exact nullspace dimension of the intertwining equations across all `10` odd primes $3 \le p \le 31$:
  - **$p \equiv 1 \pmod 4$** (`p = 5, 13, 17, 29`): **`swap_acts_linearly = True`, `intertwiner_dim = 2`**.
  - **$p \equiv 3 \pmod 4$** (`p = 3, 7, 11, 19, 23, 31`): **`swap_acts_linearly = False`, `intertwiner_dim = 0`** ($\sigma$ swaps the two inequivalent Weil representations $\mathrm{Weil}_p(1) \leftrightarrow \mathrm{Weil}_p(-1) \cong \overline{\mathrm{Weil}_p(1)}$).
- **At $p = 5$, in how many ways:** Since $\mathrm{Weil}_5 = V_+^{(3)} \oplus V_-^{(2)}$ splits into two irreducible $\mathrm{SL}_2(\mathbb{F}_5)$-summands (the $+1$ and $-1$ eigenspaces of $P_0 = \rho(-I_2)$), the unitary intertwiners form a **2-parameter continuous family $\mathrm{U}(1) \times \mathrm{U}(1)$** (independent phases on $V_+^{(3)}$ and $V_-^{(2)}$).
  - Requiring **$V_\sigma^2 = I_5$** (involution) leaves exactly **`4` discrete choices** $V_\sigma = s_+ V_+ + s_- V_-$ with $(s_+, s_-) \in \{+1, -1\}^2$, where the canonical block involutions have eigenvalues `[+1, -1, -1]` on $V_+^{(3)}$ ($\det = +1$) and `[+1, -1]` on $V_-^{(2)}$ ($\det = -1$), so $\det(V_\sigma) = -s_+$.
  - Requiring both **$V_\sigma^2 = I_5$ and $\det(V_\sigma) = +1$** leaves exactly **`2` discrete choices** (`s_+ = -1, s_- = \pm 1`).

---

## 2. How Does the Hand of a State Compare With Its Conjugate? Is the Half Still a Choice?

On $\rho_0 \otimes \Lambda^\bullet(\mathbb{C}^5)$, $l = [A, B]$ acts as $-I$ on $\rho_0$ and $+I$ on $\Lambda^\bullet(\mathbb{C}^5)$, so $l = -I$ everywhere. Under Hodge duality $\Lambda^k(\mathbb{C}^5) \cong \overline{\Lambda^{5-k}(\mathbb{C}^5)}$ (which swaps $\Lambda^{\text{even}} \leftrightarrow \Lambda^{\text{odd}}$), an eigenstate $\psi$ of $V$ with eigenvalue $e^{i\beta}$ pairs with its conjugate $\bar\psi$ having eigenvalue $\det(V)\, e^{-i\beta}$. Verified across all `32` states and all `4` $S_4$-order classes (`50` random unitary tests each):
- **When $\det(V) = +1$** (all of $\mathrm{SL}_2(\mathbb{F}_5)$, the gauge centre $V = \exp(2\pi i \phi\, 6Y)$, and the `2` $\det = +1$ involutions $V_\sigma$):
  $$S(\bar\psi) = -S(\psi) \qquad \text{(exact opposite hands on every conjugate pair)}.$$
  Because a right-handed mode of charge $R$ is a left-handed mode of charge $\bar R$, $\Lambda^{\text{even}}$ and $\Lambda^{\text{odd}}$ are **opposite-handed CPT conjugates of one chiral multiplet**, NOT a vector-like doubling. Thus **the choice of exterior half ("matter is one half and not both") is no longer an independent bit** once $S \neq 0$ (flipping $T \mapsto -T$ merely exchanges which half is Left vs Right).
- **When $\det(V) = -1$** (the `2` $\det = -1$ involutions $V_\sigma$): $S(\bar\psi) = +S(\psi)$ (**same hand** on $\psi$ and $\bar\psi$, vector-like doubling).

---

## 3. With $V$ the Moves' Own $\mathrm{Weil}_5$ Action: On Which Runs Do $Q, u, d, e, L$ All Get the Same Hand?

**None (`0` classes out of all `2,880` reachable odd-swap classes).**

For each of the `4` involution choices $V_\sigma = (s_+, s_-)$, the full finite group $\langle (U_L, V_L),\ (U_P, V_\sigma) \rangle \subset S_4 \times \mathrm{U}(5)$ was enumerated exhaustively: exact order **`5,760`**, containing **`2,880` odd-swap classes** (covering every reachable $(U(w), V(w))$ across all closed runs of all sizes):

| $V_\sigma = (s_+, s_-)$ | $\det(V_\sigma)$ | Total Group Order | Reachable Odd-Swap Classes | Classes With All `15` States of $Q, u, d, e, L$ Same Nonzero Hand | Max Same-Hand States (of `15`) | Best Breakdown `(ord, +2, -2, 0, wall)` |
|:---|---:|---:|---:|---:|---:|:---|
| `(+1, +1)` | `-1` | `5,760` | `2,880` | **`0`** | `8` | `(4, 8, 0, 7, 0)` |
| `(+1, -1)` | `-1` | `5,760` | `2,880` | **`0`** | `8` | `(4, 0, 8, 7, 0)` |
| `(-1, +1)` | `+1` | `5,760` | `2,880` | **`0`** | `8` | `(4, 0, 8, 7, 0)` |
| `(-1, -1)` | `+1` | `5,760` | `2,880` | **`0`** | `8` | `(4, 8, 0, 7, 0)` |

Even if $V(w)$ is additionally multiplied by an arbitrary continuous gauge-centre twist $\exp(2\pi i t\, 6Y)$, only `2` of the `2,880` odd-swap classes (the scalar-on-$V_\pm$ elements in the order-`1` $S_4$ class, where the moves' own non-central action has dropped out) can ever align all `15` states.

---

## 4. With $V = \exp(2\pi i\, \phi\, 6Y)$ in the Gauge Centre: On Which Runs, and for Which $\phi$?

With $6Y \in \{+1\ (Q),\ +2\ (d),\ +6\ (e),\ -3\ (L),\ -4\ (u)\}$ (and $0$ on $\nu^c$), verified both analytically and on a `120,000`-point $\phi$-grid across all `4` $S_4$-order classes:

| $S_4$-Order Class of $U(w)$ | Phase Share (`M90`) | Asymptotic Run Share (`M90`) | All `5` of $\{Q, u, d, e, L\}$ Get Same Nonzero Hand? | Exact $\phi$-Set (Measure) |
|:---|:---:|:---:|:---:|:---|
| **Order `1`** ($U(w) = \pm I$, odd $N \ge 3$) | `1` | `1/12` of odd $N$ (`1/24` all) | **YES** | **$\phi \in (1/6,\ 1/4) \cup (3/4,\ 5/6)$** (measure **`1/6`**; $\nu^c$ sits on the wall) |
| **Order `4`** (even $N \ge 2$) | `1/2` | `1/2` of even $N$ (`1/4` all) | **NO** | Empty (`measure = 0`; $2\phi < 3/8 \implies \phi < 3/16$ contradicts $-3\phi \in (1/8, 3/8) \implies \phi > 5/24$) |
| **Order `3`** (odd $N \ge 1$) | `1/3` | `2/3` of odd $N$ (`1/3` all) | **NO** | Empty (`measure = 0`; narrower arc $(1/6, 1/3)$) |
| **Order `2`** (all $N \ge 4$) | `0` | `1/4` odd, `1/2` even (`3/8` all) | **NO** | Empty (`measure = 0`; $S \equiv 0$) |

---

## 5. Which $\phi$ Gives $T^2 = P_0$ on $\mathbb{C}^5$, and What Happens There?

Requiring $V(\phi)^2 = \exp(4\pi i\, \phi\, 6Y) = P_0$ ($+1$ on $V_+^{(3)}$ where $6Y = -2$, $-1$ on $V_-^{(2)}$ where $6Y = +3$) demands $4\phi \in \mathbb{Z}$ and $6\phi \in \mathbb{Z} + \frac{1}{2}$, which selects **exact $\phi \in \{1/4,\ 3/4\}$** — precisely the outer **wall boundaries** of Q4's open intervals $(1/6, 1/4)$ and $(3/4, 5/6)$! ($V(\phi)^2 = -P_0$ has **no** solution.)

At **$\phi = 1/4$** (and with all signs negated at **$\phi = 3/4$**):

| $S_4$-Order Class | $Q$ ($6Y = +1$) | $L$ ($6Y = -3$) | $u$ ($6Y = -4$) | $d$ ($6Y = +2$) | $e$ ($6Y = +6$) | $\nu^c$ ($6Y = 0$) |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| **Order `1`** | **`+2`** | **`+2`** | `WALL` | `WALL` | `WALL` | `WALL` |
| **Order `4`** | **`+2`** | **`+2`** | `0` | `0` | `0` | `0` |
| **Order `3`** | **`+2`** | **`+2`** | `0` | `0` | `0` | `0` |
| **Order `2`** | `WALL` | `WALL` | `0` | `0` | `0` | `0` |

**What happens there:** Because $P_0 = -1$ on weak doublets ($Q, L$) and $P_0 = +1$ on weak singlets ($u, d, e, \nu^c$), $V^2 = P_0$ forces $V = \pm i$ on the weak doublets and $V = \pm 1$ on all weak singlets. Consequently, **the weak doublets $Q$ and $L$ get one and the same nonzero hand on every non-order-2 run (`5/8` of all large-$N$ runs), while all four weak singlets ($u, d, e, \nu^c$) vanish ($S = 0$) on every order-`3`/`4`/`2` run and sit on the wall on every order-`1` run**.

---

## 6. Verdict Against Pre-Registered Pass / Fail Criteria (`dc0b28a3f`)

- **E1 (Q1):** **PASS** — exact $p \equiv 1 \pmod 4$ theorem across $3 \le p \le 31$, exact $\mathrm{U}(1)^2$ / `4`-involution / `2`-det-1 classification at $p = 5$.
- **E2 (Q2):** **PASS** — $S(\bar\psi) = -S(\psi)$ for $\det V = +1$ (half is no longer an independent choice once $S \neq 0$) and $S(\bar\psi) = +S(\psi)$ for $\det V = -1$.
- **E3 (Q3):** **PASS** — `0 / 2,880` odd-swap classes give all `15` states of $Q, u, d, e, L$ one shared hand under the moves' own $\mathrm{Weil}_5$ action (max `8 / 15`).
- **E4 (Q4):** **PASS** — ONLY order-`1` runs in $S_4$ succeed, on exact $\phi \in (1/6, 1/4) \cup (3/4, 5/6)$ (measure `1/6`).
- **E5 (Q5):** **PASS** — exact $\phi \in \{1/4, 3/4\}$ (boundary of E4's intervals), giving $Q = L \neq 0$ on all order-`1, 3, 4` runs and $u = d = e = \nu^c = 0$ (or wall on order `1`).
- **E6:** **UPHELD** — blind, data-free (`0 of 19`), no knot picked.
