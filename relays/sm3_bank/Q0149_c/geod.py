"""closed geodesics of words in {L, R}: one period as letter pieces on the axes of the word's rotations (exact integers)"""
import numpy as np

Lm = ((1, 0), (1, 1))
Rm = ((1, 1), (0, 1))


def mul(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]))


def word_mat(w):
    M = ((1, 0), (0, 1))
    for ch in w:
        M = mul(M, Lm if ch == "L" else Rm)
    return M


def axis(M):
    """centre, radius, and +1 if the attracting fixed point is the left end"""
    (a, b), (c, d) = M
    tr = a + d
    disc = tr * tr - 4
    sq = np.sqrt(float(disc))
    # fixed points (a - d +- sqrt(disc)) / (2 c); attracting one: |c z + d| < 1 there
    z1 = ((a - d) + sq) / (2 * c)
    z2 = ((a - d) - sq) / (2 * c)
    att = z1 if abs(c * z1 + d) < 1 else z2
    C, R = (z1 + z2) / 2, abs(z1 - z2) / 2
    return C, R, (1 if att < C else -1), 2 * np.arccosh(abs(tr) / 2)


def moebius(g, z):
    return (g[0][0] * z + g[0][1]) / (g[1][0] * z + g[1][1])


def s_of(z, C, R):
    th = np.angle(z - C)
    return np.log(np.tan(th / 2))


def pieces(w, h=0.04):
    """sample points (complex array) and weights (ds, signed by the flow) covering one period of w's closed geodesic"""
    n = len(w)
    rots = [w[k:] + w[:k] for k in range(n)]
    ax = [axis(word_mat(r)) for r in rots]
    tops = [complex(C, R) for C, R, _, _ in ax]
    pts, wts, total = [], [], 0.0
    for k in range(n):
        C, R, dirn, ell = ax[k]
        g = Lm if rots[k][0] == "L" else Rm
        za = tops[k]
        zb = moebius(g, tops[(k + 1) % n])
        sa, sb = s_of(za, C, R), s_of(zb, C, R)
        seg = sb - sa
        m = max(2, int(np.ceil(abs(seg) / h)))
        ss = sa + (np.arange(m) + 0.5) * seg / m
        th = 2 * np.arctan(np.exp(ss))
        pts.append(C + R * np.exp(1j * th))
        wts.append(np.full(m, -dirn * seg / m))
        total += -dirn * seg
    return np.concatenate(pts), np.concatenate(wts), total, ax[0][3]


def reduce(z):
    """to the fundamental domain, then |x| (the mirror)"""
    z = np.array(z, complex)
    for _ in range(200):
        z = z - np.round(z.real)
        m = np.abs(z) < 1 - 1e-14
        if not m.any():
            break
        z[m] = -1 / z[m]
    return np.abs(z.real) + 1j * z.imag
