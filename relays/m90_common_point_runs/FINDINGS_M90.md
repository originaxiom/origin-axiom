# Card M90 — The Common Point on Every Closed Run of Moves (Blind, P-893, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed and pushed at `bb5ef2f96` with fixed size bound $N_{\max} = 16$ before writing or running any code; unchanged since).
- **Blind rule upheld:** `main`'s sealed answer (`ea45a925...`) was not searched for or inspected; no other seat was consulted.
- **Computation & outputs:** [m90_common_point_runs.py](m90_common_point_runs.py), [m90_common_point_runs_run.json](m90_common_point_runs_run.json), and `plate-data/1` figures [m90_share_fractions_by_size.plate-data.json](m90_share_fractions_by_size.plate-data.json) and [m90_mean_share_convergence.plate-data.json](m90_mean_share_convergence.plate-data.json) (both validated with `plate.seat_data_problems(d) == []`).
- **Scope:** Strictly data-free (**0 of 19**). Nothing is put in except the moves $L, R, P$ and their common point $\rho_0$.

---

## 1. What Decides the Phase-Circle Share Where $S(\theta) \neq 0$

At the unique irreducible $\mathrm{SU}(2)$ representation $\rho_0 : F_2 = \langle A, B \rangle \to \mathrm{SU}(2)$ with $\operatorname{tr}(A) = \operatorname{tr}(B) = \operatorname{tr}(AB) = 0$ (e.g. $A = i\sigma_1$, $B = i\sigma_2$, $AB = -i\sigma_3$), the commutator is $l = [A, B] = -I$, so the entire 2-dimensional space lies in the $W = \ker(\rho_0(l) + I)$ eigenspace ($\dim W = 2$).

Directly solving the intertwiner equations in $\mathrm{SU}(2)$ (verified to `< 1e-12` in [m90_common_point_runs.py](m90_common_point_runs.py)) gives:
- $U_L = \frac{1 - i\sigma_1}{\sqrt{2}}$ (order `8` in $\mathrm{SU}(2)$, order `4` in $\mathrm{SO}(3)$),
- $U_P = \frac{i\sigma_1 + i\sigma_2}{\sqrt{2}}$ (order `4` in $\mathrm{SU}(2)$, order `2` in $\mathrm{SO}(3)$),
- $U_R = \pm U_P U_L U_P^{-1}$.

Together, $U_L$ and $U_P$ generate the **binary octahedral group $2O \subset \mathrm{SU}(2)$** (order `48`), whose projective image in $\mathrm{SO}(3) = \mathrm{SU}(2) / \{\pm I\}$ is the **octahedral rotation group $O \cong S_4$** (order `24`, with `1` element of order `1`, `9` of order `2`, `8` of order `3`, and `6` of order `4`).

For any closed run $w = L^{m_1} P L^{m_2} P \cdots L^{m_k} P$ ($k$ odd), the orientation-reversing lift on the non-orientable mapping torus is $X(\theta) = e^{i\theta} U(w)$ with $U(w) = U_L^{m_1} U_P \cdots U_L^{m_k} U_P \in 2O$ having eigenvalues $e^{\pm i\phi}$ ($\phi_{\min} \in [0, \pi/2]$). By `T-MIRRORS-INDEX`,
$$S(\theta) = \operatorname{sgn}(\sin(\theta + \phi_{\min})) + \operatorname{sgn}(\sin(\theta - \phi_{\min})),$$
which is nonzero ($\pm 2$) on the two open intervals $(\phi_{\min}, \pi - \phi_{\min}) \cup (\pi + \phi_{\min}, 2\pi - \phi_{\min})$ of combined length $2\pi(1 - 2\phi_{\min}/\pi)$. Thus the **share of the phase circle where $S \neq 0$** is determined **solely** by the order $d(w) \in \{1, 2, 3, 4\}$ of $U(w)$ in $O \cong S_4$ (verified both analytically and on a `10,000`-point phase grid for every conjugacy class):

| Order of $U(w)$ in $O \cong S_4$ | $|\operatorname{tr} U(w)|$ | $\phi_{\min}$ | Exact Share of Phase Circle ($S \neq 0$) | Elements in $S_4$ | Parity in $S_4$ |
|---:|:---:|:---:|:---:|---:|:---|
| `1` | $2$ | $0$ | **`1`** (`100%`) | `1` | Even ($A_4$) |
| `4` | $\sqrt{2}$ | $\pi/4$ | **`1/2`** (`50%`) | `6` | Odd ($S_4 \setminus A_4$) |
| `3` | $1$ | $\pi/3$ | **`1/3`** (`33.33%`) | `8` | Even ($A_4$) |
| `2` | $0$ | $\pi/2$ | **`0`** (`0%`, $S \equiv 0$) | `9` (`3` even, `6` odd) | Both (`3` in $A_4$, `6` in $S_4 \setminus A_4$) |

### Exact Parity Selection Rule by Size $N = \sum_{j=1}^k m_j$

In $S_4$, both $U_L$ (`4`-cycle) and $U_P$ (`2`-cycle) are **odd** permutations. Since $k$ is odd, $\operatorname{sgn}_{S_4}(U(w)) = (-1)^{N + k} = -(-1)^N$:
- **Odd size $N$:** $U(w) \in A_4$ (**even**), so **only shares `{0, 1/3, 1}` occur** (`share = 1/2` is forbidden).
- **Even size $N$:** $U(w) \in S_4 \setminus A_4$ (**odd**), so **only shares `{0, 1/2}` occur** (`share = 1/3` and `share = 1` are forbidden).

---

## 2. Exact Counts by Size ($N = 0 \dots 16$) and the Large-$N$ Limit

All cyclic words $L^{m_1} P \cdots L^{m_k} P$ ($k$ odd, $m_j \ge 1$, $\sum_{j=1}^k m_j = N$, up to cyclic rotation) were enumerated exhaustively for $N = 1 \dots 16$ (`4,400` cyclic words total, plus the degenerate size-`0` word $P$):

| Size $N$ | Cyclic Runs | `share = 0` | `share = 1/3` | `share = 1/2` | `share = 1` | Nonzero-Share % | Mean Share | Rooted Runs ($2^{N-2}$ for $N \ge 2$) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `0` (`P`) | `1` | `1` | `0` | `0` | `0` | `0.00%` | `0.00000` | `1` |
| `1` (`LP`) | `1` | `0` | `1` | `0` | `0` | `100.00%` | `0.33333` | `1` |
| `2` (`L^2P`) | `1` | `0` | `0` | `1` | `0` | `100.00%` | `0.50000` | `1` |
| `3` | `2` | `0` | `1` | `0` | `1` | `100.00%` | `0.66667` | `2` |
| `4` | `2` | `1` | `0` | `1` | `0` | `50.00%` | `0.25000` | `4` |
| `5` | `4` | `1` | `3` | `0` | `0` | `75.00%` | `0.25000` | `8` |
| `6` | `6` | `3` | `0` | `3` | `0` | `50.00%` | `0.25000` | `16` |
| `7` | `10` | `2` | `7` | `0` | `1` | `80.00%` | `0.33333` | `32` |
| `8` | `16` | `7` | `0` | `9` | `0` | `56.25%` | `0.28125` | `64` |
| `9` | `30` | `7` | `19` | `0` | `4` | `76.67%` | `0.34444` | `128` |
| `10` | `52` | `27` | `0` | `25` | `0` | `48.08%` | `0.24038` | `256` |
| `11` | `94` | `24` | `63` | `0` | `7` | `74.47%` | `0.29787` | `512` |
| `12` | `172` | `85` | `0` | `87` | `0` | `50.58%` | `0.25291` | `1024` |
| `13` | `316` | `77` | `211` | `0` | `28` | `75.63%` | `0.31118` | `2048` |
| `14` | `586` | `291` | `0` | `295` | `0` | `50.34%` | `0.25171` | `4096` |
| `15` | `1096` | `276` | `729` | `0` | `91` | `74.82%` | `0.30474` | `8192` |
| `16` | `2048` | `1031` | `0` | `1017` | `0` | `49.66%` | `0.24829` | `16384` |

*(Note: Dihedral necklace counts — identifying reversals as well as cyclic shifts — are also stored in [m90_common_point_runs_run.json](m90_common_point_runs_run.json); reversal preserves $|\operatorname{tr} U(w)|$ and therefore preserves the share on every run, and shares the exact same large-$N$ limit.)*

### Exact Large-$N$ Limit (Proved via Transfer Matrix on $S_4 \times \mathbb{Z}/2\mathbb{Z}$)

The `48 x 48` transfer matrix on $(g, p) \in S_4 \times \mathbb{Z}/2\mathbb{Z}$ (steps $L$ and $PL$, verified to reproduce exact rooted integer counts for every $N = 1 \dots 16$ with `0` error) has:
- **Dominant eigenvalues:** exactly **`{+2, -2}`** (each simple, corresponding to the bipartite alternation between $A_4$ at odd $N$ and $S_4 \setminus A_4$ at even $N$),
- **Subdominant spectral radius:** **$\sqrt{2} \approx 1.414214$**, giving exact exponential convergence rate **$O(2^{-N/2})$** (and since aperiodic necklaces dominate cyclic words by $1 - O(2^{-N/2})$, cyclic, dihedral, and rooted words all share the exact same large-$N$ limit):

| Limit Regime | `share = 0` | `share = 1/3` | `share = 1/2` | `share = 1` | Nonzero-Share Fraction | Mean Share | Verified at $N = 39, 40$ |
|:---|---:|---:|---:|---:|---:|---:|:---|
| **Odd $N \to \infty$** (uniform on $A_4$) | **`1/4`** (`0.25`) | **`2/3`** (`0.66667`) | **`0`** | **`1/12`** (`0.08333`) | **`3/4`** (`75%`) | **`11/36`** (`0.30556`) | $N = 39$: `0.30555659` |
| **Even $N \to \infty$** (uniform on $S_4 \setminus A_4$) | **`1/2`** (`0.50`) | **`0`** | **`1/2`** (`0.50`) | **`0`** | **`1/2`** (`50%`) | **`1/4`** (`0.25000`) | $N = 40$: `0.25000065` |
| **Cesàro / Combined limit** (uniform on $S_4$) | **`3/8`** (`0.375`) | **`1/3`** (`0.33333`) | **`1/4`** (`0.25`) | **`1/24`** (`0.04167`) | **`5/8`** (`62.5%`) | **`5/18`** (`0.27778`) | — |

---

## 3. Outcome Against Pre-Registered Expectations (`bb5ef2f96`)

- **E1 (Confirmed 100%):** $\langle U_L, U_P \rangle = 2O$ (order `48`), projecting to $O \cong S_4$ (order `24`); the phase share takes only the four exact rational values `{0, 1/3, 1/2, 1}` decided purely by the order in $S_4$, confirmed on a `10,000`-point phase grid.
- **E2 (Confirmed 100%):** Exact parity selection rule holds across all `N = 1..16` (even $N$: only `{0, 1/2}`; odd $N$: only `{0, 1/3, 1}`).
- **E3 (Confirmed 100% and sharpened):** The transfer matrix has exact dominant eigenvalues `{+2, -2}` and subdominant spectral radius $\sqrt{2}$, proving uniform equidistribution on $A_4$ (odd $N$, mean share `11/36`, nonzero fraction `3/4`) and $S_4 \setminus A_4$ (even $N$, mean share `1/4`, nonzero fraction `1/2`), with combined Cesàro mean share `5/18` and exact decay rate $2^{-N/2}$.
- **E4 (Upheld):** Strictly `0 of 19`, blind, nothing put in except the moves.

---

## 4. What This Table Does Not Say

1. **No knot is chosen and no empirical parameter is touched (`0 of 19`).** Every closed run of moves with odd swap count is treated on an equal footing.
2. **Only the unique common point $\rho_0$ ($\operatorname{tr} A = \operatorname{tr} B = \operatorname{tr} AB = 0$) is evaluated here.** Higher-rank representations or non-common-point characters are not part of this card.
