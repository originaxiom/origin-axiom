"""M153, 2: the leg that turns the label, E(P; Q), on L F L F L F F F, 01: once by drawing places at random and every way round, those that turn space over as well (on_the_leg_turned.py), once by sums over all waves (letter_by_time.py). The two share nothing but the history.     python3 two_roads.py waves.pkl |p| drawn.txt ..."""
import re, sys, pickle
import numpy as np
z = pickle.load(open(sys.argv[1], "rb")); pm = float(sys.argv[2]); C0 = z["C"].T; C = (C0 / (lambda t: t / abs(t))(C0[np.unravel_index(np.abs(C0).argmax(), (2, 2))])).real; p = z["row_d"]; pr = (p / (lambda t: t / abs(t))(p[np.abs(p).argmax()])).real; u, x, vt = np.linalg.svd(C); i = int(np.argmin(np.abs(vt @ pr))); al, be = np.array([u[:, 1 - i], u[:, i]]), np.array([vt[1 - i], vt[i]]); rt = z["vol"] ** .5; f11, f13 = rt * abs(z["size_step"]) / .7071, rt * np.linalg.norm(p) / (.866 * pm); num = re.compile(r"([+-]\d\.\d+)([+-]\d\.\d+)i\((\d\.\d+)\)"); chi2 = []
print("T, leg, letter's sign | drawn: other-other, lone-lone (errors) | by waves")
for f in sys.argv[3:]:
    T = None
    for l in open(f):
        m = re.match(r"\w+ \d\d T (\d\.\d+)", l); T = float(m.group(1)) if m else T
        if "turned space" not in l: continue
        ch = "+" if "E+" in l else "-"; v = [(complex(float(a), float(b)) * (1 + .4443j) / 1.0943, float(s)) for a, b, s in num.findall(l)]; k = int(np.argmin(np.abs(z["T"] - T)))
        for h, nm in ((0, "E(A;B)"), (1, "E(B;A)")): q = al @ np.array([[z[nm][a][b][ch][k] for b in (0, 1)] for a in (0, 1)]) @ be.T * rt / (f13 ** 2 * f11) / .7071 * (1j if h == 0 else -1j) * (-1 if h == 0 else 1); q = q.real; q = -q if h == 0 and q[0, 0] > 0 else q; print("   %.3f %s %s | %+.4f (%.4f) %+.4f (%.4f) | %+.4f %+.4f" % (T, nm, ch, v[4 * h][0].real, v[4 * h][1], v[4 * h + 3][0].real, v[4 * h + 3][1], q[0, 0], q[1, 1])); chi2 += [((v[4 * h][0].real - q[0, 0]) / v[4 * h][1]), ((v[4 * h + 3][0].real - q[1, 1]) / v[4 * h + 3][1])]
chi2 = np.array(chi2); print("%d numbers, differences over the drawing's own error: mean square %.1f, largest %.1f" % (len(chi2), np.mean(chi2 ** 2), np.abs(chi2).max()))
