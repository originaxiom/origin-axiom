"""Why the signs on U cancel (agy-exp's M88, checked here on main's bundles). R: z -> z + i sqrt3 is an isometry of the
figure-eight's space with R^2 = l^-1, commuting with a, and R T = l^-1 T R. If a bundle is kept by R too, with V R(g) V^-1 =
R(R g R^-1) and V V = R(l)^-1, then V X = c R(l)^-1 X V with c = +-1. On U (l = 1) V X = c X V, on W (l = -1) V X = -c X V;
V commutes with R(a). So c = -1 makes X's eigenvalues on U come in pairs y, -y at each angle of the meridian, and c = +1 does the
same on W and makes S = 0. A protected wave has S not 0, hence c = -1, hence U balanced. No data.

    python3 r_symmetry.py all24.npz
"""
import importlib.util, pathlib, sys
import numpy as np
spec = importlib.util.spec_from_file_location("cl", pathlib.Path(__file__).resolve().parent / "cusp_link.py")
cl = importlib.util.module_from_spec(spec); spec.loader.exec_module(cl)
RB = "abABaaB"                                                        # R b R^-1 as a word

def exact():
    w = np.exp(2j * np.pi / 3); a = np.array([[1, 1], [0, 1]], complex); b = np.array([[1, 0], [-w, 1]], complex)
    R = np.array([[1, 1j * np.sqrt(3)], [0, 1]]); d = R @ b @ np.linalg.inv(R); m = cl.word((a, b), RB); l = cl.word((a, b), "BabAAbaB")
    return min(np.abs(d - m).max(), np.abs(d + m).max()), min(np.abs(R @ R @ l - np.eye(2)).max(), np.abs(R @ R @ l + np.eye(2)).max())

def r_lift(a, b, l):
    n = len(a); I = np.eye(n); rb = cl.word((a, b), RB)
    for sg in (1, -1):                                                # the spin lift of R may turn the sign of b's image
        M = np.vstack([np.kron(a.T, I) - np.kron(I, a), np.kron(b.T, I) - sg * np.kron(I, rb)])
        w, v = np.linalg.eigh(M.conj().T @ M)
        if w[0] < 1e-10 * max(w[-1], 1.0):
            V = v[:, 0].reshape(n, n, order="F"); V = V / np.sqrt(np.trace(V @ V @ l) / n); return V, sg
    return None, 0

def sym2_doublet(z):
    B = np.zeros((4, 3)); B[0, 0] = B[3, 2] = 1; B[1, 1] = B[2, 1] = 1 / np.sqrt(2)
    return [B.T @ np.kron(z["2|0"][i], z["2|0"][i]) @ B for i in (0, 1)]

def main():
    z = np.load(sys.argv[1]); print("on the exact holonomy: R b R^-1 = %s off by %.0e; R R l = +-1 off by %.0e" % ((RB,) + exact())); cs, bad = [], 0
    for k in sorted(z.files, key=lambda k: (z[k].shape[1], k)):
        if z[k].shape[1] > 20: continue
        a, b = (z[k][i].astype(complex) for i in (0, 1)); X, null, _, res = cl.lift(a, b)
        if null > 1e-6 or res > 1e-6: continue
        l = cl.word((a, b), "BabAAbaB"); V, sg = r_lift(a, b, l)
        if V is None: print("  %-7s not kept by R" % k); bad += 1; continue
        q = V @ X @ np.linalg.inv(np.linalg.inv(l) @ X @ V); c = np.trace(q) / len(a)
        dev = max(np.abs(q - c * np.eye(len(a))).max(), np.abs(V @ V @ l - np.eye(len(a))).max()); w, Q = np.linalg.eigh((l + l.conj().T) / 2); Q = Q[:, w > 1 - 1e-6]
        anti = np.abs(Q.conj().T @ (V @ X + X @ V) @ Q).max() if Q.shape[1] else 0.0
        cs.append(c.real); bad += abs(c + 1) > 1e-5 or dev > 1e-5 or anti > 1e-5
        print("  %-7s rank %2d  kept by R; c = %+.0f (off by %.0e); on U (dim %d) |VX + XV| = %.0e" % (k, len(a), c.real, dev, Q.shape[1], anti))
    t3 = sym2_doublet(z); s = z["1|163"]; g = lambda i: np.kron(t3[i], s[i]); wd = ("a", "b", "ab", "aB", "aab", "abAB")
    ch = max(abs(np.trace(cl.word((g(0), g(1)), w)) - np.trace(cl.word((z["3|163"][0], z["3|163"][1]), w))) for w in wd)
    print("  3|163 = Sym^2(2|0) x (1|163) (characters off by %.0e), so its c is c(2|0)^2 c(1|163) = %+.0f" % (ch, cs[[k for k in sorted(z.files, key=lambda k: (z[k].shape[1], k)) if z[k].shape[1] <= 20 and k not in ("1|47", "2|98")].index("1|163")]))
    print("%d bundles checked directly, all with c = -1 and the two lifts anticommuting on U: %s" % (len(cs), "yes" if not bad else "NO")); return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
