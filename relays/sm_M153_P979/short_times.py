import sys, pickle, numpy as np
from corner import CASES, KEY
np.set_printoptions(precision=3, suppress=True, linewidth=200)
for f in sys.argv[1:]:
    z = pickle.load(open(f, "rb")); Ts = z["T"]; _, l0, l1, los = CASES[z["run"], z["chi"]]; print("==", z["run"], z["chi"], "shortest way without the sign %.3f, with it %.3f; T" % (l0, l1), Ts[:6])
    for nm, k in KEY.items():
        a = z[k]
        for lab, c0, l in (("ways without the sign", 1, l0), ("ways with it", -1, l1)):
            y = np.array([(a[i]["+"] + c0 * a[i]["-"]) / 2 for i in (0, 1)]).T; i = np.abs(y).max(0).argmax(); y = y[:, i]; ph = y[np.abs(y).argmax()]; y = (y / (ph / abs(ph))).real; g = lambda T: T[:, None] ** (np.arange(3) - 1.5) * np.exp(-l * l / 4 / T)[:, None]; fit = (Ts >= los[1] * .999) & (Ts <= .2); c = np.linalg.lstsq(g(Ts[fit]), y[fit], rcond=None)[0]; b = Ts < los[1] * .999; print("   %s %-22s largest %.4f | below the fit: there %s, by the shortest way %s" % (nm, lab, np.abs(y).max(), y[b], (g(Ts[b]) @ c)))
