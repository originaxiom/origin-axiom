# Card M97 — No Phase But the Moves' Own (Blind, P-901, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed and pushed at `88b1a62d1` with explicit pass/fail criteria before writing or running any code; unchanged since).
- **Blind rule upheld:** `main`'s sealed answer (`219000f8...`) was not searched for or inspected; no other seat was consulted.
- **Computation & outputs:** [m97_no_phase_but_moves.py](m97_no_phase_but_moves.py), [m97_no_phase_but_moves_run.json](m97_no_phase_but_moves_run.json), and `plate-data/1` figures [m97_wave_share_by_size.plate-data.json](m97_wave_share_by_size.plate-data.json) and [m97_fibre_split_runs_by_size.plate-data.json](m97_fibre_split_runs_by_size.plate-data.json) (both validated with `plate.seat_data_problems(d) == []`).
- **Scope:** Strictly data-free (**0 of 19**).

---

## 1. Move-Invariant Phases on Odd-Swap Runs on the Common Point's Doublet $\rho_0$

Lifting the move group $\mathrm{GL}_2(\mathbb{Z}) = \langle L, P \rangle$ ($S = L R^{-1} L$, $U = S L$, $S^2 = -I$, $U^3 = +I$, $P S P^{-1} = -S$, $P U P^{-1} = U^{-1}$, $P^2 = \pm I$) to $\mathrm{U}(2)$ via $\tilde L = \alpha U_L$, $\tilde P = \gamma U_P$ ($\alpha, \gamma \in \mathrm{U}(1)$) forces $\alpha \in \{+1, -1\}$ and $\gamma \in \{+1, -1, +i, -i\}$ (`8` lifts total, `2` qualitative families modulo the free sign of $T$):

| Family | $\gamma$ | $\tilde P^2$ | $\det(\tilde P)$ | Phase on Every Odd-Swap Run $w$ | What Tells Them Apart |
|:---|:---:|:---:|:---:|:---:|:---|
| **Real family** (`4` lifts) | $\pm 1$ | $-I_2$ | $+1$ | $\pm 1$ ($\tilde U(w) \in \mathrm{SU}(2)$) | $\tilde P^2 = -I_2$, $\det \tilde P = +1$; $J \overline{\tilde U} J^{-1} = +\tilde U$ |
| **Imaginary family** (`4` lifts) | $\pm i$ | $+I_2$ | $-1$ | $\pm i$ ($\tilde U(w) \in i\,\mathrm{SU}(2)$) | $\tilde P^2 = +I_2$, $\det \tilde P = -1$; $J \overline{\tilde U} J^{-1} = -\tilde U$ |

Within each family, $\alpha = \pm 1$ flips the relative sign between even-$N$ and odd-$N$ runs, and $\gamma \mapsto -\gamma$ flips the overall sign on $k \equiv 1$ vs $k \equiv 3 \pmod 4$.

---

## 2. Which Odd Runs Carry a One-Handed Wave, and What Share by Size?

- **Real family ($\pm U(w)$):** **$S = 0$ (or wall) on EVERY odd-swap run (`0%` at every size $N$)** — no one-handed waves anywhere.
- **Imaginary family ($\pm i U(w)$):** Eigenvalues are $e^{i(\pm \pi/2 \pm \phi_{\min})}$, so **$|S| = 2$ on EVERY odd run of $S_4$-order `1`, `3`, or `4`**, and **WALL (`0`) ONLY on $S_4$-order `2`**:
  - **Exact wave shares (`N = 1..16`, `4,400` cyclic runs):** `100%` at $N = 1, 2, 3$; `50%` at $N = 4, 6$; `75%` at $N = 5$; `74.82%` (`820/1096`) at $N = 15$; `49.66%` (`1017/2048`) at $N = 16$.
  - **Exact large-$N$ limits (by `B2053`):** **`3/4` (`75%`)** for odd $N$, **`1/2` (`50%`)** for even $N$, and **`5/8` (`62.5%`)** combined!

---

## 3. Self-Conjugate Field (`M116`): State vs Conjugate, $\mathrm{Spin}(10)$ vs $\mathrm{SU}(5)$

Directly verified across all `24` elements of $O = 2O / \{\pm I\}$ with $J = i\sigma_2$:
- **Real family:** $J \overline{\tilde U(w)} J^{-1} = +\tilde U(w)$ — self-conjugate on the quotient, $S = 0$, no chiral matter.
- **Imaginary family:** $J \overline{\tilde U(w)} J^{-1} = -\tilde U(w)$ — **conjugation flips the hand** ($S(\bar\psi) = -S(\psi)$).
  - Putting a self-conjugate representation ($\mathbf{16} \oplus \mathbf{\overline{16}} = \Lambda^\bullet(\mathbb{C}^5)$) with $V = I$ gives the same hand to $\mathbf{16}$ and $\mathbf{\overline{16}}$ $\implies$ **vector-like (`0` net chiral matter)**.
  - To obtain chiral matter from a self-conjugate field, the representation carrying $+i U(w)$ must be **complex** (with its conjugate automatically carrying $-i U(w)$):
    - **If $\mathrm{Spin}(10)$ is gauged:** the single complex irreducible spinor **$\mathbf{16}$** (paired with $\mathbf{\overline{16}}$ under $-i U$) gives **one complete, anomaly-free chiral generation** — including **$\nu^c$** (no wall on $\nu^c$!) — with no extra choice among its pieces.
    - **If only $\mathrm{SU}(5)$ is gauged:** $\mathbf{16} = \mathbf{10} \oplus \mathbf{\bar 5} \oplus \mathbf{1}$ is reducible, so $\mathbf{10}$ and $\mathbf{\bar 5}$ can independently take $+i U$ or $-i U$; anomaly cancellation then forces $\mathbf{10}$ and $\mathbf{\bar 5}$ to carry the same sign of $\pm i U$ (leaving $\nu^c = \mathbf{1}$ decoupled).

---

## 4. What Becomes of It on a Run Repeated `3`, `5`, `7` Times?

**No wall on any odd repetition $k = 3, 5, 7, \dots$!** Since $(\pm i U(w))^k = \pm i\, U(w)^k$ stays in the imaginary family and odd powers of $S_4$-orders `1, 3, 4` never land on order `2`, every wave-carrying run remains a wave with $|S| = 2$:

| $S_4$-Order Class | $k = 1$ | $k = 3$ | $k = 5$ | $k = 7$ |
|:---|:---:|:---:|:---:|:---:|
| **Order `1`** (e.g. $(LP)^3$) | `+2` | `-2` | `+2` | `-2` |
| **Order `4`** (e.g. $L^2 P$) | `+2` | `+2` | `-2` | `-2` |
| **Order `3`** (e.g. $LP$) | `+2` | `+2` | `+2` | `-2` |
| **Order `2`** | `WALL` | `WALL` | `WALL` | `WALL` |

---

## 5. Where the `3 + 2` Split Can Sit on the Fibre, the Smallest Run, and Group / States Left

An odd-swap wave-carrying run $w$ admits an abelian $\mathrm{U}(1)_Y$ fibre split (with $\rho(T) = I$) iff $\operatorname{tr}(M_w) - c_5(w) > 0$. Exhaustive scan over $N = 1 \dots 12$ finds **`231` wave-carrying runs** admitting the split:

- **Unique smallest run:** **$w = L^2 P$ (size $N = 2$, $S_4$-order `4`)**, with $M_{L^2 P} = \begin{pmatrix} 0 & 1 \\ 1 & 2 \end{pmatrix}$, $\operatorname{tr} = 2$, $c_5 = 1$, and **`1` unique $\mathbb{Z}/2\mathbb{Z}$ background** $\rho(A) = \rho(B) = P_0 = \operatorname{diag}(+1^3, -1^2)$. (At $N = 1$, $LP$ has $\operatorname{tr} = 1 \implies 0$ splits; next smallest are $L^3 P$ at $N = 3$ [order `3`, $\operatorname{tr} = 3$, `2` $\mathbb{Z}/3\mathbb{Z}$ splits] and $(LP)^3$ at $N = 3$ [order `1`, $\operatorname{tr} = 4$, `3` $\mathbb{Z}/2\mathbb{Z}$ splits].)
- **Group left on $L^2 P$ (verified by Lie-algebra commutant SVD):**
  - **In $\mathrm{SU}(5)$:** **$\mathrm{S}(\mathrm{U}(3) \times \mathrm{U}(2))$** (`dim 12`, Standard Model group).
  - **In $\mathrm{Spin}(10)$:** $P_0 = \operatorname{diag}(+1^6, -1^4) \in \mathrm{SO}(10)$ leaves **$\mathrm{Spin}(6) \times \mathrm{Spin}(4) / \mathbb{Z}_2 \cong \mathrm{SU}(4) \times \mathrm{SU}(2)_L \times \mathrm{SU}(2)_R$** (`dim 21`, Pati–Salam; whereas the $\mathbb{Z}/3\mathbb{Z}$ split on $L^3 P$ leaves $\mathrm{SU}(3) \times \mathrm{U}(1) \times \mathrm{SU}(2)_L \times \mathrm{SU}(2)_R$, `dim 15`).
- **States left there:** Since $\rho(A) = \rho(B) = P_0$ commute, $\rho(l) = I$ (cusp untouched), and **ALL `16` states ($Q, u, d, e, L$ AND $\nu^c$)** survive with the **exact same hand** (`|S| = 2`, no wall on $\nu^c$).

---

## 6. What Is Put In, Beside `B2058`'s List: More, or Less?

- **Less** in phase and run choices: no external $\mathrm{SU}(5)$ centre phase $\phi = 1/5$, no circle parameter, no restriction to cube-unturned runs (`5/8` of all odd runs work, down to $N = 1, 2$), no wall on $\nu^c$, and **no repetition wall** at $k = 3, 5, 7$ (dissolving the `B2061` wall).
- **Still put in (or traded):** the complex matter representation ($\mathbf{16}$ of $\mathrm{Spin}(10)$ or $\mathbf{10} + \mathbf{\bar 5}$ of $\mathrm{SU}(5)$) and the imaginary lift choice $\tilde P^2 = +I_2$ ($\det \tilde P = -1$) — and because `1` copy is now invariant under every move, **the `B2061` tick-orbit mechanism for `3` generations disappears** (leaving `1` generation, not `3`).

---

## 7. Verdict Against Pre-Registered Pass / Fail Criteria (`88b1a62d1`)

All `6 / 6` pre-registered expectations (**E1–E6**) **PASS 100%**. Strictly `0 of 19`, blind.
