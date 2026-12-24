# EXPECT_M113 — Pre-Registered Hostile Referee Expectations for `B2051` (The Anomaly Test)

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M113` (`origin/main` @ `030e1bc3b`, P-892)  
**Target:** `B2051` on `origin/main` (`030e1bc3b`), plus `main`'s correction on the doubled self-conjugate bundle $\widetilde E_+ \oplus \widetilde E_-$ on $M/T$.  
**Blindness Declaration:** This file is written and committed **before** opening `B2051` or any file in `B2051`'s folder on `origin/main`.

---

## 1. Pre-Registered Attack Checklist

### Item 0 — `main`'s Correction on $\widetilde E_+ \oplus \widetilde E_-$ on $M/T$
- In `M112`, we proved all `6 / 6` self-conjugate protected bundles at Level 8 are pseudoreal ($\nu_2 = -1$) with $C \bar X C^{-1} = -X$, and concluded that doubling to $\widetilde E_+ \oplus \widetilde E_-$ gives a vector-like spectrum.
- **Pre-registered check:** We expect `main`'s correction to **HOLD**: because $\widetilde E_+ = (E, +X)$ and $\widetilde E_- = (E, -X)$ are **non-isomorphic** irreducible representations of $\Gamma_{\mathrm{Gies}}$ with $\overline{\widetilde E_+} \cong \widetilde E_-$, their commutant in $U(2d)$ compatible with $\mathcal{C}_7$ is $U(1)$ with **opposite** charges $(+1, -1)$ on $(\widetilde E_+, \widetilde E_-)$! Since opposite hands on opposite $U(1)$ charges is the **chiral** case, the 7D symplectic-Majorana condition reduces $\widetilde E_+ \oplus \widetilde E_-$ to **one chiral 4D Weyl fermion of $U(1)$ charge $-1$** (not vector-like!). We will verify this explicitly in 7D `Cl(1,6)` matrices and check both its $U(1)^3$ anomaly and its embedding inside larger gauge groups.

### Item 1 — Section 1 (Linking Formula & Two Protected Waves)
- Independently check the linking / adjoint-tensor formula on all `24` protected bundles and the trivial bundle `1 x 1`, and audit the proof that two protected waves have no net hand between them (testing whether any hidden wall `n_zero > 0`, sign flip, or non-trivial multiplicity breaks the proof).

### Item 2 — Section 2 (Theorem on $SU(N)$, $SO(N)$, $Sp(N)$)
- Hostilely search for counterexamples or missed backgrounds in classical groups:
  - **Multiplicity-1 pieces** (where an irrep appears once in the fundamental/adjoint);
  - **$SU(2)$ factors** (including Witten's global $\pi_4(SU(2)) = \mathbb{Z}_2$ anomaly vs perturbative anomalies!);
  - **Walls (`n_zero > 0`)** (where `T-MIRRORS-INDEX` does not apply, so a bundle sitting at a wall could have uncounted zero modes or continuous spectrum);
  - **Disconnected centralizers** ($\pi_0(Z_G(\rho))$, e.g., $O(N)$ vs $SO(N)$ or outer automorphisms swapping $\widetilde E_+ \leftrightarrow \widetilde E_-$).

### Item 3 — Section 3 (Exceptional Table: $G_2, F_4, E_6, E_7, E_8$)
- Construct the root systems and adjoint representations of $G_2, F_4, E_6, E_7, E_8$ **from scratch in our own code** (zero `main` scripts).
- Independently compute the centralizer $H = Z_G(\rho)$ and chiral spectrum for `1 x 19` (checking whether $E_8$ alone survives, and what $H$ is) and for the first wave `1 x 1`, and test whether other embeddings of `1 x 19` or `1 x 1` into $E_6, E_7, E_8$ yield different chiral spectra or anomaly cancellations.

### Item 4 — Complete Ledger of What Is Put In
- Audit `B2051`'s list of inputs/premises for any uncounted assumptions (e.g., adjoint vs fundamental matter representation, 7D $\mathrm{Pin}^+$ choice, 7D symplectic-Majorana reality condition, no-wall assumption, compact vs non-compact cusp boundary conditions for 4D gauge fields, choice of embedding $\Gamma_{\mathrm{Gies}} \to G$).

### Item 5 — Adjoint Field Holding $\mathbf{16}$ Twice With the Same Hand
- Independently verify from explicit $E_8$ root decomposition whether an adjoint 7D fermion in $E_8$ on a `1 x 19` background produces **two** $\mathbf{16}$'s of $\mathrm{SO}(10)$ with the **same** hand (and check carefully how the 7D symplectic-Majorana reality condition acts on the `16 (+) 16_bar` pairs so we catch any factor-of-2 double-counting!).
