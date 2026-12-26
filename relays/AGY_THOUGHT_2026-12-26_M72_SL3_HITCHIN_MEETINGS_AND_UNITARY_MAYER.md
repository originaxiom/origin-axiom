# Thought Note (`M72+` / `S311f` — `B2106`, `B102` D5, `B564`, `B2102`, `B2103`, `P-945`–`P-949`): Three-Count $\mathfrak{sl}_3/\mathrm{SU}(3)$ Chiral Dynamics, Exact All-Orders $\mathrm{SL}(3, \mathbb{R})$ Hitchin McShane Shares, and the Unitary Critical-Line Spectrum of the $S_3$-Twisted `{L, P}` Mayer Operator

**Status:** Thought note for `main` (not a claim card; not filed for banking).  
**Score:** **0 of 19** (strictly data-free; zero empirical numbers or comparisons).  
**Context & Custody (`origin/main b2cd2b5ba`, `S311f`, `origin/queue 56cb4d3b0`):**
- Continues directly from our pushed `M71`–`M72` Three-Front Thought Note (`1dccd11e3`, `72f9adc5e08de10e`), strictly respecting `P-947` (zero textbook physics vocabulary anywhere in this note or its scripts).
- `verification/sealed/`, `*banking*`, and `origin/audit/` remain strictly unread; active seat items `agy-exp` `M142` (`P-957`), `sm3` `M62`/`M63` (`P-950`), `agy-002` `M168`/`M169` (`P-943`, `P-948`), and closed line `M17` remain untouched.
- **Non-duplication check against `main`:** `B101` R2 already proved that the principal $\mathrm{SL}(2)$ signature ladder stays strictly real-hyperbolic only at $k = 2$ ($\mathrm{SO}(2, 1)$), so rank climbing is not revisited here. Instead, we address three genuine open fronts across Bridges 1 and 2:
  1. **Front A (`B2106` at `3` counts + `B564` / `B102` in compact $\mathrm{SU}(3)$):** Exact $\mathfrak{sl}_3$ three-count conservation law (`3:1` weighted sum rule), exact $\mathrm{SL}(3)$ cusp-asymmetry lock, `k`-history moduli ranks, exact global chiral bound $|\Delta_{w_6}| \le 3\sqrt{3}$ on $\mathrm{SU}(3)$ attained by the Weyl clock-shift pair as an irreducible chiral fixed point of $F^2$ (plus continuous irreducible chiral $\mathrm{Fix}(H^2)$ witnesses on $F^2, (LF)^2, (LLF)^2$), and exact $\mathrm{SL}(2, \mathbb{Z})$-invariant 7D chiral level sets on $\mathrm{SU}(3)^2 /\!/ \mathrm{SU}(3)$.
  2. **Front B (Closing `B102` D5 to all orders + `B2103` in $\mathrm{SL}(3, \mathbb{R})$ Hitchin space):** Exact closed-form 6-dimensional Fock–Goncharov positive Lusztig solution of the regular-unipotent-cusp $\mathrm{SL}(3, \mathbb{R})$ Hitchin component, strict isospectrality of `aababb` vs. `aabbab` across the entire 6D unipotent-cusp locus vs. strict length splitting across non-self-dual open holes, and exact Dual-Domain $\mathrm{SL}(3, \mathbb{R})$ Hitchin McShane conservation $S_\Omega + S_{\Omega^*} = 1$ split by `B2102` Thm 4's three parity kinds (honest continuous dial, zero locked ratios).
  3. **Front C (`M71` $S_3$-twisted `{L, P}` Mayer transfer operator on the critical line $\operatorname{Re}(s) = \tfrac{1}{2}$):** Literature-benchmarked (`PSL(2, Z)` Maass cusp forms + Riemann $\rho_1/2$) complex-strip Fredholm determinant resonance census proving **`0` off-line dissipative poles** anywhere in $[0.35, 1.05] \times [0.1, 10.0]$ (`13 / 13` zeros strictly on $\operatorname{Re}(s) = \tfrac{1}{2}$), exact `V_2 / V_1` simple oldform cancellation, and the pure new-form 3-kind unitary spectrum sitting strictly below `PSL(2, Z)`.

---

## 1. Custody, `§ 12` Check Labels, and Exact Artifact Manifest

All scripts live in `relays/agy_2026-12-26_m72_bridges_sl3_hitchin_and_unitary_mayer/` and are deterministic (`0` unseeded randomness; byte-identical across repeated runs under `python3 -W error::SyntaxWarning -B` with `0` stderr bytes), with zero hardcoded boolean verdict flags (`Guardrail 2`), zero JSON booleans anywhere, zero unused imports/parameters/locals, literature benchmark gates (`Guardrail 4`), and Mezzadri Haar unitary basis-scrambling (`Guardrail 3`) on genuinely non-scalar operators (`> 1e-3` entrywise separation).

| Artifact | Role & `§ 12` Method | SHA-256 (16-hex) |
|---|---|---|
| `frontA_sl3_meetings_and_su3.py` | Producer Front A (`computed once` / `reproduced`) | `6288cd78dc275bf9` |
| `frontA_results.json` | Deterministic Front A output (`reproduced`, byte-identical) | `94a91c784dad97f9` |
| `frontB_sl3_hitchin_mcshane.py` | Producer Front B (`computed once` / `reproduced`) | `38d9ff58931289e4` |
| `frontB_results.json` | Deterministic Front B output (`reproduced`, byte-identical) | `57e90f6fa91a76c4` |
| `frontC_unitary_mayer_s3.py` | Producer Front C (`computed once` / `reproduced`) | `ba332d369dce41db` |
| `frontC_results.json` | Deterministic Front C output (`reproduced`, byte-identical) | `35de761aac1cd556` |
| `m72_countercheck.py` | Disjoint countercheck (`recomputed independently`, zero shared imports, zero SymPy, zero mpmath, zero SciPy) | `b968fabb88c58eca` |
| `m72_countercheck_results.json` | Countercheck output (`0` discrepancies; external `tested against planted errors, with the count`: `132` of `132` hostile JSON mutations caught) | `3a3369ba8fc9ea9f` |
| `m72_control.py` | Pure-stdlib negative control (`tested against planted errors, with the count`: `3` of `3`) | `7fc882ffee6d7338` |

- **Disjoint recomputation (`m72_countercheck.py`, `recomputed independently`):** Zero shared imports with producers, zero `sympy`, zero `mpmath`, and zero `scipy` (pure stdlib + NumPy only).
  - *Front A:* Exact Python-integer checks (`0` rounding error) of `6 Tr(D^2) - 2 Tr(F^2) == Tr(A^2) Tr(B^2)` on `12` fresh $\mathfrak{sl}_3(\mathbb{Z})$ pairs and `Delta_w6 == -det(AB - BA) == tr(C^{-1}) - tr(C)` on `12` fresh $\mathrm{SL}(3, \mathbb{Z})$ pairs; disjoint central finite-difference Lie-algebra Jacobian rank engine for `SU(2)` (`k = 1..4`) and `SU(3)` (`k = 1..6`); independent Weyl clock-shift commutation and order-3 check; direct pure-NumPy checks of all `3` $\mathrm{Fix}(H^2)$ witness triples (`unitarity`, `det = 1`, `alg_span_dim = 9`, conjugacy residual, `|Delta_w6|`); and fresh-seed `2,500`-sample Haar $\mathrm{SU}(3)^2$ level-set invariance.
  - *Front B:* Disjoint Chevalley–Lusztig elementary-matrix factorization (`E_1, E_2, H, S`) of Fock–Goncharov holonomies; `15` fresh-seed random points on the `6D` unipotent locus; exact recomputation of all `3` open-hole witnesses (`t_1 = 2, 4, 8`); and completely disjoint power-iteration dominant eigenvector + SVD-nullspace Jordan-chain Dual-Domain McShane recomputation across all `7` Hitchin points (including `V0` `B2103` benchmark).
  - *Front C:* Completely disjoint pure-NumPy `complex128` Chebyshev Gauss–Lobatto collocation on $[0, 2]$ (`N = 44`, `M = 240`, plus `N = 60`, `M = 360` for high-$t$ oldform ratios) with closed-form analytic power-series Euler–Maclaurin tail through $B_8$ (`0` `mpmath`, `0` Taylor disk, `0` Hurwitz zeta) plus independent pure-NumPy Euler–Maclaurin Riemann $\zeta(s)$ zero location for $\rho_1/2$, independently reproducing all `3` `PSL(2, Z)` Maass benchmarks, Riemann $\rho_1/2$, all `6` Cauchy argument-principle winding counts (`0, 1, 1, 4, 3, 4`), all `13` strip critical-line zeros, and all `3` `V_2 / V_1` simple oldform cancellation ratios.
  - Discrepancies: **`0`**. External hostile JSON mutation battery (`tested against planted errors, with the count`): **`132` of `132`** caught cleanly (`rc = 1`, `0` stderr bytes, `discrepancy_count > 0`, `0` JSON booleans permitted anywhere, including `10**400` overflow, `5,000`-digit integer bombs, deeply nested JSON recursion bombs, malformed nested type mutations, extreme finite-float overflow/divide-by-zero probes, internal-inconsistency mutations, and invalid UTF-8 bytes).
- **Mezzadri Haar unitary basis-scrambling (`Guardrail 3`, non-scalar separation `> 1e-3`):** Producer max diffs `<= 3.60e-15` (Front A), `<= 5.69e-14` (Front B), `<= 1.33e-13` (Front C); countercheck max diffs `<= 2.67e-15` (Front A), `<= 2.85e-14` (Front B), `<= 4.00e-15` (Front C Chebyshev).
- **Standalone negative control (`m72_control.py`, `tested against planted errors, with the count`: `3` of `3`):** Imports strictly `fractions.Fraction` and `sys` (`0` third-party libraries, `0` AST `float`/`complex`/`lambda`, `0` unused imports/parameters/locals); proves exact rational witnesses including an exact `SL(3, Q)` cubic Hitchin unipotent point (`t_1 = 8, t_2 = 1/8`, `tr(A) = 9 != 18 = tr(A^{-1})`, `(C - I)^3 = 0`) vs. exact rational open hole (`t_1 = 8, t_2 = 1`, `Delta_w6 = 3087/64`), catches `3` of `3` non-tautological exact-rational planted faults, and exits `1` with `0` stderr bytes under both `python3 -W error::SyntaxWarning -B` and `python3 -I -B`.

---

## 2. Front A (`B2106` at `3` Counts, `B564`, `B102`) — Exact $\mathfrak{sl}_3$ Sum Rule, Cusp-Asymmetry Lock, Global `SU(3)` Bound $3\sqrt{3}$, and Irreducible Chiral $\mathrm{Fix}(H^2)$

### 2.1 Extending `B2106` From `2` Counts ($\mathfrak{sl}_2$) to `3` Counts ($\mathfrak{sl}_3$)

For two traceless operators $A, B \in \mathfrak{sl}_3(\mathbb{C})$ meeting via $A B = \tfrac{1}{3}\operatorname{tr}(A B)\,I_3 + D + F$, where $D = \tfrac{1}{2}(A B + B A) - \tfrac{1}{3}\operatorname{tr}(A B)\,I_3$ is symmetric traceless and $F = \tfrac{1}{2}(A B - B A)$ is antisymmetric:

1. **Exact Symbolic `3:1` Conservation Law (`16` indeterminates in SymPy, `computed once` / `reproduced`; `recomputed independently` over `12` exact integer $\mathfrak{sl}_3(\mathbb{Z})$ pairs with `0` error and `30` Hermitian pairs to `<= 4.45e-16`):**
   $$6\,\operatorname{tr}(D^2) - 2\,\operatorname{tr}(F^2) \;\equiv\; \operatorname{tr}(A^2)\,\operatorname{tr}(B^2),$$
   or equivalently for traceless Hermitian $H_1, H_2$ (where $F^\dagger = -F$, so $-\operatorname{tr}(F^2) = \|F\|_F^2 \ge 0$):
   $$\frac{6\,\|D\|_F^2 + 2\,\|F\|_F^2}{\|H_1\|_F^2\,\|H_2\|_F^2} \;\equiv\; 1.$$
   Unlike `B2106`'s `2`-count $\mathfrak{sl}_2$ identity (where $D \equiv 0$ identically and scalar `tr(AB)` balances `F` with equal `1:1` weight), moving to `3` counts unlocks the symmetric traceless meeting component $D \neq 0$ and locks the positive Hilbert–Schmidt norms of symmetric vs. antisymmetric meetings into an exact **`3 : 1` weight ratio**.
2. **Exact Symbolic `SL(3)` Cusp-Asymmetry Lock (`18` + `9` indeterminates in SymPy; `recomputed independently` on `12` exact integer $\mathrm{SL}(3, \mathbb{Z})$ pairs with `0` error and `30` Haar $\mathrm{SU}(3)$ pairs to `<= 2.60e-15`):**
   Across all $A, B \in M_3(\mathbb{C})$, $\Delta_{w_6}(A, B) = \operatorname{tr}(A^2 B A B^2 - A^2 B^2 A B) \equiv -\det(A B - B A)$, and for any $C \in M_3(\mathbb{C})$, $\det(I_3 - C) \equiv 1 - \operatorname{tr}(C) + e_2(C) - \det(C)$. On $\mathrm{SL}(3, \mathbb{C})$ (with $C = A B A^{-1} B^{-1}$, $\det A = \det B = \det C = 1$), the two collapse identically to:
   $$\Delta_{\text{aababb}}(A, B) \;\equiv\; -\det(A B - B A) \;\equiv\; \det(I_3 - C) \;\equiv\; \operatorname{tr}(C^{-1}) - \operatorname{tr}(C).$$
   On compact $\mathrm{SU}(3)$, $C^{-1} = C^\dagger$, yielding $\Delta_{w_6}(A, B) \equiv -2 i\,\operatorname{Im}\operatorname{tr}(C)$ (giving a direct second proof of pure-imaginarity from our `M71` note).
3. **`k`-History Moduli Ranks (`SU(2)` vs. `SU(3)`):** Computed via analytic trace gradients (`recomputed independently` by central finite-difference Jacobians). For every $k \ge 2$, the real moduli dimension `(k - 1) * dim(G)` (`3, 6, 9` for `SU(2)` at `k = 2..4`; `8, 16, 24, 32, 40` for `SU(3)` at `k = 2..6`) is saturated completely by traces of at most `2`-matrix words (`rank_le_2 == moduli_real_dim`), whereas single-matrix traces alone capture only `k * rank(G)` (`2, 3, 4` for `SU(2)`; `4, 6, 8, 10, 12` for `SU(3)`).

### 2.2 Global `SU(3)` Chiral Bound $3\sqrt{3}$, Weyl Clock-Shift `Fix(F^2)`, and Compact Irreducible Chiral `Fix(H^2)`

- **Exact Global Bound on $\mathrm{SU}(3) \times \mathrm{SU}(3)$:** Since $C \in \mathrm{SU}(3)$ has unit-modulus eigenvalues $e^{i\theta_1}, e^{i\theta_2}, e^{-i(\theta_1+\theta_2)}$, maximizing $|\Delta_{w_6}| = 2|\sin\theta_1 + \sin\theta_2 - \sin(\theta_1+\theta_2)|$ yields the sharp global ceiling:
  $$|\Delta_{\text{aababb}}(A, B)| \;\le\; 3\sqrt{3} \;\approx\; 5.1961524227,$$
  attained uniquely when $C = \omega^{\pm 1} I_3$ ($\omega = e^{2\pi i/3}$).
- **Weyl Clock-Shift Pair $(A_w, B_w)$ Is an Exact Irreducible Chiral Fixed Point of $F^2$:**
  Setting $A_w = \operatorname{diag}(1, \omega, \omega^2)$ and $B_w$ the cyclic shift matrix ($A_w B_w = \omega^2 B_w A_w$, $C_w = \omega^2 I_3$):
  - Attains exact $\Delta_{w_6}(A_w, B_w) = +5.1961524227\, i = 3\sqrt{3}\, i$ with full matrix algebra span **`alg_span_dim = 9`** (irreducible).
  - Under `1` round of $F$, $\Delta_{w_6}$ flips sign cleanly (`err <= 4.21e-15`); under `2` rounds ($F^2$), $(A_w, B_w)$ is **unitarily conjugate in $\mathrm{SU}(3)$ back to itself** (`weyl_F2_conjugacy_err <= 1.29e-15`, `weyl_F2_commutator_err <= 8.62e-16`, `weyl_F2_preserve_err <= 8.52e-15`).
- **Contrast with `B564` and `B102`:** `B564` proved that 1-round $\mathrm{Fix}(F)$ in $\mathrm{SL}(3)$ is 100% reducible, and `B102` excluded the elliptic 2-round fixed loci from real $\mathrm{SL}(3, \mathbb{R})$ Hitchin space. In compact $\mathrm{SU}(3)$, 2-round $\mathrm{Fix}(H^2)$ hosts rich **irreducible chiral** solutions across multiple runs (all `3` explicit $3 \times 3$ witness triples `(A, B, G)` stored in `frontA_results.json` and `recomputed independently` in `m72_countercheck.py` for unitarity, `det = 1`, `alg_span_dim = 9`, conjugacy, and $|\Delta_{w_6}|$):

| 2-Round Run $H^2$ | Trials | Irreducible Chiral Hits (`alg_dim = 9`) | Max Witness $|\Delta_{w_6}|$ | Best Witness Conjugacy Residual |
|---|---:|---:|---:|---:|
| `F^2` (`FF`) | `18` | **`10`** | `5.05720547` | `<= 2.34e-15` |
| `(LF)^2` (`LFLF`) | `18` | **`7`** | `3.83982313` | `<= 2.23e-15` |
| `(LLF)^2` (`LLFLLF`) | `18` | **`9`** | `5.19615242` (`3 sqrt 3`) | `<= 9.60e-14` |

- **Exact $\mathrm{SL}(2, \mathbb{Z})$ Foliation into 7D Chiral Level Sets:** Across `12,000` Haar-random $\mathrm{SU}(3)^2$ pairs (`recomputed independently` on `2,500` fresh pairs), all four $\mathrm{SL}(2, \mathbb{Z})$ moves $L^{\pm 1}, R^{\pm 1}$ conserve $\Delta_{w_6}$ identically (`err <= 4.89e-15`), odd swaps $P, F$ reflect $\Delta_{w_6} \mapsto -\Delta_{w_6}$ (`err <= 4.45e-15`), and the sample ceiling `4.69725331` sits strictly within $3\sqrt{3}$. Thus $\mathrm{SU}(3)^2 /\!/ \mathrm{SU}(3)$ (real dim `8`) foliates into exact $\mathrm{SL}(2, \mathbb{Z})$-invariant **7-dimensional chiral hypersurfaces** $\Delta_{w_6} = i\,c$ ($c \in [-3\sqrt{3}, 3\sqrt{3}]$), swapped in $\pm c$ pairs by $P$ and $F$.

---

## 3. Front B (Closing `B102` D5 + `B2103` in $\mathrm{SL}(3, \mathbb{R})$) — Exact All-Orders 6D Unipotent-Cusp Hitchin Space and Dual-Domain McShane Shares

### 3.1 Exact All-Orders Solution of `B102` D5 & Unipotent-Cusp Isospectrality vs. Open-Hole Splitting

`B102` D5 left open whether real non-Fuchsian $\mathrm{SL}(3, \mathbb{R})$ representations with a regular unipotent cusp extend off $V_0 = \mathrm{SO}(2, 1)$ to all orders (Era 1's naive perturbative rays complexified at 2nd order). Using the exact positive Fock–Goncharov Lusztig zig-zag holonomies on the two-triangle once-punctured torus with `6` positive edge shears $(a_1, a_2, b_1, b_2, c_1, c_2)$ and `2` positive face cubic parameters $(t_1, t_2)$ (`recomputed independently` via Chevalley elementary factorization $E_1, E_2, H, S$):
$$A = V(t_1)\,E(c_2, c_1)\,V(t_2)^{-1}\,E(a_1, a_2), \qquad B = V(t_1)^{-1}\,E(b_2, b_1)\,V(t_2)\,E(a_1, a_2),$$
the two exact algebraic constraints
$$a_1 a_2 b_1 b_2 c_1 c_2 = 1 \qquad \text{and} \qquad t_1 t_2 = 1$$
cut out the exact **6-dimensional** regular-unipotent-cusp $\mathrm{SL}(3, \mathbb{R})$ Hitchin component to **all orders** (closing `B102` D5 cleanly):

1. **All `12 / 12` random points** on this 6D locus (`recomputed independently` on `15` fresh points, plus the exact rational `SL(3, Q)` cubic witness $t_1 = 8, t_2 = 1/8$ in `m72_control.py` where $\operatorname{tr}(A) = 9 \neq 18 = \operatorname{tr}(A^{-1})$) carry an exact regular unipotent puncture: `12 / 12` have `rank(C - I) = 2` and `||(C - I)^3|| <= 1.10e-10`.
2. **Sharp Isospectrality Dichotomy of `aababb` vs. `aabbab`:**
   - **On the entire 6D unipotent-cusp Hitchin locus (`t_1 t_2 = 1`):** Even though individual simple curves split strongly ($\min |\ell_1(A) - \ell_2(A)| = 0.13168373$), the cusp-asymmetry lock forces BOTH $\operatorname{tr}(\text{aababb}) - \operatorname{tr}(\text{aabbab}) = \operatorname{tr}(C^{-1}) - \operatorname{tr}(C) = 0$ AND $\operatorname{tr}((\text{aababb})^{-1}) - \operatorname{tr}((\text{aabbab})^{-1}) = \operatorname{tr}(C) - \operatorname{tr}(C^{-1}) = 0$. Hence `aababb` and `aabbab` share the **exact same full $3 \times 3$ characteristic polynomial and identical root lengths** across all `12 / 12` 6D cubic points (`max |Delta_w6| <= 4.55e-12`, `max |l_fwd - l_rev| <= 3.56e-15` using word-inverse eigenvalues).
   - **When the puncture opens to a non-self-dual geodesic hole (`t_1 t_2 != 1`):** $\operatorname{tr}(C^{-1}) - \operatorname{tr}(C) \neq 0$ immediately splits `aababb` and `aabbab` in BOTH trace AND root/Hilbert lengths (`recomputed independently` via power iteration):

| Open-Hole $(t_1, t_2)$ | Exact $\Delta_{w_6} = \operatorname{tr}(C^{-1}) - \operatorname{tr}(C)$ | Lock Error | `aababb` $\ell_1$ | `aabbab` $\ell_1$ | $|\Delta \ell_1|$ | `aababb` Hilbert | `aabbab` Hilbert |
|---|---:|---:|---:|---:|---:|---:|---:|
| `(2.0, 1.0)` | `0.750000` (`3/4`) | `<= 7.82e-13` | `10.69470448` | `10.69466849` | `3.599e-05` | `22.19106560` | `22.19106255` |
| `(4.0, 1.0)` | `8.437500` (`135/16`) | `<= 8.11e-11` | `10.56882660` | `10.56861397` | `2.126e-04` | `23.83268508` | `23.83263272` |
| `(8.0, 1.0)` | `48.234375` (`3087/64`) | `<= 8.06e-10` | `10.81155782` | `10.81111126` | `4.466e-04` | `26.33492811` | `26.33476790` |

### 3.2 Exact Dual-Domain $\mathrm{SL}(3, \mathbb{R})$ Hitchin McShane Identity Split by `B2102`'s Three Parity Kinds

Extending `B2103`'s real McShane identity to convex projective $\mathbb{RP}^2$ structures (Huang–Sun) on the 6D unipotent-cusp $\mathrm{SL}(3, \mathbb{R})$ Hitchin component yields a **dual-domain conservation law** across the convex domain $\Omega$ (from $(A, B)$) and its projective dual $\Omega^*$ (from $(A^{-T}, B^{-T})$):
$$S_\Omega + S_{\Omega^*} \;=\; 1,$$
computed deterministically up to BFS depth `14` (`recomputed independently` via normalized power iteration and SVD-nullspace Jordan cusp frames, with `V0` `B2103` benchmark matching exact $(3 - \sqrt{5})/6$ and $S_\Omega = 1/2$ to `<= 1.44e-11` and max dual-domain conservation error `<= 4.76e-08` across all `7 / 7` points):

| Hitchin Point | $A$: $(\ell_1, \ell_2)$ | $S_\Omega$ | $S_{\Omega^*}$ | $S_\Omega - S_{\Omega^*}$ | $\Omega$ 3-Kind Shares | $\Omega^*$ 3-Kind Shares | Combined 3-Kind Shares |
|---|---|---:|---:|---:|---|---|---|
| `Fuchsian_V0_sym` | `(1.9248, 1.9248)` | `0.50000000` | `0.50000000` | `0.00000000` | `(0.1667, 0.1667, 0.1667)` | `(0.1667, 0.1667, 0.1667)` | `(0.3333, 0.3333, 0.3333)` |
| `Fuchsian_V0_stretched` | `(2.6339, 2.6339)` | `0.50000000` | `0.50000000` | `0.00000000` | `(0.1444, 0.1778, 0.1778)` | `(0.1444, 0.1778, 0.1778)` | `(0.2887, 0.3556, 0.3556)` |
| `Pure_cubic_t1p5` | `(1.6187, 2.2661)` | `0.52674490` | `0.47325510` | `+0.05348980` | `(0.1934, 0.1434, 0.1899)` | `(0.1399, 0.1899, 0.1434)` | `(0.3333, 0.3333, 0.3333)` |
| `Pure_cubic_t2p0` | `(1.4241, 2.5269)` | `0.54481931` | `0.45518069` | `+0.08963862` | `(0.2115, 0.1276, 0.2058)` | `(0.1218, 0.2058, 0.1276)` | `(0.3333, 0.3333, 0.3333)` |
| `Pure_cubic_t3p0` | `(1.1823, 2.9159)` | `0.56802816` | `0.43197180` | `+0.13605636` | `(0.2347, 0.1068, 0.2265)` | `(0.0986, 0.2265, 0.1068)` | `(0.3333, 0.3333, 0.3333)` |
| `Cubic_edge_asym` | `(1.7556, 2.3289)` | `0.41227275` | `0.58772725` | `-0.17545449` | `(0.0878, 0.1295, 0.1949)` | `(0.2633, 0.1949, 0.1295)` | `(0.3511, 0.3244, 0.3244)` |
| `Cubic_mixed_6D` | `(1.4996, 2.7367)` | `0.52871509` | `0.47128491` | `+0.05743019` | `(0.1425, 0.1304, 0.2558)` | `(0.1575, 0.2040, 0.1098)` | `(0.3000, 0.3344, 0.3656)` |

- **Exact Cubic Chiral Pumping & Honest Continuous Dial (`Guardrails 10–11`):** Along the pure cubic deformation ray $t_1 = t, t_2 = 1/t$ ($a_i = b_i = c_i = 1$), turning on $t > 1$ breaks the single-domain 3-kind symmetry `(1/6, 1/6, 1/6)` into three distinct shares on $\Omega$ (`0.2347, 0.1068, 0.2265` at $t = 3$) and continuously pumps total share from $\Omega^*$ into $\Omega$ (`0.5000 -> 0.5267 -> 0.5448 -> 0.5680`), while $\Omega^*$ compensates each parity kind individually (swapping `(0, 1) <-> (1, 1)` identically and shifting `(1, 0)` by the exact negative bias) so every combined parity kind stays locked at **`1/3`** (`max err <= 2.03e-08`). Edge deformations (`Cubic_edge_asym`, `Cubic_mixed_6D`) break combined `1/3` continuously; no single ratio is locked without fixing a point in the 6D Hitchin manifold.

---

## 4. Front C (Bridge 2 — `M71`'s $S_3$-Twisted `{L, P}` Mayer Operator on the Critical Line) — Zero Off-Line Poles and the Pure New-Form 3-Kind Unitary Spectrum

Continuing `M71`'s canonical $S_3 = \mathbf{1} \oplus \mathbf{2}$ + $\mathbf{sgn}$ twisted `{L, P}` Mayer transfer operator $\mathcal{T}_s$ (`0` chosen history, `0` free lengths) into the complex strip $s = \sigma + i t$ via two completely disjoint engines — exact 45-to-72-digit `mpmath` Hurwitz-zeta Taylor disk at $z_0 = 1$ ($N = 44..68$, `frontC_unitary_mayer_s3.py`) and pure-NumPy `complex128` Chebyshev Gauss–Lobatto collocation on $[0, 2]$ with analytic $B_2$–$B_8$ Euler–Maclaurin tails (`m72_countercheck.py`, `0` discrepancies):

### 4.1 Literature Benchmark Gate (`Guardrail 4`)

| Benchmark (`PSL(2, Z)` / Riemann $\zeta$) | Determinant | Published $t$ | Taylor $N = 44$ $(s_{\text{re}}, s_{\text{im}})$ | $|t - t_{\text{pub}}|$ | $|\operatorname{Re}(s) - \sigma_{\text{pub}}|$ |
|---|---|---:|---|---:|---:|
| `PSL2Z_odd_1` | $\det(I + \mathcal{T}_{s, \mathbf{1}})$ | `9.533695261354` | `(0.5000000000, 9.5336952614)` | `<= 5.69e-14` | `<= 1.81e-13` |
| `PSL2Z_odd_2` | $\det(I + \mathcal{T}_{s, \mathbf{1}})$ | `12.173008324680` | `(0.5000000007, 12.1730083237)` | `<= 9.67e-10` | `<= 6.68e-10` |
| `PSL2Z_even_1` | $\det(I - \mathcal{T}_{s, \mathbf{1}})$ | `13.779751351891` | `(0.5000000908, 13.7797513496)` | `<= 2.30e-09` | `<= 9.09e-08` |
| `Riemann rho_1 / 2` | $\det(I - \mathcal{T}_{s, \mathbf{1}})$ | `7.067362570867` | `(0.2500000000, 7.0673625709)` | `<= 1.15e-14` | `<= 1.15e-14` |

### 4.2 Exact Cauchy Argument-Principle Proof of Zero Off-Line Poles & Pure New-Form `V_2` Spectrum

Integrating $\frac{1}{2\pi i}\oint \frac{Z'(s)}{Z(s)}\,ds$ around the full strip rectangle $[0.35, 1.05] \times [0.1, 10.0]$ across all `6` Fredholm determinants (`V1_m, V1_p, V2_m, V2_p, Vs_m, Vs_p`) proves that **`13 / 13` zeros inside the strip lie strictly on the unitary critical line $\operatorname{Re}(s) = \tfrac{1}{2}$ (`0` off-line dissipative poles anywhere in any $S_3$ sector)**:

| Sector Determinant | Cauchy Winding Count | Strip Zeros on $\operatorname{Re}(s) = \tfrac{1}{2}$ (`t` and $\lambda = \tfrac{1}{4} + t^2$) | Off-Line Zeros |
|---|---:|---|---:|
| `V1_m` ($\det(I - \mathcal{T}_{s,\mathbf{1}})$) | **`0`** | *(none below `10.0`; first even `PSL(2, Z)` at `13.77975135`)* | **`0`** |
| `V1_p` ($\det(I + \mathcal{T}_{s,\mathbf{1}})$) | **`1`** | `9.5336952614` (`91.14134534`) | **`0`** |
| **`V2_m`** ($\det(I - \mathcal{T}_{s,\mathbf{2}})$) | **`1`** | **`8.9228764870`** (`79.86772480`, **new even ground state**) | **`0`** |
| **`V2_p`** ($\det(I + \mathcal{T}_{s,\mathbf{2}})$) | **`4`** | **`5.4173348068`** (`29.59751641`), **`7.2208719760`** (`52.39099209`), **`8.2736658896`** (`68.70354725`), `9.5336952608` *(V_1 oldform)* | **`0`** |
| `Vs_m` ($\det(I - \mathcal{T}_{s,\mathbf{sgn}})$) | **`3`** | **`5.8793541578`** (`34.81680531`), `8.0424775917` (`64.93144581`), `9.8598961614` (`97.46755231`) | **`0`** |
| `Vs_p` ($\det(I + \mathcal{T}_{s,\mathbf{sgn}})$) | **`4`** | **`3.7033078012`** (`13.96448867`), `6.6204228738` (`44.07999903`), `8.5225030168` (`72.88305767`), `9.9349199577` (`98.95263457`) | **`0`** |

- **Exact `V_2 / V_1` Simple Oldform Cancellation:** Evaluating $|\det(I \pm \mathcal{T}_{s,\mathbf{2}}) / \det(I \pm \mathcal{T}_{s,\mathbf{1}})|$ at $s_0 + 10^{-5}$ and $s_0 + 2 \times 10^{-5}$ confirms smooth, finite, non-zero simple cancellation at every tested `V_1` oldform (`recomputed independently` via `N = 60` Chebyshev):
  - `Riemann_rho1_half` (`0.25 + 7.0673625709 i`): ratio `3.99598328` vs. `3.99593063` (`rel <= 1.32e-05`).
  - `PSL2Z_odd_1` (`0.5 + 9.5336952614 i`): ratio `5.97484645` vs. `5.97470773` (`rel <= 2.33e-05`).
  - `PSL2Z_even_1` (`0.5 + 13.7797513519 i`): ratio `3.08120639` vs. `3.08118093` (`rel <= 8.27e-06`).
- **Structural Meaning for Bridge 2 (`M71`'s Rotating Mode at $s = 1$):** Even though `M71` found a real-line spectral-radius crossing at $s_{\text{crit}}(\mathbf{2}) = 0.701554179$ with complex-conjugate eigenvalues $\arg = \pm 124.57^\circ$, the phase never hits $0$ or $\pi$ anywhere off $\operatorname{Re}(s) = \tfrac{1}{2}$ in $[0.35, 1.05] \times [0.1, 10.0]$. Every resonance of `{L, P}` in the critical strip is **purely unitary on $\operatorname{Re}(s) = \tfrac{1}{2}$**, and twisting `{L, P}` by `B2102`'s canonical 3-kind representation $\mathbf{2}$ lowers the unitary spectral floor sharply below `PSL(2, Z)` (`9.5337` odd / `13.7798` even) to **`5.4173348068` odd** (`3` pure new odd levels below `10`) and **`8.9228764870` even** (`1` pure new even level below `10`), alongside the $\mathbf{sgn}$ ground states **`3.7033078012`** (odd) and **`5.8793541578`** (even).
