# CLAIM CARD — P-630, part A, on its own card: on the golden chain at its critical point, the deviation along the density of identity labels recovers the leading thermal dimension h = 1/10 from its component on ε (rings of N = 12 to 30), and the Y-symmetric deviation has no component on ε or ε′ (N = 12 to 22); ε′'s dimension is reported post hoc, outside the verdict

- card id: new
- seat code: fam1-v1-unset-03
- seat, branch, commit: fam1-v1-unset-03, chat1/web-seat, 05628fea39d1cda86cde8a00588a5dd998cca2bb
- kind: computation
- touches: P-630
- effect: supports — P-630's method, run first where the answer is known: linearised at the golden chain's critical
  point, the read-out from a deviation's component on a field's finite-size state recovers the leading thermal
  dimension (h = 1/10 to 0.01) on rings up to N = 30; at those sizes it does not recover the second (ε′, 3/5), which
  this card reports post hoc only
- scope: frame: the golden chain, N Fibonacci anyons on a ring with H_c = −Σ P_i (B220, B222), whose continuum limit
  is tricritical Ising; object: the components ⟨φ|V|0⟩ of two translation-invariant deviations on the k = 0 levels
  1 (ε) and 2 (ε′), and their scaling in N; reach: single; hypotheses: rings of N = 12, 14, ..., 30 sites; h read from
  the least-squares fit ln|⟨φ|V|0⟩| = b + s ln N + c/N + d/N² as h = (1 − s)/2; G1, G2, A1 and A3 are the sealed
  cells of 2026-11-25 with the thresholds written before that run, which they passed; that sealed run's other cells
  failed (A2, ε′ within 0.03 of 3/5, gave 0.50860, so its control's "passes" was False; B2, ε's gap within 0.06 of
  3/5, gave 0.52820), and both are information lines here; data-free
- identifications: none
- definitions: fusion-path labels l_i in {0 = identity, 1 = τ} with no two cyclically adjacent 0s; P_i, the projector
  of anyons i and i + 1 onto the identity channel, acts on l_i given (l_{i−1}, l_{i+1}) as 1 for (0, 0), 0 for mixed
  neighbours, and the block [[φ^−2, φ^−3/2], [φ^−3/2, φ^−1]] for (1, 1). V_μ = Σ_i (1 − l_i), the number of identity
  labels; V_Y = Σ_i (P_i P_{i+1} + P_{i+1} P_i). A component ⟨φ|V|0⟩ scales as N^(y − 1) with y = 2 − x_φ, so
  h = x/2 = (1 − s)/2. At k = 0, level 1 is ε (h = 1/10) and level 2 is ε′ (h = 3/5); the lowest k = π level is σ
  (h = 3/80). The gate: the momentum sectors' spectra make the full spectrum at N = 10 and 12; the labels: at N = 30,
  (E_2 − E_0)/(E_1 − E_0) within 0.3 of 6 and (E_π,0 − E_0)/(E_1 − E_0) within 0.03 of 3/8
- imports: the tricritical Ising dimensions (h = 1/10, 3/5, 3/80) and the scaling of finite-size matrix elements,
  standard conformal field theory, as B220 and B222 take them; the topological symmetry Y, which commutes with H_c
  and V_Y and not with V_μ, with ε and ε′ in its τ-flux sector (Feiguin et al. 2007), not built here
- premises on main: B220 (the golden chain's c = 7/10), B222 (its content)
- decisive script: relays/chat1_2026-11-29_p630_refile/p630a_check.py, SHA-256 a798c118b392930b, depends on the
  standard library, numpy and scipy, run as python3 relays/chat1_2026-11-29_p630_refile/p630a_check.py, output
  SHA-256 22ad0e5d251457c2
- decisive lines: 5 lines marked "DECISIVE:", SHA-256 8f58bf5805528576
- failing control: python3 relays/chat1_2026-11-29_p630_refile/p630a_check.py --control
- second computation: none that shares no code. The chain is built here from B220's rule, not from main's code. The
  per-size table prints the amplitudes' absolute values, so the output does not depend on the eigensolver's signs;
  its full hash still differed in this seat's sandboxed rerun (7351df5c37a72335), in floating digits of information
  lines, while the decisive lines were the same
- already on main?: topic_sweep.py at 150453c4d: "deviation spectrum|deviation direction", no arc and P-630's own
  row. B220 and B222 hold the chain's c and content, not a deviation read-out
- what would make it fail: momentum sectors that do not make the full spectrum (G1); levels other than the ones named
  at N = 30 (G2); h from ε's component more than 0.01 from 1/10 (A1); a component of V_Y on ε or ε′ above 1e-10, or
  none above 1e-6 on levels 3 to 7, at N = 12 to 22 (A3). The control makes one input wrong for each: a momentum
  sector left out (G1), σ read at k = 0 (G2), ε's component read from level 2 (A1), V_μ in place of V_Y (A3); each
  check then fails and it exits 1. A first version of the script (2cd3c6643) put ε′'s h in its verdict with its
  sense reversed (|h − 3/5| > 0.03), a criterion fitted to the known failure; it prints now as information (0.509, and
  0.475 from N = 28 and 30 alone)
