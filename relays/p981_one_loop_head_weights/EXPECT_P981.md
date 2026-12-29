# Pre-Registration & Kill Criterion: `P-981` (`M189`) — One-Loop Head Weighting for the Page's Own Matter and Force

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Trigger:** `M189` (`origin/main` @ `7dcd88982`): *"Taken up: the force has more members than one family by the most at five letters (P-981), with what stands against it: counted three times over, the least is at two letters. If you want to go on there: weigh the heads as one round of a loop weighs them, for the page's own matter, and see whether five stays. Expectations first, and say beforehand what would end it."*  
**Custody:** Committed **before** writing or running `p981_one_loop_check.py` or inspecting `B2080`/`B2113` numerical head ratios. Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## 1. Frozen Zero-Parameter One-Loop Weightings to Test Across $N = 2..12$

We test **all four** canonical, textbook 1-loop weightings of gauge bosons ($\mathfrak{su}(N)$, $\dim = N^2 - 1$) against `docs/THE_ARGUMENT.md`'s own matter ($\Lambda^{\text{even}}(\mathbb{C}^N)$, $\dim = 2^{N-1}$) with zero free parameters:

1. **Weighting W1 — Exact 7D Bulk 1-Loop Casimir / Vacuum-Energy Head Count (the page's actual 7D fields!):**
   - 7D Yang–Mills gauge field: $d_{\text{YM},7} = 7 - 2 = \mathbf{5}$ physical on-shell bosonic polarizations per adjoint generator of $\mathfrak{su}(N)$.
   - 7D bulk matter of `docs/THE_ARGUMENT.md`: minimal 7D spinor (`8` real on-shell fermionic dof per complex state of $\Lambda^{\text{even}}(\mathbb{C}^N)$, or `4` if symplectic-Majorana half — we will test **both** `4` and `8`!) $\times$ `own spin (2)` $\times$ `direction (3)` (and also without `direction`, $\times 1$).
   - Exact 1-loop Casimir factor on a circle / mapping torus in $D = 7$ (periodic vs. antiperiodic factor $1 - 2^{-(D-1)} = 63/64$, and also the exact reflection-parity twisted vs. untwisted Casimir difference on $R_{p, q}$!).
   - Evaluate $F_{\text{Cas,7D}}(N) = c_{\text{7D}}\cdot 2^{N-1} - (N^2 - 1)$ (where $c_{\text{7D}} = w_{\text{mat}} / w_{\text{gauge}}$) across $N = 2..12$.
2. **Weighting W2 — Exact 4D Low-Energy 1-Loop Casimir / Thermal Vacuum-Energy Head Count:**
   - 4D massless gauge boson: $2$ physical polarizations per adjoint generator.
   - 4D massless chiral Weyl fermion: $2$ physical helicity states per $\Lambda^{\text{even}}(\mathbb{C}^N)$ state $\times n_g$ families ($n_g = 1, 2, 3, 4$).
   - Test both periodic Casimir ratio ($c = n_g$) and antiperiodic / thermal Stefan–Boltzmann factor ($7/8 \implies c = \frac{7}{8} n_g$), plus exact 4D massive/KK Coleman–Weinberg spin weight $(2s+1)(-1)^{2s}$.
3. **Weighting W3 — Exact 4D 1-Loop Gauge-Propagator Loop (1-Loop Beta Function $b_0(N, n_g)$):**
   - In the 1-loop vacuum polarization of the gauge force itself, gauge bosons weigh by $\frac{11}{3} C_2(\mathrm{adj}) = \frac{11}{3} N$ (with `-` sign for asymptotic freedom) while each Weyl family of $\Lambda^{\text{even}}(\mathbb{C}^N)$ weighs by $\frac{2}{3} T(\Lambda^{\text{even}}(\mathbb{C}^N)) = \frac{2}{3} \cdot 2^{N-4}$ ($N \ge 3$; $0$ for $N = 2$).
   - Evaluate $-b_0(N, n_g) = \frac{2}{3} n_g \cdot 2^{N-4} - \frac{11}{3} N$ across $N = 2..12$ and $n_g \in \{1, 2, 3, 4\}$, plus the exact $\mathrm{SU}(N)$ vs. split $S(U(p)\times U(q))$ subgroup beta functions!
4. **Weighting W4 — Exact 7D Bulk 1-Loop Gauge Beta / Heat-Kernel $a_2(F^2)$ Coefficient:**
   - In $D = 7$ (general $D$-dimensional 1-loop gauge $F^2$ heat-kernel coefficient $c_1(D) C_2(\mathrm{adj}) - c_f(D) T(R)$, where a $D$-dimensional gauge vector contributes $\frac{26 - D}{12}$ [check: $D=4 \to 22/12 = 11/6$, $D=7 \to 19/12$] and a Dirac/spinor bundle of spinor rank $r_s$ contributes $\frac{r_s}{6}$ — we will derive the exact textbook heat-kernel $a_2(F^2)$ formula from scratch and check $D=4$ benchmark $11/3$ vs $2/3$ first!).

---

## 2. Pre-Registered Expectations & Explicit Kill Criterion ("What Would End It")

- **Expectation E1 (7D Bulk Casimir W1 — `N = 5` DIES):** Because the page's own 7D matter carries `own spin (2)` and `direction (3)` on top of a 7D spinor (`4` or `8` on-shell dof) against only `5` polarizations of the 7D gauge field, $c_{\text{7D}} \ge 24/5 = 4.8$ (or $48/5 = 9.6$, or $16/5 = 3.2$ even without direction!). Since $c \cdot 2^{N-1} - (N^2 - 1)$ loses its $N = 5$ minimum as soon as $c > \mathbf{11/8 = 1.375}$ (Wait: check $N=4 \to 5$: $\Delta(2^{N-1}) = 8$, $\Delta(N^2-1) = 9 \implies$ $N=5$ beats $N=4$ iff $8c < 9 \iff c < \mathbf{9/8 = 1.125}$! And $N=5$ beats $N=6$ iff $16c > 11 \iff c > \mathbf{11/16 = 0.6875}$!!), **$N = 5$ survives ONLY in the narrow window $c \in (11/16,\, 9/8) = (0.6875,\, 1.125)$!** Therefore, for **W1 (7D bulk Casimir)** and **W2 (4D 3-family Casimir, $c = 3$ or $21/8 = 2.625$)**, we expect **`N = 5` DOES NOT STAY** — the minimum collapses to **$N = 2$**!
- **Expectation E2 (4D 1-Loop Gauge Beta Function W3 — `N = 5` STAYS UNIQUELY FOR $n_g = 3$!):** Because the Dynkin index $T(\Lambda^{\text{even}}) = 2^{N-4}$ grows linearly slower in $N$ relative to $C_2(\mathrm{adj}) = N$ (factor $1/8$ smaller per $N$ than raw dimension ratio $2^{N-1}/(N^2-1)$!) while the 4D gauge-loop factor $\frac{11}{3}$ is $5.5\times$ larger than the Weyl-fermion factor $\frac{2}{3}$, for **$n_g = 3$ families** we expect $-b_0(N, 3) = 2^{N-3} - \frac{11}{3} N$ to have its **UNIQUE GLOBAL MINIMUM at $N = 5$** (`-43/3 = -14.333`, vs `N = 4: -12.667` and `N = 6: -14.000`) and flip sign (lose asymptotic freedom) at **$N \ge 8$**! (Whereas for $n_g = 1$ it minimizes at $N = 7$, and for $n_g = 2$ at $N = 6$!)
- **Expectation E3 (7D Bulk Heat-Kernel $a_2(F^2)$ W4):** Because the 7D matter field's `own spin (2) x direction (3)` multiplies the fermion $F^2$ coefficient by $6\times$ (or $12\times$ with 7D Dirac spinor), we expect the 7D bulk $F^2$ coefficient to also collapse its minimum off $N = 5$ (down to $N = 2$ or $3$).

### Explicit Kill Criterion (Stated Beforehand)
- **What ENDS `P-981` as a 7D/Casimir mechanism for $N = 5$:** If **BOTH** the exact 7D bulk 1-loop Casimir weighting (**W1**) and the exact 4D 3-family 1-loop Casimir weighting (**W2**) have $c_{\text{loop}} > 9/8 = 1.125$ and collapse the global minimum to $N = 2$ (and W4 also fails to stay at $N = 5$), then **1-loop vacuum/Casimir head-weighting FAILS for the page's own matter and `P-981` ENDS cleanly as `FALSIFIED` on Casimir/7D-bulk loops!**
- We will report **both** that clean kill on Casimir/7D-bulk loops **and** the exact status of the 4D 1-loop beta-function peak $b_0(N, 3)$ at $N = 5$ (clearly noting that $b_0(N, 3)$ requires $n_g = 3$ as input and remains positive/consistent for $N = 2..7$, so it is a 4D maximal-asymptotic-freedom extremum rather than a Rule-5 emptiness cutoff!).

0 of 19.
