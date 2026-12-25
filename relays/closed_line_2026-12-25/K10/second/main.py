"""Step 3. Integrals over N and the binary cubic.

Integration: a smooth partition of unity b(x)/B(x), b = exp(-al cosh d(x,p)),
B = sum of b over the group, and a plain cubic lattice in normal coordinates
v (x = exp_p v), turned and shifted at random. The fields are taken at the
point folded back into the domain. The volume of N comes out as a test.

usage: main.py run
"""
import sys
import time
import numpy as np
from spaces import J, Group, inv
from waves import Family, solve


def lattice(step, rad, seed):
    rng = np.random.default_rng(seed)
    m = int(rad / step) + 2
    k = np.arange(-m, m + 1)
    g = np.stack(np.meshgrid(k, k, k, indexing="ij"), -1).reshape(-1, 3)
    Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    v = ((g + rng.random(3)) * step) @ Q.T
    r = np.linalg.norm(v, axis=1)
    v, r = v[r < rad], r[r < rad]
    sh = np.sinh(r) / r
    return np.hstack([np.cosh(r)[:, None], sh[:, None] * v]), \
        sh ** 2 * step ** 3


def fold(G, x):
    """nearest-image folding into the Dirichlet domain"""
    x = x.copy()
    P = G.faces[:, :, 0] @ J
    I = np.array([inv(g) for g in G.faces])
    todo = np.arange(len(x))
    for _ in range(60):
        d = -(x[todo] @ P.T)
        k = d.argmin(1)
        go = d[np.arange(len(todo)), k] < x[todo, 0] - 1e-12
        todo, k = todo[go], k[go]
        if len(todo) == 0:
            break
        x[todo] = np.einsum("nij,nj->ni", I[k], x[todo])
        x[todo, 0] = np.sqrt(1 + (x[todo, 1:] ** 2).sum(1))
    return x


def quadrature(G, step, alpha, seed):
    x, w = lattice(step, np.arccosh(np.cosh(G.outer) + 36 / alpha), seed)
    y = fold(G, x)
    e = np.exp(-alpha * (x[:, 0] - y[:, 0])) * w
    keep = e > 1e-12 * e.max()
    x, y, e = x[keep], y[keep], e[keep]
    P = G.els[:, :, 0] @ J
    B = np.zeros(len(y))
    for a in range(0, len(y), 3000):
        z = y[a:a + 3000]
        B[a:a + 3000] = np.exp(-alpha * (-(z @ P.T) - z[:, :1])).sum(1)
    return y, e / B


def cubic(I2, I3, I4, V):
    """Normal form from the integrals of <a,b>, tr(abc), <a,b><c,d>."""
    w, U = np.linalg.eigh(I2)
    T = U @ np.diag(w ** -0.5) @ U.T
    c3 = np.sqrt(V) / 3 * np.einsum("abc,ai,bj,ck->ijk", I3, T, T, T)
    q = V * np.einsum("abcd,ai,bj,ck,dl->ijkl", I4, T, T, T, T)
    c30, c21, c12, c03 = (c3[0, 0, 0], 3 * c3[0, 0, 1], 3 * c3[0, 1, 1],
                          c3[1, 1, 1])
    A = ((c30 - c12) + 1j * (c21 - c03)) / 4
    B = ((3 * c30 + c12) + 1j * (c21 + 3 * c03)) / 4
    d = np.angle(B ** 3 * A.conjugate()) if abs(A) * abs(B) > 0 else 0.0
    t = np.linspace(0, np.pi, 7201)
    y = np.stack([np.cos(t), np.sin(t)])
    W = np.einsum("ijkl,in,jn,kn,ln->n", q, y, y, y, y)
    return abs(A), abs(B), d, W.min(), W.max()


def integrals(h, w):
    hJ = h @ J
    g2 = np.einsum("naij,nbji->nab", hJ, hJ)
    pr = np.einsum("naij,nbjk->nabik", hJ, hJ)
    g3 = np.einsum("nabik,ncki->nabc", pr, hJ)
    g3 = (g3 + g3.transpose(0, 2, 1, 3)) / 2
    return (np.einsum("n,nab->ab", w, g2), np.einsum("n,nabc->abc", w, g3),
            np.einsum("n,nab,ncd->abcd", w, g2, g2),
            np.abs(np.einsum("naii->na", hJ)).max() / np.sqrt(g2.max()))


def one(G, coc, kind, n, npts, step, alpha, seed, radius=3.0):
    t = time.time()
    fam = Family(kind, n, seed + 100, radius)
    c, rV, rH, cond, size = solve(G, coc, fam, npts, seed)
    y, w = quadrature(G, step, alpha, seed + 200)
    h = fam.field(y, c)
    I2, I3, I4, tr = integrals(h, w)
    vol = w.sum()
    A, B, d, W0, W1 = cubic(I2, I3, I4, G.volume)
    ds = f"{d:+.6f}" if min(A, B) > 1e-3 else "not defined"
    print(f"{G.run:9s} {kind} n={n} pts={npts} step={step} al={alpha}"
          f" seed={seed} | jump V {rV:.1e} h {rH:.1e} trace {tr:.0e}"
          f" vol err {vol-G.volume:+.1e} nodes {len(y)} |\n"
          f"          |A| {A:.7f} |B| {B:.7f} delta {ds}"
          f" W {W0:.6f} {W1:.6f}  [{time.time()-t:.0f} s]", flush=True)
    return A, B, d, W0, W1


if __name__ == "__main__":
    run = sys.argv[1]
    G = Group(run)
    coc = G.cocycles()
    print(f"{run}: V {G.volume:.6f} outer radius {G.outer:.4f}"
          f" faces {len(G.faces)} dim H1 {G.dimH}")
    big = G.outer > 1.6
    one(G, coc, "plane", 400, 500, 0.25, 3.0, 1)
    one(G, coc, "plane", 800, 700, 0.2, 2.5, 2)
    one(G, coc, "plane", 1600 if big else 1200, 1000, 0.15, 2.5, 3)
    one(G, coc, "point", 1000, 900, 0.2, 2.5, 4)
