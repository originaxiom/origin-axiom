# Pre-Registered Expectations (Strictly Unread): Card M175 (`P-954` — "A Home at Short Lengths")

**Seat:** `agy-002` (`agy-002/verify`)  
**Date:** 2026-12-26  
**Baseline:** `origin/main @ 8e7a0eb91`  
**Target (UNREAD at commit time):** `relays/advisor_2026-12-26_a_home_at_short_lengths/A_HOME.md` on `cld/cool-hamilton-k9eqvo @ 8bae91193` (and the three cited arXiv papers `1908.09916`, `1102.0285`, `1407.6362`, also UNREAD at commit time)  
**Data Policy:** Strictly **0 of 19** (letters and pure numbers only; zero empirical Standard Model data anywhere).

These expectations are written and committed **before** fetching or reading `cld/cool-hamilton-k9eqvo @ 8bae91193` or opening any of the cited papers.

---

## Pre-Registered Expectations for Q1–Q4 (From First Principles)

### Q1. `(a)`: $E_8$ elements with $g^2 = -1$ on matter — completeness of the list & what changes with an axis of order 3
- **Why $g^2 = -1$ on matter fails to leave 3 whole families at a point:**
  - In $E_8 \supset \mathrm{Spin}(10) \times \mathrm{SU}(4)$ (centralizer of $\mathrm{Spin}(10)$ is $\mathrm{SU}(4)$), matter sits in $(\mathbf{16}, \mathbf{4}) \oplus (\overline{\mathbf{16}}, \overline{\mathbf{4}})$. An element $g \in \mathrm{SU}(4)$ satisfying $g^2 = -I_4$ has eigenvalues in $\{+i, -i\}$ with $\det(g) = +1$, forcing the multiplicity of $+i$ to be **even** ($0, 2$, or $4$ — never `3`!).
  - In $E_8 \supset \mathrm{SU}(5)_{\text{gauge}} \times \mathrm{SU}(5)'$ (centralizer of $\mathrm{SU}(5)$ is $\mathrm{SU}(5)'$, "five phases"), $\mathbf{248} = (\mathbf{24}, \mathbf{1}) \oplus (\mathbf{1}, \mathbf{24}) \oplus (\mathbf{10}, \mathbf{5}) \oplus (\overline{\mathbf{10}}, \overline{\mathbf{5}}) \oplus (\overline{\mathbf{5}}, \mathbf{10}) \oplus (\mathbf{5}, \overline{\mathbf{10}})$. Requiring $g^2 = -1$ on matter with diagonal phases $e^{i\phi_1}, \dots, e^{i\phi_5}$ ($\sum \phi_a \equiv 0 \pmod{2\pi}$) constrains both $\mathbf{5}$ (phases $e^{i\phi_a}$) and $\mathbf{10} = \Lambda^2(\mathbf{5})$ (phases $e^{i(\phi_a + \phi_b)}$) simultaneously; we expect an exact enumeration of all Kac order-4 (and order-2/4 with $\mathrm{SU}(5)$ center or $\mathrm{U}(1)_Y$) classes in $E_8$ to confirm whether `3` whole families (`3 x (10 + 5-bar + 1)`) are strictly forbidden.
- **Is the list of what a turn may be whole?**
  - Because $\operatorname{Out}(E_8) = 1$, every finite-order automorphism of $E_8$ is inner and conjugate to a torus element classified by Kac's affine $E_8^{(1)}$ Dynkin diagram. **However**, checking only torus elements inside $\mathrm{SU}(5)'$ (the centralizer of unbroken $\mathrm{SU}(5)$) is NOT automatically whole unless one also checks:
    1. Elements combining a $\mathrm{SU}(5)'$ phase with an element of $Z(\mathrm{SU}(5))$ or $\mathrm{U}(1)_Y \subset \mathrm{SU}(5)$ (when $\mathrm{SU}(5)$ is already parted to $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$),
    2. Outer/geometric twists that do not act purely as $g^2 = -I$ on all of $\mathbf{248}$ (e.g. $g^2 = z$ equal to one of the two involutions in $E_8$, acting as $-1$ on the $\mathbf{128}$ spinor block of $\mathrm{Spin}(16)$ while $+1$ on $\mathbf{120}$),
    3. Multiple fixed points / non-abelian orbifold holonomies where families are distributed across distinct fixed loci rather than all `3` sitting at a single point.
- **What changes with an axis of order 3 ($g^3 = 1$ or $g^3 = \pm 1$)?**
  - **The determinant parity obstruction vanishes!** In $\mathrm{SU}(4)$, $\operatorname{diag}(\omega, \omega, \omega, 1)$ ($\omega = e^{2\pi i/3}$) has $\det = \omega^3 = +1 \in \mathrm{SU}(4)$ and places **exactly `3` copies of $\mathbf{16}$** in the $\omega$-eigenspace! Likewise in $E_8 \supset E_6 \times \mathrm{SU}(3)$, the central element $\operatorname{diag}(\omega, \omega, \omega) \in Z(\mathrm{SU}(3))$ gives **exact multiplicity `3`** on $(\mathbf{27}, \mathbf{3})$ (yielding `3` complete families of $\mathrm{SO}(10)$ / $\mathrm{SU}(5)$!). Thus an order-3 turn CAN leave three whole families in a single eigenspace (unlike an order-4 turn with $g^2 = -1$ on matter).

### Q2. `(d)`: Which numbers of directions can be turned over in 11D, soundness, & the three arXiv papers
- **Turning over $k$ spatial directions in 11D M-theory ($\mathbb{R}^{1,10}$, 3-form $C_3$):**
  - Orientation-reversing reflections ($k$ odd) must flip $C_3 \to -C_3$; orientation-preserving rotations ($k$ even) keep $C_3 \to +C_3$.
  - On 11D Majorana spinors, $(\gamma_1 \cdots \gamma_k)^2 = (-1)^{k(k-1)/2}$:
    - $+1$ for $k \equiv 0, 1 \pmod 4$: **`k = 1, 4, 5, 8, 9`** (all give genuine $\mathbb{Z}_2$ involutions on 11D spinors and preserve half of 11D supersymmetry: $k=1$ Hořava–Witten M9, $k=4$ K3/$T^4/\mathbb{Z}_2$, $k=5$ Dasgupta–Mukhi/Witten OM5 on $T^5/\mathbb{Z}_2$, $k=8$ $T^8/\mathbb{Z}_2$ with M2 tadpole, $k=9$ $T^9/\mathbb{Z}_2$ OM1!).
    - $-1$ for $k \equiv 2, 3 \pmod 4$: **`k = 2, 3, 6, 7, 10`** (order 4 on spinors, NOT $\mathbb{Z}_2$! In particular, **$k = 3$ — turning over three directions as on `Pbca` — has $(\gamma_1\gamma_2\gamma_3)^2 = -1$**, which forces a $\mathrm{Pin}^-$ vs $\mathrm{Pin}^+$ mismatch / non-supersymmetric or anomalous orbifold unless compensated!).
  - **In what sense is the theory shown to be sound at the allowed $k$?** Expect anomaly/tadpole cancellation + bordism (`\Omega^{\text{Pin}^+}_{12}` / Dai–Freed / Witten $\eta$-invariant) checks at the UV/IR boundary, rather than a non-perturbative constructive proof of 11D M-theory. We will verify the exact status in `arXiv:1908.09916`, `arXiv:1102.0285`, and `arXiv:1407.6362` after committing this file.

### Q3. Section 2: Can no small algebra beside the space hold five letters under one force?
- **Expected answer (finite associative $*$-algebras / Connes spectral triples):** **YES for finite-dimensional associative $*$-algebras $A_F$ with real structure $J$ (bimodules)**, with sharp caveats on what "small algebra" excludes!
  - By Wedderburn–Artin, any finite-dimensional $*$-algebra is $A_F = \bigoplus_i M_{n_i}(\mathbb{K}_i)$ ($\mathbb{K}_i \in \{\mathbb{R}, \mathbb{C}, \mathbb{H}\}$). Its unitary group acts on a real spectral-triple bimodule $H_F$ via $u \cdot \psi \cdot u^\dagger$ (since $b^\circ = J b^* J^{-1}$), which can ONLY generate **fundamental ($\mathbf{n}$), antifundamental ($\overline{\mathbf{n}}$), and bifundamental ($\mathbf{n} \otimes \overline{\mathbf{m}}$)** representations!
  - Holding five letters under one force $\mathrm{SU}(5)$ requires $\Lambda^\bullet(\mathbb{C}^5) = \mathbf{1} \oplus \mathbf{5} \oplus \mathbf{10} \oplus \overline{\mathbf{10}} \oplus \overline{\mathbf{5}} \oplus \mathbf{1}$, in particular the **antisymmetric tensor $\mathbf{10} = \Lambda^2(\mathbf{5})$**, which CANNOT occur as an $M_5(\mathbb{C})$-bimodule (Krajewski / Chamseddine–Connes obstruction; by contrast, Pati–Salam $\mathrm{SU}(4)\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ and SM $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$ only use fundamentals/bifundamentals!).
  - **Sharp boundary to check:** What if the algebra is **$\mathrm{Cl}(10) \cong M_{32}(\mathbb{C})$** (which DOES hold $\Lambda^\bullet(\mathbb{C}^5)$ as its spinor module, with $\mathrm{Spin}(10) \supset \mathrm{SU}(5)$ sitting inside $\mathrm{Cl}_0(10)^\times$, NOT as the full unitary group $\mathrm{U}(32)$!), or a non-associative Jordan/octonion algebra, or drops the first-order condition? We will audit Section 2's exact hypothesis and proof.

### Q4. One-sentence formulation of Weak Place 6
- Will be finalized in one precise, non-overstated sentence after verifying every mathematical claim and literature citation in `A_HOME.md`.
