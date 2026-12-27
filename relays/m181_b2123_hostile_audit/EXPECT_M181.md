# Pre-Read Hostile Audit Expectations: `M181` (`B2123`, `P-973`)

**Seat:** `agy-002` (`origin/agy-002/verify`)  
**Date:** 2026-12-27  
**Custody:** Written and committed **before** opening `B2123`, `B1813`, or any associated script on `origin/main @ 67804a79c`, solely from the statement of `M181` on `docs/seats/agy-002.md`.  
**Policy:** Strictly **`0 of 19`** (zero measured SM numbers; `verification/sealed/` untouched), **`ZERO_NON_RELAY_DIFFS`**.

---

## Pre-Read Expectations & Attack Checklist

1. **Theorem 1 (Validity, Three Cases, Endpoints `[0, 1]`, Minimum Taken by the Other Letter at the Next Place, "No Unit Gives a Power"):**
   - **Scale-invariance ("no unit") vs. power law:** Expect to test two potential gaps:
     1. *Regularity gap:* Algebraic scale invariance alone admits pathological non-measurable (Hamel-basis) solutions unless continuity, measurability, or monotonicity is explicitly required.
     2. *Two-variable vs. one-variable gap:* A scale-invariant weight on **two** record lengths $(a, b)$ has general form $b^\alpha \phi(a/b)$ for an *arbitrary* function $\phi$, NOT automatically a pure power, unless the weight depends on a single scalar quantity or separates cleanly. Check exactly how `B2123` derives a power law and whether an extra structural assumption is silently used.
   - **Three cases & endpoints of `[0, 1]`:** Expect three regimes governed by the sign of the exponent / parameter (e.g., $< 0$, $= 0$, $> 0$, or $< 1$, $= 1$, $> 1$). Check whether the boundary values at $0$ and $1$ are only approached as limits (not attained on $(0, 1)$), whether the degenerate case ($\alpha = 0$, equal chances $1/2$) is handled cleanly without strict-inequality errors, and whether "the least value is taken by the *other* of the two at the next place" holds for all three cases or fails at equality / boundary / one sign of the exponent.

2. **Premise Decomposition ("chance is the ratio of a weight that changes little where the records do"):**
   - Expect this single phrase to bundle at least **two** independent assumptions (and possibly a third):
     - **(A) Weight-ratio / Luce-choice form:** The transition probability has the factorized ratio form $w(\text{after } L) / [w(\text{after } L) + w(\text{after } R)]$ rather than a general Markov kernel $p_L(x)$ depending on the current state/ratio.
     - **(B) Local regularity / slow variation ("changes little where the records do"):** Continuity, differentiability, or smooth dependence on the record lengths (ruling out jumps, thresholds, log-periodic oscillations, or Hamel pathologies).
     - *(Check on reading whether symmetry $L \leftrightarrow R$ or single-scalar dependence is also folded in.)*
   - Expect that dropping **(A)** admits *any* ratio-dependent transition function $p_L(r) \in [0, 1]$ (e.g. arbitrary smooth monotone functions, rational/logistic/Gauss-type kernels, or history-dependent laws), while dropping **(B)** admits step/threshold rules (deterministic Euclidean/continued-fraction dynamics), log-periodic discrete-scale-invariant weights $t^\alpha \exp(A \sin(\omega \ln t))$, and non-measurable Cauchy solutions.

3. **The Sentence on the Clock (`B1813`'s Line of Rules):**
   - Expect to check **every** rule in `B1813`'s list individually against the claim *"each but the last needs somebody who counts the steps"*.
   - Specifically test whether any earlier rule in `B1813` can be expressed purely in terms of internal state (current record lengths, their ratio, or local transition steps) without an external global step counter $n$, or whether any rule uses $n$ only as a dummy/stationary limit vs. genuine non-autonomous $n$-dependence.

4. **The Three Glosses (*"A size is how much one is told; no length of time is marked; it picks none"*):**
   - Expect at least one of the three plain-English sentences to overclaim beyond what Theorem 1 literally proves:
     - Check whether *"A size is how much one is told"* introduces an unproved information-theoretic / epistemological interpretation (unless Theorem 1 explicitly defines an information/entropy functional).
     - Check whether *"no length of time is marked"* is true for the scale-free rule or contradicted by discrete step-size $1$ / ratio crossover $r = 1$ / finite-step recurrence timescales.
     - Check whether *"it picks none"* overstates "a 1-parameter family of exponents remains unfixed" vs. "no history/letter is favored" (since for $\alpha \neq 0$, the rule *does* bias toward one of the two letters at any $r \neq 1$!).

5. **Section 3 Table (Independent Re-Computation):**
   - Expect to build a completely standalone Python verification script (`audit_m181_b2123.py`) from the mathematical definitions in `B2123` (without running or copying any script from `origin/main`), independently recomputing every cell of `B2123` Section 3 and checking every boundary/edge case and counterexample candidate.
