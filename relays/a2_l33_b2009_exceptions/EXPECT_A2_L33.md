# Card A2-L33 — Pre-Registered Blind Expectations (M91, 0 of 19)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-02`
- **Blind Discipline:** Committed **prior** to writing/running our standalone blind script `a2_l33_blind.py` and **prior** to opening `B2025`'s dated note, `exceptions.py`, or `exceptions_run.txt`. Only `M91`, `B2009`'s `FINDINGS.md`, and our own prior `a2_l32_out.json` orbit list were consulted.
- **No Claim Card:** Blind second computation and relay report only (per `M91` and `M87` item 3). Strictly `0 of 19`.

## 1. Orbit Population & Exact Definitions (from `M91` and `B2009`)
- **Target orbits:**
  1. All **`8` orbits in category `(a)`** at mod 27 (`2` orbits of size `72`) and mod 81 (`6` orbits of size `648`), verified in `A2-L32`.
  2. **Every orbit at mod 27 and mod 81** where the order-6 character $\rho$ ($C \mapsto \omega_3$, $\sigma \mapsto -1$) factors through $G_O = \langle C|_O, \sigma|_O \rangle$, $\psi = \rho|_S$ has order `3`, and `fix_C = 0`:
     - From `A2-L32` (`|O| <= 2400`): **`3` orbits at mod 27** (size `72`, leaf `18`) and **`36` orbits at mod 81** (`27` of size `72` + `9` of size `648`).
     - In addition, we will scan the `63` mod-81 orbits of size `> 2400` to verify whether any of them also satisfy `(factors = True, |psi| = 3, fix_C = 0)`, and include any that do.
- **Quantities computed via compiled `libgap` on each orbit $O$:**
  - $G = \langle C|_O, \sigma|_O \rangle$, point stabilizer $S = \mathrm{Stab}_G(x_0)$ (for $x_0 = \text{first orbit point}$; all point stabilizers are conjugate in $G$ since $G$ acts transitively on $O$), $|G|$, $|S| = |G| / |O|$.
  - Whether $S$ is conjugate in $G$ to $\langle C|_O \rangle$ (`IsConjugate(G, S, Subgroup(G, [gC]))`).
  - Exact irreducible character table $\mathrm{Irr}(G)$ in GAP: for each $\chi \in \mathrm{Irr}(G)$,
    - $m(\chi) = \langle \chi|_S, \mathbf{1}_S \rangle_S$,
    - $m'(\chi) = \langle \chi|_S, \psi \rangle_S$ where $\psi = \rho|_S$ ($\rho(C) = \omega_3$, $\rho(\sigma) = -1$),
    - $d_{\text{neu}}(\chi) = \langle \chi|_{\langle C \rangle}, \mathbf{1}_{\langle C \rangle} \rangle_{\langle C \rangle}$ (neutral dimension).
  - Exception multiset $E(O) = \{(\deg \chi, m(\chi), m'(\chi), d_{\text{neu}}(\chi)) : m(\chi) \ne m'(\chi)\}$, count of exceptions $|E(O)|$, count with $d_{\text{neu}} > 0$, weighted sum $\sum (m - m') d_{\text{neu}}$ (must equal `fix_C` identically by Frobenius reciprocity!), and exact equality check against **`B2009`'s six**:
    `[(1,1,0,1), (1,1,0,1), (1,0,1,0), (1,0,1,0), (2,0,1,0), (2,1,0,1)]`.

## 2. Pre-Committed Expectations & Disagreement Criteria
- **Expectation E1 (The `8` `(a)` orbits):**
  - On all `2` mod-27 (`size 72`) and all `6` mod-81 (`size 648`) orbits in category `(a)`: we expect $|G| = 216$ (mod 27) and $|G| = 1,944$ (mod 81), $|S| = 3$, **`S` conjugate to `<C>` = `True`**, and exact exception multiset **`== B2009's six`** (`6` exceptions, `3` with `d_neu > 0`, $\sum (m - m') d_{\text{neu}} = 3$).
- **Expectation E2 (The `3 + 36` orbits with `factors = True, |psi| = 3, fix_C = 0`):**
  - Since `fix_C = 0`, $C$ fixes no point of $O$, so $S$ can **never** contain a conjugate of $C$, hence **`S` conjugate to `<C>` = `False`** on 100% of these orbits.
  - Because $\sum (m - m') d_{\text{neu}} = \mathrm{fix}(C) = 0$ (whereas B2009's six sum to $+3$), **none** of these orbits can have B2009's six exceptions (`is_b2009_six = False` on 100% of them). Specifically, we expect both positive (`m > m'`) and negative (`m < m'`) neutral-dimension exceptions (including higher-degree irreducibles where $\chi|_S$ disagrees with $\chi|_{\langle C \rangle}$), explaining directly via B2009's Frobenius reciprocity why these orbits do not halve even when $G \cong G_3$ (`|G| = 216, |S| = 3`)!
- **Expectation E3 (Coincidence test):**
  - We predict **0 orbits** where `"S conjugate to <C>"` and `"the exceptions are B2009's six"` come apart across all tested orbits at mod 27 and mod 81 — and will explicitly report ANY orbit where they diverge (or where `|G|` is larger than `216`/`1,944`, or where any `> 2400` orbit qualifies).
- **Disagreement Criterion:** Any orbit where `S_conj_C != is_b2009_six`, any exception profile differing from `B2025`'s dated note once opened after commit, or any discrepancy in `|G|`, `|S|`, exception counts, or neutral dimensions will be reported verbatim.

0 of 19.
