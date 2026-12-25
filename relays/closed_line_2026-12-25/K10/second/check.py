"""Step 4. Tests that do not enter the main numbers.

1 count   : only the tensor h is matched across the faces, no cocycle is
            used. Smallest singular values (sines of angles between
            'matches on faces' and 'has size one inside').
2 local   : curl, trace and h = Hess f - f g by central differences of the
            fitted field at random points of the domain.
3 det     : determinant in an orthonormal frame against tr(h^3)/3.
4 base    : another base point, another domain, another random seed.
5 quasi   : plain quasi-random points in the domain (coarse).

usage: check.py run
"""
import sys
import numpy as np
from scipy.stats import qmc
from spaces import J, Group, boost_to, inv
from waves import Family, solve, face_points, jump_rows, frame_rows
from main import one, integrals, cubic


def inside(G, m, seed):
    """quasi-random points, uniform for hyperbolic volume, in the domain"""
    q = qmc.Sobol(3, seed=seed).random(m)
    R = G.outer
    r = np.linspace(0, R, 20001)
    cdf = np.sinh(2 * r) - 2 * r
    rr = np.interp(q[:, 0] * cdf[-1], cdf, r)
    z = 2 * q[:, 1] - 1
    ph = 2 * np.pi * q[:, 2]
    s = np.sqrt(1 - z * z)
    n = np.stack([s * np.cos(ph), s * np.sin(ph), z], 1)
    x = np.hstack([np.cosh(rr)[:, None], np.sinh(rr)[:, None] * n])
    d = -(x @ (G.faces[:, :, 0] @ J).T)
    ok = (d >= x[:, :1] - 1e-13).all(1)
    return x[ok], np.pi * cdf[-1] / m


def count(G, n=500):
    fam = Family("plane", n, 11)
    rng = np.random.default_rng(12)
    fi, Y, X = face_points(G, 500, rng)
    A = jump_rows(G, fam, fi, Y, X)[0][2000:, :n]
    x, _ = inside(G, 1024, 13)
    x = x[:400]
    B = np.einsum("nms,nks->nmk", frame_rows(x), fam.H(x)).reshape(-1, n)
    A, B = A / np.sqrt(len(Y)), B / np.sqrt(len(x))
    M = np.vstack([A, B])
    sc = np.linalg.norm(M, axis=0)
    U, s, _ = np.linalg.svd(M / sc, full_matrices=False)
    U = U[:, s > 1e-9 * s[0]]
    t = np.sort(np.linalg.svd(U[:len(A)], compute_uv=False))
    return t[:5]


def local(G, fam, c, e2=4e-3):
    """central differences of the homogeneous extensions in R^{3,1}"""
    rng = np.random.default_rng(14)
    x, _ = inside(G, 256, 15)
    x = x[:20]
    e = 1e-3

    def ext(z, what):
        r = np.sqrt(-np.einsum("ni,ij,nj->n", z, J, z))
        y = z / r[:, None]
        if what == "H":      # degree -1, indices down
            h = fam.field(y, c[:, :1])[:, 0]
            return (J @ h @ J) / r[:, None, None]
        u, *_ = fam.radial(y)
        if fam.kind == "plane":
            f = u ** -3
        else:
            f = fam.scale * np.exp(-2 * np.arccosh(u)) / np.sqrt(u * u - 1)
        return r * (f @ c[:, 0])
    E = np.eye(4) * e
    dH = np.stack([(8 * (ext(x + E[m], "H") - ext(x - E[m], "H"))
                    - (ext(x + 2 * E[m], "H") - ext(x - 2 * E[m], "H")))
                   / (12 * e) for m in range(4)], 1)
    size = np.abs(ext(x, "H")).max()
    curl = np.abs(dH - dH.transpose(0, 2, 1, 3)).max() / np.abs(dH).max()
    e = e2
    E = np.eye(4) * e
    H2 = np.empty((len(x), 4, 4))
    for i in range(4):
        for j in range(4):
            H2[:, i, j] = (ext(x + E[i] + E[j], "F") - ext(x + E[i] - E[j], "F")
                           - ext(x - E[i] + E[j], "F")
                           + ext(x - E[i] - E[j], "F")) / (4 * e * e)
    hes = np.abs(H2 - ext(x, "H")).max() / size
    h = fam.field(x, c)[:, 0]
    w = []
    for p, k in zip(x, h):
        Q = inv(boost_to(p))
        m = Q @ k @ Q.T
        w.append([abs(np.trace(m[1:, 1:])), np.abs(m[0]).max(),
                  abs(np.linalg.det(m[1:, 1:])
                      - np.trace(np.linalg.matrix_power(k @ J, 3)) / 3)])
    w = np.array(w).max(0)
    return curl, hes, w[0] / size, w[1] / size, w[2] / size ** 3


if __name__ == "__main__":
    run = sys.argv[1]
    G = Group(run)
    coc = G.cocycles()
    print(f"{run}: outer radius {G.outer:.4f}, base point"
          f" {np.round(G.v, 4)}")
    print("  count: five smallest values",
          " ".join(f"{v:.1e}" for v in count(G)))
    fam = Family("plane", 800, 21)
    c, *_ = solve(G, coc, fam, 700, 22)
    r = local(G, fam, c)
    r2 = local(G, fam, c, 2e-3)
    print(f"  local: curl {r[0]:.0e}, h - (Hess f - f g) {r[1]:.1e} at step"
          f" 0.004 and {r2[1]:.1e} at step 0.002,"
          f" trace {r[2]:.0e}, h x {r[3]:.0e}, det test {r[4]:.0e}"
          f" (all relative)")
    for m in (2 ** 15, 2 ** 18):
        y, w = inside(G, m, 23)
        h = fam.field(y, c)
        I2, I3, I4, _ = integrals(h, np.full(len(y), w))
        A, B, d, W0, W1 = cubic(I2, I3, I4, G.volume)
        print(f"  quasi {len(y):7d} points: V {w*len(y):.4f} |A| {A:.5f}"
              f" |B| {B:.5f} W {W0:.4f} {W1:.4f}")
    G2 = Group(run, seed=31, tries=150, away=G.p)
    print(f"  second base point {np.round(G2.v, 4)}, at distance"
          f" {G2.shift:.3f} from the first, outer radius"
          f" {G2.outer:.4f}, faces {len(G2.faces)}")
    one(G2, G2.cocycles(), "plane", 1400, 1100, 0.2, 2.5, 32)
