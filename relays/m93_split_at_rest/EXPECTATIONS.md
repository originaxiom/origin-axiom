# Pre-Registered Expectations — Card M93: Can the Split Stand Where the Fields Come to Rest? (Blind, P-896, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M93` (blind, `P-896`, data-free, `0 of 19`; sealed main result `be2354e0...` NOT inspected, no other seat consulted)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M93`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — Flat $\mathrm{SU}(5)$ backgrounds with $T \in Z(\mathrm{SU}(5))$ leaving $\mathrm{S}(\mathrm{U}(3)\times\mathrm{U}(2))$ and nothing larger):**
  - On the mapping torus $M_w$ of a cube-unturned odd-swap run $w$ ($U(w) = \pm I_2$ in $2O$, odd $N \ge 3$), $\pi_1(M_w) = \langle A, B, T \mid T A T^{-1} = w(A),\ T B T^{-1} = w(B) \rangle$.
  - Requiring $\rho(T) \in Z(\mathrm{SU}(5))$ forces $\rho(w(A)) = \rho(A)$ and $\rho(w(B)) = \rho(B)$.
  - Requiring the centralizer of $\operatorname{im}(\rho)$ in $\mathrm{SU}(5)$ to be $\mathrm{S}(\mathrm{U}(3)\times\mathrm{U}(2))$ and nothing larger forces $\operatorname{im}(\rho) \subset Z(\mathrm{S}(\mathrm{U}(3)\times\mathrm{U}(2))) = \mathrm{U}(1)_Y = \{\exp(2\pi i \alpha\, 6Y) : \alpha \in \mathbb{R}/\mathbb{Z}\}$ (abelian!), with at least one of $\rho(A), \rho(B)$ outside $Z(\mathrm{SU}(5))$ (i.e. $5\alpha \notin \mathbb{Z}$).
  - Because $\mathrm{U}(1)_Y$ is abelian, $\rho|_{F_2}$ factors through $H_1(F_2; \mathbb{Z}) = \mathbb{Z}^2$, where $w$ acts by $M_w \in \mathrm{GL}_2(\mathbb{Z})$ with $\det(M_w) = -1$ and $M_w \equiv I_2 \pmod 2$ (since $U(w) = 1$ in $S_4 \twoheadrightarrow S_3 = \mathrm{GL}_2(\mathbb{F}_2)$).
  - Therefore $|\det(M_w^T - I_2)| = \operatorname{tr}(M_w)$ is always divisible by `4` (at least `4`), and the `3` non-trivial 2-torsion assignments $(\alpha_A, \alpha_B) \in \{0, 1/2\}^2 \setminus \{(0, 0)\}$ (i.e. $\rho(A), \rho(B) \in \{I_5, P_0\}$ not both $I_5$) ALWAYS solve $(M_w^T - I_2)\alpha \equiv 0 \pmod 1$ and lie outside $Z(\mathrm{SU}(5))$.
  - **Prediction:** Such a background exists on **EVERY** cube-unturned odd-swap run $w$. For each fixed central choice of $\rho(T) \in Z(\mathrm{SU}(5))$, the exact count of such backgrounds (fixed `3+2` split, no Weyl redundancy since $S_5$ cannot swap a 3-block and 2-block) is **$\operatorname{tr}(M_w) - c_5(w) \ge 3$**, where $c_5(w) = |\ker(M_w^T - I_2 \text{ on } \mathbb{F}_5^2)| \in \{1, 5, 25\}$. On $w_0 = (LP)^3$, $\operatorname{tr}(M_{w_0}) = 4, c_5 = 1 \implies$ **`3`** backgrounds per central $\rho(T)$ (`12` for the `4` non-trivial centre elements, `15` including $\rho(T) = I_5$).
  - **Pass / Fail for E1:** PASS if verified on all cube-unturned odd-swap runs up to $N = 15$ (`132` cyclic runs). FAIL if any cube-unturned run has `0` such backgrounds or disagrees with $\operatorname{tr}(M_w) - c_5(w)$.

- **E2 (Question 2 — Effect at the cusp and on the leading energy of M92):**
  - Because $\rho(A), \rho(B) \in \mathrm{U}(1)_Y$ commute, the cusp longitude is trivial: $\rho(l) = \rho([A, B]) = I_5$.
  - Since $\rho(T) \in Z(\mathrm{SU}(5))$ is unchanged, the background is **completely invisible at the cusp** $\langle T, l \rangle$ and changes the leading one-loop cusp energy of `M92` by **exact zero**! Thus the $\mathrm{S}(\mathrm{U}(3) \times \mathrm{U}(2))$ split stands at $\phi = 1/5, 4/5$ with zero leading energy cost.
  - **Pass / Fail for E2:** PASS if $\rho(l) = I_5$ and $\Delta V_{\text{cusp}} = 0$ identically on every such background. FAIL otherwise.

- **E3 (Question 3 — Hands of $Q, u, d, e, L$ for each of the four non-trivial centre elements $\rho(T) = \omega_5^r I_5$, $r \in \{1, 2, 3, 4\}$):**
  - On $\Lambda^k(\mathbb{C}^5)$, $\rho(T)$ acts as $\omega_5^{k r}$ ($k = 2$ for $\mathbf{10} = \{Q, u, e\}$, $k = 4$ for $\mathbf{\bar 5} = \{d, L\}$, $k = 0$ for $\nu^c$ [wall]):
    - $r = 1$ ($\omega_5^1$, $\phi = 2/5$): $Q, u, e$ have $S = +2$; $d, L$ have $S = -2$ (**opposite**).
    - $r = 2$ ($\omega_5^2$, $\phi = 4/5$): $Q, u, d, e, L$ **all have $S = -2$** (**same hand**).
    - $r = 3$ ($\omega_5^3$, $\phi = 1/5$): $Q, u, d, e, L$ **all have $S = +2$** (**same hand**).
    - $r = 4$ ($\omega_5^4$, $\phi = 3/5$): $Q, u, e$ have $S = -2$; $d, L$ have $S = +2$ (**opposite**).
  - **Pass / Fail for E3:** PASS if direct cusp calculation matches this exact table for all `4` non-trivial centre elements. FAIL otherwise.

- **E4 (Question 4 — Complete list of ALL flat $\mathrm{SU}(5)$ backgrounds with $T \in Z(\mathrm{SU}(5))$ on $w_0 = L P L P L P$, by unbroken group):**
  - On $w_0 = (LP)^3$, the quotient $\langle A, B \mid w_0(A) = A,\ w_0(B) = B \rangle$ is isomorphic to the **quaternion group $Q_8$** (order `8`, irreps: four 1D irreps $\mathbf{1}, \chi_A, \chi_B, \chi_{AB}$ and one 2D irrep $\mathbf{2} = \rho_0$).
  - Every flat $\mathrm{SU}(5)$ background with $\rho(T) \in Z(\mathrm{SU}(5))$ (up to $\mathrm{SU}(5)$-conjugacy, per fixed central $\rho(T)$) is a 5-dimensional $\det = +1$ representation of $Q_8$, yielding **exact `17` isomorphism classes** partitioned into **`9` unbroken gauge-group types** (`5` abelian with $\rho(l) = I_5$: $\mathrm{SU}(5)$ [`1`], $\mathrm{S}(\mathrm{U}(3)\times\mathrm{U}(2))$ [`3`], $\mathrm{S}(\mathrm{U}(2)^2\times\mathrm{U}(1))$ [`3`], $\mathrm{S}(\mathrm{U}(3)\times\mathrm{U}(1)^2)$ [`3`], $\mathrm{S}(\mathrm{U}(2)\times\mathrm{U}(1)^3)$ [`1`]; and `4` non-abelian containing $\mathbf{2}$ with $\rho(l) \neq I_5$: $\mathrm{U}(2)$ [`1`], $\mathrm{U}(3)$ [`1`], $\mathrm{S}(\mathrm{U}(2)\times\mathrm{U}(1)^2)$ [`3`], $\mathrm{U}(1)^3$ [`1`]).
  - **Pass / Fail for E4:** PASS if exact free-group reduction confirms $\Gamma_{(LP)^3} \cong Q_8$ and exhaustive $\det = +1$ partition enumeration confirms all `17` classes and their exact centralizers. FAIL if $\Gamma_{(LP)^3} \not\cong Q_8$ or any class is missed.

- **E5 (Question 5 — Generations on the weave's triplet $\mathbf{3}_{\text{gen}} = \mathrm{Ad}(\rho_0)$ [I-31]):**
  - On the three quaternion units $\{\mathbf{i}, \mathbf{j}, \mathbf{k}\}$, conjugation by $A = \mathbf{i}, B = \mathbf{j}$ gives $\mathbf{3}_{\text{gen}} = \chi_A \oplus \chi_B \oplus \chi_{AB}$ (with $l = +I_3$), and on a cube-unturned run ($U(w) = \pm I_2$), $\operatorname{Ad}(U(w)) = +I_3$.
  - Tensoring with $\rho_0 \otimes \Lambda^{\text{even}}(\mathbb{C}^5)$ in an SM background ($\rho(l) = I_5$) leaves all `3` copies with identical cusp holonomy, so the net number of each piece $Q, u, d, e, L$ is **`3`** (all of the same hand at $r = 2, 3$: net `3` generations of $Q, u, d, e, L$, with $\nu^c$ on the wall; and at $r = 1, 4$: net `+3` on $Q, u, e$ and `-3` on $d, L$).
  - **Pass / Fail for E5:** PASS if direct 6D matrix cusp computation on $\mathbf{3}_{\text{gen}} \otimes \rho_0 \otimes \rho_{\text{piece}}$ confirms net `3` for every piece $Q, u, d, e, L$. FAIL otherwise.

- **E6 (Strict scope — `0 of 19`):**
  Blind, data-free, no empirical parameters touched.
