# Pre-registration — three attack lines on the κ-obstruction (Claude Duet relay, 2026-12-20)

Written and committed before any computation below was run. This is a relay for main to harvest or reject;
it carries no B-number, changes no ledger and claims nothing on main's behalf.

The question as the owner put it: how does Origin Axiom give physical reality? The record's own single crossing
candidate is the κ-obstruction: is κ = tr[A,B] the obstruction to a real physical cancellation (vacuum energy)?
The owner widened the bar (2026-12-20): assumptions and a few inputs are allowed, as long as the derivation is
nontrivial and does better than current physics, i.e. fewer free inputs than outputs, or a prediction current
physics does not make, surviving the null and look-elsewhere tests the record uses.

## K1 — the vacuum-energy reading of the κ-obstruction

**Claim under test.** "κ ≠ 2 obstructs exact cancellation of the vacuum (zero-point) energy."
The record's lemma chain (L0–L5) defines cancellation as absolutely continuous spectrum (perfect destructive
interference of backscattering). Vacuum-energy cancellation in physics is a statement about a spectral SUM
(Σ ω_bosons − Σ ω_fermions, or Σ ε over a filled sea), not about spectral TYPE. K1 tests whether the two coincide.

**Instrument.** Two lattice systems built from the Fibonacci word, N = F_k sites, k up to 17:
- (a) the off-diagonal Fibonacci chain, hoppings t_A = 1, t_B = t ∈ {0.5, 0.8, 1.25, 2}, zero on-site energy
  (a bipartite chain, realised experimentally in photonic waveguide arrays);
- (b) a supersymmetric pair H_b = QᵀQ, H_f = QQᵀ with Q bidiagonal, entries q_A = 1, q_B = q ∈ {0.5, 2}.
For each: κ(E) = tr(T_A T_B T_A⁻¹ T_B⁻¹) from the substitution's transfer matrices at energies inside the spectrum;
the total band measure of the periodic approximants as k grows; and the vacuum-energy residual
(a) Σ_all ε_i (the filled sea relative to its particle–hole image), (b) ½Σ√eig(H_b) − ½Σ√eig(H_f).

**Kill criterion (fixed now).** The vacuum-energy reading is REFUTED if, for some parameter choice, all three hold:
(i) |κ(E) − 2| > 0.1 at every sampled spectral energy; (ii) total band measure decreases monotonically over the
last five approximants (the Cantor signature); (iii) |residual| / Σ|ε| < 1e−10 at every k.
It SURVIVES if no tested choice meets (i)–(iii), i.e. if κ ≠ 2 forces a nonzero residual.

## K2 — does the seed's selection λ* = 1 (I = 1/4) carry a physical signature?

**Claim under test.** The record's L4: matching tr[L,R] = 3 to the Fibonacci Hamiltonian's tr[T_A,T_B] = λ² + 2
forces λ* = 1. For this to be physics, λ = 1 must be observable as special, not just a point on a curve.

**Instrument.** The diagonal Fibonacci Hamiltonian, λ on a grid of 23 points in [0.25, 3.0] including 1.0.
Observables: (O1) the spectral dimension estimate s_k(λ), the root of Σ_bands w_i^s(level k) = Σ_bands w_i^s(level k+1),
k = 13→14; (O2) the total band measure at k = 15; (O3) the largest gap width at k = 15.

**Kill criterion (fixed now).** Fit each observable on the grid excluding λ = 1 with a cubic smoothing spline in
log λ (equivalently a degree-5 polynomial); the selection has NO SIGNATURE if, for every observable, the residual of
the λ = 1 point from the fit is below 3× the RMS of the leave-one-out residuals at the other points. It has a
signature if any observable's λ = 1 residual exceeds that. (Literature expectation, stated before computing:
dim σ_λ is real-analytic in λ on (0, ∞) — Damanik, Gorodetski, Yessen, Invent. Math. 2016 — so a kill is expected.)

## K3 — is there any route, inside the record, that is "better than current physics"?

**Claim under test.** Some OA output buys more of the nineteen (or a prediction outside them) than it spends.

**Instrument.** An accounting, no new data looked at in any of main's sealed frames (deliberately: running main's
final-attack frame here would spend its held-out CKM targets, which main's rules allow to be spent once):
- the record's own scoreboard for the six charged-fermion ratios (GENESIS §7, THE_PROGRAMME_SO_FAR §7.2);
- the record's one live empirical falsifier, P10 (TM1: sin²θ₁₂ = 1 − 2/(3cos²θ₁₃)): its literature status and its
  current pull, recomputed here from the published global fit and the latest reactor result I can source;
- the field's own price list, B1670 on PR #1323 (six of the nineteen bought by existing physics).

**Kill criterion (fixed now).** "Better than current physics" is NOT MET if (i) every OA value output costs at least
as many inputs (discrete bits counted at log₂ of the menu, continuous fits counted one each) as it delivers, AND
(ii) every OA prediction outside the nineteen is a relation already published before the record derived it.
It is MET if any OA output has net positive compression under the record's own null, or any prediction is new.

## Out of scope, stated so nothing is quietly dropped
- A cosmological-constant numerology scan: the record killed its CC formula by null testing (60% of random
  constants match equally well); nothing here reopens that.
- Main's THE FINAL ATTACK, Step B: sealed and owned by main; not touched.
