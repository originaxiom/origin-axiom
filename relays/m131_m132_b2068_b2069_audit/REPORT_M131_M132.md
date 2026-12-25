# M131 & M132 Hostile Referee Report — `B2068` & `B2069` (`origin/main @ 64e727e3e`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Pre-registration:** [`EXPECT_M131_M132.md`](./EXPECT_M131_M132.md) committed prior to fetching/opening `B2068` or `B2069` at `09b7f2501` (`sha256: d2aa6c8c2dff46fe8e9a56fdb160ffe43d7fb19b4c5aa303bcc6dd7de7499677`).
- **Independent verifier:** [`m131_m132_audit.py`](./m131_m132_audit.py) and raw output [`m131_m132_audit_run.txt`](./m131_m132_audit_run.txt) (zero `main`/builder/SM code imported).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); nothing built on `B2069`; `ZERO_NON_RELAY_DIFFS`.

---

## Card `M131` — Hostile Audit of `B2068` (The Flat Closed Odd Histories)

### 1. Is the step from "flat" to "$|H_1| = 16$ on the two-sided cover without the axis" sound for every axis and both closings?
- **YES — THE PROOF IN `B2068` §1 IS 100% SOUND (`m131_m132_audit.py` `[1.1]`–`[1.2]`):**
  - **Along $l$:** For $n = 1$, $[A, B] = 1$ gives a torus/Klein-bottle bundle with hyperbolic monodromy ($\operatorname{tr}(H^2) = t^2 + 2 \ge 3$), which has **Sol geometry**, never flat. For $n \ge 2$, $[A, B]^n = 1$ gives the hyperbolic 2-orbifold $T^2(n)$ ($\chi_{\text{orb}} = -(1 - 1/n) < 0$), whose fundamental group has exponential growth and can never be virtually abelian (flat/Bieberbach).
  - **Along $T^2$ (for any $n \ge 1$):** The orientable double cover $N_{\text{or}}$ has $\pi_1^{\text{orb}}(N_{\text{or}}) = \langle A, B, T^2 \mid T^2 A T^{-2} = H^2(A),\; T^2 B T^{-2} = H^2(B),\; (T^2)^n = 1 \rangle$, whose only torsion is the axis $\langle T^2 \rangle \cong \mathbb{Z}_n$. The homomorphism $T^2 \mapsto 1 \pmod n,\; A, B \mapsto 0$ **always** exists for every $H$ and $n \ge 1$, so its kernel is a smooth closed orientable 3-manifold $\widehat M$ (flat whenever $N_{\text{closed}}$ is flat!) with $\pi_1(\widehat M) = \langle A, B \mid H^{2n}(A) = A,\; H^{2n}(B) = B \rangle$ and $H_1(\widehat M, \mathbb{Z}) = \mathbb{Z}^2 / (H^{2n} - I)\mathbb{Z}^2$, of finite order $|2 - \operatorname{tr}(H^{2n})| = (x^n - x^{-n})^2 > 0$.
  - Among the 6 closed orientable flat 3-manifolds ($T^3, G_2, G_3, G_4, G_5 = M_{\text{HW}}, G_6$), **only** Hantzsche–Wendt ($M_{\text{HW}}$) has finite $H_1$ ($\mathbb{Z}_4 \oplus \mathbb{Z}_4$, order `16`).
  - Verified `(x^n - x^-n)^2 = 16` $\implies x^n = 2 + \sqrt{5} = \varphi^3$ (`diff = 0.00e+00`), allowing only $n = 3$ ($t = 1$, tick) and $n = 1$ ($t = 4$: `L P L P L P` and `L L L L P`), and verified `L L L L P`'s cover simplifies to $\langle A, B \mid A^4 = 1, B^4 = 1 \rangle = \mathbb{Z}_4 * \mathbb{Z}_4$ (free product, non-amenable, not flat).

### 2. Is a history left out, closed in some third way?
- Within Dehn fillings of the Klein-bottle cusp alone, `B2064` §1 proved $l$ and $T^2$ are the only two slopes (so no third Dehn-filling slope exists).
- **Outside pure cusp Dehn fillings:** The SM seat's own `M130` half-turn orbifold quotients (`Ia-3` [206] and `Ibca` [73], dividing by $h = -I$) are also flat closed orbifolds, and periodic/reducible runs are excluded by `GM3`.

### 3. Section 3 — Does a special point really need no source, and does `main` say clearly enough that flat is put in?
- **Flat is put in:** Said very clearly in "What is put in" (*"That the space has to be flat, or empty, is NOT shown"*), §3, and "Not claimed".
- **Does a special point really need no source? — SHARP CLASSICAL VS QUANTUM CATCH:**
  - **Classically (7D Einstein equations):** A cone axis of order $n \ge 2$ (codimension **2**, as on the tick `P a -3`) carries a distributional curvature $R \propto (1 - 1/n)\,\delta^{(2)}(x)$, which **definitely requires a localized 4-brane stress-energy source**. By contrast, an isolated inversion point $\mathbb{R}^3 / \pm 1$ ($n = 1$, codimension **3**, as on three ticks `Pbca`) is locally Ricci-flat away from the point AND has **zero distributional Ricci curvature** ($\int_{B_\epsilon} R\sqrt{g}\,d^3x \sim \epsilon \to 0$ upon smoothing).
  - **Quantum-mechanically (THE CATCH, from `B2066` itself!):** Even at $n = 1$, an isolated $\mathbb{R}^3 / \pm 1$ point is a geodesically incomplete orbifold singularity that generates a **non-zero localized 1-loop 4D UV divergence** (`B2066` §3's `-1` inversion term $\sim \Lambda_{\text{UV}}^4\,\delta^{(3)}(x)$ — a quantum-induced 3-brane tension / cosmological constant at the special point) and requires a UV boundary condition/resolution. So "needs no source" holds **only classically**, not once 1-loop fields are turned on!

---

## Card `M132` — Hostile Audit of `B2069` (`P-905`, *nothing built on it*)

### 1. Is the case right, by hand?
- **YES — VERIFIED EXACTLY (`m131_m132_audit.py` `[2.1]`–`[2.2]`):**
  - Under $E_8 \supset E_6 \times SU(3) \supset E_6 \times SU(2)_{\text{prin}}$: $\mathbf{248} \to (\mathbf{78}, 0) \oplus (\mathbf{27}, 1) \oplus (\overline{\mathbf{27}}, 1) \oplus (\mathbf{1}, 1 \oplus 2)$.
  - On a third turn ($b = 1/6$), verified `hand_spin1(y) == -sgn sin(2 pi * 3 y)` to `0.00e+00` across 199 test points.
  - Under $E_6 \supset \mathrm{Spin}(10) \times U(1)$, $\mathbf{27} = \mathbf{16}_{+1} \oplus \mathbf{10}_{-2} \oplus \mathbf{1}_{+4}$ and $\mathbf{78} = \mathbf{45}_0 \oplus \mathbf{1}_0 \oplus \mathbf{16}_{-3} \oplus \overline{\mathbf{16}}_{+3}$: our independent scan confirms the exact passing window `1/3 < 3x < 3/8` (and mirror images, e.g. `5/8 < 3x < 2/3`), where one whole $\mathbf{27}$ stands with one hand, the $\mathbf{78}$ is silent, and all 4D anomalies cancel (`16 - 20 + 4 = 0`, `16 - 80 + 64 = 0`, `2 - 2 = 0`).

### 2. Does it really not close, for any axis, or is there a closing for both the forces' fermion and the `27`?
- **IT REALLY DOES NOT CLOSE FOR ANY AXIS $n \ge 1$ — IN FACT, IT FAILS TWICE OVER (`m131_m132_audit.py` `[2.3]`):**
  1. **Forces' fermion ($\mathbf{45}_0, \mathbf{1}_0$):** Because the adjoint is **real** ($\mathcal{C}_7$-self-conjugate on $\mathbf{45}_0, \mathbf{1}_0$), its overall phase $\theta_0$ must be real ($\theta_0 \in \{0, 1/2\}$; $\theta_0 = 1/4$ is forbidden by reality of the adjoint!). Theorem 1 then asks $n(2\theta_0 \pm 2/6) = \pm n/3 \equiv 1/2 \pmod 1 \iff 2n = 3 \times (\text{odd})$, **impossible for every integer $n \ge 1$** (even vs odd!). Along $l$, $(-1)(-1) = +1$ never closes either.
  2. **BONUS — Even the `27` ALONE never closes for any $n \ge 1$:** On $(\mathbf{27}, \text{spin } 1) \otimes (\text{spin } 1/2)$, the angles are $x + \{\pm 1/2, \pm 1/6\}$; matching the difference $2/3$ forces $3 \mid n$, and then closing `16` at $x$ requires $2nx \equiv 1/2 \pmod 1$, which gives `10` (at $-2x$) $-4nx \equiv 0 \pmod 1 \neq 1/2$!

### 3. Is "nothing else passes" said with the right limits?
- **Mostly yes**, with two minor extra limits to keep alongside the two the builder already named (*$T$ in the connected centralizer* and *numerical Lie-algebra construction rounded to 24ths within `1e-5`*):
  1. It covers **simple** Lie groups only (excluding semisimple / product groups);
  2. It embeds the undisturbed state via a single **$SU(2)$** subgroup (excluding $U(2)$ twists or non-unitary embeddings).

### 4. Does the page keep apart what is proved, what is the builder's computation, and what is `main`'s view?
- **YES — CLEANLY SEPARATED:** The verdict line distinguishes what is proved by hand (Section 1's case and Section 3's non-closing) from the builder's blind exhaustive computation (Section 2, explicitly noting `main` only sampled it and naming the builder's two limits), and Section 4 clearly isolates **`Main's view:`** as a separate editorial judgement.
