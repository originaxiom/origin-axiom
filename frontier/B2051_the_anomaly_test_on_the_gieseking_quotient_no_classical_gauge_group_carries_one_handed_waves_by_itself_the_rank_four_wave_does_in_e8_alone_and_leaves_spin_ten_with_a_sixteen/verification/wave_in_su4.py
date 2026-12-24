"""The rank-4 protected wave 1 x 19 as a flat SU(4) bundle on the Gieseking quotient. For E8 > SU(4) x Spin(10),
ad = (15,1) + (1,45) + (4,16) + (4bar,16bar) + (6,10): the group left is Spin(10) exactly when <R(a), R(b), X> has no
invariant on 15, on 4 or on 6; the net 16s are the net hand of the 4. No data.

    python3 wave_in_su4.py all24.npz
"""
import importlib.util, pathlib, sys
import numpy as np
spec = importlib.util.spec_from_file_location("cl", pathlib.Path(__file__).resolve().parent / "cusp_link.py")
cl = importlib.util.module_from_spec(spec); spec.loader.exec_module(cl)

def basis(sg, n=4):
    idx = [(i, j) for i in range(n) for j in range(i if sg > 0 else i + 1, n)]; B = np.zeros((n * n, len(idx)))
    for c, (i, j) in enumerate(idx):
        if i == j: B[i * n + j, c] = 1
        else: B[i * n + j, c], B[j * n + i, c] = 1 / np.sqrt(2), sg / np.sqrt(2)
    return B

def invariants(gens):
    sv = np.linalg.svd(np.vstack([g - np.eye(len(g)) for g in gens]), compute_uv=False); return int((sv < 1e-6).sum())

def main():
    z = np.load(sys.argv[1]); a, b = (z["1|19"][i].astype(complex) for i in (0, 1)); X, null, _, res = cl.lift(a, b); det = np.linalg.det
    print("1 x 19: rank %d; lift residual %.0e; |det R(a) - 1| = %.0e, |det R(b) - 1| = %.0e, |det X - 1| = %.0e, |det(-X) - 1| = %.0e" % (
        len(a), res, abs(det(a) - 1), abs(det(b) - 1), abs(det(X) - 1), abs(det(-X) - 1)))
    B6, B10 = basis(-1), basis(1); f6 = lambda g: B6.T @ np.kron(g, g) @ B6; f10 = lambda g: B10.T @ np.kron(g, g) @ B10; ad = lambda g: np.kron(g, g.conj())
    print("invariants under the knot's group alone:   4: %d, 6: %d, 15: %d" % (invariants([a, b]), invariants([f6(a), f6(b)]), invariants([ad(a), ad(b)]) - 1))
    print("invariants with the lift (the quotient's): 4: %d, 6: %d, 15: %d" % (invariants([a, b, X]), invariants([f6(g) for g in (a, b, X)]), invariants([ad(g) for g in (a, b, X)]) - 1))
    for nm, g in (("4", lambda m: m), ("4bar", np.conj), ("6", f6), ("10", f10)):
        d = cl.cusp(g(a), g(b), g(X)); w = sum(1 for lam, al in d["joint"] if abs(lam + 1) < 1e-6 and min(al, 1 - al) < 1e-6)
        print("  %-4s S = %+d, net hand %+d, walls %d" % (nm, cl.S_of(d), -cl.S_of(d) // 2, w))
    return 0

if __name__ == "__main__":
    sys.exit(main())
