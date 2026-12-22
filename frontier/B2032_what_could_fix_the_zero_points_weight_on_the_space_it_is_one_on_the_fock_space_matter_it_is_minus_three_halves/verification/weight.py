"""B2032 (data-free). The zero point's weight, by what the coupling acts on. See EXPECTATIONS_HASHED.md.  Run: python3 weight.py (seconds).
Fock space of W = C^5: 32 states, creators a+_x (Jordan-Wigner). T on W becomes G_c(T) = sum T_xy (a+_x a_y - (c/5) delta_xy)."""
import itertools, json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
z = np.exp(2j * np.pi / 5); X = np.roll(np.eye(5), 1, axis=0).astype(complex); Z = np.diag([z ** k for k in range(5)])
D = lambda a, b: z ** (3 * a * b % 5) * np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b)
PTS = list(itertools.product(range(5), repeat=2)); I5, I32 = np.eye(5), np.eye(32)
_s, _p = np.diag([1.0, -1.0]), np.array([[0, 0], [1.0, 0]])                       # sign, creator on one mode


def creator(x):
    M = np.eye(1)
    for k in range(5): M = np.kron(M, _p if k == x else (_s if k < x else np.eye(2)))
    return M


UP = [creator(x) for x in range(5)]; DN = [m.T for m in UP]; N = sum(u @ d for u, d in zip(UP, DN)); VAC = np.eye(32)[:, 0]
G = lambda T, c: sum(T[x, y] * UP[x] @ DN[y] for x in range(5) for y in range(5)) - c / 5 * np.trace(T) * I32
FULL = UP[0] @ UP[1] @ UP[2] @ UP[3] @ UP[4] @ VAC
HOLES = np.stack([DN[x] @ FULL for x in range(5)], axis=1)                           # the five four-fold filled states
on_holes = lambda M: HOLES.conj().T @ M @ HOLES


def weight_on_the_5bar(c):
    """G_c on the holes is -(T - tr T/5)^t on the traceless part and (4 - c) on the identity: the weight relative to -T^t"""
    err = max(np.abs(on_holes(G(D(*w), c)) + D(*w).T).max() for w in PTS if w != (0, 0)); one = on_holes(G(I5, c)); s = one[0, 0].real
    return -s, max(err, np.abs(one - s * I5).max())


def swap():
    """the exchange of empty and full: a unitary C with C a_x C^-1 = +- a+_x for every x"""
    C = I32
    for u, d in zip(UP, DN): C = C @ (u + d)
    return C


def main():
    out = {}
    for c in (0, 2.5, 5, 1): out["weight at c = %s" % c], out["error at c = %s" % c] = weight_on_the_5bar(c)
    C = swap(); T = np.random.default_rng(3).normal(size=(5, 5))
    keep = lambda c: float(np.linalg.norm(C @ G(I5, c) @ np.linalg.inv(C) + G(I5, c)) / 32 ** 0.5)     # the identity must go to minus itself, as every T goes to -T^t
    out["swap error, traceless T"] = float(np.linalg.norm(C @ G(T - np.trace(T) / 5 * I5, 0) @ np.linalg.inv(C) + G((T - np.trace(T) / 5 * I5).T, 0)))
    out["swap error of the identity by c"] = {str(c): keep(c) for c in (0, 1, 2, 2.5, 3, 4, 5)}
    norms = [np.trace(G(D(*w), 2.5).conj().T @ G(D(*w), 2.5)).real for w in PTS]; out["norms of the 25 at c = 5/2, over 8 tr(D+ D)"] = [min(norms) / 40, max(norms) / 40]
    out["norm of the identity at c = 0, over the same"] = float(np.trace(G(I5, 0) @ G(I5, 0)).real / 40)
    gam = [u + d for u, d in zip(UP, DN)] + [1j * (u - d) for u, d in zip(UP, DN)]; B = np.stack([(gam[i] @ gam[j]).ravel() for i in range(10) for j in range(i)], axis=1)
    res = lambda M: float(np.linalg.norm(M.ravel() - B @ np.linalg.lstsq(B, M.ravel(), rcond=None)[0]) / np.linalg.norm(M))
    out["distance from so(10): the 25 at c = 5/2, the identity at c = 0 and 5"] = [max(res(G(D(*w), 2.5)) for w in PTS), res(G(I5, 0)), res(G(I5, 5))]
    g = json.loads(next(HERE.parents[1].glob("B2031_*")).joinpath("verification", "couplings.json").read_text()); rows = []
    M = lambda x, y, i, j, r: np.array([[complex(float(v[0]), float(v[1])) for v in row] for row in g["%s,%s,%d,%d" % (x, y, i, j)][r]])
    rat = lambda Y: (lambda s: [float(s[1] / s[0]), float(s[2] / s[0])])(np.linalg.svd(Y, compute_uv=False)); left = lambda Y: np.linalg.svd(Y)[0]
    for x in ("0.13", "0.31"):
        for r in ("S", "St"):
            for y in (1.7, 3.0, 5.0, 8.0):
                A = M(x, y, 0, 0, r); F = sum(z ** (-i * j % 5) * M(x, y, i, j, r) for i, j in PTS if (i, j) != (0, 0)); Y3, Y2 = -1.5 * A + F / 6, -1.5 * A - F / 4
                rows.append(dict(x=x, reading=r, y=y, two_over_three=float(np.linalg.norm(Y2) / np.linalg.norm(Y3)), up=rat(A), three=rat(Y3), two=rat(Y2),
                                 heavy_overlap=[float(abs(left(A)[:, 0].conj() @ left(Y)[:, 0])) for Y in (Y3, Y2)]))
    out["rows"] = rows; (HERE / "weight.json").write_text(json.dumps(out, indent=1) + "\n")
    for k, v in out.items():
        if k != "rows": print(k, v)
    for q in rows: print("Re %s %-2s y = %.1f | the 2 over the 3: %.5f | s2/s3: up %.3e, the 3 %.3e, the 2 %.3e; the 2's over the 3's %.3f | heavy states against up: %.4f %.4f" % (
        q["x"], q["reading"], q["y"], q["two_over_three"], q["up"][0], q["three"][0], q["two"][0], q["two"][0] / q["three"][0], *q["heavy_overlap"]))


if __name__ == "__main__": main()
