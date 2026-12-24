"""This seat's code for closed orbits of the two chart maps, their volumes and second derivatives. mpmath only.
F_L(u, v) = (u, u v)/(v^2 + 1), shape v^2/(v^2 + 1); F_R(u, v) = (u v, v)/(u^2 + 1), shape 1/(u^2 + 1). A word is applied from its last letter to its first."""
import mpmath as mp


def step(c, u, v):
    if c == "L":
        d = v * v + 1
        return u / d, u * v / d, v * v / d
    d = u * u + 1
    return u * v / d, v / d, 1 / d


def jac(c, u, v):
    if c == "L":
        d = v * v + 1
        return ((1 / d, -2 * u * v / d ** 2), (v / d, u * (1 - v * v) / d ** 2))
    d = u * u + 1
    return ((v * (1 - u * u) / d ** 2, u / d), (-2 * u * v / d ** 2, 1 / d))


def mul(A, B):
    return tuple(tuple(A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in (0, 1)) for i in (0, 1))


def app(A, x):
    return A[0][0] * x[0] + A[0][1] * x[1], A[1][0] * x[0] + A[1][1] * x[1]


def residual(seq, orb):
    n = len(seq)
    r = []
    for j in range(n):
        a, b, _ = step(seq[j], *orb[j])
        t = orb[(j + 1) % n]
        r.append((a - t[0], b - t[1]))
    return r, max(abs(x) for q in r for x in q)


def polish(seq, orb, tol, most=60):
    """Newton for all the points at once: d_{j+1} = A_j d_j + r_j round the cycle. Returns the orbit, the number of steps, the last residual"""
    n = len(seq)
    for it in range(most):
        r, size = residual(seq, orb)
        if size < tol:
            return orb, it, size
        if size > 1e6:
            break
        P, c = ((mp.mpf(1), mp.mpf(0)), (mp.mpf(0), mp.mpf(1))), (mp.mpf(0), mp.mpf(0))
        As = [jac(seq[j], *orb[j]) for j in range(n)]
        for j in range(n):
            P = mul(As[j], P)
            q = app(As[j], c)
            c = (q[0] + r[j][0], q[1] + r[j][1])
        a, b, e, d = 1 - P[0][0], -P[0][1], -P[1][0], 1 - P[1][1]
        det = a * d - b * e
        x = ((d * c[0] - b * c[1]) / det, (a * c[1] - e * c[0]) / det)
        out = []
        for j in range(n):
            out.append((orb[j][0] + x[0], orb[j][1] + x[1]))
            q = app(As[j], x)
            x = (q[0] + r[j][0], q[1] + r[j][1])
        orb = out
    return None, most, size


def D(w):
    """the Bloch-Wigner function"""
    return mp.im(mp.polylog(2, w)) + mp.arg(1 - w) * mp.log(abs(w))


def shapes(seq, orb):
    return [step(c, *p)[2] for c, p in zip(seq, orb)]


def volume(seq, orb):
    return mp.fsum(D(w) for w in shapes(seq, orb))


def iterate(seq, z):
    orb = [z]
    for c in seq[:-1]:
        orb.append(step(c, *orb[-1])[:2])
    return orb


def monodromy(seq, orb):
    P = ((mp.mpf(1), mp.mpf(0)), (mp.mpf(0), mp.mpf(1)))
    for c, p in zip(seq, orb):
        P = mul(jac(c, *p), P)
    return P


def seed(ur, ui, vr, vi):
    t = mp.mpf(10) ** 12
    return mp.mpc(ur, ui) / t, mp.mpc(vr, vi) / t


def silver():
    z2 = mp.sqrt(2) * (1 + 1j)
    y2 = mp.sqrt(mp.mpc(2, 2))
    x2 = -y2 * z2 ** 3 / 8
    return x2 / z2, y2 / z2


START = {"LR": ((0.4, -0.8), (1.1, 0.1)), "LLRR": ((0.3, -0.8), (0.8, -0.3)), "LLLRRR": ((0.3, -0.7), (0.6, -0.4))}


def base(P, tol):
    """the closed orbit of the word P with every shape in the upper half plane, by Newton from a rough start; the positive shapes single it out"""
    seq = P[::-1]
    (a, b), (c, d) = START[P]
    orb, _, _ = polish(seq, iterate(seq, (mp.mpc(a, b), mp.mpc(c, d))), tol)
    return orb if orb and positive(seq, orb) else None


def positive(seq, orb):
    return all(mp.im(w) > mp.mpf(10) ** -9 for w in shapes(seq, orb))


def family(H, P, k0, z0, ks, cyc, tol, report=None):
    """the orbits of H P^k for k in ks, from the seed at k0, by inserting the ground cycle at floor((k - 1)/2) |P|"""
    rP, rH, n = P[::-1], H[::-1], len(P)
    orb, k = iterate(rP * k0 + rH, z0), k0
    out, steps = {}, {}
    while True:
        orb, it, size = polish(rP * k + rH, orb, tol)
        if orb is None:
            return None, steps
        steps[k] = it
        if k in ks:
            out[k] = (rP * k + rH, orb)
        if k == max(ks):
            return out, steps
        i = ((k - 1) // 2) * n
        orb = orb[:i] + cyc + orb[i:]
        k += 1
