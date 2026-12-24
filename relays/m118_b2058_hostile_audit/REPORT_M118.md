# M118 Hostile Referee Report — `B2058` (`P-896`) (`origin/main @ b935cb6d2`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Pre-registration:** [`EXPECT_M118.md`](./EXPECT_M118.md) committed prior to fetching/opening `B2058` at `a018d23c4` (`sha256: 141c7707f2a649bb18443267613250403c053a67105503f2d9018c963db156cb`).
- **Independent verifier:** [`m118_audit.py`](./m118_audit.py) and raw output [`m118_audit_run.txt`](./m118_audit_run.txt) (zero `main` code or data imported).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Executive Verdict (Four Items of `M118`, Sparing the Counting)

1. **The inputs — NOT COMPLETE; TWO HIDDEN INPUTS NOT IN THE BULLETED LIST (ONE NEW COMPARED TO THE OLDER ROAD):**
   - **Hidden input #1 (NEW relative to the older road): choosing the `3 + 2` parity matrix $P = \operatorname{diag}(+1,+1,+1,-1,-1) \in SU(5)$ over `4 + 1` and `5 + 0`.** On the older road, the level-5 Weil representation / `T` already carried the `3 + 2` split. Once all of `SU(5)` is gauged and `T` is moved to `SU(5)`'s center ($z = e^{2\pi i/5} I_5$), `T` is completely blind to `3 + 2`. In `SU(5)` there are **three** order-2 conjugacy classes with $\det = +1$: `5 + 0` (`SU(5)`, dim 24), `4 + 1` (`S(U(4) x U(1))`, dim 16), and `3 + 2` (`S(U(3) x U(2))`, dim 12). Saying *"one of the three parities, on the fibre"* names only the $\mathbb{Z}_2$ character $\chi \in H^1(\Sigma_1, \mathbb{Z}_2)$ — it does **not** specify which order-2 class in `SU(5)` carries $\chi$ (i.e. why `3 + 2` is picked over `4 + 1` or `5 + 0`, or the other 17 of the 20 flat `SU(5)` backgrounds on `L P L P L P`).
   - **Hidden input #2: restricting to the index-24 unturned-run subgroup.** Verified `|GL(2, Z/4Z)| = 96`, `|unturned mod 4| = 4`, index `24`. `B2058` §7 candidly notes this is not derived, but it is missing from the bulleted "What is put in" list (on a general run such as `LR` or `LP`, none of the three parities is invariant and the construction fails).
   - *(Carried over from `B2056`/`B2057`: the inner automorphism lift of `T` on the gauge bundle, $A_M \mapsto V A_M V^{-1}$, rather than outer geometric CP.)*

2. **Does the 7D symplectic-Majorana condition ($\mathcal{C}_7 \Psi = \Psi$, "the field that is its own conjugate") survive the parity on the fibre, on `Q` and `L` in particular? — YES, EXACTLY (`0.00e+00`).**
   - Constructed explicitly on `(8D Cl(1,6) spinor) x (2D Q_8 doublet E_cp) x (32D Lambda^*(C^5))` with $\mathcal{C}_7 = (B_7 \otimes J_2 \otimes \star_5) \circ K$:
     - `||star5^2 - I_32|| = 0.00e+00`, `||B_7^* B_7 + I_8|| = 0.00e+00`, `||B_7 (gamma_5 x m)^* B_7^-1 - (gamma_5 x m)|| = 0.00e+00`.
     - Because $P_{\text{SM}} = \operatorname{diag}(+1,+1,+1,-1,-1)$ is **real** and has $\det(P_{\text{SM}}) = +1$, Hodge-star conjugation $\star_5 \circ K$ commutes with $\Lambda^*(P_{\text{SM}})$ to `0.00e+00`, pairing $Q \leftrightarrow Q^c$ and $L \leftrightarrow L^c$ **inside** the $P_{\text{SM}} = -1$ eigenspace.
     - All three $Q_8$ intertwiners $q \in \{R(a), R(b), R(ab)\} \subset SU(2)$ satisfy $q^T J_2 q = +J_2$ (`< 1e-14`), so twisting $E_{\text{cp}}$ by $\chi$ preserves $J_2$ with no sign flip.
     - **Bonus:** $\mathcal{C}_7$ also commutes with `T` at $z = e^{2\pi i/5} I_5$ (`9.96e-16`) **and** with every general $U(1)_Y \subset SU(5)$ fibre holonomy of Section 6 (`1.07e-15`), because $\det = +1$ holds for all of $SU(5)$. By contrast, the $\det = -1$ parity $\operatorname{diag}(-1,-1,-1,+1,+1)$ *anticommutes* with $\star_5$ (`0.00e+00`).

3. **Anomalies in 7D (on the run's space, at the cusp, or on the fibre) — BULK & FIBRE ARE ANOMALY-FREE; ONE NON-COMPACT CUSP SUBTLETY FOR $\nu$.**
   - **4D zero modes ($\overline{\mathbf{5}} \oplus \mathbf{10}$):** All perturbative gauge/mixed anomalies vanish identically (`grav-Y = Y^3 = SU3^2-Y = SU2^2-Y = SU3^3 = 0`) and Witten $SU(2)$ cancels (`#SU(2) doublets = 4`, even).
   - **7D bulk & parity anomalies:** Seven is odd (no local $I_9$). For 1 symplectic-Majorana copy of $E_{\text{cp}} \otimes \Lambda^*(\mathbb{C}^5)$ (= 1 Dirac-equivalent copy of $\Lambda^*(\mathbb{C}^5) = W \oplus \overline{W}$ with $W = \mathbf{1} \oplus \mathbf{5} \oplus \mathbf{10}$, $\dim W = 16$):
     - $\operatorname{tr}_{\Lambda^*}(F^2) = 8 \operatorname{tr}_5(F^2)$ (Dynkin index $T = 4$, **even**);
     - $\operatorname{tr}_{\Lambda^*}(F^4) = -4 \operatorname{tr}_5(F^4) + 6 (\operatorname{tr}_5(F^2))^2$ (**even** coefficients, err `2.73e-12`), so $\frac{1}{2}\operatorname{ch}_4$ integrates to an **integer** (no 7D `SU(5)` gauge parity anomaly);
     - $\pi_7(SU(5)) = \mathbb{Z}$ (no $\pi_7$ torsion anomaly; `SU(3) x SU(2)` embeds in `SU(5)` with trivial image in $\pi_7$);
     - 7D $\mathrm{Pin}^+$ gravitational count is `32` Dirac-equivalent fermions (`32 = 0 mod 32`; and `96 = 0 mod 32` for 3 generations), and $W \oplus \overline{W}$ has all even Chern classes, so no 7D bulk $\mathrm{Pin}^+$ parity anomaly.
   - **On the fibre:** Because the unturned subgroup is torsion-free (`B2058` §7), the run's space is a **smooth** manifold (no orbifold fixed planes, unlike $S^1/\mathbb{Z}_2$ Kawamura orbifolds), and $P_{\text{SM}} = \exp(i\pi \cdot 6Y) \in U(1)_Y \subset SU(5)$ is a flat gauged `SU(5)` holonomy — **no** fibre-localized anomalies.
   - **Left over at the cusp:** Because $\nu$ ($6Y = 0$) sits on a wall with continuous spectrum reaching $E = 0$, the non-compact manifold fails the spectral-gap hypothesis of the Dai–Freed / APS theorem: while $\nu$ is an `SU(5)` singlet (zero gauge anomaly), the 7D **gravitational $\eta$-invariant** is not a discrete topological invariant without specifying a cusp boundary condition for $\nu$.

4. **Section 5 ("three for each piece if the generations sit on the triplet, 'the three being put in'") — MOSTLY FAIR, BUT SLIGHTLY *MORE* IS PUT IN THAN JUST "3":**
   - On an **unturned run**, the ambient $S_4$ triplet $\mathbf{3}$ is **completely reducible**, splitting into three separate 1D characters $\chi_a \oplus \chi_b \oplus \chi_{ab}$.
   - **What is put in *more* than "3":** Because $\mathbf{3} = \chi_a \oplus \chi_b \oplus \chi_{ab}$ is reducible on the run, the statement *"What is found is that nothing cancels"* is **not** forced by irreducibility on the run itself — it relies on importing the ambient $S_4$-triplet lift $T|_{\mathbf{3}} = +I_3$ (equal signs on all three parities) rather than a mixed-sign lift $\operatorname{diag}(+1,+1,-1)$ (which would cancel two generations to net index `1`).
   - **Two verified structural notes:**
     - Because $\mathbf{3} = \chi_a \oplus \chi_b \oplus \chi_{ab}$ is real ($\nu_2 = +1$), $E_{\text{cp}} \otimes \mathbf{3} \otimes \Lambda^*(\mathbb{C}^5)$ remains pseudoreal ($\nu_2 = -1$), so $\mathcal{C}_7 \Psi = \Psi$ **survives** on the 3-generation model too.
     - The fibre parity $P^{\chi_a}$ breaks the $S_3$ symmetry of the three generations down to $\mathbb{Z}_2$ on the weak doublets ($Q, L$ sit on $\{\mathbf{1}, \chi_{ab}, \chi_b\}$ while $u, d, e$ sit on $\{\chi_a, \chi_b, \chi_{ab}\}$), singling out the $\chi_a$ generation (where $Q_1, L_1$ sit on the untwisted $E_{\text{cp}} \otimes \mathbf{1}$) — all three still give $E_{\text{cp}}$, so the net index is `3`, and there are now **three** gapless neutral companions $\nu_1, \nu_2, \nu_3$ on the wall.

---

## Verification Summary (`m118_audit.py`)

| Check | Result | Numerical Precision |
|---|---|---|
| `SU(5)` order-2 classes ($\det = +1$) | `5+0` (24), `4+1` (16), `3+2` (12); `2+3` has $\det = -1$ | Exact |
| Unturned subgroup index in $\mathrm{GL}(2,\mathbb{Z}/4\mathbb{Z})$ | $96 / 4 = 24$; $F^3 = \bigl(\begin{smallmatrix}3&2\\2&1\end{smallmatrix}\bigr) \equiv I \pmod 2$ | Exact |
| $\mathcal{C}_7 = (B_7 \otimes J_2 \otimes \star_5) \circ K$ involution & $T_{\text{spin}}$ | $\|\star_5^2 - I\| = 0$, $\|B_7^* B_7 + I\| = 0$, $[B_7 K, \gamma_5 \otimes m] = 0$ | `0.00e+00` |
| $[\mathcal{C}_7, \Lambda^*(P_{\text{SM}})]$ on $Q, Q^c, L, L^c$ | Commutes; pairs $Q \leftrightarrow Q^c$, $L \leftrightarrow L^c$ in $P_{\text{SM}} = -1$ | `0.00e+00` |
| $[\mathcal{C}_7, \Lambda^*(z_5 I_5)]$ & general $U(1)_Y$ (§6) | Commutes (`9.96e-16`, `1.07e-15`); $\det = -1$ parity anticommutes (`0.00e+00`) | `< 1.1e-15` |
| $Q_8$ intertwiners $q \in SU(2)$ on $J_2$ | $q^T J_2 q = +J_2$ for all 3 parities | `< 1e-14` |
| 4D anomalies ($\overline{\mathbf{5}} \oplus \mathbf{10}$) | All 5 perturbative = 0; 4 $SU(2)$ doublets (even) | Exact |
| 7D `SU(5)` & $\mathrm{Pin}^+$ indices on $\Lambda^*(\mathbb{C}^5)$ | $T = 4$ (even); $\operatorname{tr}(F^4) = -4\operatorname{tr}_5(F^4) + 6(\operatorname{tr}_5(F^2))^2$; $32 \equiv 0 \pmod{32}$ | `2.73e-12` |
| §5 triplet under $P^{\chi_a}$ | Reducible $\chi_a \oplus \chi_b \oplus \chi_{ab}$; $Q, L \to \{\mathbf{1}, \chi_{ab}, \chi_b\}$; $T|_{\mathbf{3}} = +I_3$ imported | Exact |
