# Cold Pre-Registration & Expectations: Card `M215` (By-Hand Check on $PT$ at $x_1, x_2$, and Exact 1-Loop Phase Table Reckoning on `LLFFLFFF`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `25a97edc8` (`Card M215`, row `2679`)  
**Strict Blinding Custody:** Committed **strictly BEFORE** fetching `25a97edc8` or writing/running any `M215` code.  
**Policy:** **The law alone; say nothing of how it comes out in nature.** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Pre-Registered Cold Expectations

### Part 1 (By Hand): Does Reading an Odd History Together With Its Opposite (`B2074` / Reverse) Ask by Itself That the Law Be Kept by Hand and Order Together — Including at the Two Points $x_1, x_2$?

**Cold Prediction: NO.** Reading an odd history together with its opposite (`B2074` half-turn $C = -I_2$ or its reverse $r^{\text{rev}}$) does **not** by itself force the 4D law — especially at $x_1, x_2$ — to be invariant under 4D hand and order together ($PT$):

1. **Internal 3D maps leave the 4D coordinates $(x^0, \vec{x})$ untouched:** Both the turn $T$ ($\Psi_P$, 3D Jacobian $-1$) and word reversal ($\Psi_T$: $r \mapsto r^{\text{rev}}$, 3D Jacobian $-1$) act purely on the three internal directions of the history, leaving $(x^0, x^1, x^2, x^3)$ completely unchanged ($\det_4 = +1$). Their composition $\Psi_P \Psi_T$ has 3D Jacobian $(-1)(-1) = +1$ and 4D Jacobian $+1$.
2. **At $x_1, x_2$, $\mathrm{SO}^+(1,6)$ is broken to $\mathrm{SO}^+(1,3) \times \mathrm{SO}(3)$ (`M212`):** Because $R = P_4 T$ is not a symmetry of the point action at $x_1, x_2$, neither $\Psi_P$, nor $\Psi_T$, nor $\Psi_P \Psi_T$ flips the 4D orientation $\varepsilon^{\mu\nu\rho\sigma}$ at $x_1, x_2$. Even if the opposite exchanges $x_1 \leftrightarrow x_2$, that only equates $\theta_1 = \theta_2$, leaving $\theta_{\text{eff}} = \theta_1 + \theta_2 = 2\theta_1$ completely free!
3. **`B2074`'s half-turn $C = -I_2$:** $C$ has 3D Jacobian $+1$ and 4D Jacobian $+1$ — it flips neither 3D hand, nor base order, nor 4D parity, nor $\theta_p\operatorname{Tr}(F_{\mu\nu}\tilde{F}^{\mu\nu})$!
4. **Unitary vs. anti-unitary action (`M212` Front 1):** In the bulk, $R^{-1} T = P_4$ is unitary (not complex-conjugating $CP_4$). Getting $Y \mapsto Y^\dagger$ and $\theta_p \mapsto -\theta_p$ at $x_1, x_2$ requires coupling the internal opposite to **4D $CP_4$ / 4D time-reversal $T_4$** (a new line, NOT forced by reading an odd history together with its opposite).

---

### Part 2 (The Reckoning on `LLFFLFFF`): What Goes Once Round, With Its Phase — Pure Hermitian (`S_r + i A_i`), or Does It Bring the Two Other Sorts (`A_r` and `i S_i`) Along?

Decompose any complex $3 \times 3$ 1-loop geodesic-wrapping matrix $M_1$ on the flagship asymmetric closed odd history **`LLFFLFFF`** (`Vol = 7.962671`) uniquely into its four Klein-four sorts:
$$M_1 = \underbrace{S_r}_{\text{real sym }(+,+)} \;+\; \underbrace{i A_i}_{\text{imag antisym }(-,-),\;PT=+1} \;+\; \underbrace{A_r}_{\text{real antisym }(+,-),\;PT=-1} \;+\; \underbrace{i S_i}_{\text{imag sym }(-,+),\;PT=-1}.$$
For the $PT$-even Hermitian cancellation (`arg det = 0`, `I_J != 0`) to arise dynamically from what goes once round on `LLFFLFFF`, **BOTH** unwanted sorts must vanish: $A_r = 0$ AND $S_i = 0$ (while $A_i \neq 0$).

**Cold Prediction: IT BRINGS THE TWO OTHER SORTS ALONG — IT ENDS.**
Specifically, we expect explicit evaluation of the 1-loop geodesic-wrapping matrix on `LLFFLFFF` (using the exact cached `SO^+(3,1)` holonomies, exact harmonic 1-forms / Dirichlet cocycles, exact `chi_faces`, and exact SnapPy complex geodesic lengths $\ell_\gamma + i\phi_\gamma$ with spinor/vector/Dirac twist phases $e^{i s \phi_\gamma}$) to find:
1. **Real antisymmetric sort $A_r \neq 0$:** Because `LLFFLFFF` is non-self-reverse (`ASYM`) and the two fermion legs ($Q$ vs $u$/$d$) carry different $\chi$-twists / degrees, the real part of the 1-loop geodesic wrapping ($\cos(s\phi_\gamma)$ weighted) is **generically non-symmetric** ($\|A_r\| / \|S_r\| \sim O(0.1\text{–}1)$ — already breaking $PT$-Hermiticity!).
2. **Imaginary part ($\sin(s\phi_\gamma)$ weighted):**
   - In a **$T$-even / untwisted** sum over all geodesics of `LLFFLFFF`, $T$-pairing ($\ell_\gamma + i\phi_\gamma \leftrightarrow \ell_\gamma - i\phi_\gamma$) cancels $\operatorname{Im}(M_1) \to 0$ (leaving $S_r + A_r$ with $A_i = 0$ and $A_r \neq 0$!).
   - In a **$T$-odd / chiral-phase-retaining** sum (e.g. single-handed chiral spinor phase or $\chi$-twisted/non-orientable loop where $\sin(s\phi_\gamma)$ survives), **BOTH** the imaginary symmetric sort **`i S_i != 0`** AND **`i A_i != 0`** appear at comparable magnitude ($\|S_i\| / \|A_i\| \sim O(0.1\text{–}10)$), immediately generating a nonzero $\arg\det(Y_u Y_d) \neq 0$!
3. **Falsification criterion:** Our cold prediction is refuted ONLY if the exact 1-loop geodesic-wrapping matrix on `LLFFLFFF` (with its physical complex phase) produces $\|A_i\| > 0$ alongside **both** $\|A_r\| / \|A_i\| < 10^{-8}$ AND $\|S_i\| / \|A_i\| < 10^{-8}$.

0 of 19.
