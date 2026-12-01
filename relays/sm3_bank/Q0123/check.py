"""sm3 (fam1-v1-unset-06): banking recomputation for Q0123, the parts the card defines and a banking seat can reach
(standard library, numpy, scipy), without the producer's frozen certificates.

EL1: |G_k| for k = 3..8 by my own random Schreier-Sims on O_(3^k) (a vectorised orbit, checked injective), hence the
step ranks; the order returned is that of a subgroup, so each is a lower bound, equal to the card's. EL3: the largest
W_6 eigenvalue below 6 on the five named orbits, and the mod-243 ceiling orthogonal to O_81's pullbacks. The 2I
leaves: sizes, d_0, d_1, the paired counts under the card's matching, and chi_12's signs. EL5's two ratios as
arithmetic on the card's numbers. Not decided here: EL1 at k = 9, EL2, EL4, the 8^3_4 collar (see the verdict).
Plain run: DECISIVE lines, exit 0. --control plants S(x, y, z) = (y, x, xy + z) and a matching L; the orbits leave the
Markoff surface, EL1 fails at k = 3, 4, and the run exits 1.
"""
import sys
import math
import numpy as np
import el_mine as E
import ss_mine as SS


def main(control):
    if control:
        orig = E.moves

        def planted(n):
            m = orig(n)
            m["S"] = lambda t: (t[1], t[0], (t[0] * t[1] + t[2]) % n)
            m["L"] = lambda t: (t[0], t[2], (t[0] * t[2] + t[1]) % n)
            m["Li"] = lambda t: (t[0], (t[2] - t[0] * t[1]) % n, t[1])
            return m
        E.moves = planted
        big = E.big_orbit

        def planted_big(k):
            n = 3 ** k
            pts, idx = E.orbit(n, (3, 3, 3), ("C", "S"))
            P = np.array(pts)
            return P, E.perm(n, pts, idx, "C").astype(np.int32), E.perm(n, pts, idx, "S").astype(np.int32), True
        E.big_orbit = planted_big
    ranks, sizes, okorb = [], [], True
    prev = None
    for k in range(3, 9):
        if control and k > 4:
            break
        P, PC, PS, ok = E.big_orbit(k)
        okorb &= ok
        sizes.append(len(P))
        o = SS.StabChain([PC, PS], seed=k).run(quiet=40)
        e = round(math.log(o // 24, 3)) if o % 24 == 0 and o > 0 else None
        if e is None or 24 * 3 ** e != o:
            ranks.append(None)
            prev = None
            continue
        ranks.append(e - prev if prev is not None else e)
        prev = e
    el1 = ranks == [2, 2, 3, 7, 7, 7] and sizes == [8 * 3 ** (2 * k - 4) for k in range(3, 9)] and okorb
    print("DECISIVE: EL1: |O_(3^k)| = 8 * 3^(2k-4) for k = 3..8 %s; |G_k| = 24 * 3^e with step ranks for k = 3..8: %s "
          "(the card's 2, 2, 3, 7, 7, 7: %s); k = 9 not computed here"
          % (sizes == [8 * 3 ** (2 * k - 4) for k in range(3, 9)], ranks, el1))
    if control:
        print("DECISIVE: the parts computed here agree with the card: %s (control: the planted moves leave the Markoff "
              "surface, so the rest is not run)" % el1)
        return el1
    cases = [(27, (3, 3, 3), 3), (81, (3, 3, 3), 9), (125, (0, 5, 35), 5), (625, (0, 5, 35), 25), (343, (7, 14, 168), 7)]
    gr = E.graphene(cases)
    worst = max(abs(r["val"] - r["want"]) for r in gr)
    ceil, n243, n81 = E.mod243_ceiling()
    card_vals = [5.29150262213, 5.91904400495, 5.73971008937, 5.9894770407, 5.86647269545]
    el3 = worst < 1e-10 and all(abs(r["val"] - c) < 1e-10 for r, c in zip(gr, card_vals)) and abs(ceil - 5.67208641029) < 1e-10 \
        and ceil < gr[1]["val"]
    print("DECISIVE: EL3: orbit sizes %s; the largest W_6 eigenvalue below 6 equals 2 sqrt(5 + 4 cos(pi/M)) for M = 3, 9, 5, "
          "25, 7 (residual below 1e-10 %s) and the card's values %s; on O_243 (%d points) orthogonal to O_81's pullbacks the "
          "ceiling is 5.67208641029 to 1e-10 %s, below M = 9's %s"
          % ([r["size"] for r in gr], worst < 1e-10, all(abs(r["val"] - c) < 1e-10 for r, c in zip(gr, card_vals)), n243,
             abs(ceil - 5.67208641029) < 1e-10, ceil < gr[1]["val"]))
    n2i, table, closed, ns2, counts = E.leaves()
    sizes2 = [t["size"] for t in table]
    d0 = [t["d0"] for t in table]
    dp = [(t["d1"], t["paired"]) for t in table]
    halving = sum(1 for t in table if t["d1"] > 0 and t["paired"] == t["d1"])
    el2i = (n2i == 120 and closed and sizes2 == [1, 6, 6, 40, 16, 6, 72, 40, 74] and d0 == [1, 2, 2, 14, 6, 2, 24, 14, 26]
            and dp == [(0, 0), (2, 0), (2, 0), (13, 0), (5, 0), (2, 0), (24, 3), (13, 0), (24, 8)]
            and all(t["d1"] == t["d1_formula"] for t in table) and halving == 0 and ns2 == 120 and counts == [4920, 4920, 4560])
    print("DECISIVE: 2I: %d elements; the 9 leaves closed under L, R, X, C %s, sizes %s, d_0 %s, (d_1, paired) %s, "
          "full halvings %d; |S_-2| = %d, chi_12 (pos, neg, zero) %s" % (n2i, closed, sizes2, d0, dp, halving, ns2, counts))
    r1 = 55.1418523174 / 8.08974769971
    r2 = math.exp(math.pi * (math.sqrt(13) - 1) / math.sqrt(3))
    el5 = abs(r1 - 6.81626354298) < 1e-9 and abs(r2 - 112.837332582) < 1e-8
    print("DECISIVE: EL5 arithmetic: g_4(2)/g_4(0) from the card's values = 6.81626354298 to 1e-9 %s; "
          "exp(pi(sqrt 13 - 1)/sqrt 3) = 112.837332582 to 1e-8 %s" % (abs(r1 - 6.81626354298) < 1e-9, abs(r2 - 112.837332582) < 1e-8))
    ok = el1 and el3 and el2i and el5
    print("DECISIVE: the parts computed here agree with the card: %s; EL1 at k = 9, EL2, EL4 and the 8^3_4 collar are not "
          "decided from the card" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
