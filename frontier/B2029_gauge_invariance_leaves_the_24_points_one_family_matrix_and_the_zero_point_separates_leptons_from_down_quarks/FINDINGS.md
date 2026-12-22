# B2029 — Gauge invariance leaves the 24 points one family matrix; the zero point has a finite coupling of the same law, and with it leptons and down quarks separate, at the price of one free weight

**Verdict: PROVED for its checks** (part 1 exact for every symbol on the 24 points; parts 2 and 3 to 2e-15 at two base points
and their images under T and S, in both Higgs readings; data-free). Main, 2026-12-22. It resumes P-866's open item, the join
of B1953's operator with B1951's gauge group, where the line stopped on 2026-11-17. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /zero point|gauge[- ]invariant part|Haar average|phase[- ]point|lepton.*copy|identity component/: 8 of 1769 arcs on main match (NEGATIVE 2, PROVED 6); 5 register rows match (DONE 1, QUEUED 4)`.
- **What the record already holds:**
  - **B1953:** O(τ) = Σ ζ^(−ab) Y(τ, w) ⊗ D(w) over the 24 points of order 5 is covariant, splits 3 + 2, and has one
    component along hypercharge, F = Σ ζ^(−ab) Y(τ, w), with tr O₃ = F/2 and tr O₂ = −F/2.
  - **B1951, B1952, B1955:** the 3 + 2 split's group, one generation under counted bits, and the up sector's state.
  - **B1934, B1942, B1943, B1949, B1962:** leptons copy the down sector wherever the level divides 5.
- **What is new:** the consequence of the two trace lines for the couplings a gauge-invariant reading keeps; the coupling at
  w = 0 and its law; and that covariance leaves the zero point's weight free.
- **The literature:** the average over a group's centraliser block is Schur's lemma. The ratio −2 to 3 is the known Clebsch
  factor of an SU(5) coupling with one adjoint insertion on the five. Nothing here is new as group theory.

## The result (`verification/zero_point.py`; expectations hashed before the exact run, sha256 8d8ee2d399054acd)

G = S(U(3) × U(2)) is the centraliser of the parity on W = ℂ⁵. The part of an operator on families ⊗ W that G leaves alone is
Y₃ ⊗ P₃ + Y₂ ⊗ P₂.

**1. On the 24 points there is one family matrix.** For every w ≠ 0, tr D(w) = 0 and tr(D(w)P) = 1. So for any family-valued
symbol y(w) on the 24 points, Y₃ = F/6 and Y₂ = −F/4, with F = Σ y(w). **Y₂ = −(3/2)·Y₃, whatever the couplings are.** The two
blocks have the same mass ratios, generation by generation. No choice of point, average, weight on the 24, Higgs direction or end
changes this. On frame C's coupling the invariant part is 1.2 to 3.9 % of the operator's square.

**2. The zero point has a coupling, and it obeys the same law.** The frame's rule sets a channel to zero where it vanishes, and
evaluates at w = 0; the coupling near zero tends to that value linearly (0.6 % away at 1/200, 0.05 % at 1/2000).

| expectation | result |
|---|---|
| X1, the ratio −3/2 on the 24 points | HOLDS, 2e-15 |
| X2, Y(γτ, 0) = c φ U_L Y(τ, 0) U_R† with the 24 points' own unitaries and modulus, γ = T, S | HOLDS, 2e-15 |
| X3, with the zero point at weight 1 the two blocks' ratios agree at τ, τ + 1, −1/τ, and differ from each other | HOLDS, 6e-16; they differ by at least 0.087 |
| X4, the zero point's phase is the phase table's constant | HOLDS, 3e-16 |
| X5, covariance does not fix the zero point's weight (weight 2 passes too) | HOLDS, 2e-16 |

**3. With it the two blocks separate.** With weight κ, Y₃ = κ·A + F/6 and Y₂ = κ·A − F/4, A = Y(τ, 0). The frame's outputs at
κ = 1, printed and not compared:

| base point, reading | the 3 | the 2 | the zero point alone |
|---|---|---|---|
| 0.13 + 1.7i, S | 1, 0.0896, 0.000003 | 1, 0.2379, 0.0245 | 1, 0.0968, 0.00024 |
| 0.13 + 1.7i, S̃ | 1, 0.2418, 0.0053 | 1, 0.2821, 0.0958 | 1, 0.2333, 0.0217 |
| 0.31 + 1.2i, S | 1, 0.4365, 0.00002 | 1, 0.5571, 0.0371 | 1, 0.4524, 0.0008 |
| 0.31 + 1.2i, S̃ | 1, 0.6510, 0.0039 | 1, 0.5640, 0.0432 | 1, 0.6331, 0.0151 |

## What it means

- **"Leptons copy down quarks" is a theorem of the 24 points, not a fault of a choice.** The record met it as a property of
  lines, levels, frames and readings. Under this gauge group it holds for anything built on the 24 points alone.
- **One thing separates them: the trace part,** which only the zero point supplies.
- **The price is one complex number, κ.** The modular group moves the 24 points among themselves and keeps the zero point, so
  covariance says nothing about their relative weight. κ = 1 is what "all 25 points alike" gives; that is a rule one may state,
  not a result. Until something fixes it, this step trades a wrong relation for a new choice.

## Not claimed

- That the 3 is the down quarks and the 2 the leptons. It is the reading of B1951's dictionary, which rests on counted bits.
- That the invariant part is the physical coupling. The rest of the operator is not gauge invariant under G; what it is, if
  the reading holds, is open.
- Anything for the up sector, whose operator on W is not covariant at level 5 (B1953).
- Any size: τ, the Higgs reading and the end remain, and κ is added.
- The law at points other than the two base points and their images.
- Any comparison with data. The two base points are B1953's; none was scanned.

## What it leaves

1. An independent computation, by another family (asked of the web seat, M120).
2. κ: is there a rule inside the object that fixes it, stated before it is computed?
3. The up sector on the same structure.
