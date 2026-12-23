"""sm3 (fam1-v1-unset-06): banking recomputation for Q0217 (standard library, numpy; nothing of the producer's).

EL1: the tower's ranks and order through k = 9 by my own polycyclic closure on the Hensel chart (tower.py), every power,
conjugate and commutator sifted; the jets of the layers; K_6 on the 52,488 points without the chart. EL2: fixed points,
the two sector dimensions, the commutators' span, the map onto S_3 x Z_3, the W_6 blocks, [J_k, V^2]. Then the four
sentences of the card that do not hold as written. Plain run: exit 0. --control plants S = (y, x, xy + z), which is off
the surface: the tower's lines change and the run exits 1.
"""
import sys
import numpy as np
import tower
import el

RANKS = [2, 2, 3, 7, 7, 7, 12]


def el1(planted):
    try:
        ch, T, g2, _ = tower.closure(tower.Chart(8, planted))
    except (AssertionError, KeyError, ValueError):
        print("DECISIVE: EL1: the planted moves do not act on the chart; no tower")
        return None, None, False
    ranks = [len(T.basis[j]) for j in sorted(T.basis)]
    order = g2 * 3 ** sum(ranks)
    ok = ranks == RANKS and order == 291783971017366291224 == 24 * 3 ** 40
    print("DECISIVE: EL1: |G_2| = %d; step ranks for k = 3..9 %s; |G_9| = %d; as filed %s" % (g2, ranks, order, ok))
    con, aff = el.jets(ch, T)
    ok2 = con == [2, 2, 2, 4, 4, 4, 4] and aff == [2, 2, 3, 7, 7, 7, 10]
    print("DECISIVE: EL1: constant dimensions %s, affine %s, further modes at k = 9: %d; as filed %s"
          % (con, aff, ranks[-1] - aff[-1], ok2))
    return ch, T, ok and ok2


def main(planted):
    ch, T, ok = el1(planted)
    if not ok:
        return False
    pc, PT, pg2, _ = tower.closure(tower.Points(6))
    pr = [len(PT.basis[j]) for j in sorted(PT.basis)]
    r = el.replay_k6(pc, PT)
    ok &= r == (52488, True, True, True, 7) and pr == RANKS[:4] and pg2 == 24
    print("DECISIVE: EL1: without the chart, on the points mod 729: ranks for k = 3..6 %s; K_6 on all %d points: fixes "
          "O_243 %s, exponent 3 %s, commutative %s, rank %d" % ((pr,) + r))
    ph = el.phi()
    fx = {k: el.fixed_points(k) for k in (4, 5, 6)}
    n, f = fx[6][0], len(fx[6][1])
    dims = [(n + 2 * f) // 3, (n - f) // 3]
    ok &= all(len(v[1]) == 3 and v[0] == 8 * 3 ** (2 * k - 4) for k, v in fx.items()) and dims == [17498, 17495]
    print("DECISIVE: EL2: |Fix(C)| = 3 at k = 4, 5, 6; at mod 729 the sector dimensions are %s" % dims)
    span = [el.rank3([row[c] for row in el.fibre_span(m)]) for m in range(4, 10) for c in (0, 1)]
    drop = [el.rank3([el.fibre_span(m)[0][0]]) for m in range(4, 10)]
    x = ch.gen["C"]
    L, R = ch.mul(ch.gen["S"], ch.mul(x, x)), ch.mul(ch.gen["S"], x)
    lay = [T.layer(ch.power(L, 12))[0] + 2, T.layer(ch.mul(ch.power(L, 4), ch.power(R, 4)))[0] + 2]
    ok &= set(span) == {2} and set(drop) == {1} and lay == [4, 3]
    print("DECISIVE: EL2: L^12 is in K_%d and L^4 R^4 in K_%d; their commutators with C move (3, 3, 3) by rank 2 for "
          "m = 4..9 %s, the first alone by rank 1 %s" % (lay[0], lay[1], set(span) == {2}, set(drop) == {1}))
    ok &= ph["graph"] == ph["G3"] == 216 and ph["image"] == 18
    print("DECISIVE: EL2: C -> ((1,2,0), 1), S -> ((1,0,2), 0) is a map of G_3 (order %d) onto a group of order %d: %s"
          % (ph["G3"], ph["image"], ph["graph"] == ph["G3"]))
    jv = [el.jv(k) for k in (4, 5, 6)]
    ok &= all(all(v[1:]) for v in jv)
    print("DECISIVE: EL2: [J_k, V^2] = 0 on every point of O^- for k = 4, 5, 6 (%s points): %s"
          % ([v[0] for v in jv], all(all(v[1:]) for v in jv)))
    # the sentences that do not hold as written
    nm = el.null_mode()
    print("DECISIVE: as written, (i): |G_3 / [K_3, G_3]| = %d / %d = %d, not 18; the map's kernel has order %d"
          % (ph["G3"], ph["com"], ph["quotient"], ph["kernel"]))
    print("DECISIVE: as written, (ii): C's fixed points at k = 4, 5, 6 are %s; the card's 3 + i 3^(k-2) %s lie on the orbit: %s"
          % ([v[1] for v in fx.values()], [v[2] for v in fx.values()], [v[3] for v in fx.values()]))
    _, T7, g7, _ = tower.closure(tower.Chart(7))
    r7 = [len(T7.basis[j]) for j in sorted(T7.basis)]
    print("DECISIVE: as written, (iii): the chart with y mod 3^(k-2) at k = 9 carries a group of order 24 * 3^%d, that of "
          "G_8; y mod 3^(k-1) gives G_9" % sum(r7))
    print("DECISIVE: as written, (iv): W_6 on 2 (x) omega has eigenvalues %s: its null space has dimension 2, not 1"
          % nm[("2", 1)])
    print("DECISIVE: every result of the card agrees with mine: %s" % bool(ok))
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    good = main(control)
    sys.exit(0 if good else 1)
