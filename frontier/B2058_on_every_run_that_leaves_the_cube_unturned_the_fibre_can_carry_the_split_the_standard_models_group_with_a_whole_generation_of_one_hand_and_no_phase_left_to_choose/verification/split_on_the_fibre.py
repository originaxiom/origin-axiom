"""P-895, found after the seal was opened: the split 3 + 2 carried by the fibre. No data; every unturned run up to a size.

On a run psi that leaves the cube unturned, psi acts trivially on the three parities of the two records (the sign characters chi of the fibre's free group). So the flat background
    x in the fibre -> R(x) in the common point's doublet, P^chi(x) on the five (P the parity, +1 on the 3 and -1 on the 2);   T -> U on the doublet, V on the five
exists for each chi. Checked here, for every such run up to size N and every chi: that it is a flat background; what it does at the cusp (T and l = [a, b]); the group it leaves of
SU(5); and the hand of every one of the 32 states, for V in SU(5)'s centre.
    python3 split_on_the_fibre.py [N]"""
import importlib.util, itertools, pathlib, sys
import numpy as np
H = pathlib.Path(__file__).resolve().parent
def common_point():
    f = sorted(H.parents[1].glob("B2053_*/verification/common_point.py")) + [H.parents[1] / "b2053" / "verification" / "common_point.py"]
    s = importlib.util.spec_from_file_location("b2053_common_point", f[0]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
cp = common_point(); inv = np.linalg.inv; P5 = np.diag([1.0, 1, 1, -1, -1]); SUB = [c for k in range(6) for c in itertools.combinations(range(5), k)]
NAME = {(0, 0): "nu", (0, 2): "e", (2, 0): "u", (2, 2): "d", (1, 1): "Q", (3, 1): "L", (3, 2): "nu*", (3, 0): "e*", (1, 2): "u*", (1, 0): "d*", (2, 1): "Q*", (0, 1): "L*"}
def wedge(D):                                          # a diagonal matrix of the five on the 32 states of the exterior algebra
    d = np.diag(D); return np.array([np.prod(d[list(c)]) if c else 1.0 for c in SUB])
def fibre_images(word):                                # psi(a), psi(b) as pairs (doublet matrix, counts of a and b), by the record's own moves
    a, b = (cp.qi, np.array([1, 0])), (cp.qj, np.array([0, 1])); mul = lambda x, y: (x[0] @ y[0], x[1] + y[1])
    for m in word: a, b = {"L": (a, mul(b, a)), "R": (mul(a, b), b), "P": (b, a)}[m]
    return a, b
def runs(N):
    for n in range(1, N + 1):
        for m in sorted({min(c[i:] + c[:i] for i in range(k)) for k in range(1, n + 1, 2) for c in cp.compositions(n, k)}): yield n, "".join("L" * x + "P" for x in m)
def unbroken(mats):                                    # the dimension of the part of su(5) that commutes with the given matrices
    E = []
    for i in range(5):
        for j in range(5): B = np.zeros((5, 5)); B[i, j] = 1; E.append(np.concatenate([(M @ B @ inv(M) - B).ravel() for M in mats]))
    return 25 - np.linalg.matrix_rank(np.array(E).T, tol=1e-9) - 1
def hand(X):                                           # the cusp's sign sum of X on one state's doublet; None on a wall
    im = np.linalg.eigvals(X).imag; return None if np.abs(im).min() < 1e-9 else int(np.sign(im).sum())
def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 11; CHI = [(0, 0), (1, 0), (0, 1), (1, 1)]; seen, kept, table = 0, {c: 0 for c in CHI}, {}; other = 0
    for n, w in runs(N):
        U = cp.lift(w); (A, ca), (B, cb) = fibre_images(w); mod2 = (np.array([ca, cb]) % 2 == np.eye(2, dtype=int)).all(); turned = abs(abs(np.trace(U)) - 2) > 1e-9
        assert mod2 == (not turned) or abs(np.trace(U)) < 1e-9                    # unturned: the three parities are kept one by one (so do the half turns about a face axis)
        if turned: other += 1; continue
        seen += 1
        for chi in CHI:
            pa, pb = [np.diag(np.diag(P5) ** (e @ np.array(chi) % 2)) for e in (np.array([1, 0]), np.array([0, 1]))]; qa, qb = [np.diag(np.diag(P5) ** (c @ np.array(chi) % 2)) for c in (ca, cb)]
            for k in (1, 2, 3, 4):
                V = np.exp(2j * np.pi * (-2 * k) / 5) * np.eye(5)                  # phi = k/5, the element of SU(5)'s centre
                big = lambda D, F: np.kron(D, np.diag(wedge(F))); X = big(U, V); ra, rb = big(cp.qi, pa), big(cp.qj, pb)
                assert np.abs(X @ ra @ inv(X) - big(A, qa)).max() < 1e-9 and np.abs(X @ rb @ inv(X) - big(B, qb)).max() < 1e-9 and np.abs(big(A, qa) - big(A, pa)).max() < 1e-9     # T x T^-1 = psi(x): flat
                l = ra @ rb @ inv(ra) @ inv(rb); assert np.abs(l + np.eye(64)).max() < 1e-9                                                    # at the cusp l = -1, whatever chi
                g = unbroken([V, pa, pb]); h = {}
                for c, v in zip(SUB, wedge(V)): h.setdefault(NAME[(sum(i < 3 for i in c), sum(i >= 3 for i in c))], set()).add(hand(U * np.sign(np.trace(U).real) * v))
                table.setdefault((chi != (0, 0), k), set()).add((g, tuple((s, h[s].copy().pop() if len(h[s]) == 1 else "mixed") for s in ("Q", "u", "d", "e", "L", "nu"))))
            kept[chi] += 1
    print("closed runs with an odd number of swaps up to size %d: %d leave the cube unturned, %d do not. On each unturned one the background exists for chi = %s" % (N, seen, other, ", ".join("%s" % (c,) for c in CHI if kept[c] == seen)))
    for (split, k), s in sorted(table.items()):
        assert len(s) == 1; g, h = next(iter(s)); print("T in SU(5)'s centre, phi = %d/5, the fibre %s: %2d of SU(5)'s 24 left; S: %s" % (k, "carries the parity (any of the three)" if split else "carries nothing", g, ", ".join("%s %s" % (a, "wall" if b is None else "%+d" % b) for a, b in h)))
if __name__ == "__main__":
    main()
