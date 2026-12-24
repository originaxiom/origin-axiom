# Card M93 — Can the Split Stand Where the Fields Come to Rest? (Blind, P-896, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed and pushed at `de6adcea8` with explicit pass/fail criteria before writing or running any code; unchanged since).
- **Blind rule upheld:** `main`'s sealed result (`be2354e0...`) was not searched for or inspected; no other seat was consulted.
- **Computation & outputs:** [m93_split_at_rest.py](m93_split_at_rest.py), [m93_split_at_rest_run.json](m93_split_at_rest_run.json), and `plate-data/1` figures [m93_sm_backgrounds_by_size.plate-data.json](m93_sm_backgrounds_by_size.plate-data.json) and [m93_lp3_backgrounds_by_dim.plate-data.json](m93_lp3_backgrounds_by_dim.plate-data.json) (both validated with `plate.seat_data_problems(d) == []`).
- **Scope:** Strictly data-free (**0 of 19**).

---

## 1. Flat $\mathrm{SU}(5)$ Backgrounds With $T \in Z(\mathrm{SU}(5))$ Leaving $\mathrm{S}(\mathrm{U}(3) \times \mathrm{U}(2))$ and Nothing Larger

**YES — on EVERY cube-unturned odd-swap closed run $w$, and at least `3` per central choice of $\rho(T) \in Z(\mathrm{SU}(5))$.**

- **Exact theorem:** On $M_w$, $\pi_1(M_w) = \langle A, B, T \mid T A T^{-1} = w(A),\ T B T^{-1} = w(B) \rangle$. Putting $\rho(T) \in Z(\mathrm{SU}(5))$ forces $\rho(w(A)) = \rho(A)$ and $\rho(w(B)) = \rho(B)$. Requiring the centralizer of $\operatorname{im}(\rho)$ in $\mathrm{SU}(5)$ to be $\mathrm{S}(\mathrm{U}(3) \times \mathrm{U}(2))$ and nothing larger forces $\operatorname{im}(\rho) \subset Z(\mathrm{S}(\mathrm{U}(3) \times \mathrm{U}(2))) = \mathrm{U}(1)_Y = \{\exp(2\pi i \alpha\, 6Y) : \alpha \in \mathbb{R}/\mathbb{Z}\}$ (abelian!), with at least one of $\rho(A), \rho(B) \notin Z(\mathrm{SU}(5))$ ($5\alpha \notin \mathbb{Z}$).
- Since $\mathrm{U}(1)_Y$ is abelian, $\rho|_{F_2}$ factors through $H_1(F_2; \mathbb{Z}) = \mathbb{Z}^2$ where $w$ acts by $M_w \in \mathrm{GL}_2(\mathbb{Z})$ with $\det(M_w) = -1$ and $M_w \equiv I_2 \pmod 2$ (because $U(w) = 1$ in $S_4 \twoheadrightarrow S_3 = \mathrm{GL}_2(\mathbb{F}_2)$).
- Hence $|\det(M_w^T - I_2)| = \operatorname{tr}(M_w)$ is always divisible by `4` ($\ge 4$), and the `3` non-trivial 2-torsion assignments $(\alpha_A, \alpha_B) \in \{0, 1/2\}^2 \setminus \{(0, 0)\}$ ($\rho(A), \rho(B) \in \{I_5, P_0\}$ not both $I_5$) ALWAYS solve $(M_w^T - I_2)\alpha \equiv 0 \pmod 1$ and lie outside $Z(\mathrm{SU}(5))$.
- **Exact count (fixed `3+2` split, per central choice of $\rho(T) \in Z(\mathrm{SU}(5))$):**
  $$\#\text{SM backgrounds}(w) = \operatorname{tr}(M_w) - c_5(w) \ge 3, \qquad c_5(w) = |\ker(M_w^T - I_2 \text{ on } \mathbb{F}_5^2)| \in \{1, 5, 25\}.$$
  Verified across **all `132` cube-unturned odd-swap cyclic runs up to $N = 15$**:

| Size $N$ | Cube-Unturned Cyclic Runs | Min SM Backgrounds / $T$ | Max SM Backgrounds / $T$ | Runs With $c_5 > 1$ |
|---:|---:|---:|---:|---:|
| `3` (`(LP)^3`) | `1` | `3` | `3` | `0` |
| `7` | `1` | `11` | `11` | `0` |
| `9` | `4` | `35` | `75` | `1` |
| `11` | `7` | `15` | `135` | `2` |
| `13` | `28` | `75` | `307` | `8` |
| `15` | `91` | `27` | `1363` | `20` |

---

## 2. What It Does at the Cusp — and to the Leading Energy of M92

Because $\rho(A), \rho(B) \in \mathrm{U}(1)_Y$ commute, the cusp longitude holonomy is strictly trivial:
$$\rho(l) = \rho([A, B]) = I_5, \qquad \rho(T) = \omega_5^r I_5 \in Z(\mathrm{SU}(5)).$$
Therefore, **at the cusp $\langle T, l \rangle$ the background is 100% identical to the unbroken $\phi = 1/5$ (or $4/5$) background of `M92`**, and changes the leading one-loop cusp energy of `M92` by **exact zero** ($\Delta V_{\text{cusp}} = 0$). The $\mathrm{S}(\mathrm{U}(3) \times \mathrm{U}(2))$ split lives purely in the bulk (on the fibre loops $A, B$) and **stands at the exact global minimum $\phi = 1/5, 4/5$ of `M92` with zero leading energy cost**.

---

## 3. Hands of $Q, u, d, e, L$ for Each Non-Trivial Centre Element $\rho(T) = \omega_5^r I_5$ ($r = 1, 2, 3, 4$)

On $\Lambda^k(\mathbb{C}^5)$, $\rho(T) = \omega_5^r I_5$ acts as $\omega_5^{k r}$ ($k = 2$ on $\mathbf{10} = \{Q, u, e\}$, $k = 4$ on $\mathbf{\bar 5} = \{d, L\}$, $k = 0$ on $\nu^c$):

| Centre Element $\rho(T)$ | Equivalent `M92` $\phi$ | $S(Q)$ | $S(u)$ | $S(e)$ | $S(d)$ | $S(L)$ | $S(\nu^c)$ | All `5` Same Hand? |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $r = 1$ ($\omega_5^1 I_5$) | `2/5` | `+2` | `+2` | `+2` | `-2` | `-2` | `WALL` | **NO** ($\mathbf{10}$ opposite to $\mathbf{\bar 5}$) |
| **$r = 2$ ($\omega_5^2 I_5$)** | **`4/5`** (M92 min) | **`-2`** | **`-2`** | **`-2`** | **`-2`** | **`-2`** | `WALL` | **YES (all `-2`, net hand `+1`)** |
| **$r = 3$ ($\omega_5^3 I_5$)** | **`1/5`** (M92 min) | **`+2`** | **`+2`** | **`+2`** | **`+2`** | **`+2`** | `WALL` | **YES (all `+2`, net hand `-1`)** |
| $r = 4$ ($\omega_5^4 I_5$) | `3/5` | `-2` | `-2` | `-2` | `+2` | `+2` | `WALL` | **NO** ($\mathbf{10}$ opposite to $\mathbf{\bar 5}$) |

---

## 4. Complete List of All Flat $\mathrm{SU}(5)$ Backgrounds With $T \in Z(\mathrm{SU}(5))$ on $w_0 = L P L P L P$

By exact Todd–Coxeter coset enumeration on $\langle A, B \mid B A B = A,\ A B^2 A B = B \rangle$ (verified for both $(LP)^3$ and $(PL)^3$), the coinvariant quotient is the **quaternion group $\Gamma_{(LP)^3} \cong Q_8$ (order `8`)**, whose irreps are the four 1D characters $\mathbf{1}, \chi_A, \chi_B, \chi_C$ and the unique 2D irrep $\mathbf{2} = \rho_0$.

Exhaustive enumeration of all 5-dimensional $\det(A) = \det(B) = +1$ representations of $Q_8$ yields **exact `20` flat $\mathrm{SU}(5)$ backgrounds per central choice of $\rho(T)$** (`14` abelian with $\rho(l) = I_5$ and `6` non-abelian containing $\mathbf{2}$ with $\rho(l) \neq I_5$), partitioned into **`10` unbroken gauge-group types** (every centralizer dimension independently verified by commutant SVD):

| Unbroken Subgroup of $\mathrm{SU}(5)$ | $\dim$ in $\mathfrak{su}(5)$ | Abelian? | Cusp $\rho(l) = I_5$? | Count (per $T$) | $Q_8$ Irrep Decomposition (`m_1, m_A, m_B, m_C, m_2`) |
|:---|---:|:---:|:---:|---:|:---|
| **$\mathrm{SU}(5)$** | `24` | Yes | Yes | `1` | `5 x 1` |
| **$\mathrm{S}(\mathrm{U}(4) \times \mathrm{U}(1))$** | `16` | Yes | Yes | `3` | `4 x chi + 1` ($\chi \in \{\chi_A, \chi_B, \chi_C\}$) |
| **$\mathrm{S}(\mathrm{U}(3) \times \mathrm{U}(2))$ (SM)** | `12` | Yes | Yes | **`3`** | `3 x 1 + 2 x chi` ($\chi \in \{\chi_A, \chi_B, \chi_C\}$) |
| **$\mathrm{S}(\mathrm{U}(3) \times \mathrm{U}(1)^2)$** | `10` | Yes | Yes | `3` | `3 x chi_1 + chi_2 + chi_3` |
| **$\mathrm{U}(3)$** (`S(U(3) x U(1))`) | `9` | No | No | `1` | `2 + 3 x 1` |
| **$\mathrm{S}(\mathrm{U}(2) \times \mathrm{U}(2) \times \mathrm{U}(1))$** | `8` | Yes | Yes | `3` | `2 x chi_1 + 2 x chi_2 + 1` |
| **$\mathrm{S}(\mathrm{U}(2) \times \mathrm{U}(1)^3)$** | `6` | Yes | Yes | `1` | `2 x 1 + chi_A + chi_B + chi_C` |
| **$\mathrm{S}(\mathrm{U}(2) \times \mathrm{U}(1)^2)$** | `5` | No | No | `3` | `2 + 2 x chi + 1` |
| **$\mathrm{U}(2)$** (`S(U(2) x U(1))`) | `4` | No | No | `1` | `2 x 2 + 1` |
| **$\mathrm{U}(1)^3$** (`S(U(1)^4)`) | `3` | No | No | `1` | `2 + chi_A + chi_B + chi_C` |
| **Total** | — | `14` ab / `6` non-ab | `14` / `6` | **`20`** | (`80` for the `4` non-trivial centre elements; `100` including $T = I_5$) |

---

## 5. Generations on the Weave's Triplet $\mathbf{3}_{\text{gen}} = \mathrm{Ad}(\rho_0)$ (`I-31`)

Directly computing the cusp sign sum $S$ and net hand $-S/2$ on the `6`-dimensional bundle $\mathbf{3}_{\text{gen}} \otimes \rho_0 \otimes \rho_{\text{piece}}$ (where $\mathbf{3}_{\text{gen}} = \chi_A \oplus \chi_B \oplus \chi_{AB}$ on $\{\mathbf{i}, \mathbf{j}, \mathbf{k}\}$ has $l = +I_3$ and $\operatorname{Ad}(U(w)) = +I_3$, so $l = -I_6$ on the entire 6D space) in any of the SM backgrounds gives:

| Centre Element $\rho(T)$ | Net $Q$ | Net $u$ | Net $d$ | Net $e$ | Net $L$ | Net $\nu^c$ |
|:---|---:|---:|---:|---:|---:|:---:|
| $r = 1$ ($\phi = 2/5$) | `-3` | `-3` | `+3` | `-3` | `+3` | `WALL` |
| **$r = 2$ ($\phi = 4/5$, M92 min)** | **`+3`** | **`+3`** | **`+3`** | **`+3`** | **`+3`** | `WALL` |
| **$r = 3$ ($\phi = 1/5$, M92 min)** | **`-3`** | **`-3`** | **`-3`** | **`-3`** | **`-3`** | `WALL` |
| $r = 4$ ($\phi = 3/5$) | `+3` | `+3` | `-3` | `+3` | `-3` | `WALL` |

- **Per `M93`'s note from `agy-002` (`M116`):** The table above is for **one half** ($\Lambda^{\text{even}}$), giving **net `3` generations of every piece $Q, u, d, e, L$** at the `M92` minima $r = 2, 3$ (`+3` at $r = 2$, `-3` at $r = 3$). Without a half-selection condition (keeping both $\Lambda^{\text{even}}$ and $\Lambda^{\text{odd}}$), both halves contribute the same hand, doubling this to **net `6`** (`2 x 3`) of each piece.

---

## 6. Verdict Against Pre-Registered Pass / Fail Criteria (`de6adcea8`)

- **E1 (Q1):** **PASS** — verified on all `132 / 132` cube-unturned runs up to $N = 15$: SM backgrounds exist on **every** cube-unturned run, with exact count $\operatorname{tr}(M_w) - c_5(w) \ge 3$ per central $T$.
- **E2 (Q2):** **PASS** — $\rho(l) = I_5$ and $\Delta V_{\text{cusp}} = 0$ identically.
- **E3 (Q3):** **PASS** — exact hands table confirmed for all `4` non-trivial centre elements.
- **E4 (Q4):** **REFINED (Honest Miss Caught by Exhaustive Code)** — $\Gamma_{(LP)^3} \cong Q_8$ (order `8`) confirmed by Todd–Coxeter, **and** exhaustive $\det = +1$ enumeration caught **`3` abelian `S(U(4) x U(1))` backgrounds (`4 x chi + 1`)** omitted from the hand-count in `E4`, giving **`20`** backgrounds across **`10`** unbroken group types (`14` abelian + `6` non-abelian) rather than `17` across `9`.
- **E5 (Q5):** **PASS** — direct 6D cusp computation confirms net **`3`** of each piece $Q, u, d, e, L$ from $\Lambda^{\text{even}}$ (`6` if both halves kept without a half condition).
- **E6:** **UPHELD** — blind, data-free (`0 of 19`).
