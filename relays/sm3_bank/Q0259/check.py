"""sm3 (fam1-v1-unset-06): banking recomputation for Q0259, on my code for Q0255 (standard library, numpy, python-flint;
nothing of the producer's).

EL1: the tower's ranks and order through k = 9 by my own polycyclic closure on the Hensel chart (tower.py), every power,
conjugate and commutator sifted; the jets; K_6 on the 52,488 points without the chart. EL2: fixed points, sector
dimensions, the commutators' span, the map onto S_3 x Z_3, W_6 on 2 (x) omega, [J_k, V^2]. Then halving.py: the
characters of L_m / H_m under C and the two commutators, every other character of K_m that occurs, and the cocycle.
Plain run: exit 0. --control plants S = (y, x, xy + z), off the surface: the run exits 1.
"""
import sys
import numpy as np
import tower
import el
import halving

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


def six_words():
    """the six conjugates are L, L^-1, R, R^-1, C L C^-1, C L^-1 C^-1, as permutations of O_(81)"""
    N = 81
    pts, ix = el.orbit(N)
    C, L, R = (el.perm(N, pts, ix, g) for g in ("C", "L", "R"))
    S = el.perm(N, pts, ix, "S")
    inv = np.argsort
    conj = lambda m, j: m if j == 0 else conj(C[m[inv(C)]], j - 1)
    a = sorted(tuple(conj(m, j)) for m in (L, R) for j in range(3))
    b = sorted(tuple(m) for m in (L, inv(L), R, inv(R), conj(L, 1), conj(inv(L), 1)))
    return a == b and np.array_equal(L, S[C[C]]) and np.array_equal(R, S[C])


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
    nm = el.null_mode()
    pi = {"C": np.diag([np.exp(-2j * np.pi / 3), 1]), "S": np.array([[0, 1], [1, 0]], dtype=complex)}
    C, S = pi["C"], pi["S"]
    Li, Ri = np.linalg.inv(S @ C @ C), np.linalg.inv(S @ C)
    L, R = S @ C @ C, S @ C
    Ci = C.conj()
    six = sum(np.linalg.matrix_power(C, j) @ (L + R) @ np.linalg.matrix_power(Ci, j) for j in range(3))
    card = L + Li + R + Ri + C @ L @ Ci + C @ Li @ Ci
    w = abs(six).max() < 1e-12 and abs(card - six).max() < 1e-12 and max(map(abs, nm[("2", 1)])) < 1e-8
    words = six_words()
    cong = all(sum(t * t for t in p) % (3 * 3 ** k) == p[0] * p[1] * p[2] % (3 * 3 ** k)
               for k in (3, 4, 5, 6) for p in el.orbit(3 ** k)[0])
    diag = [v[1] for v in fx.values()] == [[3 + i * 3 ** (k - 1) for i in range(3)] for k in fx]
    corrected = w and words and cong and diag and ph["kernel"] == 12
    ok &= corrected
    print("DECISIVE: the sentences corrected since Q0217 hold: kernel of order %d; diagonal points 3 + i 3^(k-1) %s; the "
          "congruence mod 3^(k+1) on every point for k = 3..6 %s; the six words of W_6 %s; W_6 = 0 on 2 (x) omega %s"
          % (ph["kernel"], diag, cong, words, w))
    lam = [(a, b) for a in range(3) for b in range(3) if (a, b) != (0, 0)]       # characters of d1 + d2 + d3 = 0, on (d1, d2)
    rot = lambda t: ((-t[1]) % 3, (t[0] - t[1]) % 3)                              # d -> (d2, d3): a d2 + b d3
    fixed = [t for t in lam if rot(t) == t]
    orbs = {frozenset((t, rot(t), rot(rot(t)))) for t in lam}
    two = sorted(fixed) == [(1, 2), (2, 1)] and sorted(map(len, orbs)) == [1, 1, 3, 3]     # d1 - d2 is (1, 2)
    ac = [halving.all_characters(tower.closure(tower.Points(m))[1], m) for m in (4, 5)] + [halving.all_characters(PT, 6)]
    new = two and all(c["at0"] == 8 and c["fixed0"] == 2 and c["shifted"] for c in ac)
    ok &= new
    print("DECISIVE: of the 8 characters of L_m / H_m C moves 6 in two 3-cycles and fixes omega^(+-(d1 - d2)): %s; on K_m "
          "itself for m = 4, 5, 6 it fixes %s, and one of the card's two commutators has chi != 1 for each of the 8: %s"
          % (two, [c["fixed0"] for c in ac], [c["shifted"] for c in ac]))
    rest = all(c["other_not"] == 0 and c["over_not_eight"] == 0 for c in ac)
    dimen = all((n1 + 2 * 3) // 3 - (n0 + 2 * 3) // 3 == (n1 - 3) // 3 - (n0 - 3) // 3
                for n0, n1 in ((8 * 9 ** (k - 3), 8 * 9 ** (k - 2)) for k in range(4, 40)))
    ok &= rest and dimen
    print("DECISIVE: the characters of K_m that occur anywhere on the orbit number %s for m = 4, 5, 6; beyond the 8, C fixes %s, "
          "each shifted by one of the commutators too, none over a base point C fixes: %s; equal multiplicity on the new "
          "functions follows from |Fix(C)| = 3 at every level: %s"
          % ([c["all"] for c in ac], [c["other"] for c in ac], rest, dimen))
    nf = halving.new_fibres(5)
    print("DECISIVE: the halving itself, on the new functions at level k (k, neutral, charged, charged spectrum = half the "
          "neutral, by polynomials mod a prime): %s" % nf)
    g3, g9 = halving.graph(3), halving.graph(9)
    print("DECISIVE: the halving for every m >= 5: on the %d pairs (y mod 9, character of order 9) in %d orbits a "
          "Z/3-degree with d(C) = 1, d(S) = 0 exists: %s, and C fixes %d of them; on one digit (%d pairs) it exists: %s, "
          "and C fixes %d" % (g9[1], g9[2], g9[3], g9[4], g3[1], g3[3], g3[4]))
    ok &= [n[3] for n in nf] == [False, True, True] and g9[3] and g9[4] == 0
    print("DECISIVE: every result of the card agrees with mine, and every sentence tested holds: %s" % bool(ok))
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    good = main(control)
    sys.exit(0 if good else 1)
