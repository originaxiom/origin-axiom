# Three attack lines on the κ-obstruction — findings (Claude Duet relay, 2026-12-20)

**Bottom line: nothing crosses into physics.** The vacuum-energy reading of the κ-obstruction is refuted by an explicit
counterexample; the seed's selection λ* = 1 has no observable signature; and no output in the record is "better than
current physics" by the record's own accounting. 0 of 19 stands. This is a relay: no B-number, no ledger touched,
nothing claimed on main's behalf. Kill criteria were committed in `PREREGISTRATION.md` (commit a959255e) before any
script was run.

## K1 — the vacuum-energy reading: REFUTED

On the off-diagonal Fibonacci chain (bond hoppings 1 and t, no on-site energy; N = F_k up to 1597):
- κ = tr(S_A S_B S_A⁻¹ S_B⁻¹) = 2 + (t − 1/t)², independent of energy (checked to 7e−15 on a grid; κ = 4.25 at t = 0.5, 2;
  2.2025 at t = 0.8, 1.25). Control t = 1: κ = 2, band measure 4 at every level (absolutely continuous).
- Band measure shrinks at a steady ratio about 0.80–0.95 per level for every t ≠ 1 (the Cantor signature; e.g. t = 0.5:
  0.210 → 0.169 → 0.135 → 0.109 → 0.087).
- The vacuum-energy residual Σε (filled sea against its particle–hole image) is 1e−16 of Σ|ε|, and the supersymmetric
  pair H_b = QᵀQ, H_f = QQᵀ built from the same bonds gives ½Σω_b − ½Σω_f at 1e−14 of Σω_b, at every level.
All three pre-registered conditions hold for t ∈ {0.5, 0.8, 1.25, 2}.

**What this means.** A vacuum-energy sum cancels when a symmetry pairs the modes (here the chain's chiral symmetry, which
is a supersymmetry of H²). κ measures spectral type, not spectral sums, and does not see the pairing. The record's lemma
chain L0–L5 is correct mathematics with L0's notion of cancellation (absolutely continuous spectrum, i.e. transport):
κ = 2 ⟺ commuting letters ⟺ a.c. spectrum, with Sütő 1989 and Damanik–Lenz for κ > 2. Read that way it is a statement
about wave transport in a quasiperiodic medium, known since 1983–89 and observed in photonic and polariton Fibonacci
lattices. Read as vacuum energy it is false. Neither reading crosses.

## K2 — the selection λ* = 1: NO SIGNATURE

Diagonal Fibonacci Hamiltonian, 23 couplings in [0.25, 3] including λ = 1, approximants F = 610 and 987. The λ = 1 point
sits on a smooth curve for all three observables: spectral-dimension estimate (residual 0.87× the leave-one-out RMS),
total band measure (1.01×), largest gap (0.51×); threshold 3×. This matches the theorem that the spectrum's dimension is
real-analytic in λ (Damanik–Gorodetski–Yessen 2016). The trace match tr[L,R] = 3 = λ² + 2 picks a point; no observable
marks it, and no physical Fibonacci system has its coupling set by the seed.

## K3 — "better than current physics": NOT MET

- **The six charged-fermion ratios** (the record's only value-level contact): about 20 bits delivered against about 20
  discrete bits (15 searched on the data), 2 fitted and 2 hand-set continuous inputs and 2 identification sources spent;
  B1798 NEGATIVE for PASSED under the class-choosing null. Net compression ≤ 0 by the record's own count.
- **The one live empirical falsifier, P10 (TM1):** recomputed here, 0.3184 against JUNO's second release 0.3036 ± 0.0064
  (arXiv:2609.37895, fetched): +2.30σ (first release: +1.05σ). TM2 (P10′): +5.81σ, falsified as the record says. But TM1 is
  Harrison–Scott 2002 / Albright–Rodejohann 2009: the record reaches a published relation with more assumptions (Λ, the
  frame, the tensor), not a new prediction.
- **The field's own price list** (B1670, PR #1323): existing physics buys 6 of the 19 (Koide free; GST; Georgi–Jarlskog;
  the SUSY-GUT gauge relation and m_s; criticality for m_H; θ̄). The record buys 0.

## What would actually cross

1. Not κ. Both readings are closed: the true one (transport) is known physics, the vacuum one is false. A replacement
   question that is well posed: does the weave's joint action FORBID every mode-pairing symmetry of its Hamiltonian? K1
   shows the two-letter Fibonacci grammar alone does not.
2. A value: one dimensionless number the theory outputs where the accepted framework leaves it free, graded on a sealed
   card with held-out targets and a matched null (GENESIS v1.60's seven conditions). Main's THE FINAL ATTACK, Step B is
   the record's own instrument for this; its held-out CKM targets can be spent once, so this relay did not touch it.
3. Against the widened bar: any OA frame must beat B1670's six, i.e. buy a degree of freedom that Koide, GST, GJ, SUSY
   GUTs, criticality and Peccei–Quinn do not, at lower input cost.

## Files
`verification/k1_vacuum_reading.py`, `k2_lambda_star.py`, `k3_accounting.py` and their `*_out.json` (numpy only; each
runs in under a minute: `python3 -I <script> <out.json>`).
