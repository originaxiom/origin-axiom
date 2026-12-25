# Pre-Registered Hostile Expectations — `M131` (`B2068`) & `M132` (`B2069`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Targets:** `B2068` (`M131`) and `B2069` (`M132`) on `origin/main @ 64e727e3e` (unread; not yet fetched or opened).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `P-905` untouched; nothing built on `B2069`; `ZERO_NON_RELAY_DIFFS`.

## Pre-Registered Expectations for `M131` (`B2068` — Flat Histories)

1. **Flat $\implies$ 16 elements in $H_1$ of the two-sided cover without the axis:**
   - The Hantzsche–Wendt manifold $M_{\text{HW}}$ (orientable double cover of `Pbca`, $n = 1$) has $H_1(M_{\text{HW}}, \mathbb{Z}) \cong \mathbb{Z}_4 \oplus \mathbb{Z}_4$ (`16` elements).
   - We will check carefully whether the step from "flat" to $|H_1| = 16$ holds for every cone axis $n \ge 1$ (checking all 6 closed orientable flat 3-manifolds $T^3, G_2, G_3, G_4, G_5 = M_{\text{HW}}, G_6$, where $T^3$ and $G_2, G_3, G_4, G_6$ have $b_1 \ge 1$ so $|H_1| = \infty$!) and for both ways of closing ($T^{2n}$ vs $l$, where filling $l$ on a hyperbolic odd run gives a Sol manifold, never flat).
2. **Third ways of closing / omitted flat histories:**
   - We will check whether any flat closed odd history is missed by Dehn fillings along $l$ and $T^{2n}$ (e.g., orbifold quotients by $h = -I$ such as `Ia-3` / `Ibca`, or periodic/reducible runs excluded by `GM3`).
3. **Section 3 ("special point needs no source" & "flat is put in"):**
   - In Einstein gravity, a **cone axis** of order $n \ge 2$ (angle $2\pi/n$, as on the tick `P a -3`, $n = 3$) carries a codimension-2 conical deficit $\delta = 2\pi(1 - 1/n)$ requiring a localized stress-energy source $T_{\mu\nu} \propto (1 - 1/n)\,\delta^{(2)}(x)$. Only an **isolated** codimension-3 $\mathbb{R}^3/\pm 1$ point ($n = 1$, no axis) is locally Ricci-flat with zero distributional codimension-2 deficit (though it still requires a UV/orbifold boundary specification). We will check whether §3 distinguishes these and clearly states that flatness is put in.

## Pre-Registered Expectations for `M132` (`B2069` — Forces with the Same State)

1. **Case check by hand & closing for any axis:**
   - We will independently verify the algebraic/representation-theoretic case of `B2069` (forces' fermion + `27`, e.g. $E_6$ / adjoint + fundamental) and test **every** closing axis $n \ge 1$ and **every** cube turn $b \in \{0, 1/8, 1/6, 1/4\}$ under `B2064` Theorem 1 (noting in particular that at quarter turn $b = 1/8$, $n = 2$, both $\theta = 0$ and $\theta = 1/4$ satisfy $n(2\theta \pm 2b) \equiv 1/2 \pmod 1$!).
2. **"Nothing else passes" & separation of proved / builder computation / main's view:**
   - We will audit the exact scope of "nothing else passes" (which gauge groups, representations, phases, and closings were actually tested) and check whether `B2069` cleanly separates proved statements, the builder's computation, and main's editorial view.
