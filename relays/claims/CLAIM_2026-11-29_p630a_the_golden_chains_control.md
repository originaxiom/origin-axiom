# CLAIM CARD — P-630, part A, on its own card: on the golden chain at its critical point, the deviation along the density of identity labels recovers the leading thermal dimension h = 1/10 from its component on ε, and, on rings up to N = 30, does not recover ε′'s h = 3/5 (it gives 0.509); the Y-symmetric deviation has no component on either

- card id: new
- seat code: fam1-v1-unset-03
- seat, branch, commit: fam1-v1-unset-03, chat1/web-seat, 1915d961b7442c33d9d942a96535f552fda66068
- kind: computation
- touches: P-630
- effect: conditions — P-630's method, run first where the answer is known: linearised at a critical point, a
  deviation's component on a field's finite-size state recovers the leading thermal dimension (h = 1/10 to 0.01) and,
  on rings up to N = 30, not the second (ε′, h = 3/5: 0.509), so at these sizes the method is shown to work for the
  leading exponent only
- scope: frame: the golden chain, N Fibonacci anyons on a ring with H_c = −Σ P_i (B220, B222), whose continuum limit
  is tricritical Ising; object: the components ⟨φ|V|0⟩ of two translation-invariant deviations on the k = 0 levels
  1 (ε) and 2 (ε′), and their scaling in N; reach: single; hypotheses: rings of N = 12, 14, ..., 30 sites; h read from
  the least-squares fit ln|⟨φ|V|0⟩| = b + s ln N + c/N + d/N² as h = (1 − s)/2; the criteria were written in the
  script's docstring and committed (2cd3c6643) before its run, by a seat that knew the returned card's sealed outputs
  (A1 0.09993; A2 0.50860, which missed its expectation |h − 3/5| ≤ 0.03), and A2 now states the returned card's
  claim, that 3/5 is not recovered; nothing is compared with data
- identifications: none
- definitions: fusion-path labels l_i in {0 = identity, 1 = τ} with no two cyclically adjacent 0s; P_i, the projector
  of anyons i and i + 1 onto the identity channel, acts on l_i given (l_{i−1}, l_{i+1}) as 1 for (0, 0), 0 for mixed
  neighbours, and the block [[φ^−2, φ^−3/2], [φ^−3/2, φ^−1]] for (1, 1). V_μ = Σ_i (1 − l_i), the number of identity
  labels, which does not commute with the topological symmetry Y; V_Y = Σ_i (P_i P_{i+1} + P_{i+1} P_i), which does.
  A component ⟨φ|V|0⟩ grows as N^(y − 1) with y = 2 − x_φ, so h = x/2 = (1 − s)/2. At k = 0, level 1 is ε (h = 1/10)
  and level 2 is ε′ (h = 3/5); the lowest k = π level is σ (h = 3/80). The gate: the momentum sectors' spectra make
  the full spectrum at N = 10 and 12; the labels: at N = 30, (E_2 − E_0)/(E_1 − E_0) within 0.3 of 6 and
  (E_π,0 − E_0)/(E_1 − E_0) within 0.03 of 3/8
- imports: the tricritical Ising dimensions (h = 1/10, 3/5, 3/80) and the scaling of finite-size matrix elements,
  standard conformal field theory, as B220 and B222 take them
- premises on main: B220 (the golden chain's c = 7/10), B222 (its content)
- decisive script: relays/chat1_2026-11-29_p630_refile/p630a_check.py, SHA-256 954c5731172b2b95, depends on the
  standard library, numpy and scipy, run as python3 relays/chat1_2026-11-29_p630_refile/p630a_check.py, output
  SHA-256 f499f318dd4438ce
- decisive lines: 6 lines marked "DECISIVE:", SHA-256 935f8b96accd9c4e
- failing control: python3 relays/chat1_2026-11-29_p630_refile/p630a_check.py --control
- second computation: none that shares no code. The chain is built here from B220's rule, not from main's code; the
  size map's two readings (σ's gap h = 0.09957, ε's gap h = 0.52820) are printed as information. The full output's
  hash differs from run to run: the Lanczos start vector is random, so the printed amplitudes' signs vary; the
  decisive lines take absolute values, print h to three decimals, and were the same in the sandbox's rerun
- already on main?: topic_sweep.py at 150453c4d: "deviation spectrum|deviation direction", no arc and P-630's own
  row. B220 and B222 hold the chain's c and content, not a deviation read-out
- what would make it fail: momentum sectors that do not make the full spectrum (G1); levels other than the ones named
  at N = 30 (G2); h from ε's component more than 0.01 from 1/10 (A1); h from ε′'s within 0.03 of 3/5 at N up to 30
  (A2); a component of V_Y on ε or ε′ above 1e-10, or none above 1e-6 on levels 3 to 7, at N = 12 to 22 (A3). The
  control makes one input wrong for each: a momentum sector left out (G1), σ read at k = 0 (G2), ε's component read
  from level 2 (A1), ε′'s amplitudes replaced by an exact N^(−1/5) sequence, the scaling h = 3/5 gives (A2), and V_μ
  in place of V_Y (A3); each check then fails and it exits 1
