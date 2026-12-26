# Pre-Registered Expectations — Card M138: What Moves a Letter, As a Field (Blind, P-931, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M138` (blind, `P-931`, strictly data-free, `0 of 19`; main's sealed answer `9d6d3a78...` to Q1, Q2, Q3, Q5 was **not** read; Q4 has not been done by main)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M138`.

## Pre-Registered Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Q1 & Q2 — Room in matter's own law $\mathcal{D}_0 = i\Gamma^\mu \partial_\mu + (d + d^*)$ without a history derivative, self-opposite/Majorana, and fate of the `129`):**
  - Matter's field $\Psi \in S_4 \otimes \Omega^\bullet(X_1) \otimes T X_1 \otimes \Lambda^\bullet(\mathbb{C}^5)$ is Majorana ($J \Psi = \Psi$) with hand by degree ($\Gamma_5 = (-1)^{p+1}$), and $T = (-I_3; -I_5)$ keeps the `129` even letter-changes: `24, 40bar` on `deg 0` ($\Delta p = 0, \Delta k = 0, +2$ — **chirality-preserving**), and `5bar, 45, 15bar` on `deg 3` volume ($\Delta p = +3, \Delta k = -1, +1, +3$ — **chirality-flipping**).
  - **With a direction of the four ($\Gamma^\mu$ / $\Gamma^\mu \Gamma_5$, preserving 4D chirality):**
    - The **anti-Hermitian half of `24`** ($\mathfrak{su}(5)$, keeping length: $X^\dagger = -X, J X J^{-1} = +X$, real antisymmetric in Majorana basis) has room as the **vector force** $i \Gamma^\mu A_\mu$.
    - The **other half of `24`** (Hermitian $i\,\mathfrak{su}(5)$, keeping NO length: $X^\dagger = +X, J X J^{-1} = -X$) cannot enter $\Gamma^\mu A_\mu$ (wrong symmetry / $J$-sign); it enters **with a direction of the four as an axial vector** ($\Gamma^\mu \Gamma_5 B_\mu$, different signs on the two hands, NOT a scalar!).
    - **`40bar` (`S_3`, $\Delta k = +2$, `deg 0`):** Cannot be a scalar (even $\Delta p$, even $\Delta k$ preserves chirality!). Inside derivations $S(0|5)$ alone, `40bar` has **no opposite** ($S_3^\dagger = \mathbf{40} \notin S(0|5)$, `B2096` Adjoint-Exit Theorem); as an endomorphism of $\Lambda^\bullet(\mathbb{C}^5)$ paired with its adjoint `40` ($S_3 \oplus S_3^\dagger$, $\theta^3\partial \pm \theta\partial^3$), its real Hermitian/anti-Hermitian combinations sit **with a direction of the four** (vector/axial-vector slot, checked explicitly by exact $J$ and $\dagger$ signs in matrix code — NEVER in the scalar slot!).
  - **Without a direction of the four (scalar mass/Yukawa $\bar\Psi \Phi \Psi$, flipping 4D chirality):**
    - ONLY the **`65` complex volume letter-changes** — **`5bar` (`S_0`), `45` (`S_2`), and `15bar` (`S_4`)** (paired with their adjoints `5, 45bar, 15` so the law is its own opposite!) — have odd $\Delta p$ and odd $\Delta k$ and can be **scalars**!
  - **Pass / Fail for E1:** PASS if explicit matrix construction of $S_4 \otimes \Omega^\bullet(X_1) \otimes \Lambda^\bullet(\mathbb{C}^5)$ with exact Majorana $J$ and Dirac adjoint confirms (`err < 1e-12`): `24` (length-keeping) = vector force; `24` (non-length-keeping) = axial vector with $\Gamma^\mu \Gamma_5$; `40bar` is chirality-preserving (with a direction of the four, not a scalar, and exits $S(0|5)$ under adjoint); and ONLY `5bar, 45, 15bar` (`65` complex) fit without a direction of the four!

- **E2 (Q3 — With the sign on the records: does any scalar on the list have a $G_{\text{SM}}$-neutral part `(1, 1)_0`?):**
  - **NO!** Decomposing `5bar`, `45`, and `15bar` under $G_{\text{SM}}$ yields **`0` copies of `(1, 1)_0`** (even `40bar` has `0` copies of `(1, 1)_0`!). The **only** `(1, 1)_0` among all `129` lived in `24`, which is a force (with a direction of the four), NOT a scalar! Thus **no scalar on the list has a VEV that can part $\mathrm{SU}(5) \to G_{\text{SM}}$**!
  - **Pass / Fail for E2:** PASS if exact $G_{\text{SM}}$ decomposition of `5bar, 45, 15bar` confirms multiplicity of `(1, 1)_0` equals `0`.

- **E3 (Q4 — Does each scalar really touch matter on three ticks, and which families does it join?):**
  - Constructing the exact Majorana bilinear $\Psi_A^T C_{\text{tot}} \mathcal{O}_\Phi \Psi_B$ across all `3` families on three ticks (`e_1, e_2, e_3` directions, `deg 0..3`, `32` letter states) and testing EVERY irrep of `5bar, 45, 15bar` (both $\mathrm{SU}(5)$ and $G_{\text{SM}}$ components on `deg 3` [record-even] and `deg 1` [record-odd]):
  - Because the letter-change operators act on $\Omega^\bullet(X_1) \otimes \Lambda^\bullet(\mathbb{C}^5)$ and act as the **identity on the direction index $T X_1$**, the three-tick pairing will be **strictly family-diagonal** (`(1,1), (2,2), (3,3)` ONLY — no cross-family `i != j` mixing!)!
  - Consequently, any Yukawa channel that requires **antisymmetry in family indices** (such as $\mathbf{10}_i \mathbf{10}_j \overline{\mathbf{45}}$!) will **vanish identically on three ticks**, while **symmetric** channels (`5bar` on `10×10, 10×5bar, 5bar×1`; `45` on `10×5bar`; `15bar` on `5bar×5bar`!) will be tested explicitly — checking whether any component of `5bar, 45, 15bar` decouples completely or has zero Majorana-symmetric mass term!
  - **Pass / Fail for E3:** PASS if exact Majorana bilinear matrix evaluation (`err < 1e-12`) gives the exact `3 × 3` family-coupling pattern (`zero` vs `nonzero`) for every single scalar component of `5bar, 45, 15bar` on three ticks, with zero hand-waving.

- **E4 (Q5 — Exact book parameter count with those scalars alone (`5bar, 45, 15bar` = `65` complex, `0` neutral scalars)):**
  - **Under $\mathrm{SU}(5)$ (`M126` / `M137` rules):** `2` gauge + `12` fmass (`6c`) + `84` Yukawa (`42c` — identical to `M137` since `24` and `40bar` had `0` Yukawas!) + exact `pot(1,2,3,4)` of `5bar + 45 + 15bar` (`pot[1] = 0`) − `30` broken names (`dim G_F = 27 + 3 = 30`, `0` unbroken) $\implies$ **strictly below `M137`'s `181` and `269`** (expected around **`100–160`**), verified by exact Weyl-$S_5$ Polya–Molien + independent multinomial cross-check!
  - **Under $G_{\text{SM}}$ (with the sign on the two records, `5bar + 45 + 15bar` = `12` complex $G_{\text{SM}}$ species, `dim V_R = 130`, `0` neutral scalars, `0` tadpoles):** Computed to the exact integer (expected dramatically below `M137`'s `7,586` — around **`1,000–3,000`**!) with independent multinomial cross-check!
  - **Pass / Fail for E4:** PASS if `B2089` and SM calibrations pass identically, multinomial cross-checks match to the exact integer, and both $\mathrm{SU}(5)$ and $G_{\text{SM}}$ counts for `5bar + 45 + 15bar` alone are verified (plus a check if Q4 drops any decoupled scalar!).

- **E5 (Strict blindness & scope — `0 of 19`):** Strictly data-free, zero empirical inputs, sealed `9d6d3a78...` untouched.
