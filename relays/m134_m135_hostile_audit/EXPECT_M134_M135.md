# Pre-Registered Expectations — Cards `M134` (`B2071`) & `M135` (`WHAT_IS_LEFT_OF_THE_HALF_TURN.md`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Timestamp:** `2026-12-25` (committed **before** fetching/reading `B2071` on `origin/main @ 5314da062` or `WHAT_IS_LEFT_OF_THE_HALF_TURN.md` on `sm/banking @ b5694cea1`)
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Card `M134` — Pre-Registered Expectations for `B2071` (Matter as Differential Forms on a Closed History)

1. **"Matter is the forms, the hand being the parity of the degree" — one premise, two, or the old four in a coat?**
   - Expect this to replace the spinor + $SU(2)$ common-point doublet $E_{\text{cp}}$ + moves-carried $T_{\text{tot}}^2 = +1$ + spin-closing machinery with internal differential forms $\Omega^*(N_{\text{closed}})$ (a Kähler–Dirac / bispinor field $S_3 \otimes S_3^*$ in the internal 3-space) coupled to 4D Weyl spinors $S_4$ with 4D chirality locked to form-degree parity $(-1)^p$.
   - Expect it to be **at least two (and arguably three/four) bundled premises**, not one free simplification:
     - (a) **Breaking 7D Lorentz invariance** (a 4D Weyl spinor valued in 3D forms $S_4 \otimes \Omega^*(N)$ is NOT a 7D Dirac spinor, nor a 7D Kähler–Dirac field which would carry 4 copies of 4D Dirac spinors);
     - (b) **Locking 4D hand to internal degree parity** ($\gamma_5 = (-1)^p$), a chiral projection replacing the 7D $\mathrm{Pin}^+$ reflection projection;
     - (c) **Cutting $\Lambda^*(\mathbb{C}^5)$ to one chiral half** ($\mathbf{16} = \Lambda^{\text{even}}$ vs $\mathbf{16} \oplus \overline{\mathbf{16}}$, replacing $\mathcal{C}_7 \Psi = \Psi$ or selecting $\Lambda^{\text{even}}$ directly).
   - Expect we must audit carefully whether the claimed drop `16 -> 13` legitimately eliminates `3` choices or hides trades in plain sight.

2. **Is the axis really of no account? (Forms at the axis, and matter's index there)**
   - For **untwisted** orbifold-smooth forms, the Lefschetz Euler characteristic $\chi(\Omega^*(N_{\text{closed}}))$ is independent of the cone order $n \ge 1$ because orientation-preserving $T^{2k}$ fixes a circle $S^1$ ($\chi(S^1) = 0$) while each orientation-reversing odd power $T^{2k+1}$ fixes two isolated inversion points ($\det(I - dT^{2k+1}) > 0$, index $+2$), averaging to $\frac{1}{2n} \cdot n \cdot 2 = +1$.
   - **Expected catches on "the axis is of no account":**
     - (a) **Twisted by a flat $SU(5)$ bundle $V_T$:** On an order-$n$ axis, $V_T^{2n} = I_5$ allows $2n$-th roots of unity $\lambda \neq \pm 1$; our Lefschetz formula predicts $\chi(E_\lambda) = +1$ for $\lambda = +1$, $-1$ for $\lambda = -1$, and **$0$ for all $\lambda \neq \pm 1$**. Thus the axis order $n$ directly governs which $V_T$ classes exist (for $5 \mid n$, $V_T = \zeta_5 I_5$ kills ALL charged matter and leaves only sterile $\nu^c$!).
     - (b) **Geometry/physics at the axis:** A cone axis $n \ge 2$ is still a codimension-2 singular set carrying distributional Ricci curvature $\propto (1 - 1/n)\delta^{(2)}(x)$ (requiring a 4-brane source, `M131`) and requiring orbifold-smooth boundary conditions (Cheeger $L^2$ vs orbifold forms on a cone).

3. **Section 2's proof & the premise that "something charged stands"**
   - Because $\chi(E_\lambda) = 0$ for every $\lambda \neq \pm 1$, **any** $V_T \in SU(5)$ for which $\Lambda^2(V_T)$ and $\Lambda^4(V_T)$ avoid $\pm 1$ (e.g., $V_T = \zeta_5 I_5$ or generic diagonal $V_T$) produces **zero** charged massless matter (leaving only uncharged $\Lambda^0 = \nu^c$ with hand $+1$), which is trivially anomaly-free!
   - Thus *"something charged stands"* is a **genuine, load-bearing extra premise** (needed to rule out the empty-charged / $\nu^c$-only anomaly-free backgrounds).
   - We will test exhaustively across all $V_T \in SU(5)$ (all diagonal eigenvalue patterns with $\pm 1$ in $\Lambda^2, \Lambda^4$, and all finite orders $2n$) whether $V_T = I_5$ is truly the unique anomaly-free solution once something charged stands, or whether subtle vector-like/partial-cancellation $V_T$ backgrounds slip through!

4. **Section 4 — `B2067`'s three goes; a direction gives three without an axis and one with — is that right on a curved space?**
   - Without $E_{\text{cp}}$, `B2067`'s `3` versions of the doublet disappear.
   - For forms valued in the tangent bundle $TN$ ("a direction"): on a **flat** closed history, $TN$ is flat and $\chi(N, TN) = -3$ for $n = 1$ (no axis, $T = -I_3$) vs $-1$ for $n \ge 2$ (with axis, $\frac{1}{n}\sum_{k=0}^{n-1}(-1 + 2\cos((2k+1)\pi/n)) = -1$).
   - **Expected catches on a CURVED space:**
     - (a) On a curved space ($R \neq 0$), **$d_\nabla^2 = R \neq 0$** on $\Omega^*(N, TN)$, so twisted de Rham cohomology does **not** even exist!
     - (b) While the elliptic index of $D_{TN} = d_\nabla + d_\nabla^*$ is still topological ($-3$ without an axis, $-1$ with an axis, provided no extra fixed-point anomalies enter), on a curved space an index of $-3$ (or $-1$) guarantees only the **net chiral difference** $n_L - n_R$, NOT "exact 3 waves with 0 of the other hand" (curvature can produce extra vector-like zero-mode pairs).
     - (c) Furthermore, on a curved space $TN$ is NOT flat and does not split globally into three flat 1D direction bundles (nor is a flat "direction" bundle guaranteed to exist on general curved histories).

5. **The count (`16 -> 13`):**
   - Expect to audit every single added/dropped line in `B2071`'s ledger against `B2065`'s `16`: specifically checking whether "matter is forms + hand is degree parity" bundles multiple choices (7D Lorentz break, chiral projection, one-half $\Lambda^{\text{even}}$ selection), whether "something charged stands" is counted, and whether dropping `least axis` + `SU(2) doublet` + `moves carried` truly saves `3` net choices or fewer.

---

## Card `M135` — Pre-Registered Expectations for `WHAT_IS_LEFT_OF_THE_HALF_TURN.md` (`sm/banking @ b5694cea1`)

1. **Do our four points from `M130` touch the reduced proposal ("forces cannot tell $h$, matter is not asked")?**
   - **Prediction:** Our four matter-projection catches from `M130` (§2/§4: $\det(-P_{3+2}) = -1 \notin SU(5)$, $\mathbb{Z}_2(M)$ mod-16 phase `8 mod 16`, non-real 5D $SU(3)$ rep `4*(3)` on the fixed lines, broken 7D reality $\mathcal{C}_7$) **largely do NOT touch** the reduced proposal once matter is kept unprojected (equivalently $\Psi_+ \oplus \Psi_-$ on $N/\langle h \rangle$, where $P_{3+2} \in SU(5)$ has $\det = +1$, $\mathcal{C}_7$ commutes with $P_{3+2}$, 5D fixed-line matter is vector-like `4*(3) + 4*(3bar)`, and `8 + 8 = 16 = 0 mod 16`).
   - **HOWEVER**, our geometric catch from `M130` §1 (**3 codimension-2 singular half-turn lines**, `Pbca -> Ibca`, `P a -3 -> Ia-3`) **STILL touches it** (forces live on the singular orbifold $N/\langle h \rangle$). We will also check if any subtler discrete/orbifold anomaly or $X, Y$-boson / gravity coupling issue survives along the 3 fixed lines.

2. **May the forces be asked something that matter is not?**
   - **On the undivided space $N_{\text{closed}}$:** **NO** as a classical/quantum truncation of coupled Yang–Mills–Dirac theory on $N_{\text{closed}}$: an unconstrained matter field $\Psi$ on $N_{\text{closed}}$ generates a current $J_\mu^a(x) = \bar\Psi \Gamma_\mu T^a \Psi$ whose $\Psi_+$-$\Psi_-$ cross-terms do **NOT** obey $h^* J = P_{3+2} J P_{3+2}^{-1}$ and source the dropped gauge components ($h$-odd $A_{\text{SM}}$ and $h$-even $A_{XY}$)! And if gravity lives on $N_{\text{closed}}$, metric fluctuations break $h$-symmetry.
   - **On the divided orbifold $N_{\text{closed}} / \langle h \rangle$:** **YES, as a local 7D orbifold QFT**, *provided* gravity also lives on $N_{\text{closed}} / \langle h \rangle$ and matter is explicitly doubled to **two independent bulk fields** $\Psi_+ \oplus \Psi_-$ (opposite $h$-parities $+P_{3+2}$ and $-P_{3+2}$).
   - **Crucial structural check in that local QFT on $N/\langle h \rangle$:** Each individual bulk field ($\Psi_+$ giving `(u^c, d^c, e^c, nu^c)` and $\Psi_-$ giving `(Q, L)`) is **separately 4D-anomalous** (`8` Weyl states each), and because $A$ obeys $h^* A = P_{3+2} A P_{3+2}^{-1}$, the two bulk sectors $\Psi_+$ and $\Psi_-$ are **completely decoupled from each other** in the Yang–Mills action ($\bar\Psi_+ (\partial+A)\Psi_+ + \bar\Psi_- (\partial+A)\Psi_-$) — so no $X, Y$ boson ever connects the zero modes $(Q, L) \subset \Psi_-$ to $(u^c, d^c, e^c, \nu^c) \subset \Psi_+$, leaving an extra exact $\mathbb{Z}_2$ deck symmetry $(\Psi_+, \Psi_-) \mapsto (\Psi_+, -\Psi_-)$!

3. **Content & "Is that one choice, or two?"**
   - Will verify independently that the content is indeed 1 whole generation (`16` Weyl states) + `12` SM gauge bosons on every closed odd history, and that on $N/\langle h \rangle$ both versions ($\Psi_+$ and $\Psi_-$) are required for anomaly cancellation and a complete generation.
   - **Choice count prediction — AT LEAST TWO (not one):**
     1. Dividing the space/forces by $h$ AND choosing the specific Weil twist $P_{3+2} \in SU(5)$ on $h$ (over trivial $I_5$ [`5+0`, 24 forces] and $\operatorname{diag}(+1,-1,-1,-1,-1) \in SU(5)$ [`1+4`, 16 forces], and re-attaching $h$ to the `5` even though `B2065` keeps $V_T = I_5$).
     2. Putting **both** matter versions ($\Psi_+ \oplus \Psi_-$) on the divided space (equivalently: applying the $h$-quotient to forces but *withholding* it from matter — an explicit asymmetry / matter-doubling choice).
