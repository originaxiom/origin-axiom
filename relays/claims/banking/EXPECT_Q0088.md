# Expectation, Q0088 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0088.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 4c3c3adc167c),
read alone as M71 allows: the claim card only, with its queue record.

This seat will compute, with its own code (relays/claims/banking/q0088_own.py):
- exactly over Z: the 240 doubled E_8 roots (112 D_8, 128 spinor with even minus count); q = r_6 + r_7 + r_8; |F| for q = -1
  (expected 48); the values q(r_H) for which r_H + r_a + r_b = 0 has solutions with r_a, r_b in F (expected [2]); |H_all| (30);
  the ordered pairs (r_a, r_b) in F^2 with -(r_a + r_b) a root (expected 480); H_+ under +P_5 (expected [12, 18]) and the
  pairs onto H_+ (expected 192); 6Y on H_+: H_u (+3, 6 roots) and H_d (-3, 6 roots) with the same family weights
  {(2,0,0), (0,2,0), (0,0,2)}; the matter pairs' 6Y on each: Q u^c (+1, -4) onto H_u only, Q d^c (+1, +2) and L e^c (-3, +6)
  onto H_d;
- at tau = 0.25 + 1.35 i: min |m tau - n|^2 over (m, n) != (0, 0) (> 0.5); with 50-digit mpmath, E_2^(2)(-1/(2 tau)) +
  2 tau^2 E_2^(2)(tau) (< 1e-40); the Szego kernel's oddness |S(z; -p) + S(-z; p)| (< 1e-44) and the swap
  (Y(-p), Y(p)) -> (-Y(p), -Y(-p)) under (z, w) -> (-z, -w), at points this seat chooses (the card names none).
Not computed: det(-i[H_u, H_d]) and the 12 Haar scramblings, whose matrices and points the card does not state; neither is in
its list of what would make it fail.
Failing control: q = r_6 + r_7 - r_8, which must change the counts [480, 192], exit 1.
Expected verdict: ACCEPT if the listed outcomes reproduce.
