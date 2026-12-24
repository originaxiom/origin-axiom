# EXPECT_M112 — Pre-Registered Hostile Referee Expectations for `agy-exp` M87 & Hands Counted Per Charge

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M112` (`origin/main` @ `e8a3510f5`, P-892)  
**Target:** `agy-exp`'s `M87` (`relays/m87_protected_wave_hands/` on `agy/self-consistent-loop-2026-11-11 @ 758b6b1f2`), plus `main`'s added point on hands counted per charge and the 7D symplectic reality condition.  
**Blindness Declaration:** This file is written and committed **before** fetching or opening `758b6b1f2` or any file in `relays/m87_protected_wave_hands/`.

---

## 1. Pre-Registered Attack Checklist on `agy-exp`'s M87

We will independently check every claim from scratch using our own exact Level-8 `2T x H_8` irrep engine (`a2_level8_complete.py`, zero `agy-exp` code):

1. **Exactly two extensions to the Gieseking group $\widetilde\Gamma = \langle \Gamma, T \rangle$:**
   - For any irreducible mirror-kept unitary representation $\rho$ of $\Gamma$ (factoring through $2T \times H_8$), Schur's lemma guarantees any unitary $X$ with $X \rho(g) X^{-1} = \rho(T g T^{-1})$ satisfies $X^2 \rho(a)^{-1} = \lambda I$, so rescaling gives **exactly two** extensions $(E, +X)$ and $(E, -X)$ with $X^2 = \rho(a)$ — non-isomorphic on $M/T$ (differing by $\mathcal{O}_{M/T}$). We will verify whether `agy-exp` proves this cleanly and handles the Frobenius–Schur / cohomology obstruction correctly.
2. **Conjugation partition among the 24 protected Level-8 bundles (`6` self-conjugate + `9` conjugate pairs, circles 2 & 3 conjugate):**
   - Independently compute complex-conjugacy classes ($\chi_{\bar\rho} = \overline{\chi_\rho}$) across all `24` protected Level-8 bundles (`6` from Level $\le 4$ + `18` new at Level 8), plus their Frobenius–Schur indicators $\nu_2(\rho) \in \{+1 \text{ (real)}, -1 \text{ (pseudoreal)}, 0 \text{ (complex)}\}$, and check the `x`-turn circle partition (including whether circles 2 and 3 are conjugate).
3. **Opposite hands on each conjugate pair under the conjugate lift:**
   - As proved in `M108`, $S(\bar E, \bar X) = -S(E, X)$ identically. We will verify this on all 9 conjugate pairs and check the sign on all 6 self-conjugate bundles (expecting $C \bar X C^{-1} = -X$ on every self-conjugate protected bundle since $S \neq 0$!).
4. **The "four free signs":**
   - Check how `agy-exp` counts the free signs across `x`-turn circles vs individual bundles, whether conjugacy relations reduce the count, and whether any sign is double-counted or missed.

---

## 2. Pre-Registered Attack on `main`'s Added Point (Hands Per Charge & 7D Symplectic Reality)

We will test `main`'s added point rigorously in explicit 7D `Cl(1, 6)` spinor algebra:

1. **Hands counted per charge:**
   - In 4D, CPT / charge conjugation identifies a right-handed Weyl fermion in representation $E$ with a left-handed Weyl fermion in $\bar E$.
   - Therefore:
     - Opposite hands on $(E, \bar E)$ (e.g. $R$ on $E$, $L$ on $\bar E$, as given by the **conjugate lift** $(X, +\bar X)$) give **two left-handed fields in $\bar E$** (or **one** if a 7D reality condition identifies the field on $\bar E$ with the charge-conjugate of the field on $E$) — genuinely **chiral**!
     - Same hands on $(E, \bar E)$ (the **anti-conjugate lift** $(X, -\bar X)$) give $L$ in $E$ and $L$ in $\bar E$, i.e. **vector-like**!
2. **7D symplectic reality condition (`Cl(1, 6)`):**
   - In 7D Lorentzian `(1, 6)`, $B_7 = B_4 \otimes B_3$ satisfies $B_7^* B_7 = (+I_4) \otimes (-I_2) = -I_8$ (**symplectic / quaternionic** — NO single Majorana spinor exists in 7D without a symplectic bundle structure $J^* J = -I$!).
   - On a **conjugate pair $E \oplus \bar E$**, the canonical symplectic form $J = \begin{pmatrix} 0 & I \\ -I & 0 \end{pmatrix}$ satisfies $J^* J = -I$, so $\mathcal{C}_7 = (B_4 \otimes B_3 \otimes J) \circ \text{conj}$ satisfies $\mathcal{C}_7^2 = +1$.
   - **Critical sign check:** On spinors, $B_4 \gamma_5^* B_4^{-1} = -\gamma_5$ AND $B_3 \sigma_y^* B_3^{-1} = -\sigma_y$, so $(B_4 \otimes B_3)(\gamma_5 \otimes \sigma_y)^*(B_4 \otimes B_3)^{-1} = +(\gamma_5 \otimes \sigma_y)$. On $E \oplus \bar E$ with lift $\mathrm{diag}(X, \eta \bar X)$ ($\eta = \pm 1$), $J \overline{\mathrm{diag}(X, \eta \bar X)} J^{-1} = \eta\, \mathrm{diag}(X, \eta \bar X)$.
   - Therefore $\mathcal{C}_7 (\gamma_5 \otimes m) \mathcal{C}_7^{-1} = \eta (\gamma_5 \otimes m)$:
     - **Conjugate lift ($\eta = +1$):** $\mathcal{C}_7$ **commutes** with $\gamma_5 \otimes m$, so the 7D symplectic-Majorana condition IS allowed on $\gamma_5 m = +1$ (reducing the conjugate pair to **one** chiral 4D Weyl fermion in $\bar E$)!
     - **Anti-conjugate lift ($\eta = -1$):** $\mathcal{C}_7$ **anticommutes** with $\gamma_5 \otimes m$, so it is **FORBIDDEN** on $\gamma_5 m = +1$!
   - **Crucial hostile test on the 6 self-conjugate protected bundles:** We will check their Frobenius–Schur indicators $\nu_2 \in \{+1, -1\}$!
     - If $\nu_2 = +1$ (real/orthogonal), no single-copy 7D reality condition exists ($B_7^* B_7 = -1$).
     - If $\nu_2 = -1$ (pseudoreal/symplectic), a single-copy $\mathcal{C}_7$ exists with $\mathcal{C}_7^2 = +1$, **BUT** since $S \neq 0$ forces $C \bar X C^{-1} = -X$, $\mathcal{C}_7$ **anticommutes** with $\gamma_5 \otimes m$ — so the 7D symplectic-Majorana reality condition is **OBSTRUCTED** on every single-copy self-conjugate protected bundle too!
   - We will also check whether **Dirac action Hermiticity** and **symplectic-Majorana kinetic term non-vanishing** ($\bar\Psi \not\partial \Psi \neq 0$ for Grassmann fields!) hold under $\mathcal{C}_7$.
