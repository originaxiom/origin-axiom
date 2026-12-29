"""M163: a weight of matter at the two points that the turn keeps, unlike for the ten and the five-bar: what it does to the light pair, with the histories' own waves.
H: V times the square of a light wave, over both points (a wave as even as can be has 2).  Light block of e less that of d = (z10 - z5)/(2 V) (HA C - C HB); by the force once round z10 - z5 = - 2 V (7/64)(6/5) X log(1/(q q)).
Then main's own test (B2126, a_term_at_a_point.py): whole tables, weights 3.6 and 2.4 times a term, with the histories' own squares and overlaps in the place of random ones.    python3 at_the_points_weight.py light_block.json"""
import sys, json, pickle
import numpy as np
Zb = json.load(open(sys.argv[1])); sys.argv = ["x"]
import corner as C
rng = np.random.default_rng(163); OWN = {"LFLFLFFF 01", "FFFFFL 11", "LFLFFFF 11"}; c = 7 / 64 * 6 / 5
def root(K): w, V = np.linalg.eigh(K); return V @ np.diag(w ** -.5) @ V.conj().T
print("squares at the points: size 2; the closed step has its own term, of another spin")
for (run, chi), (tag, l0, l1, _) in C.CASES.items():
    key = "%s %s" % (run, chi); z = pickle.load(open("T_%s/time_%s_%s_d.pkl" % (run, chi, tag), "rb")); td = z["out"]["d"][0]; C0 = td[1:, 1:].T.imag; p = td[1:, 0].real; s = abs(td[0, 0]); HA, HB, HS = z["HA"], z["HB"], z["HS"][0, 0]       # C0[A, B]
    re = lambda v: (lambda u: u.real / np.linalg.norm(u.real))(v / (lambda t: t / abs(t))(v[np.abs(v).argmax()])); VA, VB = (np.array([complex(*x) for x in Zb[key][k]]).reshape(2, 2) for k in ("VA", "VB")); a, b = (np.array([re(M[:, i]) for i in (0, 1)]) for M in (VA, VB)); ha, hb, cc = a @ HA @ a.T, b @ HB @ b.T, a @ C0 @ b.T; D = ha @ cc - cc @ hb
    line = "%-12s%s | bendings with the sign, other and lone: %.2f %.2f (between %+.2f), without: %.2f %.2f (between %+.2f), step %.2f" % (key, "*" if key in OWN else " ", ha[0, 0], ha[1, 1], ha[0, 1], hb[0, 0], hb[1, 1], hb[0, 1], HS)
    print(line); print("              e less d over the entry itself: lone %+.3f, other %+.3f; off the diagonal over the lone entry %+.3f %+.3f; the whole difference over one leg's: %.3f" % (D[1, 1] / cc[1, 1], D[0, 0] / cc[0, 0], D[0, 1] / cc[1, 1], D[1, 0] / cc[1, 1], np.linalg.norm(D) / np.linalg.norm(ha @ cc)))
    print("              by the force: log(lightest e / d) of the lone pair per X and unit of log(1/(q q)): %+.4f, where one leg of a ten has %.2f" % (-c * D[1, 1] / cc[1, 1], 7 / 64 * 18 / 5 * ha[1, 1]))
    out = []
    for eps in (1e-2, 1e-3):
        for light in (1e-2, 1e-4):
            r, r0 = [], []
            for _ in range(400):
                y = rng.normal(size=4) / 2 ** .5 + 1j * rng.normal(size=4) / 2 ** .5; y11, y13, y31, y33 = y; y33 = light * y33; pp = p @ np.array([b[0], b[1]]).T
                def tab(r_, zt, zf, HT, HF, one_T, one_F, turned):
                    """rows ten, columns five-bar. weights by the squares at the points; the step's own by HS, the size's by 2"""
                    M = np.zeros((3, 3), complex)
                    if not turned: M[0, 0], M[0, 1:], M[1:, 1:] = y11 * s, r_ * pp, y33 * cc
                    else: M[0, 0], M[1:, 0], M[1:, 1:] = y11 * s, r_ * pp, y33 * cc.T
                    KT, KF = np.eye(3), np.eye(3); KT[0, 0] += zt * one_T; KT[1:, 1:] += zt * HT; KF[0, 0] += zf * one_F; KF[1:, 1:] += zf * HF; return np.linalg.svd(root(KT) @ M @ root(KF), compute_uv=False)
                for e_, lst in ((eps, r), (0., r0)):
                    d, e = tab(y13, 3.6 * e_, 2.4 * e_, ha, hb, HS, 2., False), tab(y31, 3.6 * e_, 2.4 * e_, hb, ha, 2., HS, True); lst.append(np.log(d[2] / e[2]))
            out.append("term %.0e, y33 %.0e: %.2g" % (eps, light, np.median(np.abs(np.array(r) - np.array(r0))) / eps))
    print("              whole tables, how far the weight moves lightest d over e, over the term (middle of 400 laws; main's random squares: 0.25 to 0.4): " + "; ".join(out))
