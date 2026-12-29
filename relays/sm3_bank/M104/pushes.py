"""M104: do gravity's waves turn any push of M69 into a pull?  python3 pushes.py DIRECTORY_OF_M69_WAYS"""
import os, sys
import numpy as np
W = {"LLFLFLF": -13500, "LLFFFFF": -441000, "LLLLFLFLF": -16500000, "LLFLLFLF": -5840, "LLLLFFLFFF": -45300000, "LLLLFFFLFF": -45300000, "LLLLFLLFLLF": -2830000}
ok = True
for nm, om in W.items():
    l, c, w, _ = np.load(os.path.join(sys.argv[1], "ways_%s.npz" % nm))["Z"].T
    k = c < 1.5
    l, c, w = l[k], c[k], w[k]
    G = float((6 * w / (l ** 5 * (np.cosh(l) - c)) * (4 + 6 * c + 4 * c * c)).sum())
    ok &= om + G < 0
    print("%-12s M69 %12d, gravity's waves %+11.0f, together %12.0f" % (nm, om, G, om + G))
print("all seven still push:", ok)
sys.exit(0 if ok else 1)
