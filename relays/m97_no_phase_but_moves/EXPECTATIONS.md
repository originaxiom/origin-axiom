# Pre-Registered Expectations — Card M97: No Phase But the Moves' Own (Blind, P-901, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M97` (blind, `P-901`, data-free, `0 of 19`; sealed main answer `219000f8...` NOT inspected, no other seat consulted)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M97`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — Move-invariant phases on odd-swap runs on the common point's doublet $\rho_0$):**
  - Lifting the move group $\mathrm{GL}_2(\mathbb{Z}) = \langle L, P \rangle$ (with $S = L R^{-1} L$, $U = S L$, $U^3 = 1$, $P U P = U^{-1}$, $P^2 = 1$) to $\mathrm{U}(2)$ via $\tilde L = \alpha U_L$, $\tilde P = \gamma U_P$ ($\alpha, \gamma \in \mathrm{U}(1)$) forces $\alpha^2 = 1$ ($\alpha \in \{+1, -1\}$, from $\alpha^6 = 1$ and $\alpha^4 = 1$) and $\gamma^2 \in \{+1, -1\}$:
    - **Real family ($\tilde P^2 = -I_2$, $\det \tilde P = +1$, $\gamma \in \{+1, -1\}$):** on every odd-swap run $w$, the phase is **$\pm 1$** ($\tilde U(w) \in \mathrm{SU}(2)$, $\det = +1$).
    - **Imaginary family ($\tilde P^2 = +I_2$, $\det \tilde P = -1$, $\gamma \in \{+i, -i\}$):** on every odd-swap run $w$, the phase is **$\pm i$** ($\tilde U(w) \in i\,\mathrm{SU}(2)$, $\det = -1$).
  - Thus there are **`2` qualitative families** (real $\pm 1$ vs imaginary $\pm i$, told apart by $\tilde P^2 = -I_2$ vs $+I_2$, equivalently $\det \tilde P = +1$ vs $-1$), and **`4` sign choices** $(\alpha, \gamma)$ within each (`8` total lifts, or `2` projective classes modulo the free sign of $T$).
  - **Pass / Fail for E1:** PASS if exact $\mathrm{GL}_2(\mathbb{Z})$ relation checking confirms $\alpha \in \{\pm 1\}$, $\gamma \in \{\pm 1, \pm i\}$, and that no other phase on odd-swap runs is kept by all moves. FAIL otherwise.

- **E2 (Question 2 — Which odd runs carry a one-handed wave, and what share by size?):**
  - **Real family ($\theta_0 \in \{0, \pi\}$, $\tilde U(w) \in \mathrm{SU}(2)$):** `S = 0` (or wall) on **EVERY** odd run (`0%` at every size $N$).
  - **Imaginary family ($\theta_0 \in \{\pi/2, 3\pi/2\}$, $\tilde U(w) = \pm i U(w)$):**
    - Eigenvalues are $e^{i(\pm \pi/2 \pm \phi_{\min})}$, so **$|S| = 2$ on EVERY odd run of $S_4$-order `1`, `3`, or `4`**, and **WALL (`0`) ONLY on $S_4$-order `2`**!
    - By `M90` (`B2053`), the share of odd runs carrying a one-handed wave is:
      - **Odd $N \to \infty$:** **`3/4`** (`75%`, orders `1` and `3`);
      - **Even $N \to \infty$:** **`1/2`** (`50%`, order `4`);
      - **Combined limit:** **`5/8`** (`62.5%`), matching `M90`'s exact nonzero-share counts at every size $N = 1 \dots 16$ (`100%` at $N = 1, 2, 3$, `50%` at $N = 4$, `75%` at $N = 5$, etc.)!
  - **Pass / Fail for E2:** PASS if real family gives `0%` and imaginary family gives exact `|S| = 2` on all order-`1, 3, 4` runs (limits `3/4` odd, `1/2` even, `5/8` combined). FAIL otherwise.

- **E3 (Question 3 — Self-conjugate field (`M116`), state vs conjugate, $\mathrm{Spin}(10)$ vs $\mathrm{SU}(5)$):**
  - Because $\rho_0$ is pseudoreal ($J \overline{U(w)} J^{-1} = +U(w)$):
    - **Real family ($\pm U(w)$):** $J \overline{\tilde U} J^{-1} = +\tilde U$ (self-conjugate on the quotient, $S = 0$, no chiral matter).
    - **Imaginary family ($\pm i U(w)$):** $J \overline{\tilde U} J^{-1} = -\tilde U$, so **conjugation flips the hand** ($S(\bar\psi) = -S(\psi)$)!
  - On a self-conjugate field (`M116`):
    - Putting a **self-conjugate** representation (like $\mathbf{16} \oplus \mathbf{\overline{16}} = \Lambda^\bullet(\mathbb{C}^5)$) with $V = I$ gives the same hand to both $\mathbf{16}$ and $\mathbf{\overline{16}}$ $\implies$ **vector-like** (`0` net chiral matter).
    - To get chiral matter, the representation carrying $+i U(w)$ must be **complex** (with its conjugate carrying $-i U(w)$):
      - If **$\mathrm{Spin}(10)$ is gauged:** the single complex irreducible spinor **$\mathbf{16}$** (paired with $\mathbf{\overline{16}}$ under $-i U$) gives **one complete, anomaly-free chiral generation** — including **$\nu^c$** (no wall for $\nu^c$!) — with **NO** extra choice between its pieces!
      - If **only $\mathrm{SU}(5)$ is gauged:** $\mathbf{16} = \mathbf{10} \oplus \mathbf{\bar 5} \oplus \mathbf{1}$ is reducible, so $\mathbf{10}$ and $\mathbf{\bar 5}$ can independently take $+i U$ or $-i U$ (giving either the anomaly-free $\mathbf{10} + \mathbf{\bar 5}$ or the anomalous $\mathbf{10} + \mathbf{5}$); anomaly cancellation then forces them to share the same sign of $\pm i U$ (leaving $\mathbf{1} = \nu^c$ decoupled).
  - **Pass / Fail for E3:** PASS if direct matrix conjugation confirms $J \overline{\tilde U} J^{-1} = -\tilde U$ for $\gamma = \pm i$ and $+\tilde U$ for $\gamma = \pm 1$. FAIL otherwise.

- **E4 (Question 4 — Repeating a run $3, 5, 7$ times):**
  - For any odd $k \in \{3, 5, 7, \dots\}$, $(\pm i U(w))^k = \pm i\, U(w)^k$ STILL lies in the imaginary family $\pm i\,\mathrm{SU}(2)$!
  - Since raising an element of $S_4$-order `1`, `3`, or `4` to any odd power $k = 3, 5, 7$ NEVER produces an element of order `2` (`1^k = 1`; `3^3 = 1`, `3^5 = 3`, `3^7 = 3`; `4^3 = 4`, `4^5 = 4`, `4^7 = 4`), **EVERY wave-carrying run STILL carries a one-handed wave when repeated `3, 5, 7` (or ANY odd number of) times** — **NO wall on repetition** (unlike `B2061`)!
  - **Pass / Fail for E4:** PASS if verified across all `4` $S_4$-order classes for $k = 3, 5, 7$ (only order-`2` stays on the wall; orders `1, 3, 4` all remain waves with $|S| = 2$). FAIL otherwise.

- **E5 (Question 5 — Where can the $3 + 2$ split sit on the fibre, which run is smallest, and which group and states are left?):**
  - An odd-swap run $w$ admits an abelian $\mathrm{U}(1)_Y$ split on the fibre ($\rho(T) = I$) iff $\operatorname{tr}(M_w) - c_5(w) > 0$.
  - **Smallest such run:** **$w = L^2 P$ (size $N = 2$, $S_4$-order `4`)**, where $M_{L^2 P} = \begin{pmatrix} 0 & 1 \\ 1 & 2 \end{pmatrix}$ has $\operatorname{tr} = 2$, $c_5 = 1$, giving **`1` unique $\mathbb{Z}/2\mathbb{Z}$ background** $\rho(A) = \rho(B) = P_0 = \operatorname{diag}(+1^3, -1^2)$! (At $N = 1$, $LP$ has $\operatorname{tr} = 1 \implies 0$ splits!)
  - **Group left there:**
    - If $\mathrm{SU}(5)$ is gauged: **$\mathrm{S}(\mathrm{U}(3) \times \mathrm{U}(2))$** (the Standard Model group).
    - If $\mathrm{Spin}(10)$ is gauged: $P_0 = \operatorname{diag}(+1^6, -1^4) \in \mathrm{SO}(10)$ leaves **$\mathrm{Spin}(6) \times \mathrm{Spin}(4) / \mathbb{Z}_2 \cong \mathrm{SU}(4) \times \mathrm{SU}(2)_L \times \mathrm{SU}(2)_R$ (Pati–Salam)** (requiring a second/higher-order holonomy, e.g. on a run with $\operatorname{tr}(M_w) \ge 3$ not divisible by $2$ only, to break further to SM $\times \mathrm{U}(1)_{B-L}$)!
  - **States left there:** Because $\rho(A) = \rho(B) = P_0$ commute, $\rho(l) = I$, so **ALL `16` states ($Q, u, d, e, L$ AND $\nu^c$)** survive with the **exact same hand** ($|S| = 2$, no wall on $\nu^c$!).
  - **Pass / Fail for E5:** PASS if exhaustive check over all odd runs $N = 1..12$ confirms $L^2 P$ ($N = 2$) is the unique smallest run admitting the $3+2$ fibre split, and confirms exact centralizers in both $\mathrm{SU}(5)$ and $\mathrm{Spin}(10)$. FAIL otherwise.

- **E6 (Question 6 — What is put in, beside `B2058`'s list: more, or less?):**
  - **LESS** in phase/symmetry choices (no external $\mathrm{SU}(5)$ centre phase $\phi = 1/5$, no circle parameter, no restriction to cube-unturned runs, no $\nu^c$ wall, and no repetition wall at $k = 3, 5, 7$!), while keeping the exterior/spinor matter representation (and $\pm i$ lift choice $\tilde P^2 = +I_2$), and **losing** the `B2061` tick-orbit mechanism for `3` generations (`1` copy is already invariant under every move!).
  - **Strict scope:** Blind, data-free (`0 of 19`).
