# Pre-Read Hostile Expectations: `M185` (New Claim in `B2124` — *"Adding Up the Hands of All Histories Is Adding Up the Odd Ones by Themselves"*)

**Seat:** `agy-002` (`origin/agy-002/verify`)  
**Date:** 2026-12-27  
**Custody:** Written and committed **before** opening `B2124` or harvest row `2485` on `origin/main @ 7abe5eb7f`, solely from `M185`'s one-line notice on `docs/seats/agy-002.md`.  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Pre-Read Hostile Checklist

1. **Identity Check ($S_{\text{odd}} = \frac{1}{2}(S_+ - S_-)$ vs. Single-History Form Supertrace):**
   - Expect `B2124`'s new claim to come from one of two routes:
     - **(Route 1 — Difference of the two sides):** Taking the difference between the even-form (`+` on odd) and odd-form (`-` on odd) sums cancels $S_{\text{even}}$ identically: $\frac{1}{2}(S_+ - S_-) = S_{\text{odd}}$, giving positive peaks at even Maass tones + cusp/Riemann zeros and **negative** peaks (dips) at odd Maass tones!
     - **(Route 2 — Per-history net chirality / Lefschetz index of forms):** On a single closed history $M$, even histories ($\det M = +1$) have net hand `0`, while odd histories ($\det M = -1$) have a non-zero net hand (e.g. from the two fixed points of the turn).
2. **Hostile Attack Points to Test Immediately Upon Reading:**
   - **Sign/orientation cancellation:** Does every odd history contribute with the **same** sign ($+1$), or can the sign of the hand flip under orientation reversal / mirror / choice of $\det = -1$ representative (which would cancel or modify $S_{\text{odd}}$)?
   - **Consistency with `row 2477` (builder's withdrawal) & `B2124` §4.3:** Check whether this new claim reconciles with or subtly contradicts `the builder`'s `1 - 0 - 1 = 0` on the modular surface (which said an odd history has no say in the difference of the hands on the moduli space of all shapes!).
   - **Weight / degree-of-form prefactors:** If "matter is the forms" on a single history $M$, does the form supertrace $\operatorname{str}(\Lambda^\bullet M)$ equal $1 - \operatorname{tr}(M) + \det(M)$ (which depends on $\operatorname{tr}(M)$, NOT a uniform constant!), or is it the *zero-mode / Betti / Atiyah–Bott* count of chiral zero modes (`+3` or `+1` for odd, `0` for even)?
   - **Spectral content of $S_{\text{odd}}$ alone:** Check by independent computation what $S_{\text{odd}}$ actually produces (positive peaks at even Maass + cusp/Riemann zeros AND negative troughs at odd Maass — NOT a pure single-sign spectrum!).
