# Pre-Registered Expectations — Card `M138` (`B2074`, `P-914` & `P-910`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Timestamp:** `2026-12-25` (committed **before** fetching/reading `B2074` on `origin/main @ d6a6ab2b1`)
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Pre-Registered Expectations for All Four Questions of `M138`

1. **Section 1, point 4 — Is a closed odd history read up to $h$ really $S^3$ with that closed 3-braid, for every run and every axis, turned over by $T$? What happens to the braid's axis?**
   - On the orientable double cover $N_{\text{or, open}}$ (mapping torus of $H^2 \in \mathrm{SL}(2, \mathbb{Z})$ on $T^2 \setminus \{0\}$), dividing by $h = -I_2$ yields $D^2(2, 2, 2) \times_{H^2} S^1$ containing the closed 3-braid $\widehat{\beta(H^2)}$ of cone order `2`.
   - Because $H$ is orientation-reversing, $\operatorname{exp}(H^2) = \operatorname{exp}(w) - \operatorname{exp}(w) = 0$ (zero boundary Dehn-twist framing!), so filling along $T^2$ gives topological **$S^3$** for every odd-swap run $H$.
   - **Expected critical catches on the braid's axis & $T$:**
     - (a) **For $n = 1$ (no axis):** the braid axis is smooth (cone order `1`), leaving $S^3$ with only the closed 3-braid of order `2` (e.g. Borromean rings for `F^3`).
     - (b) **For $n \ge 2$ (order-$n$ axis, e.g. tick `LP` at $n = 3$):** the braid's axis is **NOT** erased — it becomes a **singular cone circle of order $n$** in $S^3$ linked with the closed 3-braid of order `2`! (And on the tick `LP`, $H^2 = LR = \sigma_1 \sigma_2^{-1}$ closes to the figure-eight knot $4_1$ as the 3-braid — wait: we will check carefully whether $4_1$ is the 3-braid or the axis in `B2074`'s exact construction, since in `S^3 \ 4_1` $T^2$ is the meridian of $4_1$ while in `D^2(2,2,2) x S^1` the closed 3-braid of $LR$ is ALSO $4_1$!).
     - (c) **Action of $T$:** $N_{\text{closed}}/\langle h \rangle$ is the further $\mathbb{Z}_2$ orientation-reversing quotient by $T$ (fixing 2 special points on the braid axis, folding the axis circle into an interval $[p_1, p_2]$), so it is $S^3 / \langle T \rangle$ (not $S^3$ itself!) unless one stays on the orientable double cover $N_{\text{or}}/\langle h \rangle$.

2. **Section 2 — Multi-version anomaly theorem: does it use anything not said ("try its nouns in the plural")?**
   - Under `B2071` §2's two-line cubic anomaly argument ($6(a_5 - b_{45}) = 0$, valid for arbitrary integers $a_i, b_{ij} \in \mathbb{Z}$), allowing $m$ versions of matter with $T$-phases $\{\omega_r\}$ forces $H(z_i^{-1}) = H(z_i z_j) = c$ for all $1 \le i < j \le 5$, where $H(z) = \sum_r (\delta_{\omega_r z, +1} - \delta_{\omega_r z, -1})$ satisfies $H(-z) = -H(z)$.
   - **Expected counterexamples / unstated assumptions ("nouns in the plural"):**
     - (a) **Odd-order $V_T$ with multiple versions!** If we take **multiple versions** $\omega_r \in \{\zeta_m^0, \dots, \zeta_m^{m-1}\}$ (for odd $m$, e.g. $m = 3$ with $\omega_r \in \{1, \omega, \omega^2\}$, or $m = 2$ with $\omega_1 = \zeta_5, \omega_2 = \zeta_5^{-2}$ on $V_T = \zeta_5 I_5$!), then $H(z) = +1$ for ALL $z \in \mu_m$, so **$V_T = \operatorname{diag}(1, 1, 1, \omega, \omega^2)$ (breaking $SU(5) \to SU(3) \times U(1)^2$!) and $V_T = \zeta_5 I_5$ BOTH give 1 whole anomaly-free generation!** We expect §2 either restricts the allowed version phases (e.g. to order-2 / $\pm 1$, or one version per orbit) or misses these multi-version solutions!
     - (b) **Multiple fields (non-abelian fibre + run $V_A, V_B, V_T$):** Just as in `B2071` §2, keeping $U(1)^4$ gauged silently assumes abelian / commuting backgrounds ($V_A = V_B = I_5$).
     - (c) **Multiple copies with opposite hands / vector-like pairs / nothing-charged solutions** (leaving $\nu^c$'s) and **multiple runs/axes** (axis closing $V_T^{2n} = I_5$).

3. **Section 3 — "Consistency lets the one stand and not the other": answer to our objection, or a way round it?**
   - **Expectation: A WAY ROUND IT (a filter, not an answer).**
   - Consistency (anomaly cancellation) does **NOT** force $h$ to act as `3 + 2`: `V_h = I_5` (`5 + 0`, 24 forces) and `V_h = diag(+1,-1,-1,-1,-1)` (`1 + 4`, 16 forces) are **equally consistent and anomaly-free**!
   - Furthermore, once multi-version matter is permitted (as $h$ itself requires: $\Psi_+ \oplus \Psi_-$!), odd-order $V_T \neq I_5$ (and, as noted in `M138`, `agy-exp`'s Weil reading!) can ALSO stand consistently — so the asymmetry between $h$ acting on the `5` and $T$ not acting on the `5` is not purely forced by consistency alone.

4. **Section 5 — Saves nothing; does it still claim too much where it says what is gained?**
   - Expect §5 to highlight real structural gains (works on every closed odd history including the tick; no fibre sign needed so `B2066` has nothing to lower; ties `3 + 2` to the central element $h$), **while potentially understating the new costs traded in**:
     - Introducing **three codimension-2 singular half-turn lines** (`Pbca -> Ibca`, `P a -3 -> Ia-3`), which require 4-brane stress-energy sources even on `Pbca` (which previously had zero lines!),
     - **Doubling bulk matter** into two separately-anomalous, completely $X, Y$-decoupled sectors $\Psi_+ \oplus \Psi_-$ with an exact $\mathbb{Z}_2$ deck symmetry blocking Yukawa/mass couplings between $(Q, L)_0$ and $(u^c, d^c, e^c, \nu^c)_0$ unless a scalar breaks it,
     - Replacing dynamical symmetry breaking (`B2066`) with a hard-wired orbifold boundary condition (and still needing Weil's `j -> -j` to choose `3 + 2` over `5 + 0` and `1 + 4`).
