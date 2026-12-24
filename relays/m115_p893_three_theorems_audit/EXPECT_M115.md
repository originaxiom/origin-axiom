# EXPECT_M115 — Pre-Registered Hostile Referee Expectations for `B2053`, `B2054`, and `B2055`

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M115` (`origin/main` @ `9515144a6`, P-893)  
**Targets:** `B2053`, `B2054`, and `B2055` on `origin/main` (`9515144a6`).  
**Blindness Declaration:** This file is written and committed **before** opening `B2053`, `B2054`, or `B2055`. We will NOT touch or work on `P-894`.

---

## 1. Pre-Registered Attack Plan on `B2053`
- **Builder's Step 1 (spin lift kept by every mapping class, including orientation-reversing ones):**
  - On $T^2 \setminus \{0\}$, the unique odd spin structure (Arf invariant 1) is fixed by all of $\mathrm{GL}(2, \mathbb{Z})$ including orientation-reversing swaps.
  - **Attack:** Check whether fixing the $\mathbb{Z}_2$ spin structure on the fibre actually gives a well-defined **$\mathrm{Pin}^\pm$ / spinor lift** on the non-orientable mapping torus for every odd-swap monodromy (checking signs, $m^2 = +1$ vs $-1$, and whether the lift is unique or carries a $\pm 1$ choice).
- **Passage from `trace m = -S/2` to `"a net hand"`:**
  - **Attack:** Check whether `B2053` honestly accounts for all premises required to read $\operatorname{tr}(m) = -S/2$ as a 4D chiral "net hand" (7D product space, $\mathrm{Pin}^+$ projection, non-trivial gauge charge separating $E$ from $\bar E$ vs self-conjugate neutral bundles, and wall exclusion `n_zero = 0`), and whether `T-MIRRORS-INDEX` actually applies on every odd-swap closed run (generalizing from the figure-eight to arbitrary closed runs).

## 2. Pre-Registered Attack Plan on `B2054` (Section 3: $W^* W$ Eigenvalues `0` and `3`)
- **Claim:** $W^* W$ has only eigenvalues `0` and `3`, on every orbit of readings, on every leaf, modulo every $N$.
- **Attack:**
  - Independently construct $W$ from scratch on orbits across all small and composite moduli ($N = 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, \dots$) and all leaves (including degenerate / small / fixed-point / singular orbits where moves might collide!).
  - Either find an explicit counterexample orbit where $\operatorname{spec}(W^* W) \not\subset \{0, 3\}$, OR prove algebraically why $W^* W$ has only eigenvalues `{0, 3}` (i.e., $W^* W / 3$ is an orthogonal projection / $W$ is $\sqrt{3}$ times a partial isometry, or exact fiber-orthogonality) and check whether any edge-case hypothesis (e.g. orbit size, $3 \nmid N$, non-degeneracy) was silently omitted.

## 3. Pre-Registered Attack Plan on `B2055` (The One That Matters Most — Heat Trace & Area)
- **Claim:** The count over all runs is an area, via small-time heat-trace expansion with mirrors, two corners, and a cusp closed by a twist $e$.
- **Attack on the four critical analytic points:**
  1. **Self-adjointness & discrete spectrum of $D$:** Check whether $D$ (with mirror boundary conditions, two corners, and twisted cusp) is essentially self-adjoint or requires a specific self-adjoint extension at the corners (conical/wedge deficiency indices!), and whether the twist $e$ strictly eliminates the continuous spectrum in the cusp.
  2. **Cusp contribution at order $t^{-1/2}$:** Compute the exact cusp heat-trace expansion at order $t^{-1/2}$ as a function of the twist $e$ (analytically via Poisson summation / Selberg / Hurwitz-Bernoulli AND numerically on a truncated cusp cylinder!). Check whether it truly vanishes for the chosen $e$, and whether choosing that $e$ is **free of a price** or is an unpriced input/choice.
  3. **Corners argued by their area alone:** Check WHICH order in $t$ (`t^{-1}`, `t^{-1/2}`, `t^0`) `B2055` uses!
     - At leading order $t^{-1}$ (Weyl law), corners have measure zero and domain monotonicity (Dirichlet–Neumann bracketing) suffices to argue by area alone.
     - At subleading orders $t^{-1/2}$ or $t^0$, **corners contribute non-trivially** (e.g., $\frac{\pi^2 - \theta^2}{24\pi\theta}$ at $t^0$ for scalar Laplacians, and boundary-condition-dependent corner terms for Dirac!), so an area-only argument is **NOT** sufficient if $t^{-1/2}$ or $t^0$ is needed!
  4. **Explicit verdict:** Separate clearly what **stands**, what **falls**, and what is **only assumed**.
