#!/usr/bin/env python3
"""Post hoc, outside the verdict of PEER_Q0081: the spin-odd sector read as a star of six torus wavevectors.

Run 1 of q0081_check.py found L^18 R^18, the half-period translation (a, b) -> (a + 9, b + 9), not central in G_81,
and its odd sector not invariant (S2 false as read). The card's visible text speaks of six wavevectors (masked here),
sent by q_L = (q_1, q_1 - q_2) and q_R = (q_2 - q_1, q_2), with weights exp(-i phi q_#): that is how L and R act on
torus characters through the affine formulas S3 confirmed (constants c_L = c_R = 1). This seat read the sector, after
seeing S2 fail, as the span of the characters chi_q (q in the star {(0, +-k), (+-k, 0), +-(k, k)}, which those maps
close up) on both sheets, with phi = pi k / 9. It then checks the Bloch identity of this seat's copy of Q0064, where it
was visible: det(mu I_6 - W_+^2(phi)) = (mu - 1)^2 (mu^2 - (1 + 4 cos phi) mu + 4)^2. W_+ is built from the point maps
on O_81 directly, not from the card's masked matrices. Reuses q0081_check.py's code, unchanged.

THE CONDITION, written before this script was run (post hoc, as above). The star reading holds if and only if:
  H1. For k = 1, ..., 8, the span of the twelve functions chi_q on sheet s (s = 0, 1; q in the star of k) is invariant
      under W_+ (defect below 1e-10), and the characteristic polynomial of W_+^2 on the sheet-0 functions equals
      (mu - 1)^2 (mu^2 - (1 + 4 cos phi) mu + 4)^2 with phi = pi k / 9, each coefficient within 1e-8.
  H2. At k = 1 (phi = pi/9, M = 9), the largest eigenvalue modulus of W_+ on that span is 1.915298165 within 1e-8.
Information lines: each star vector's sign under (a, b) -> (a + 9, b + 9).

    python3 relays/chat1_2026-11-29_peer_q0081/q0081_posthoc.py            # exits 0, prints the result
    python3 relays/chat1_2026-11-29_peer_q0081/q0081_posthoc.py --control  # 1 + 2 cos phi for 1 + 4 cos phi; exits 1
"""
import cmath
import math
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import q0081_check as Q  # noqa: E402  (this seat's own script, unchanged)

CONTROL = "--control" in sys.argv


def coordinates():
    r0 = (3, 3, 3)
    r1 = Q.L_(r0)
    L2, R2 = Q.power(Q.LP, 2), Q.power(Q.RP, 2)
    co = {}
    for par, r in ((0, r0), (1, r1)):
        for a in range(18):
            for b in range(18):
                p = Q.power(L2, a)[Q.power(R2, b)[Q.IDX[r]]]
                co[p] = (par, a, b)
    return co


def main():
    n = len(Q.PTS)
    co = coordinates()
    W = np.zeros((n, n))
    for i in range(n):
        W[i, Q.LP[i]] += 1
        W[i, Q.RP[i]] += 1
    ok1, top1 = True, None
    for k in range(1, 9):
        star = [(0, k), (0, -k), (k, 0), (-k, 0), (k, k), (-k, -k)]
        cols = []
        for s in (0, 1):
            for q in star:
                f = np.zeros(n, dtype=complex)
                for p, (par, a, b) in co.items():
                    if par == s:
                        f[p] = cmath.exp(2j * math.pi * (q[0] * a + q[1] * b) / 18)
                cols.append(f / np.linalg.norm(f))
        B = np.array(cols).T
        A = np.linalg.lstsq(B, W @ B, rcond=None)[0]
        defect = float(np.max(np.abs(W @ B - B @ A)))
        A2 = A @ A
        blk = A2[:6, :6]                                    # sheet-0 functions to sheet-0 functions
        phi = math.pi * k / 9
        cc = 2 if CONTROL else 4                            # wrong on purpose in the control: 1 + 2 cos phi
        quad = np.poly1d([1, -(1 + cc * math.cos(phi)), 4])
        target = np.poly1d([1, -1]) ** 2 * quad ** 2
        got = np.poly(blk)
        err = float(np.max(np.abs(got - target.coeffs)))
        good = defect < 1e-10 and err < 1e-8 and float(np.max(np.abs(A2[:6, 6:]))) < 1e-10
        ok1 = ok1 and good
        lam = float(np.max(np.abs(np.linalg.eigvals(A))))
        if k == 1:
            top1 = lam
        signs = [(-1) ** ((q[0] + q[1]) % 2) for q in star]
        print("  k = %d (phi = pi %d/9): invariance defect %.1e, char-poly error %.1e, top modulus %.10f; signs under "
              "(9, 9): %s" % (k, k, defect, err, lam, signs), flush=True)
    c = 1 + 4 * math.cos(math.pi / 9)
    mu = (c + math.sqrt(c * c - 16)) / 2
    ok2 = top1 is not None and abs(top1 - 1.915298165) < 1e-8 and abs(top1 - math.sqrt(mu)) < 1e-8
    ok = ok1 and ok2
    print("POST HOC: H1 %s, H2 %s (top at k = 1 %.10f, sqrt(mu_+(pi/9)) %.10f); the star reading holds: %s"
          % (ok1, ok2, top1, math.sqrt(mu), ok))
    if CONTROL:
        return 1 if not ok else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
