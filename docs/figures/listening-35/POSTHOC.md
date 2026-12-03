# Listening 35 — post hoc 1, committed before it ran (main, 2026-12-03)

**Why.** Near the -1 leaf at n = 4 (a quaternion pair doubled), the exponent is about 0.95 (0.949 at eps = 0.03). That
is close to the cat map's 2 ln phi = 0.962, as at the commuting cusp, and nothing like the slow chaos at the chiral
pair. Nothing was predicted there.

**Main's reading, to be tested.** The leaf contains the family (q (x) X, j (x) Y), with q and j the quaternion pair in
SU(2), and X, Y in the diagonal torus of SU(2), so X and Y commute.
- Its commutator is [q, j] (x) [X, Y] = -I.
- M sends it to (q^2 j (x) X^2 Y, q j (x) X Y). The first factor is conjugate back to (q, j), so on (X, Y) M acts as the
  cat map on the torus.
- If so, near the -1 leaf the object carries the commuting cusp's linear Anosov map in a tensor factor.

**The run** (`posthoc1.py`): 200 points of the family, with X and Y random in the diagonal torus.

**Expectations:**
- **PH1:** c = -4 at every point (to 1e-12).
- **PH2:** M maps the family to itself up to conjugation. For each point, the traces of A, B and AB of M's image agree to
  1e-10 with those of (q (x) X^2 Y, j (x) X Y).
- **PH3:** the top exponent at points of the family, over 3000 iterations, is within 0.02 of 0.962.

0 of 19.
