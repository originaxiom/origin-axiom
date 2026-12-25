# Pre-Registered Expectations — Card `M139` (`ONE_ALGEBRA.md`, `sm/banking @ a815b66da`, `P-918`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Timestamp:** `2026-12-25` (committed **before** fetching/reading `ONE_ALGEBRA.md` on `sm/banking @ a815b66da`)
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Pre-Registered Expectations for All Three Questions of `M139`

1. **Is it the same field, with the same equation, on every closed odd history?**
   - **Same field (state for state): YES.** By $\Lambda^{\text{even}}(T^*N_{\mathbb{C}} \oplus \mathbb{C}^5) = (\Omega^{\text{even}} \otimes \Lambda^{\text{even}}(\mathbb{C}^5)) \oplus (\Omega^{\text{odd}} \otimes \Lambda^{\text{odd}}(\mathbb{C}^5))$, tensoring with one 4D Weyl chirality $S_{4,L}$ gives $(S_{4,L} \otimes \Omega^{\text{even}} \otimes \mathbf{16}) \oplus (S_{4,L} \otimes \Omega^{\text{odd}} \otimes \overline{\mathbf{16}})$, which is the exact 4D charge conjugate (on the second summand: $\psi_2 = C_4 \psi_R^*$) of `B2071`'s $(S_{4,L} \otimes \Omega^{\text{even}} \otimes \mathbf{16}) \oplus (S_{4,R} \otimes \Omega^{\text{odd}} \otimes \mathbf{16})$.
   - **Same equation on every closed odd history: YES, via a Majorana-style pairing using $\wedge_5$, WITH ONE IMPORTANT STRUCTURAL CAVEAT:**
     - Because $A \in \mathfrak{su}(5)$ satisfies $\star_5 A_{\mathbf{16}}^* \star_5^{-1} = A_{\overline{\mathbf{16}}}$, the Dirac–Kähler kinetic/mass term $\psi_L^\dagger (d_A + d_A^*) \psi_R$ maps cleanly to the symmetric Grassmann-Weyl bilinear $\psi_1^T \varepsilon (d_A + d_A^*) \otimes \wedge_5 \psi_2$ (symmetric because $\varepsilon^T = -\varepsilon$, Grassmann exchange gives $-1$, $(d_A+d_A^*)$ is symmetric, and $\alpha_{2k} \wedge \beta_{5-2k} = +\beta_{5-2k} \wedge \alpha_{2k}$), preserving the exact same zero modes, KK spectrum, and $V_T$ eigenvalues on every closed odd history.
     - **Caveat:** The operator $(d_A + d_A^*)$ maps $\Lambda^{\text{even}}(T^*N_{\mathbb{C}} \oplus \mathbb{C}^5)$ **outside** itself into $\Lambda^{\text{odd}}(T^*N_{\mathbb{C}} \oplus \mathbb{C}^5)$, so writing the equation/action **still breaks `3 + 5` apart** (acting with $d_A + d_A^*$ and metric $*_3$ ONLY on the 3 real directions and contracting ONLY the 5 complex places via $\wedge_5$!).

2. **The count (`14 -> 12` claimed by SM seat): saving, or four things in one coat? Charging real + complex in one algebra?**
   - **`12` IS DEFINITELY WRONG (NOT A `-2` SAVING):**
     - **Claimed saving #1 ("two even/odd rules become one") is `0` saved (a `2`-for-`2` change of basis!):** `B2071` makes two $\mathbb{Z}_2$ projections: (i) $\gamma_5 (-1)^p = +1$ (hand = form parity), (ii) $(-1)^q = +1$ (even half of $\mathbb{C}^5$). `ONE_ALGEBRA` **STILL** makes **two** $\mathbb{Z}_2$ projections: (i) $\gamma_5 = +1$ (*"all of one hand"* — dropping this gives vector-like $16_L + 16_R$), and (ii) $(-1)^{p+q} = +1$ (*"even half of $\Lambda^*(3+5)$"* — dropping this gives vector-like $16_L + \overline{16}_L$)! Charge-conjugating the right-handed half is a variable relabelling, not a removed binary choice!
     - **Claimed saving #2 ("two exterior algebras become one") is at most `-1` (`14 -> 13`), and `0` (`14 -> 14`) strictly:** Combining real $T^*N$ and complex $\mathbb{C}^5$ into one algebra $\Lambda^*(T^*N_{\mathbb{C}} \oplus \mathbb{C}^5)$ requires complexifying $T^*N$ and gluing two heterogeneous spaces with no shared symmetry only to split them immediately back apart in the operator ($d_A + d_A^*$ on the 3, $\wedge_5$ and $SU(5)$ on the 5).
     - **Pre-registered count verdict:** **`14`** strictly (or **`13`** at the absolute most generous if applying $\Lambda^*$ once is credited `-1`); **never `12`**.

3. **"It works because the number of places is odd." Is it so?**
   - **YES, WITH TWO SHARP QUALIFICATIONS:**
     - For **even $N$** (e.g. $N = 4, 6$), $\overline{\Lambda^{\text{even}}(\mathbb{C}^N)} \cong \Lambda^{\text{even}}(\mathbb{C}^N)$ (NOT $\Lambda^{\text{odd}}$!), so $\Lambda^{\text{even}}(\mathbb{C}^N) \wedge \Lambda^{\text{odd}}(\mathbb{C}^N)$ never lands in $\Lambda^N(\mathbb{C}^N)$ and `ONE_ALGEBRA` fails to reproduce `B2071` or allow any $SU(N)$-invariant $(d + d^*)$ mass pairing between its two halves!
     - **Two qualifications:** (a) It ALSO requires **$\det = +1$ ($SU(N)$, not $U(N)$)**, since in $U(N)$ $\Lambda^N(\mathbb{C}^N) = \det$ is non-trivial so $\overline{\Lambda^{\text{even}}} \not\cong \Lambda^{\text{odd}}$; (b) it works for **every** odd $N$ ($N = 1, 3, 5, 7, \dots$), not specifically $N = 5$ (though we will check which odd $N$ are 4D $SU(N)$-anomaly-free in $\Lambda^{\text{even}}$!).
