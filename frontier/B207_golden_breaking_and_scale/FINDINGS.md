# B207 — the golden shadow's breaking lattice + the metallic scale-spectrum

**Date:** 2026-06-25. **Status:** firewall-clean MATH seeding the firewall-content push
(`speculations/S038`): two reproducible probes on the *content-side* questions — symmetry breaking and
scale — that the program had left firewalled. **No physics; nothing to `CLAIMS.md`; P1–P16 untouched.**
Ledger **V204**.

## Part 1 — symmetry breaking: the golden shadow's finite breaking lattice

The golden object's congruence shadow is `2I = SL(2,𝔽₅) = E₈` (B206). Symmetry breaking is `G→H`; computed
as pure finite-group structure:
- **`⟨RL⟩` (the metallic dynamics) is cyclic of order 10** (the 5-fold/icosahedral axis); its **normalizer in
  `2I` is the order-20 dicyclic `2D₅`** — the residual symmetry the dynamics selects.
- **`2I ⊃ 2T (=E₆)` but `2I ⊉ 2O (=E₇)`** — the icosahedral group has no octahedral subgroup (`A₅` has no
  `S₄`). So the golden shadow's finite McKay-breaking goes **`E₈ → E₆` directly, skipping `E₇`.**

**Firewall:** this is finite-group / McKay structure, **not** gauge symmetry breaking; the Lie chain
`E₈⊃E₇⊃E₆` and the finite containment `2I⊃2T` are different things (subgroup containment does not transfer
through McKay). The `E₇`-skip is a real fact about the *finite* shadow.

## Part 1b — symmetry breaking, finished: no GUT chain (an arithmetic obstruction)

Is the `E₈→E₆` branch a *family-realized* breaking chain, or just golden's internal subgroup lattice? **The
latter, decisively** — a clean arithmetic obstruction:
- **`E₆=2T=SL(2,𝔽₃)` never occurs:** `m²+4 ≡ 1 or 2 (mod 3)` for *all* m, so 3 never ramifies in the metallic
  fields.
- **`E₇=2O` never occurs:** `|2O|=48` is never `|SL(2,𝔽_p)|=p(p²−1)` (orders 6,24,120,336,…) — `2O` is not a
  congruence quotient at all.
- **Only `E₈`** occurs, hit by the `ℚ(√5)` family (m=1,4,11 — odd-index Lucas).

So the `E₈→E₆` chain is golden's **internal** lattice (`2T⊂2I`), *not* realized across the family, and the
dynamics selects `2D₅` (5-fold), not `2T`. **Verdict: NEGATIVE for a GUT-style symmetry-breaking chain — the
firewall holds.** The genuine symmetry-breaking structures remain (a) the dynamical κ=2 wall (generic, banked
B161/B162) and (b) golden's *isolated* `E₈` (B206); there is no chain between them.

## Part 2 — scale: the metallic family's dimensionless scale-spectrum

The object is scale-free → no **absolute** scale (B151 stands). Its intrinsic **dimensionless** invariants:
regulator `log λ_m` (= geodesic length/4 = entropy), dilatation `λ_m²`, conformal dimension
`Δ_m=−(ln λ_m/π)²` (B196), WRT period `P(m)` (B204). Hierarchy diagnostics (`m=1..12`):
- regulator `~ 0.91·log(m)` — **logarithmic growth**; consecutive ratio → 1; max/min ≈ 5.2 (O(1)).
- **No intrinsic exponential hierarchy.** So any large hierarchy must come from the quantization **level `N`**
  (volume conjecture `~e^{N·entropy}`) — from quantization, *not* the object's geometry. The firewall holds,
  and this **locates** where a hierarchy would enter (the level, with rate set by the entropy/volume).
- **Golden has the smallest regulator (`log φ`)** → the *least-hierarchical* / extremal point (the same
  extremality that makes it dynamically minimal and arithmetically exceptional — cf. B206).

## Part 3 — scale, computed: the metallic bundle volumes are bounded (SnapPy)

The hyperbolic volumes of the metallic once-punctured-torus bundles `RᵐLᵐ` (`= twister bundle('aᵐBᵐ')`,
m=1 = figure-eight), canonized to geometric triangulations:
- **golden (m=1) = 2.02988 = `2·v_tet`** (figure-eight = two ideal tetrahedra; the **minimal** cusped
  hyperbolic volume) — the floor.
- **silver (m=2) = 3.66386 = `v_oct`** (one regular ideal octahedron; census **m136**), exactly.
- `Vol_m` increasing and **bounded**, with an Aitken-³-accelerated numerical limit `≈ 2·v_oct = 7.32772`
  (`m→∞`); the volumes sit in `[2.03, 7.33)`, golden at the floor.

**Correction (verify-don't-trust):** an initial pass misread the volumes as growing *linearly*; canonizing to
geometric triangulations shows they **converge** (increments decay `1.63,1.15,0.76,…`).

**Correction (re-audit, 2026-06-25) — the "→ Borromean" framing was OVER-REACHED here.** B207 establishes the
*numerical* limit `≈ 2·v_oct` (an Aitken estimate, `~3·10⁻³` short at the term-counts used) and notes that
`2·v_oct = Vol(Borromean rings)` — but that is a **value coincidence**, not a derivation. The structural fact
that `RᵐLᵐ` *is* a Dehn filling of the Borromean complement is **earned in [B211 / L31](../B211_metallic_arithmetic_geometric_faces/FINDINGS.md)** by *drilling* the short core geodesics (`m`-independently → `6³₂=L6a4=t12067`, the Borromean rings complement, vol exactly `2·v_oct`). So the bounded/monotone/floor facts stand; the **identification of the limit manifold belongs to B211, not to this Aitken estimate**.

**Scale read:** the volume-conjecture exponential rate `|⟨RᵐLᵐ⟩_N| ~ e^{N·Vol_m/2π}` **saturates** (`Vol_m`
bounded by `2·v_oct`) — the object cannot supply an *unbounded* exponential rate; all unbounded scale is the
quantization **level `N`**. This *confirms and sharpens* the firewall (B151): no absolute scale, and even the
intrinsic rate is bounded. Golden = the minimal rate.

## Firewall
Finite-group structure + dimensionless invariants + hyperbolic volumes only. No scale, no gauge content, no physical-magnitude
claim; nothing to `CLAIMS.md`; P1–P16 untouched. The firewalled physics *reading* is `speculations/S038`
(one-way: S038 cites B207, never the reverse).

## Reproduction
- `python golden_breaking.py` — `2I` order spectrum, `⟨RL⟩`/normalizer (`2D₅`), the `2T`/`2O` (E₆/E₇) test.
- `python scale_spectrum.py` — the dimensionless spectrum + hierarchy diagnostics.
- `python scale_volume.py` — the metallic bundle volumes (SnapPy): golden=2 v_tet (min), silver=v_oct,
  Aitken limit → 2 v_oct.
- `tests/test_b207_golden_breaking_and_scale.py` — 3 locks (the volume lock is SnapPy-gated). 3 passed.

## Dated note, 2026-12-27 (P-318; found by the sweep of 2026-10-23, worked out again by the builder)

**"So any large hierarchy must come from the quantization level N" says more than Part 2 shows.** What is shown is that the regulator grows like the logarithm of m and that the volumes stay
bounded. That N is the only other source is not shown, and the record has another since: ratios that go by the height of a modulus, which enters an exponent (B1656, B1720). The sentence
is to be read as: *not from the regulator, and not from the volume.*
