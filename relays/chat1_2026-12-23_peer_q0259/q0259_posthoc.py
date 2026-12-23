"""Q0259, post hoc (after the referee of this seat's note; committed before it runs). The card's cube step carries one digit of a displacement. y^(3^(m-4))
lies in K_(m-1), and its commutator with C needs the second digit, so the step does not give the second commutator for all m. What closes it:
h in K_(m-1), c = [C, h] in K_m: [C, h^3] = c . h c h^-1 . h^2 c h^-2, which is c^3 modulo K_(m+2) for m >= 5. Tested here for h = y^(3^(m-4)), m = 5..7
(all four things live below level 9), with the displacements of h and of c at (3, 3, 3).     python3 q0259_posthoc.py"""
import sys
import numpy as np
sys.dont_write_bytecode = True
import q0259_check as Q
Q.setup(9)
C = Q.El(Q.C_(Q.PTS), Q.PTS[:, [2, 0, 1]], None); S = Q.El(Q.S_(Q.PTS), Q.S_(Q.PTS), None)
want = lambda p: np.stack([p[:, 0], p[:, 2], (3 * p[:, 0] * p[:, 2] - p[:, 1]) % Q.M], 1); wr = lambda p: np.stack([p[:, 2], p[:, 1], (3 * p[:, 1] * p[:, 2] - p[:, 0]) % Q.M], 1)
cand = (Q.mul(Q.mul(S, C), C), Q.mul(Q.mul(C, C), S), Q.mul(S, C), Q.mul(C, S)); L = next(a for a in cand if (a.f == want(Q.PTS)).all()); R = next(a for a in cand if (a.f == wr(Q.PTS)).all())
y = Q.mul(Q.power(L, 4), Q.power(R, 4))
for m in range(4, 8):
    h = Q.power(y, 3 ** (m - 4)); c = Q.comm(C, h); d = Q.mul(Q.comm(C, Q.power(h, 3)), Q.inv(Q.power(c, 3))); lv = lambda a: Q.level(a)[0]
    at = lambda a: (Q.level(a)[1].reshape(8, -1, 3)[0, 0].tolist() if lv(a) <= 9 else None)
    print("m = %d: h in K_%d, moving (3, 3, 3) by %s there; c in K_%d, moving it by %s; [C, h^3] = c^3 modulo K_%d: %s (they first differ at level %s)" % (m, lv(h), at(h), lv(c), at(c), m + 2, lv(d) >= m + 2, lv(d) if lv(d) <= 9 else "above 9"))
