# Pre-Registered Expectations — Card M168 (Hostile Audit of `B2136`: History in Time)

*Committed and pushed BEFORE writing or running any verification script for `M168`. Data-free (`0 of 19`). Never modified after push.*

---

## 1. The Three Questions of `Card M168` (Hostile Audit of `B2136`)

1. **Next-letter rule:** Is the next-letter rule of `B2136` §2 really the **same** as that of `B2123` (including multi-step Markov cylinder probabilities), or only alike at one step?
2. **The "even spread":** What exactly has been put in with the invariant measure $\mu = \frac{du\,dw}{(u+w)^2}$ — is it a normalizable probability distribution, does gravity select it, and what happens under the forward vs. backward arrow of time?
3. **Fairness of Section 3:** Did `main` lean too far the other way when reversing its four "sober sentences" in `B2136` §3 — specifically on (a) closing / orientation parity, (b) number of bounces above the Planck scale, (c) whether 4D force fields restore BKL turns against a minimally coupled scalar, and (d) radiation/dust/flat-with-fluxes?

---

## 2. Pre-Registered Tests & Verdict Marks

### T1. Exact Multi-Step Comparison: `B2136` vs. `B2123`
- **Test:** Compute analytically and numerically (via high-precision quadrature) the exact `1`-step, `2`-step, `3`-step, and `4`-step forward letter cylinder probabilities $P(L_1 \dots L_m \mid w_0)$ induced by the Farey natural-extension conditional density $p(u \mid w) = \frac{w}{(u+w)^2}\,du$ on $u \in (0,\infty)$, and compare against `B2123`'s Markov chain $P((p,q) \to (p+q,q)) = p/(p+q)$.
- **Control (non-Farey measures):** Compute the same conditional probabilities for alternative smooth initial distributions (e.g. Gauss-type density $\frac{1}{\ln 2(1+u)^2}$ and power-law $s \neq 1$ densities $\propto \frac{w^\alpha}{(u+w)^{\alpha+1}}$ with $\alpha \neq 1$).
- **Mark:**
  - If all `1..4`-step cylinders match `B2123` to `< 1e-12` for $\alpha = 1$ AND deviate at $O(1)$ for $\alpha \neq 1$, then **`B2136` §2 IS exact multi-step `B2123` ONLY when the exact `s = 1` Farey measure is put in by hand** (confirming `B2136` did not remove `B2123`'s choice of $s = 1$, only renamed it).

### T2. What Is Smuggled In With the "Even Spread" & Time Arrow
- **Test 2a (Infinite measure & intermittency):** Verify $\iint_{(0,\infty)^2} \frac{du\,dw}{(u+w)^2} = \infty$ directly by partial integrals over $[1/R, R]^2$ (diverging as $2 \ln R$ or $\ln R$), and verify that `gravity_writes.py`'s `9,000`-letter count piles $> 60\%$ of steps into the extreme bins $[0, 0.1] \cup [0.9, 1.0]$ (infinite-measure Darling–Kac intermittency) and does NOT integrate Einstein's ODE.
- **Test 2b (Arrow of time in Bianchi IX ODE):** Integrate the exact vacuum Bianchi IX Einstein ODE both **backward** toward the singularity ($V \to 0$, subtraction $u \to u - 1$ or $1/(u-1)$) and **forward** in cosmic time ($V$ growing, where addition $r \to r + s$ would occur), checking whether forward evolution stays in the BKL regime or exits into expansion/recollapse.
- **Mark:** If $\mu$ diverges, depends on choosing $s = 1$, and forward-time Bianchi IX exits the BKL regime after `0–1` bounce, then `B2136`'s claim that gravity writes forward `B2123` histories "by itself" overstates what Einstein's equations supply.

### T3. Hostile Audit of `B2136` Section 3 (Did `main` Lean Too Far?)
- **Test 3a (4D force fields + minimally coupled scalar):** Integrate the exact Bianchi IX + 3 orthogonal magnetic fluxes (`flux = 1.0`) + minimally coupled massless scalar (`scal = 0.05`) ODE. **Prediction:** Because a minimally coupled scalar allows all three Kasner exponents $p_1, p_2, p_3 > 0$, BOTH curvature walls ($e^{4x_i}$) AND 4D gauge-field walls ($e^{2x_i}$) vanish exponentially, so **4D force fields DO NOT bring the turns back** (contradicting the implication of §3's Damour–Henneaux remark, which applies to 10D/11D dilaton-coupled $p$-forms, not 4D SM gauge fields).
- **Test 3b (Number of classical bounces above the Planck scale):** Track $\ln V = x_1 + x_2 + x_3$ across BKL bounces in the exact vacuum Bianchi IX ODE and measure the growth of $\ln V$ (and proper time $\ln t$) per bounce/era to quantify how many bounces fit in the `~60` decades between $t_{\text{now}}$ and $t_{\text{Pl}}$ vs. the `9,000` letters needed in `gravity_writes.py`.
- **Test 3c (Closing & orientation parity mismatch):** Verify directly across closed odd histories (`[1]`, `[2]`, `[3]`, `[1,1,1]`, `[2,1,1]`, `[1,1,2]`, `[2,2,1,1,1]`, `[1,2]`) that:
  1. volume $V$ shrinks monotonically (zero phase-space closure),
  2. periodic orbits are Lyapunov-unstable (compute perturbation growth across 10 bounces), and
  3. BKL turn parity equals `#adds mod 2` (`sum(k_i) mod 2`), NOT `#exchanges mod 2` (`len(k_i) mod 2`), disagreeing with `THE_ARGUMENT.md`'s parity on half of our odd histories.
- **Test 3d (Fairness check — what stands in §3):** Independently verify radiation (`V^{-4/3}`), dust (`V^{-1}`), and flat Bianchi I + 3 magnetic fluxes (without scalar) to confirm which parts of §3 genuinely hold.

---

## 3. Guardrails
- `0 of 19`, zero booleans/NaNs/Infs in JSON outputs (Guardrail 2), exact numerical residuals `< 1e-10`, validated `plate-data/1` JSON (`seat_data_problems == []`).
