# Cold Pre-Registration & Expectations: Card `M209` (Hostile Audit of `sm3`'s Stabilized Three Flat Ticks — `BEFORE_THE_WALL.md` & `held.py`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `0978e65ac` (`Card M209`, `row 2651`)  
**Strict Blinding Custody:** Committed **strictly before** fetching `0978e65ac`, reading `relays/sm3_bank/thoughts/BEFORE_THE_WALL.md`, reading `held.py`, or running any `M209` code.  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Pre-Registered Cold Expectations (Four Hostile Attack Fronts)

### 0. Reconstructed Setup on Three Flat Ticks (Hantzsche–Wendt $G_6$)
- Three flat ticks is the closed orientable flat 3-manifold $G_6 = \mathbb{R}^3 / \Gamma_{\text{HW}}$ with side lengths $(L_1, L_2, L_3)$, $b_1(G_6) = 0$, three nontrivial $\mathbb{Z}_2$ characters $\chi_1 = (+,-,-), \chi_2 = (-,+,-), \chi_3 = (-,-,+)$ matching $TM^3 = \mathbb{R}_{\chi_1} \oplus \mathbb{R}_{\chi_2} \oplus \mathbb{R}_{\chi_3}$, and orientation-reversing folding $T(x, y, z) = (-x, -y, -z)$ with 2 isolated fixed points $x_1, x_2$.
- Each 2-form face $\omega_a = \star_3 dx^a$ ($dy \wedge dz, dz \wedge dx, dx \wedge dy$) transforms in $\chi_a$ and is **$T$-even** ($T^* \omega_a = +\omega_a$).
- Putting quantized magnetic flux $F^{(a)} = (2\pi n / (L_b L_c))\, \omega_a$ on each face gives a 4D Einstein-frame potential:
  $$V(L_1, L_2, L_3) = \frac{a}{V_3} + \frac{c_{\text{pt}}}{V_3^2} + \frac{c_F}{V_3^2}\left(\frac{L_1}{L_2 L_3} + \frac{L_2}{L_3 L_1} + \frac{L_3}{L_1 L_2}\right) + V_{\text{Cas}}(L_1, L_2, L_3),$$
  where $V_3 = L_1 L_2 L_3$, $a \propto \Lambda_7 > 0$, $c_{\text{pt}} < 0$ (negative tension at $x_1, x_2$, $\approx -\frac{4}{3} c_F$ at the classical Minkowski minimum $V = V' = 0$), $c_F > 0$ (power $u^7$ at $L_1 = L_2 = L_3$), and $V_{\text{Cas}} < 0$ (`B2080`, power $u^{10}$, shape-unstable saddle at equal lengths).

### 1. Attack 1: Is Something Light Left of That Field? (And Hidden Cost Check)
- **4D gauge bosons $A^{(a)}_\mu$:** Expected **NONE** (projected out because $\chi_a \neq (+,+,+)$ gives $b_0(\chi_a) = 0$, mass $\sim \pi / L$).
- **4D internal scalars $A^{(a)}_i$ (Wilson-line moduli):** For a **1-form** potential $A^{(a)}$ with $T^*(A^{(a)}) = +A^{(a)}$ (keeping $T^* F^{(a)} = +F^{(a)}$), the harmonic 1-form $dx^a$ is $T$-odd ($T^* dx^a = -dx^a$), so we expect the 3 flat Wilson-line scalars $\phi_a$ in $A^{(a)} = \phi_a dx^a$ to be **projected out by $T$** (no massless 4D scalars from an Abelian 1-form!).
- **HOWEVER — two hostile traps we expect to inspect closely in `sm3`'s actual field:**
  1. **Abelian $\mathrm{U}(1)^3$ vs. non-Abelian $\mathrm{SO}(3)$:** If $A^{(a)}$ is **3 Abelian $\mathrm{U}(1)$'s**, why is it "one field" rather than 3 decoupled dark $\mathrm{U}(1)$'s (and is it only consistent on *flat* $G_6$ where $TM^3$ is flat)? If it is **non-Abelian $\mathrm{SO}(3)$**, simultaneous fluxes $F^{(1)}, F^{(2)}, F^{(3)}$ have $[A^{(a)}, A^{(b)}] \neq 0$, violating the Abelian Bianchi/Yang–Mills equations and triggering a **Nielsen–Olesen tachyonic instability**!
  2. **2-form / dual-potential check:** If instead the flux is carried by a dual 2-form $B^{(a)}_{MN}$ (or higher-form field), its 4D components $B^{(a)}_{\mu\nu}$ (or $B^{(a)}_{bc}$) must be checked for surviving **light 4D axions / moduli**.
  3. **Number count check (`one line, two numbers`):** Classical $V = a u^3 + c_{\text{pt}} u^6 + c_F u^7$ has **THREE** parameters ($a = \Lambda_7$, $c_{\text{pt}} = \tau$, $c_F \propto n^2/g_F^2$), only reduced to **two** after tuning $V(u_*) = 0$ (which still uses $\Lambda_7$ — in `M206`'s rule, *"the constant that is fitted is counted as a number"*, so we expect to check whether `sm3` undercounted fitted $\Lambda_7$ or fixed $a = 0$!).

### 2. Attack 2: Does Any of the Lengths Still Fall, and How High Is the Rim of the Valley?
- **Expected Verdict: YES — the valley is strictly METASTABLE (never a global minimum), and the true lowest escape rim is NOT the 1D uniform collapse $L_1 = L_2 = L_3 \to 0$, but the ANISOTROPIC collapse ($L_1 \to 0$ with $L_2, L_3$ finite, OR $L_1 = L_2 \to 0$ with $L_3$ large)!**
- Specifically:
  - Along uniform collapse ($u \to \infty$), $-|c_{\text{Cas}}| u^{10} \to -\infty$ overtakes $+c_F u^7$ at $u_{\text{rim}} \sim (7 K / 10)^{1/3}$ ($K = c_F / |c_{\text{Cas}}|$).
  - Along **anisotropic collapse** ($L_1 \ll L_2, L_3$), 1-loop Casimir scales as $-c_1 / (L_1^8 L_2 L_3)$ whereas flux scales only as $+2 c_F / (L_1^3 L_2^3 L_3)$ — Casimir wins by **5 full powers of $1/L_1$**!
  - Because `B2080` has a negative shape Hessian at $L_1 = L_2 = L_3$, near the critical ratio $K_{\text{crit}} \approx 50\text{–}60$, the true 3D saddle-point rim lies along the **anisotropic** direction (`1 short, 2 long` or `2 short, 1 long`), with barrier height vanishing as $(K - K_{\text{crit}})^3$ near threshold — much lower than the 1D isotropic barrier!
  - Also: along **decompactification** ($L \to \infty$, $u \to 0$), $V(u) \to 0^+$ from above, so $L \to \infty$ is degenerate with the Minkowski minimum (and if 1 length decompactifies while 2 shrink, $V \to -\infty$).
  - Finally, we expect to check whether `held.py` properly included the **exact** 3-length anisotropic Casimir energy $V_{\text{Cas}}(L_1, L_2, L_3)$ (including the Hantzsche–Wendt half-turn twist images and **exact** $S \otimes S' \otimes TM^3$ holonomy, rather than just an isotropic approximation or plain un-holonomized spinors!).

### 3. Attack 3: Does Matter Feel It If It Carries a Direction Too, and What Is Left of the Three Families Then?
- **Expected Verdict: YES — if matter's `direction` ($TM^3$) and the flux field's `direction` ($TM^3$) are the SAME geometric direction (a gauged $\mathrm{SO}(3)$ / $\mathrm{SU}(2)$ connection on $TM^3$, OR matter charged under the $\mathrm{U}(1)^3$ flux), then matter MUST feel the flux — and turning on $F^{(a)} \neq 0$ BREAKS the 3-family zero-mode spectrum!**
  - Specifically, on flat $G_6$, the 3 untwisted/twisted families sit in $\mathbb{R}_{\chi_1} \oplus \mathbb{R}_{\chi_2} \oplus \mathbb{R}_{\chi_3}$.
  - If $F^{(a)}$ couples to matter via an $\mathrm{SO}(3)$ covariant derivative $D_i \Psi^b = \partial_i \Psi^b + g_F \varepsilon^{bac} A^{(a)}_i \Psi^c$ (or via $\mathrm{U}(1)$ charges where $g_b, g_c$ flip $F^{(a)} \mapsto -F^{(a)}$), then:
    1. On a flat 2-torus with nonzero magnetic flux $n \neq 0$, the covariant Kähler–Dirac operator $d_A + d_A^*$ gaps $\Omega^0$ and $\Omega^2$ completely ($E \ge |B| > 0$) and leaves **$n$ Landau zero modes** in $\Omega^{1,0}$ (giving **$n$ Left + $n$ Right** modes on $T^2 \times S^1$ before folding $T$, scaling linearly with flux quantum $n$ — **NOT fixed at 3**!).
    2. Because $g_2, g_3$ flip $F^{(1)} \mapsto -F^{(1)}$ (just like $\alpha, \beta$ on `L F` in `M207`!), coupling matter to a single flux forces opposite-charge pairing ($+q \leftrightarrow -q$), which under $T$ either destroys net chirality (`net = 0`) or multiplies the family count by $2n$ (and with all three non-Abelian fluxes $F^{(1)}, F^{(2)}, F^{(3)}$ turned on simultaneously, $[A^{(a)}, A^{(b)}] \neq 0$ gaps/distorts the spectrum!).
    3. Conversely, if `sm3` declares that matter does **NOT** feel $A^{(a)}$ at all, then the flux field is NOT carrying the same geometric direction — it is an extra decoupled dark sector put in purely to hold the box!
- **Plus the `B2118` mixing reminder:** Even if matter does NOT feel $A^{(a)}$ and keeps 3 families on flat three ticks, flat three ticks STILL has **zero** family mixing along the history (`B2118` — three plain copies!).

0 of 19.
