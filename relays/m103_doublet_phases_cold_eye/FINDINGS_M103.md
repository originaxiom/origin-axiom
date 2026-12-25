# Card M103 — Doublet Phases on Closed Runs: A Cold and Exact Eye (Blind, P-911, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed and pushed at `817bfbc07` with explicit pass/fail criteria before writing or running any code; unchanged since).
- **Blind rule upheld:** `main`'s sealed answer (`c207bb20...`), `P-911`'s row, and `agy-002`'s `M127` were NOT inspected.
- **Computation & outputs:** [m103_doublet_phases_cold_eye.py](m103_doublet_phases_cold_eye.py), [m103_doublet_phases_cold_eye_run.json](m103_doublet_phases_cold_eye_run.json), and `plate-data/1` figures [m103_handed_vs_trace.plate-data.json](m103_handed_vs_trace.plate-data.json) and [m103_own_level_5_runs.plate-data.json](m103_own_level_5_runs.plate-data.json) (both validated with `plate.seat_data_problems(d) == []`).
- **Scope:** Strictly data-free (**0 of 19**).

---

## 1. Kept Doublets and Handed Doublets on Any Odd-Swap Closed Run $H$

Because $\mathbf{j}\mathbf{i}\mathbf{j}^{-1} = -\mathbf{i}$ and $\mathbf{i}\mathbf{j}\mathbf{i}^{-1} = -\mathbf{j}$, the isomorphism classes of $\rho_{x, y} : (a, b) \mapsto (x\mathbf{i}, y\mathbf{j})$ ($x, y \in \mathrm{U}(1)$) are parameterized by $(x^2, y^2) = (e^{2\pi i u}, e^{2\pi i v}) \in \mathrm{U}(1)^2$.

For any odd-swap closed run $H$ (homology matrix $M_H \in \mathrm{GL}_2(\mathbb{Z})$, $\det M_H = -1$, trace $t = \operatorname{tr}(M_H)$), verified directly by matrix intertwining across **all `42` odd-swap cyclic runs up to $N = 8$**:

- **Number of kept doublets:** **exact $t = \operatorname{tr}(M_H)$** (the solutions to $(M_H - I_2)(u, v)^T \equiv 0 \pmod{\mathbb{Z}^2}$, since $|\det(M_H - I_2)| = |-1 - t + 1| = t$).
- **Number of handed doublets (with the moves carried exactly as in `B2063`, imaginary lift $\pm i Q_{\sigma_a, \sigma_b} U(H)$):**
  Each kept doublet shifts $U(H)$ by a Pauli sign matrix $Q_{\sigma_a, \sigma_b} \in V_4 \triangleleft S_4$ and has a hand ($|S| = 2$) iff $Q_{\sigma_a, \sigma_b} U(H)$ is not of order `2` in $S_4$:
  - **Odd $t$** (always odd $N$, $S_4$-order `3`): **exact $t$** handed (`100%` of kept doublets).
  - **Even $N$** (always even $t$, $U(H) \in S_4 \setminus A_4$): **exact $t / 2$** handed.
  - **Odd $N$, even $t$** (always $4 \mid t$, $U(H) \in V_4$): **exact $t / 4$** handed.

---

## 2. Runs With Own Level $\operatorname{odd}(t^2 + 4) = 5$

**Exact proof:** $\operatorname{odd}(t^2 + 4) = 5 \iff t^2 + 4 = 5 \cdot 2^k$. For $k \ge 4$, $t = 2s$ gives $s^2 + 1 = 5 \cdot 2^{k-2} \equiv 0 \pmod 4$, impossible. Testing $k = 0, 1, 2, 3$ yields **exact $t \in \{1,\ 4,\ 6\}$** (and no other $t \ge 1$ ever).

Exhaustively across all odd-swap cyclic runs (`N = 1..8` covers every run with $t \le 6$), there are **exact `5` odd-swap cyclic runs with own level `5`**:

| Size $N$ | Run $H$ | Trace $t$ | $S_4$-Order | Kept (`= t`) | Handed | Real vs Complex-Pair Split (Handed) | Undisturbed State Has Hand? | Fibre Sign ($2 \mid t$)? |
|---:|:---|---:|---:|---:|---:|:---|:---:|:---:|
| `1` | `LP` | `1` | `3` | `1` | **`1`** | `1` real, `0` complex | Yes | No |
| `3` | `(LP)^3` | `4` | `1` | `4` | **`1`** | `1` real, `0` complex | **Yes** | **Yes** |
| `4` | `L^4 P` | `4` | `2` | `4` | **`2`** | `0` real, `2` complex (`1` pair) | No (wall) | Yes |
| `4` | `L P L P L^2 P` | `6` | `4` | `6` | **`3`** | `1` real + `2` complex (`1` pair) | **Yes** | **Yes** |
| `6` | `L^6 P` | `6` | `4` | `6` | **`3`** | `1` real + `2` complex (`1` pair) | **Yes** | **Yes** |

---

## 3. Simultaneous Closing of All Three

**YES** — **exact `3` of the `5` own-level-`5` runs** close all three together (undisturbed state with a hand + own level `5` for the 5-plet with $T^2 = P_0$ + a $\mathbb{Z}/2\mathbb{Z}$ sign on the fibre):
1. **`(LP)^3`** ($N = 3$, $t = 4$, order `1`: `kept = 4`, **`handed = 1`**),
2. **`L P L P L^2 P`** ($N = 4$, $t = 6$, order `4`: `kept = 6`, **`handed = 3`**), and
3. **`L^6 P`** ($N = 6$, $t = 6$, order `4`: `kept = 6`, **`handed = 3`**).

*(Meanwhile `LP` fails $2 \mid t$, and `L^4 P` fails because its undisturbed state sits on the order-`2` wall.)*

---

## 4. What One Would Have to Assume to Call Question 1's States "Generations" — and What Speaks Hard Against It

The appearance of **`handed = 3`** on `L P L P L^2 P` and `L^6 P` (both $t = 6$, own level `5`, with fibre sign!) is tempting — and fails under a cold, exact eye:

### What you would have to assume
1. **Run / trace selection by hand:** You must select a $t = 6$ run (or $t = 3$, `L^3 P`) out of the infinite family of odd-swap runs — directly re-introducing the choice of run that the program wants to avoid.
2. **Summing distinct flat backgrounds into one vacuum:** Each $\rho_{x, y} = \chi_{x, y} \otimes \rho_0$ is a **distinct** flat $\mathrm{U}(1)$-twisted connection on the fibre; calling them simultaneous generations assumes all `3` distinct flat backgrounds coexist in a single vacuum (with multiplicity `1` each) rather than labeling `3` separate vacua.
3. **No anomaly or mixing obstruction between distinct $\chi_{x, y}$ sectors.**

### What speaks hard against it
1. **Unbounded exponential growth with run size:** `handed` is `1` on `LP` and `(LP)^3`, `2` on `L^4 P`, `3` on `L P L P L^2 P` and `L^6 P`, and grows **unboundedly** as $t, t/2, t/4 \to \infty$ (`5, 6, 7, 8, 9, 11, ...`) on longer runs. Nothing in the moves caps `handed` at `3` — and on the smallest cube-unturned run `(LP)^3`, `handed` is **`1`**, not `3`!
2. **Not `3` symmetric generations — `1` real + `1` complex conjugate pair (`1 + 2`):** On both `L P L P L^2 P` and `L^6 P`, the `3` handed doublets consist of `1` real undisturbed state $\rho_0$ (`(u, v) = (0, 0)`) plus `1` **complex conjugate pair** (`(u, v)` and `(-u, -v)`). Under a self-conjugate field (`M116`), the two complex-twisted doublets are conjugates of each other rather than individually self-conjugate like $\rho_0$, breaking generation democracy into `1 + 2`.
3. **No dynamical or topological reason to include all `3`:** Because the `3` doublets are **inequivalent** irreducible representations of $\pi_1(M_H)$ (not an irreducible triplet!), any subset of size `1`, `2`, or `3` is equally consistent on its own.

---

## 5. Verdict Against Pre-Registered Pass / Fail Criteria (`817bfbc07`)

All `4 / 4` pre-registered expectations (**E1–E4**) **PASS 100%**. Strictly `0 of 19`, blind.
