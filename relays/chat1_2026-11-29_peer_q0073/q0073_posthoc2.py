#!/usr/bin/env python3
"""Post hoc, outside the verdict of PEER_Q0073: the card's vectors read from r = 0.

The post hoc run of q0073_posthoc.py (q0073_posthoc_out.txt) took H_5 as the stabiliser of omega and found, under the
reading "sym" (X = C L C^-1, which makes W_6 commute with C) and with K' = C K, the vectors at r = 1..7
B'_{1,1} = [0, 18, 0, 90, 0, 486, 0] and B'_{1,2} = [0, 18, 0, 126, 0, 810, 0]. The card prints
[3, 0, 18, 0, 90, 0, 486] and [3, 0, 18, 0, 126, 0, 810], and its range of r is masked in this seat's copy: the card's
vectors are these, read from r = 0, if Delta_0 (the sectors' dimension difference) is 3. This seat saw that after the
run, and the reading is chosen to fit it. This script checks it, with Delta_0 included, reusing q0073_check.py and
q0073_posthoc.py unchanged.

THE CONDITION, written before this script was run (post hoc, as above). Under "sym", H_5 = Stab(omega) with
K' = C K, and r = 0..6:
  H3. Delta(B'_{1,1}) = [3, 0, 18, 0, 90, 0, 486] and Delta(B'_{1,2}) = [3, 0, 18, 0, 126, 0, 810];
  H4. Delta(B'_{1,0}) at mod 243 equals Delta(B_1) at mod 27 and at mod 81; Delta(B'_{-j,-m}) = -Delta(B'_{j,m}) for
      all nine; Delta_0(B'_{0,1}) = 0 and Delta_4(B'_{0,1}) = 36.
Information lines: all nine vectors from r = 0, and B_0, B_1, B_2 at mod 27 and 81.

    python3 relays/chat1_2026-11-29_peer_q0073/q0073_posthoc2.py            # exits 0, prints the result
    python3 relays/chat1_2026-11-29_peer_q0073/q0073_posthoc2.py --control  # K in place of C K; exits 1
"""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import q0073_check as Q  # noqa: E402  (this seat's own scripts, unchanged)
import q0073_posthoc as PH  # noqa: E402
from fractions import Fraction  # noqa: E402

CONTROL = "--control" in sys.argv


def delta0(ops, ph):
    """Delta_0 = dim(q = 1) - dim(q = 2) = ((1 + 2w)/3) (Tr C^2 - Tr C), exactly."""
    tc, ec = ops["C"][0], ph["C"]
    p = np.arange(len(tc))
    t1, t2 = np.zeros(3, dtype=np.int64), np.zeros(3, dtype=np.int64)
    for x in np.nonzero(tc == p)[0]:
        t1[ec[x] % 3] += 1
    for x in np.nonzero(tc[tc] == p)[0]:
        t2[(ec[x] + ec[tc[x]]) % 3] += 1
    d = t2 - t1
    x, y = int(d[0] - d[2]), int(d[1] - d[2])
    assert 2 * x - y == 0
    return Fraction(x - 2 * y, 3)


def vectors(tw, conv, H, labels):
    bund = Q.Bundles(tw, conv, H)
    ops = {nm: bund.op(nm) for nm in Q.MOVES + ["C", "s"]}
    out = {}
    for j, m in labels:
        ph = {nm: Q.phases(ops[nm][1], H, j, m) for nm in ops}
        out[(j, m)] = [delta0(ops, ph)] + Q.deltas(ops, ph, rmax=6)
    return out


def main():
    towers = {k: Q.tower(k) for k in (3, 4, 5)}
    _, _, words, _ = PH.stabiliser_words(towers[5])
    Kw = words[0][0]
    Kprime = Kw if CONTROL else Kw + ["C"]                     # wrong on purpose in the control: K for C K
    low = {}
    for k in (3, 4):
        v = vectors(towers[k], "sym", Q.H_of(k, "sym"), [(j, 0) for j in range(3)])
        for j in range(3):
            low[(k, j)] = v[(j, 0)]
            print("  mod %d B_%d, r = 0..6: %s" % (3 ** k, j, Q.show(v[(j, 0)])), flush=True)
    H5 = [((a, b), Kprime * b + ["C"] * a) for b in range(3) for a in range(3)]
    V = vectors(towers[5], "sym", H5, [(j, m) for j in range(3) for m in range(3)])
    for (j, m), v in V.items():
        print("  mod 243 B'_{%d,%d}, r = 0..6: %s" % (j, m, Q.show(v)), flush=True)
    h3 = V[(1, 1)] == [3, 0, 18, 0, 90, 0, 486] and V[(1, 2)] == [3, 0, 18, 0, 126, 0, 810]
    h4 = V[(1, 0)] == low[(3, 1)] == low[(4, 1)]
    h4 = h4 and all(V[((-j) % 3, (-m) % 3)] == [-x for x in V[(j, m)]] for j in range(3) for m in range(3))
    h4 = h4 and V[(0, 1)][0] == 0 and V[(0, 1)][4] == 36
    ok = h3 and h4
    print("POST HOC: H3 %s, H4 %s; the card's vectors hold, read from r = 0: %s" % (h3, h4, ok))
    if CONTROL:
        return 1 if not ok else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
