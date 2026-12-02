"""sm3 (fam1-v1-unset-06): banking recomputation for Q0126 (the common 2O x 2T cover of the Markoff 3-adic tower, the
loop K_p, and the structure of the Jarlskog invariant J).

cov.py: 2O (unit quaternions) and 2T = SL_2(F_3) as regular permutation groups, the Markoff points mod N and the moves
S, C, and the images of SL_2(Z) in products (sympy). jar.py: Theta_r for L_15 and L'_15, the 3 x 5 CRT matrix,
H = M M^H, D_ch, both bridges and J, as the card writes them (mpmath, 50 digits).
Not recomputed (given by reference): the 14 manifolds' presentations and cusp shapes (C3, C4's numbers), and C2's
B_{j,m}^{(s)}, which the card does not define.
Plain run: DECISIVE lines, exit 0. --control identifies q with -q in 2O (the central quotient); the image in 2O x 2T
is then 576, not 1152, exit 1.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp
from sympy.combinatorics import Permutation, PermutationGroup
import cov
import jar


def part(p, lo, hi):
    return Permutation([p.array_form[i] - lo for i in range(lo, hi)])


def two_O_central():
    import math
    r = 1 / math.sqrt(2)
    key = lambda q: max(tuple(round(x * 1e9) for x in q), tuple(round(-x * 1e9) for x in q))
    return cov.regular([(0, r, r, 0), (0.5, 0.5, 0.5, 0.5)], cov.qmul, (1, 0, 0, 0), key)


def main(control):
    n2o, (oS, oC), oix, oels = two_O_central() if control else cov.two_O()
    n2t, (tS, tC), tix, tels = cov.two_T()
    G, _, _ = cov.joint([(oS, oC), (tS, tC)])
    o1152 = G.order()
    print("DECISIVE: |2O| = %d, |2T| = %d, |Im(SL_2(Z) -> 2O x 2T)| = %d" % (n2o, n2t, o1152))
    if control:
        return o1152 == 1152
    minus1_O = [oix[tuple(round(x * 1e9) for x in cov.qmul((-1, 0, 0, 0), oels[k]))] for k in oels]
    minusI_T = [tix[tuple(tuple((-x) % 3 for x in row) for row in tels[k])] for k in tels]
    rows = []
    for N in (27, 81, 243):
        pts, mS, mC = cov.markoff(N)
        nm = len(pts)
        Gk, _, _ = cov.joint([(mS, mC)])
        Gt, _, _ = cov.joint([(mS, mC), (oS, oC)])
        Gh, S, C = cov.joint([(mS, mC), (oS, oC), (tS, tC)])
        v0 = pts.index((3, 3, 3))
        H = Gh.stabilizer(v0)
        rows.append((N, nm, Gk.order(), Gt.order(), Gh.order(), H.order()))
        if N == 27:
            r = cov.word("SC", S, C)
            r12 = r ** 12
            rline = (part(r, nm, nm + 48).order(), part(r, nm + 48, nm + 72).order(),
                     all(r12.array_form[i] == i for i in range(nm)), part(r12, nm, nm + 48).array_form == minus1_O,
                     part(r12, nm + 48, nm + 72).array_form == list(range(24)))
            D, Z = H.derived_subgroup(), H.center()
            zT = Permutation(list(range(nm + 48)) + [nm + 48 + x for x in minusI_T])
            zO = Permutation(list(range(nm)) + [nm + x for x in minus1_O] + list(range(nm + 48, nm + 72)))
            hline = (D.order(), H.order() // D.order(), Z.order(), len(list(H.conjugacy_classes())),
                     H.contains(zT), D.contains(zT), H.contains(zO), D.contains(zO))
        if N == 243:
            K = cov.word("SC" * 27 + "Sc" * 2 + "SC" * 3 + "Sc" * 2 + "SC" * 4, S, C)
            kO, kT, kM = part(K, nm, nm + 48), part(K, nm + 48, nm + 72), part(K, 0, nm)
            K4 = K ** 4
            red = {i: (v[0] % 81, v[1] % 81, v[2] % 81) for i, v in enumerate(pts)}
            Nc = Gh.normal_closure(PermutationGroup([K4]))
            inside = all(all(red[g.array_form[i]] == red[i] for i in range(nm)) and part(g, nm, nm + 72).order() == 1
                         for g in Nc.generators)
            kline = (kO.order(), kT.order(), kM.order(), part(K, 0, nm + 48).order(), K.order(),
                     part(K4, 0, nm + 48) == part(K, 0, nm + 48), part(K4, nm, nm + 72).order() == 1, Nc.order(), inside)
    print("DECISIVE: per N in (27, 81, 243): (N, Markoff points, |G_k|, |tilde_G_k|, |hat_G_k|, |Stab(v_0)|) = %s" % rows)
    print("DECISIVE: ord_2O(R) = %d, ord_2T(R) = %d; R^12 trivial on the Markoff points %s, -1 in 2O %s, +I in 2T %s; "
          "hat_H_3: |[H, H]| = %d, |H^ab| = %d, |Z(H)| = %d, %d classes, zT in H %s, in [H, H] %s, zO in H %s, in [H, H] %s"
          % (rline + hline))
    print("DECISIVE: K_p: order in 2O %d, in 2T %d, on the Markoff points %d, in tilde_G_5 %d, in hat_G_5 %d; K_p^4 = K_p on "
          "tilde_G_5 %s, K_p^4 trivial on 2O x 2T %s; normal closure of K_p^4 of order %d, inside ker(-> hat_G_4) and "
          "ker(-> 2O x 2T) %s; |hat_G_5| / |hat_G_4| = %d" % (kline + (rows[2][4] // rows[1][4],)))
    mp.mp.dps = 50
    kap = [mp.mpf(1) / 3, -mp.mpf(3) / 19]
    t0 = 2 * mp.sqrt(3) * 1j
    zero = max(abs(jar.J(*b)) for k in kap for b in jar.bridges(t0, k))
    tg = mp.mpf("0.21") + 1j * mp.mpf("1.3")
    A = mp.matrix([[1, 2 - 1j, 0.5], [2 + 1j, 0, 1j], [0.5, -1j, -1]])
    V = (mp.eye(3) - 1j * A) * mp.inverse(mp.eye(3) + 1j * A)
    vals, odd, scr = [], 0, 0
    for k in kap:
        for (Hu, Hd), (Hu2, Hd2) in zip(jar.bridges(tg, k), jar.bridges(-mp.conj(tg), k)):
            a = jar.J(Hu, Hd)
            vals.append(mp.nstr(a, 8))
            odd = max(odd, abs(a + jar.J(Hu2, Hd2)))
            scr = max(scr, abs(jar.J(V * Hu * V.H, V * Hd * V.H) - a))
    print("DECISIVE: J at tau = 2 sqrt 3 i, both bridges, kappa = 1/3 and -3/19: |J| < 1e-40 %s; at tau = 0.21 + 1.3 i "
          "(K, U) x (1/3, -3/19): %s; J(-conj tau) = -J(tau) to 1e-40 %s; common U(3) invariance to 1e-40 %s"
          % (zero < mp.mpf("1e-40"), vals, odd < mp.mpf("1e-40"), scr < mp.mpf("1e-40")))
    return True


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
