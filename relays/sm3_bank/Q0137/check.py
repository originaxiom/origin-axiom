"""sm3 (fam1-v1-unset-06): banking recomputation for Q0137 (the two-register peripheral kernels of E_8's 248 over
Spin(13) x Spin(3), on all 480 F_5-bases of F_25 and all 160 commuting pairs of BD_5).

e8k.py: the card's definitions in the standard library (F_25, the Weil and Spin(13) weights, BD_5's pairs and weights,
the 120 and 128, the kernels, beta_j and v_0, the SL(2, Z) action with 12 matrices of my own).
Plain run: DECISIVE lines, exit 0. --control puts the half-weights into Z/20 without the factor 4 (3 w mod 5 in place of
4 (3 w mod 5)); the histogram then fails, exit 1.
"""
import sys
from collections import Counter
import e8k as E


def main(control):
    B = E.bases()
    hist = Counter()
    for v1, v2 in B:
        _, pl = E.weil_weights(v1, v2)
        w64 = E.spin64(pl)
        if control:                                              # the half-weights put into Z/20 without the factor 4
            from itertools import product
            w64 = [tuple(sum(e * ((3 * q[t]) % 5) for e, q in zip(eps, pl)) % 20 for t in range(2))
                   for eps in product((1, -1), repeat=6)]
        hist[tuple(sorted(Counter(Counter(w64).values()).items()))] += 1
    good = dict(hist) == {((2, 12), (3, 12), (4, 1)): 480}
    print("DECISIVE: ordered F_5-bases %d; w_64 multiplicity histograms %s" % (len(B), sorted(hist.items())))
    if control:
        return good
    PP = E.bd5_pairs()
    tot, bad = 0, []
    for v1, v2 in B:
        n, b = E.law(v1, v2)
        tot += n
        bad += b
    lv = {}
    for kind, data, order in PP:
        for signs in ((1, -1), (-1, 1), (-1, -1)):
            k = E.kernels(B[0][0], B[0][1], kind, data, signs)
            lv.setdefault(order, set()).add(max(k[s][1] for s in E.SPINS))
    print("DECISIVE: commuting pairs %d by order of H_per %s; cases (bases x pairs x non-trivial alpha_Z) %d, failures of "
          "the law (C_4 iff k_128 = 0 on all four; for C_4 (8, 0) at 0, (0, 0) on alpha_Z and both v_0-antiperiodic iff "
          "alpha_Z != beta_j, k_120 = (8, 4, 0, 0) when equal) %d; largest k_128 left by order on the first basis %s"
          % (len(PP), sorted(Counter(o for _, _, o in PP).items()), tot, len(bad), sorted((o, sorted(v)) for o, v in lv.items())))
    n1, b1 = E.invariance(*B[0])
    n2, b2 = E.invariance(*B[137])
    print("DECISIVE: SL(2, Z) basis changes (12 matrices x 160 pairs x 4 sign pairs, two bases): %d cases, kernels moved in %d"
          % (n1 + n2, b1 + b2))
    deg = [(v1, v2) for v1 in E.F25 for v2 in E.F25
           if (v1, v2) != ((0, 0), (0, 0)) and (v1[0] * v2[1] - v1[1] * v2[0]) % 5 == 0]
    dk = Counter()
    c4 = 0
    for v1, v2 in deg:
        u = v1 if v1 != (0, 0) else v2
        sq = any(E.fmul(x, x) == u for x in E.NZ)
        dk[(sq, E.kernels(v1, v2, "C10", (0, 0, 0, 0), (1, 1))[(0, 0)][1])] += 1
        c4 = max(c4, max(E.kernels(v1, v2, "C4", (0, 1, 0), s)[t][1] for s in ((1, 1), (1, -1), (-1, 1), (-1, -1))
                         for t in E.SPINS))
    print("DECISIVE: degenerate (v_1, v_2) %d; k_128 at the periodic structure with the trivial register, by (line spanned "
          "by a square of F_25, k_128): %s; largest k_128 under C_4 %d" % (len(deg), sorted(dk.items()), c4))
    return good


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
