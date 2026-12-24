"""Each protected bundle's cusp: the lift's lines where the longitude is -1 (W) and +1 (U), each as its meridian angle
alpha in [0, 1) and its sign, with S = the sum of W's signs (T-MIRRORS-INDEX) and, beside it, whether U's signs cancel
at every angle (the balance that makes two protected bundles link to nothing). No data.

    python3 cusp_table.py all24.npz
"""
import collections
import importlib.util
import pathlib
import sys

import numpy as np

spec = importlib.util.spec_from_file_location("cl", pathlib.Path(__file__).resolve().parent / "cusp_link.py")
cl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cl)


def main():
    z = np.load(sys.argv[1])
    n, balanced = 0, 0
    for key in sorted(z.files, key=lambda k: (z[k].shape[1], k)):
        a, b = z[key][0].astype(complex), z[key][1].astype(complex)
        X, null, gap, res = cl.lift(a, b)
        if null > 1e-6 or res > 1e-6:
            print("%-8s rank %2d  not kept by the mirror: left out" % (key, a.shape[0]))
            continue
        d = cl.cusp(a, b, X)
        per = collections.defaultdict(int)
        for al, s in d["U"]:
            per[round(al, 6)] += s
        ok = all(v == 0 for v in per.values())
        n += 1; balanced += ok
        f = lambda L: " ".join("%.4f%s" % (al, "+" if s > 0 else "-") for al, s in sorted(L)) or "(none)"
        print("%-8s rank %2d  S = %+d  W: %-40s U: %-58s U balanced at every angle: %s" % (
            key, a.shape[0], cl.S_of(d), f(d["W"]), f(d["U"]), "yes" if ok else "NO"))
    print("\n%d bundles kept by the mirror; |S| = 2 on every one: see above; U balanced at every angle on %d of %d" % (n, balanced, n))
    return 0 if balanced == n else 1


if __name__ == "__main__":
    sys.exit(main())
