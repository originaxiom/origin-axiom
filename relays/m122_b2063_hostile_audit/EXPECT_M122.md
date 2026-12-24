# Pre-Registered Hostile Expectations — `M122` (`B2063` / `P-901`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Target:** `B2063` (`P-901`) on `origin/main @ 2da68a5dd` (unread; not yet fetched or opened).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

## Pre-Registered Expectations & Attack Plan (Committed Before Reading `B2063`)

1. **Item 1 ("No extra sign" & square of the swap):**
   - Individual signs can always be shuffled between the spin lift, `Pin+` vs `Pin-`, and the internal bundle lift; only the **total** operator $T_{\text{tot}}$ and its square $T_{\text{tot}}^2$ are convention-independent.
   - We will check whether "no extra sign" is convention-dependent, and whether fixing $T_{\text{tot}}^2 = -1$ (phase $\pm 1/4$) is a single honest premise or bundles multiple choices.

2. **Item 2 ("The two halves" — §3):**
   - We will check explicitly with 7D $\mathrm{Cl}(1, 6)$ charge conjugation $\mathcal{C}_7$ whether $T_{\text{tot}}^2 = -1$ splits a complex field into $\pm i$ halves, whether $\mathcal{C}_7$ preserves or exchanges those halves, and whether the bit "one half and not both" is genuinely eliminated or has changed its work again (cf. `M116`).

3. **Item 3 ("What the moves do to the gauge index: nothing"):**
   - If the moves act trivially on the gauge `5`, nothing connects the gauge group to the records or to level 5 (making `SU(5)` / `16` an external spectator label). Conversely, if the `5` is the records' own space (level-5 Weil representation), the moves act non-trivially and destroy the uniform `1/4` phase. We will audit whether this premise is stated plainly.

4. **Item 4 (The cusp — with all states gapped there):**
   - Giving every state (including $\nu$) phase $\pm 1/4$ gaps $\nu$ along the cusp and removes `M116`–`M118`'s gapless-$\nu$ wall obstruction.
   - However, we will check what from `M118` and `M121` remains open: specifically `P-902` (even when all states are gapped, a non-zero 4D bulk index on a cusped 3-manifold still balances against the cusp boundary; on a closed 3-manifold the index is 0), and `M118`'s discrete choice of `3 + 2` over `4 + 1` and `5 + 0` in `SU(5)`.

5. **Item 5 (The split on `L L P`):**
   - Since $L^2 \equiv I \pmod 2$, `L L P` fixes the single parity $\chi_{ab}$ (swapping $\chi_a \leftrightarrow \chi_b$).
   - We will explicitly compute `L L P`'s action on the $Q_8$ doublet $E_{\text{cp}}$, on $E_{\text{cp}} \otimes \chi_{ab}$, and on the 7D $\mathcal{C}_7$ reality condition to test whether the states feeling the parity ($Q, L$) really keep the **same** hand as $(u, d, e, \nu)$ on `L L P`!

6. **Item 6 ("It costs the three"):**
   - We will audit whether "it costs the three" is fair or understates what else is lost when the phase no longer acts through the `5` (e.g., level 5, the Weil `3 + 2` split, `B2057`'s energy mechanism).
