# EXPECT_A2_L8_L16 — Pre-Registered Expectations for Exact Mirror-Index Counts at Levels 8 and 16

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Context:** Following our `M107` audit of `THE_MIRRORS_INDEX.md` (`c39059017`, confirming $\operatorname{tr}(m|_{\ker D}) = -S/2$ on all mirror-invariant flat unitary bundles with no zero-frequency cusp line), `M107` notes that this index theorem *"decides whether level 16 can be read from the group's characters (`B2046`'s reading allows that only if the index is proved)"*.  
**Blindness Declaration:** We have **not** opened `B2046` or any level-16 file on `main`. This expectation note is committed prior to running our independent Level-8 and Level-16 Clifford-theory character/index engine.

---

## 1. Independent Mathematical Method (Pure Group Theory, Zero Solver Needed)

For each $2$-power level $N = 2^k$ ($N = 4, 8, 16$), let $H_N = \langle a, b_0 \rangle \subset \mathrm{SL}(2, \mathbb{Z}[\omega]/N\mathbb{Z}[\omega])$:
- $|H_2| = 10$, $|H_4| = 320$, $|H_8| = 20{,}480$, $|H_{16}| = 1{,}310{,}720$ (each doubling $N \to 2N$ adds an elementary abelian kernel $K_{N \to 2N} \cong \mathbb{F}_2^6$ of order $64$).
- Because conjugation by $H_{2N}$ on $K_{N \to 2N} = I + N M \pmod{2N}$ factors through $H_2 \cong D_5$, the dual $\widehat{K_{N \to 2N}}$ splits into `4` singleton orbits (`1` trivial + `3` non-trivial) and `12` size-`5` orbits at **every** level $2^k \ge 4$.
- Using exact Clifford induction from $K_{N \to 2N}$ (and verifying $\sum d_i^2 = |H_N|$ as an exact completeness check!), we will compute:
  1. **Level 8 (`2T x H_8`):** The **complete** set of irreps of $H_8$ (verifying $\sum d_i^2 = 20{,}480$), the exact count of mirror-invariant bundles (`kept`), open bundles (`n_zero = 0`), wall bundles (`n_zero > 0`), and the exact distribution of $|S|/2$ (protected zero modes) across all irreps and `2T` families.
  2. **Level 16 (`2T x H_{16}`):** Whether the number of mirror-invariant bundles with $S \neq 0$ (and the total protected-wave lower bound $\sum |S|/2$) **grows again** from Level 8 (`24`) to Level 16 (e.g., multiplying by `4` to `96` or growing linearly/exponentially with level), **stabilizes**, or splits into new families, and the exact dimension and $|S|/2$ breakdown by `2T` irrep and $H_{16}$ dimension.

---

## 2. Pre-Registered Quantitative Expectations

1. **Level 8 completeness:** $\sum d_i^2 = 20{,}480$ exactly; `2T x H_8` should yield `168` mirror-invariant bundles, `144` open (`n_zero = 0`), and `24` protected waves (`|S|/2` sum, `6` inherited from Level 4 + `18` new at Level 8).
2. **Level 16 growth vs saturation:** Since $K_{8 \to 16} \cong \mathbb{F}_2^6$ has the same `D_5` conjugation structure as $K_{4 \to 8}$, we expect the protected-wave count at Level 16 to **continue growing** (likely by another factor of `4`, i.e., `24 -> 96` protected waves, or a comparable $2$-power multiple) rather than stopping at `24` — we will compute the **exact** number without guessing or truncating.
3. **Exact sanity assertions (Guardrail #7):** Every constructed irrep must pass unitarity, Riley relation `<= 1e-10`, orthogonality of characters, and exact group-order sum $\sum d_i^2 = |H_N|$ (or exact orbit-wise sum $\sum_{\rho \mid \chi \in \mathcal{O}} d_\rho^2 = |\mathcal{O}| \cdot |H_N| / 64$).
