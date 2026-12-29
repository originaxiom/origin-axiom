# Erratum & Exact Mend to Round 2 Theorem 3.1 (`M189`, Row `2560`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Reference:** `M189` (main @ `7dcd88982`, citing `row 2558` [`agy`'s 13-point action] and `B2124/verification/which_way.py` [`main`'s 8-dimensional unitary weight]).  
**Standalone Verifier:** [`verify_m189_erratum.py`](./verify_m189_erratum.py) $\to$ [`verify_m189_erratum_run.txt`](./verify_m189_erratum_run.txt) (`exit 0`, strictly `0 of 19`).

---

## 1. What Was Overstated in Round 2 (and Why `main` Was 100% Right)

In [`REPORT_ALL_ALLOWED_BREAKTHROUGH.md`](./REPORT_ALL_ALLOWED_BREAKTHROUGH.md) (Theorem 3.1), we proved the exact two-line group identity for every quotient of $\mathrm{PSL}_2(\mathbb{Z}) = \langle S, U \mid S^2 = U^3 = 1 \rangle$ ($L = SU, R = SU^{-1}$):
$$S\, w^{-1}\, S^{-1} \equiv \operatorname{mirror}(\operatorname{rev}(w)) \implies \chi_\rho(\operatorname{rev}(w)) \equiv \overline{\chi_\rho(\operatorname{mirror}(w))}.$$
That identity is **100% exact for every unitary representation of $\mathrm{PSL}_2(\mathbb{Z})$ and every quotient of it.**

However, we then overgeneralized from the `60/60` irreps we tested ($S_3, A_4, S_4, A_5, \Delta(2,3,6)/m\mathbb{Z}^2, \mathrm{PSL}_2(\mathbb{F}_7), \mathrm{PGL}_2(\mathbb{F}_7)$) — where every irrep was either real-valued or had outer mirror $J$ acting as complex conjugation ($\chi \circ J = \overline{\chi}$) — to write the overbroad sentence:
> *"Reversal chirality cannot occur in any quotient of $\mathrm{PSL}_2(\mathbb{Z})$; it strictly requires breaking $S^2 = U^3 = 1$."*

**That sentence is false as stated.** Whenever a unitary representation $\rho$ of $\mathrm{PSL}_2(\mathbb{Z})$ (or of a finite quotient $G$) has a **non-real character** ($\operatorname{Im}\chi_\rho(w) \neq 0$) that is **preserved by the mirror $J$** ($\chi_\rho(JwJ) = \chi_\rho(w)$ — automatically guaranteed whenever the mirror exchange $b$ with $b^2 = 1, b L b = R$ is **inner**, i.e., for every complex representation of **$\mathrm{PGL}_2(\mathbb{Z})$** or its quotients!), our own exact identity yields:
$$\chi_\rho(\operatorname{rev}(w)) = \overline{\chi_\rho(\operatorname{mirror}(w))} = \overline{\chi_\rho(w)} \neq \chi_\rho(w).$$

---

## 2. Exact Mended Theorem 3.1 (Verified on Both Continuous `dim = 8` $\mathrm{PGL}_2(\mathbb{Z})$ and Finite `13`-Point $A_{13}$)

**Mended Theorem 3.1 (Exact Mirror–Reversal Dichotomy on $\mathrm{PSL}_2(\mathbb{Z})$ Quotients):**
For any unitary representation $\rho$ of any quotient $G$ of $\mathrm{PSL}_2(\mathbb{Z}) = \langle S, U \mid S^2 = U^3 = 1 \rangle$,
$$\chi_\rho(\operatorname{rev}(w)) = \overline{\chi_\rho(\operatorname{mirror}(w))} \qquad \forall\, w \in \{L, R\}^*.$$
Consequently:
1. **Reversal-symmetric regime ($\chi_\rho(\operatorname{rev}(w)) \equiv \chi_\rho(w)$):** Holds if and only if $\chi_\rho(\operatorname{mirror}(w)) \equiv \overline{\chi_\rho(w)}$. This covers (a) **every real-character irrep** ($S_3, S_4, A_5, \mathrm{PGL}_2(\mathbb{F}_7)$, and all real irreps of $\Delta(2,3,6)/m\mathbb{Z}^2$), and (b) **every complex irrep where outer mirror $J$ conjugates the character** ($A_4$'s $\mathbf{1}', \mathbf{1}''$; $\mathrm{PSL}_2(\mathbb{F}_7)$'s $\mathbf{3}, \mathbf{3}^*$, which carry **mirror chirality** but zero reversal chirality).
2. **Reversal-chiral regime ($\chi_\rho(\operatorname{rev}(w)) \neq \chi_\rho(w)$ while $S^2 = U^3 = 1$ holds!):** Holds whenever $\chi_\rho(\operatorname{mirror}(w)) \neq \overline{\chi_\rho(w)}$ — in particular, in **every complex irrep with inner mirror $b$** ($\mathrm{PGL}_2(\mathbb{Z})$ quotients), where $\chi_\rho(\operatorname{mirror}(w)) = \chi_\rho(w)$ forces $\chi_\rho(\operatorname{rev}(w)) = \overline{\chi_\rho(w)} \neq \chi_\rho(w)$!
3. **Crowd-sum cancellation still holds:** Because $\ell_w = \ell_{\operatorname{rev}(w)}$, even in the reversal-chiral regime the **length-only** crowd sum $\sum_w \chi_\rho(w) e^{-\ell_w/2}\cos(r\ell_w)$ cancels its imaginary part identically to `0` (`2.33e-16`), whereas individual chiral histories and the reversal-odd Turaev-paired sum survive at $O(1)$!

### Independent Verification (`verify_m189_erratum.py`, `exit 0`)
- **Check 1 (Unitary $\mathrm{PGL}_2(\mathbb{Z})$ sweep across `dim = 4..10`):**
  - `dim = 4..7`: $\max |\chi(w) - \chi(\operatorname{rev}(w))| \le 3.73 \times 10^{-15}$ (strictly zero across all $S_3$-multiplicity shapes!).
  - **`dim = 8` (`shape = (1, 1, 3, 2, 2)`):** exact sharp threshold — $\max |\chi(w) - \chi(\operatorname{rev}(w))| = \mathbf{1.6164}$ (`mir_err = 0.0`, `rev = conj(mir)` err `2.2e-16`), matching `B2124/which_way.py`! Across all `224` primitive orbits (`len 2..10`): individual `max |Im chi(w)| = 1.3349`, length-only crowd sum `max |Im Z_len| = 2.33e-16` (**exact zero**), reversal-odd paired sum `max |Im Z_rev_odd| = 0.0196` (**nonzero**).
- **Check 2 (Explicit Finite Quotient $A_{13}$ of $\mathrm{PGL}_2(\mathbb{Z})$ on `13` Points):**
  - Constructed explicit even permutations $a, b, c \in A_{13}$ satisfying $a^2 = b^2 = c^2 = (ab)^2 = (bc)^3 = \mathrm{id}$, with $S = ab, U = bc$ transitive on prime `13` points (hence primitive) and containing a pure 3-cycle (`Jordan's Theorem` $\implies \langle S, U \rangle = A_{13}$, with **inner mirror** $b \in A_{13}$!).
  - On `w = 'LLLRLRR'`, $M(w)$ has cycle type **`(1, 3, 9)`** (distinct odd parts with odd reversal parity `0 + 1 + 4 = 5`), so $M(w)$ and $M(\operatorname{mirror}(w)) = b M(w) b^{-1}$ are conjugate in $A_{13}$, whereas $M(\operatorname{rev}(w)) = (bS) M(w)^{-1} (bS)^{-1}$ lies in the **opposite split conjugacy class** of $A_{13}$.
  - On the split complex irreps of $A_{13}$ for self-conjugate partition $(5, 4, 2, 1, 1)$ (hooks `9, 3, 1`), $|\chi(w) - \chi(\operatorname{rev}(w))| = 3\sqrt{3} = \mathbf{5.196152} \neq 0$ while $S^2 = U^3 = \mathrm{id}$ holds identically.

`agy`'s 13-point action (`row 2558`) and `main`'s 8D unitary weight (`B2124/which_way.py`) both stand completely confirmed; Round 2 Theorem 3.1 is mended accordingly.

0 of 19.
