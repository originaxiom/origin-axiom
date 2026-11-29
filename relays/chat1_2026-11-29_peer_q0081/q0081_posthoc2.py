#!/usr/bin/env python3
"""Post hoc, outside the verdict of PEER_Q0081: is any part of the card's spin-odd description true as written?

The card's effect line places B1997's rate "in the half-period translation-odd Fourier sector", and its definitions
line calls the translation central. q0081_check.py found L^18 R^18 = (a, b) -> (a + 9, b + 9) not central and its odd
sector not invariant (S2), and q0081_posthoc.py found the rate on a star of six wavevectors that is not odd under it.
The cold referee read of the note then reported, from its own scratch code, that the centre of G_81 is trivial and
that the eigenspace of W_+ at 1.9152981647 holds no vector odd under L^18 R^18. This script checks both, in this
seat's own code, reusing q0081_check.py unchanged. By hand (in the note): q_L = (q_1, q_1 - q_2) has the parity of q_2
and q_R = (q_2 - q_1, q_2) that of q_1, so no wavevector set closed under both is odd under any half-period
translation.

THE CONDITION, written before this script was run (post hoc, as above). The referee's two facts hold if and only if:
  H5. The centre of G_81 is trivial (order 1).
  H6. The eigenvalues of W_+ on l^2(O_81) of modulus 1.9152981647 (within 1e-8) span a space E, and no non-zero
      vector of E is odd under z = L^18 R^18: the projection of E onto the z-even functions is injective (its least
      singular value above 1e-6).
Information lines: dim E, and the singular values of that projection.

    python3 relays/chat1_2026-11-29_peer_q0081/q0081_posthoc2.py            # exits 0, prints the result
    python3 relays/chat1_2026-11-29_peer_q0081/q0081_posthoc2.py --control  # L alone; 1.5 for the modulus; exits 1
"""
import math
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import q0081_check as Q  # noqa: E402  (this seat's own script, unchanged)
from sympy.combinatorics import Permutation, PermutationGroup  # noqa: E402

CONTROL = "--control" in sys.argv


def main():
    n = len(Q.PTS)
    gens = [Q.LP] if CONTROL else [Q.LP, Q.RP]                 # wrong on purpose in the control: L alone
    G = PermutationGroup([Permutation(g) for g in gens])
    centre = G.center().order()
    h5 = centre == 1
    W = np.zeros((n, n))
    for i in range(n):
        W[i, Q.LP[i]] += 1
        W[i, Q.RP[i]] += 1
    ev, V = np.linalg.eig(W)
    target = 1.5 if CONTROL else 1.9152981647                    # wrong on purpose in the control: 1.5
    sel = np.abs(np.abs(ev) - target) < 1e-8
    E = V[:, sel]
    Q_, _ = np.linalg.qr(E)
    z = Q.compose(Q.power(Q.LP, 18), Q.power(Q.RP, 18))
    Pz = np.zeros((n, n))
    for i in range(n):
        Pz[i, z[i]] = 1
    even = (np.eye(n) + Pz) / 2
    sv = np.linalg.svd(even @ Q_, compute_uv=False) if E.shape[1] else np.array([0.0])
    h6 = E.shape[1] > 0 and float(sv.min()) > 1e-6
    print("H5 the centre of G_81 has order %d: %s" % (centre, h5), flush=True)
    print("H6 dim E = %d; singular values of E's even projection %s; no z-odd vector in E: %s"
          % (E.shape[1], [round(float(s), 6) for s in sv], h6), flush=True)
    ok = h5 and h6
    print("POST HOC: the referee's two facts hold: %s" % ok)
    if CONTROL:
        return 1 if not ok else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
