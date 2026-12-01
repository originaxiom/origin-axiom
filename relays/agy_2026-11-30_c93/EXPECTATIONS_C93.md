# Pre-Declared Expectations for Card AGY-C93 (Pure-Listening Stage 3 Forward-Remediation: Twisted Epstein Sums & Critical-Point Census on X_tau, 0 of 19)

Committed prior to authoring or running any `AGY-C93` script in the branch (`identifications: none`, `imports: none`, zero Standard
Model nouns, strictly `0 of 19`, enforcing `Guardrail 1` with zero fitted weights or post-inspection target moduli; forward-remediating
unpushed `AGY-C91` `1e63e016e..d56eea15f`). Targets `P-630` and `P-882` purely in real-analytic modular and Epstein spectral theory on
`X_tau = SL(2, Z) \ H`.

## Mathematical Objects & Hypotheses Tested

1. **E1 (Exact Prime-Level `P^1(F_p)` Sublattice/Hecke Decomposition, Cusp Laurent `[y^s]` Laws, & `P^1(F_5)` Shear vs Systole Orbits):**
   - For each prime `p in {2, 3, 5}`, `s in {2, 3}`, and projective line `ell in P^1(F_p) = {ell_inf, ell_0, ..., ell_{p-1}}` (`where
     ell_inf = {n == 0 mod p} and ell_j = {m + j n == 0 mod p}`) with zero-mean character sum `chi_ell(m, n) = p * 1_{L_ell}(m, n) - 1`:
     * `Z_{chi_{ell_inf}}(tau, s) = p^(1 - s) Z_1(p tau, s) - Z_1(tau, s)` and `Z_{chi_{ell_j}}(tau, s) = p^(1 - s) Z_1((tau - j)/p, s)
       - Z_1(tau, s)`, verified non-tautologically to `< 10^(-75)` against direct 2D congruence-coset 1D-Poisson summation (`using zero
       sublattice transformation g_ell(tau)`).
     * Exact cusp Laurent `[y^s] Z_{chi_ell}(tau, s) / zeta(2s)` ratios equal `+(p - 1)` on `ell_inf`, `-(1 - p^(1 - 2s))` on each of the
       `p` horizontal lines (`-7/8` and `-31/32` at `p = 2`; `-26/27` and `-242/243` at `p = 3`; `-124/125` and `-3124/3125` at `p = 5`),
       summing over all `p + 1` lines to `-(1 - p^(2 - 2s))` (`-3/4, -15/16` at `p = 2`; `-8/9, -80/81` at `p = 3`; `-24/25, -624/625` at
       `p = 5`).
     * On `P^1(F_5)`, cusp shear `L = [[1, 1], [0, 1]]` splits the `6` lines into orbits `[1, 5]` fixing `ell_inf`, whereas the hyperbolic
       systole `L R = [[1, 1], [1, 2]]` splits them into `[1, 5]` fixing the unique antipodal systole line `ell_2 = {m + 2 n == 0 mod 5}`.

2. **E2 (Exact Dyadic Antiperiodic / Half-Shift Factor `-31/32` & `-31/1024` vs Two-Term `E(tau, 3) - E(tau, 2)`):**
   - Proves symbolically over `Q` that at `s = 3`, `-(1 - 2^(1 - 2s)) = -31/32` (`and half-period scaled -(1 - 2^(1 - 2s)) / 2^(2s - 1) =
     -31/1024`), while certified `10^9` interval enclosures of `(E_{ell_0}(tau, 3) - E(tau, 3)) / (E(tau, 3) - E(tau, 2))` across `6`
     exact points in `F` are pairwise disjoint by `> 10^(-2)`, proving the spin-twisted Epstein sum is not a constant linear combination
     of `E(tau, 3)` and `E(tau, 2)`.

3. **E3 (`Guardrail 1` Unbiased Zero-Parameter Wirtinger-Maass Critical-Point, Mirror-Arc, & Hessian Census Across `F`):**
   - Evaluates exact analytic Wirtinger `1st` and `2nd` derivatives (`zero numerical finite differences`) for all `8` untuned `SL(2, Z)`-
     invariant potentials `Z_1(tau, s)` and inter-line Casimir variances `V_p(tau, s) = sum_{ell in P^1(F_p)} (Z_{chi_ell}(tau, s) -
     mean)^2` (`p in {2, 3, 5}, s in {2, 3}`):
     * At `tau = rho = 1/2 + i sqrt(3)/2`, `V_2(rho, s) == 0` (`< 10^(-140)`) identically because `S T` acts as a transitive `3`-cycle on
       `P^1(F_2)`, whereas `V_3(rho, s) > 0` and `V_5(rho, s) > 0`.
     * Across all `8` untuned modular potentials, `tau = i` is a strict saddle (`Hessian signature [+1, -1]`), `tau = rho` is a strict
       isotropic local minimum (`d_tau^2 F == 0` and Hessian signature `[+1, +1]`, provably global on `V_2 >= 0` where `V_2(rho, s) == 0`
       and on `Z_1`, and strictly below `F(i)` and all `72` sampled off-elliptic points on `V_3, V_5`), with `0` off-elliptic stationary
       points (`min |d_tau F| > 10^(-3)`) across `36` deterministic interior points in `F^o` and `36` points along all three mirror-symmetry
       boundary arcs of `dF` (`12` on `|tau| = 1`, `12` on `x = 0`, `12` on `x = 1/2`).

4. **E4 (`SL(2, Z)` Modular Covariance & Exit-`1` Negative Controls):**
   - Verifies `Z_{gamma^* chi_ell}(gamma tau, s) == Z_{chi_ell}(tau, s)` to `< 10^(-75)` across `104` `(gamma, p, ell, s)` identities for
     `gamma in {T, S, L R, R^(-1) L}`; standalone `c93_control.py` verifies untwisted `chi == 1` collapses `V_3(rho, 3)` to `0` and
     demonstrates why hand-planted `|tau - tau_*|^2` (`Guardrail 1`) is inadmissible, exiting `1`.
