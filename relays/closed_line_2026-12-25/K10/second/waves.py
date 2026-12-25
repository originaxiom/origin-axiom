"""Step 2. The waves. Two families of exact solutions of Lap f = 3 f.

plane : f = u^-3,  u = -<x, xi>, xi null (points of the sphere at infinity)
point : f = exp(-2 r)/sinh(r), r = distance to a source outside the domain

F = homogeneous extension of f of degree 1; V = gradient of F in R^{3,1}
(four numbers), H = second derivatives of F (h, with H x = 0).
On the universal cover V(g x) = g V(x) + a_g and h(g x) = g h(x).
The coefficients are fitted by least squares on random points of the faces
of the Dirichlet domain of our base point.
"""
import numpy as np
from spaces import J, Group, boost_to, inv

SYM = [(i, j) for i in range(4) for j in range(i, 4)]


def sphere(n, seed):
    k = np.arange(n) + 0.5
    z = 1 - 2 * k / n
    ph = np.pi * (1 + 5 ** 0.5) * k
    s = np.sqrt(1 - z * z)
    P = np.stack([s * np.cos(ph), s * np.sin(ph), z], 1)
    Q, R = np.linalg.qr(np.random.default_rng(seed).normal(size=(3, 3)))
    return P @ (Q * np.sign(np.diag(R))).T


class Family:
    def __init__(self, kind, n, seed=5, radius=3.0):
        self.kind, self.n = kind, n
        S = sphere(n, seed)
        if kind == "plane":
            self.xi = np.hstack([np.ones((n, 1)), S])
        else:
            self.xi = np.hstack([np.full((n, 1), np.cosh(radius)),
                                 np.sinh(radius) * S])
            self.scale = np.exp(3 * radius)

    # V = p(u) xi + q(u) x ;  H = A(u) xi_T xi_T + C(u) (g + x x)
    # with xi_T = xi - u x
    def radial(self, x):
        u = -(x @ J) @ self.xi.T
        if self.kind == "plane":
            f = u ** -3
            return u, 3 * f / u, -4 * f, 12 * f / u ** 2, -4 * f
        s = np.sqrt(u * u - 1)
        ct = u / s
        f = self.scale * (u - s) ** 2 / s          # exp(-2r)/sinh r
        f1 = -f * (2 + ct)                         # f'
        A = 2 * f * (1 + ct) ** 2                  # f'' - f
        # grad r = (u x - xi)/s ; V = f' grad r - f x
        return u, -f1 / s, f1 * ct - f, 1.5 * A / s ** 2, -0.5 * A

    def V(self, x):
        """points x waves x 4"""
        u, p, q, _, _ = self.radial(x)
        return p[..., None] * self.xi[None] + q[..., None] * x[:, None, :]

    def H(self, x):
        """points x waves x 10 (upper part of the 4x4 matrix)"""
        u, _, _, A, C = self.radial(x)
        T = self.xi[None] - u[..., None] * x[:, None, :]
        out = np.empty(u.shape + (10,))
        for m, (i, j) in enumerate(SYM):
            g = J[i, j] + x[:, i] * x[:, j]
            out[..., m] = A * T[..., i] * T[..., j] + C * g[:, None]
        return out

    def field(self, x, c):
        """h of the combinations c (waves x k): points x k x 4 x 4"""
        k = c.shape[1]
        out = np.empty((len(x), k, 4, 4))
        P = self.xi
        for a0 in range(0, len(x), 4000):
            y = x[a0:a0 + 4000]
            u, _, _, A, C = self.radial(y)
            g = J[None] + y[:, :, None] * y[:, None, :]
            for m in range(k):
                S = np.empty((len(y), 4, 4))
                for i, j in SYM:
                    S[:, i, j] = S[:, j, i] = A @ (c[:, m] * P[:, i] * P[:, j])
                # projector to the tangent space: v -> v + <v,x> x
                Q = np.eye(4)[None] + y[:, :, None] * (y @ J)[:, None, :]
                S = Q @ S @ np.swapaxes(Q, 1, 2)
                out[a0:a0 + 4000, m] = S + (C @ c[:, m])[:, None, None] * g
        return out


def frame_rows(x):
    """Matrix that carries a tensor at x (10 numbers) to 6 numbers in an
    orthonormal frame at x, off-diagonal ones times sqrt 2."""
    W = np.zeros((len(x), 6, 10))
    for k, p in enumerate(x):
        E = inv(boost_to(p))[1:]
        m = 0
        for a in range(3):
            for b in range(a, 3):
                w = 1.0 if a == b else np.sqrt(2)
                for t, (i, j) in enumerate(SYM):
                    v = E[a, i] * E[b, j]
                    if i != j:
                        v += E[a, j] * E[b, i]
                    W[k, m, t] = w * v
                m += 1
    return W


def face_points(G, n, rng):
    """n random points on the faces, one face of each pair.
    Returns face index, y on the face of g, x = g^-1 y."""
    polys, areas = [], []
    for k, (hs, V) in enumerate(((h, G.verts) for h in G.planes)):
        if G.partner[k] < k:
            continue
        on = V[np.abs(V @ hs[:3] + hs[3]) < 1e-9]
        c = on.mean(0)
        e1 = on[0] - c
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(hs[:3], e1)
        on = on[np.argsort(np.arctan2((on - c) @ e2, (on - c) @ e1))]
        for i in range(len(on)):
            a, b = on[i], on[(i + 1) % len(on)]
            ar = 0.5 * np.linalg.norm(np.cross(a - c, b - c))
            if ar > 1e-14:
                polys.append((k, c, a, b))
                areas.append(ar)
    areas = np.array(areas)
    pick = rng.choice(len(polys), size=n, p=areas / areas.sum())
    fi, Y = np.empty(n, int), np.empty((n, 4))
    for m, t in enumerate(pick):
        k, c, a, b = polys[t]
        r, s = rng.random(2)
        if r + s > 1:
            r, s = 1 - r, 1 - s
        v = c + r * (a - c) + s * (b - c)
        fi[m] = k
        Y[m] = np.array([1, *v]) / np.sqrt(1 - v @ v)
    X = np.einsum("nij,nj->ni", np.array([inv(g) for g in G.faces])[fi], Y)
    return fi, Y, X


def symmap(g):
    """10x10 matrix of S -> g S g^T on symmetric matrices."""
    M = np.zeros((10, 10))
    for t, (i, j) in enumerate(SYM):
        E = np.zeros((4, 4))
        E[i, j] = E[j, i] = 1
        R = g @ E @ g.T
        for s, (a, b) in enumerate(SYM):
            M[s, t] = R[a, b]
    return M


def jump_rows(G, fam, fi, Y, X, coc=None):
    """Rows: V(y) - g V(x) = a_g (4) and h(y) - g h(x) = 0 (6)."""
    gx = G.faces[fi]
    n = len(Y)
    dV = fam.V(Y) - np.einsum("nij,nkj->nki", gx, fam.V(X))
    SM = np.array([symmap(g) for g in G.faces])[fi]
    dH = fam.H(Y) - np.einsum("nst,nkt->nks", SM, fam.H(X))
    W = frame_rows(Y)
    dH = np.einsum("nms,nks->nkm", W, dH)
    A1 = np.swapaxes(dV, 1, 2).reshape(4 * n, fam.n)
    A2 = np.swapaxes(dH, 1, 2).reshape(6 * n, fam.n)
    L = (np.eye(4)[None] - gx).reshape(4 * n, 4)
    A = np.vstack([np.hstack([A1, L]),
                   np.hstack([A2, np.zeros((6 * n, 4))])])
    if coc is None:
        return A, None
    b = np.vstack([coc[:, fi].transpose(1, 2, 0).reshape(4 * n, -1),
                   np.zeros((6 * n, len(coc)))])
    return A, b


def solve(G, coc, fam, npts, seed):
    rng = np.random.default_rng(seed)
    fi, Y, X = face_points(G, npts, rng)
    A, b = jump_rows(G, fam, fi, Y, X, coc)
    sc = np.linalg.norm(A, axis=0)
    U, s, Vt = np.linalg.svd(A / sc, full_matrices=False)
    keep = s > 1e-13 * s[0]
    c = (Vt[keep].T @ ((U[:, keep].T @ b) / s[keep, None])) / sc[:, None]
    # residual on fresh points
    fi, Y, X = face_points(G, 400, rng)
    A, b = jump_rows(G, fam, fi, Y, X, coc)
    r = (A @ c - b)
    h = fam.field(Y, c[:fam.n])
    size = np.sqrt(np.einsum("nkij,ia,jb,nkab->nk", h, J, J, h).mean())
    rV = np.sqrt((r[:1600] ** 2).reshape(400, 4, -1).sum(1)).max()
    rH = np.sqrt((r[1600:] ** 2).reshape(400, 6, -1).sum(1)).max()
    return c[:fam.n], rV / size, rH / size, s[0] / s[keep][-1], size
