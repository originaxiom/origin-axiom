"""sm3 (fam1-v1-unset-06): banking recomputation for Q0246 (the free ground current on the figure-eight's end).

Standard library, numpy, scipy; nothing of the producer's, whose proof file I did not open. From Q0008's definitions:
the 13 of SL(2, 25) with U(v) of weights Tr(2 v x^2), its spin lift on 64 by gamma matrices, the central sign, and so
chi(m, n) for m meridians and n longitudes. The current's constant and sign by a mode sum of my own on a flat torus
times a line against the image sum. S by an image sum with a tail bound. The two-angle statement on a grid of the whole
torus with a gradient bound and tails. The end argument is by hand, in the verdict.
Plain run: exit 0. --control reads the sheet's j as the identity on the meridian (no sheet action): the run exits 1.
"""
import itertools
import math
import sys
import numpy as np
from scipy.special import k0


# ---------- F_25 = F_5[d], d^2 = 2
def fm(a, b):
    return ((a[0] * b[0] + 2 * a[1] * b[1]) % 5, (a[0] * b[1] + a[1] * b[0]) % 5)


F25 = [(a, b) for a in range(5) for b in range(5)]
NEG = lambda a: ((-a[0]) % 5, (-a[1]) % 5)
CLS = sorted({min(x, NEG(x)) for x in F25})                              # x modulo sign, 13 classes


def gammas():
    """13 anticommuting hermitian 64 x 64 matrices of square 1"""
    X, Y, Z, E = (np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]], [[1, 0], [0, 1]]))

    def kr(L):
        r = np.eye(1, dtype=complex)
        for m in L:
            r = np.kron(r, m)
        return r
    g = []
    for k in range(6):
        g += [kr([Z] * k + [X] + [E] * (5 - k)), kr([Z] * k + [Y] + [E] * (5 - k))]
    return g + [kr([Z] * 6)]


def weights(v):
    return [2 * fm(v, fm(x, x))[0] * 2 % 5 for x in CLS]                 # Tr(2 v x^2), Tr(a + b d) = 2 a


def spin64(v, G, planes):
    """the lift of order 5 of U(v): on the plane of a pair (k, -k) the rotation by 2 pi k/5 lifts to order 5"""
    w = dict(zip(CLS, weights(v)))
    M = np.eye(64, dtype=complex)
    for i, (x, y) in enumerate(planes):
        assert (w[x] + w[y]) % 5 == 0
        h = 2 * math.pi * (3 * w[x]) / 5                                 # half the angle, modulo 2 pi, of order 5
        M = M @ (math.cos(h) * np.eye(64) + math.sin(h) * G[2 * i] @ G[2 * i + 1])
    return M


def characters():
    G = gammas()
    i5 = (2, 0)                                                          # 2^2 = -1: x -> 2x pairs the weights k and -k
    planes, used = [], {(0, 0)}
    for x in CLS:
        if x not in used:
            y = fm(i5, x)
            y = min(y, NEG(y))
            planes.append((x, y))
            used |= {x, y}
    one = np.eye(64)
    M, L = spin64((1, 0), G, planes), spin64((0, 3), G, planes)          # U(1) and U(-2d)
    ok = np.allclose(M @ L, L @ M) and np.allclose(np.linalg.matrix_power(M, 5), one) and np.allclose(np.linalg.matrix_power(L, 5), one)
    tab = np.zeros((5, 5))
    for m in range(5):
        for n in range(5):
            tab[m, n] = np.trace(np.linalg.matrix_power(M, m) @ np.linalg.matrix_power(L, n)).real
    # the element diag(2, 3), whose square is -I, swaps the two weights of each of the six pairs: a product of six reflections
    P = one.astype(complex)
    for i in range(6):
        P = P @ (G[2 * i] - G[2 * i + 1]) / math.sqrt(2)
    central = np.allclose(P @ P, -one)
    # generators of the planes on which the half angle is +-2 pi m / 5: the trace with the generator inserted
    v1 = weights((1, 0))
    dl = weights((0, 3))
    pl = [i for i, (x, y) in enumerate(planes) if dl[CLS.index(x)] == 0 and (3 * v1[CLS.index(x)]) % 5 in (1, 4)
          or dl[CLS.index(x)] == 0 and (6 * v1[CLS.index(x)]) % 5 in (2, 3)]
    ins = True
    for i in pl:
        s = 1 if (6 * v1[CLS.index(planes[i][0])]) % 5 == 2 else -1
        for m in range(5):
            for n in range(5):
                t = np.trace(np.linalg.matrix_power(M, m) @ np.linalg.matrix_power(L, n) @ G[2 * i] @ G[2 * i + 1])
                ins &= abs(t - (-s) * tab[m, n] * math.tan(2 * math.pi * m / 5)) < 1e-8
    return tab, ok, central, len(pl), ins


def chi_card(m, n):
    r = (m * m - 8 * n * n) % 5
    return np.where((m % 5 == 0) & (n % 5 == 0), 64, np.where((r == 1) | (r == 4), -1, 4))


def constant():
    """one phase exp(2 pi i (a m + b n)) on the lattice (l, l sqrt 12): the vacuum current tr sigma_u (I - sign D)/2,
    D = i sigma.d, by modes with a Gaussian cut e -> 0, against (1/(pi^2 l^3)) sum m sin(2 pi (a m + b n))/(m^2 + 12 n^2)^2"""
    l, a, b, out = 1.3, 0.23, 0.11, []
    w = l * math.sqrt(12)
    N = 900
    kx = 2 * math.pi * (np.arange(-N, N + 1) + a)[:, None] / l
    ky = 2 * math.pi * (np.arange(-3 * N, 3 * N + 1) + b)[None, :] / w
    k2 = kx ** 2 + ky ** 2
    for e in (4e-3, 2e-3, 1e-3):
        x = e * k2 / 2
        # sign D = -sigma.k/|k| on exp(i k x), so tr sigma_u (1 - sign D)/2 = k_u/|k|; the k_z integral gives a K_0
        out.append(float((kx * np.exp(-np.minimum(x, 700)) * np.where(x < 700, k0(np.minimum(x, 700)), 0)).sum()) / (2 * math.pi * l * w))
    m, n = np.arange(-1500, 1501)[:, None], np.arange(-500, 501)[None, :]
    q = (m * m + 12.0 * n * n)
    q[1500, 500] = np.inf
    im = float((m * np.sin(2 * math.pi * (a * m + b * n)) / q ** 2).sum()) / (math.pi ** 2 * l ** 3)
    lim = (8 * out[2] - 6 * out[1] + out[0]) / 3                          # two Richardson steps in e
    return lim, im


def tail(Q):
    """a bound for the sum over m > 0, m^2 + 12 n^2 > Q^2, of chi_max m/(m^2 + 12 n^2)^2, cell by cell against an integral"""
    def part(s):                                                         # the sublattice s Z^2, cells s x s sqrt 12
        dl = s * math.sqrt(13)
        r0 = Q - dl
        # sum of r^-3 <= (1/(s^2 sqrt 12)) x integral over the half plane (widened by a cell) of (r - dl)^-3
        x = r0 - dl
        return (math.pi * (1 / x + dl / (2 * x * x)) + 2 * dl / (2 * x * x)) / (s * s * math.sqrt(12))
    return 4 * part(1) + 64 * part(5)


def main(control):
    tab, grp, central, npl, ins = characters()
    m, n = np.meshgrid(np.arange(5), np.arange(5), indexing="ij")
    c = grp and central and np.allclose(tab, chi_card(m, n), atol=1e-8)
    print("DECISIVE: from Q0008's maps, the 64's character on m meridians and n longitudes, the central sign apart, is the card's "
          "chi (64, -1, 4): %s; the centre -I of SL(2, 25) lifts to -1: %s, which the bounding longitude's spin sign cancels" % (c, central))
    v, im = constant()
    k = abs(v / im - 1) < 2e-4
    print("DECISIVE: the vacuum current of one phase, by modes with a cut removed, equals the image sum with the constant "
          "1/(pi^2 l^3) and its sign: %s" % k)
    # tr over the 2 of j^m with i R_b: -2 i sin(pi m/2); with the 64 and the spinor's trace the current is -2 eta S/(pi^2 l^3)
    j = np.array([[1j, 0], [0, -1j]])
    seq = [np.trace(np.linalg.matrix_power(np.eye(2) if control else j, a) @ (1j * j)) for a in range(8)]
    sheet = all(abs(t + 2j * math.sin(math.pi * a / 2)) < 1e-12 for a, t in enumerate(seq))
    R = 3000
    M, Nn = np.arange(1, R + 1)[:, None], np.arange(-R // 3, R // 3 + 1)[None, :]
    q = M * M + 12.0 * Nn * Nn
    f = np.zeros_like(q) if control else chi_card(M, Nn) * M * np.sin(np.pi * M / 2).round() / q ** 2
    S, T = 2 * math.fsum(f.sum(axis=1)), 2 * tail(R)
    s = sheet and S + T < -11 / 180 and 1.29 < -2 * (S + T) and -2 * (S - T) < 1.71
    print("DECISIVE: tr j^m (i j) = -2 i sin(pi m/2): %s; S = %.4f within %.4f: S < -11/180 and 1.29 < -2 S < 1.71: %s" % (sheet, S, T, s))
    print("DECISIVE: %d geometric plane(s) have half angle +-2 pi m/5 and no longitude part, and there the insertion multiplies chi by "
          "tan(2 pi m/5), as in the card's G: %s" % (npl, ins and npl > 0))
    # the whole torus of angles
    R, N = 300, 1024
    M, Nn = np.arange(1, R + 1)[:, None], np.arange(-(R // 3), R // 3 + 1)[None, :]
    q = M * M + 12.0 * Nn * Nn
    ch = chi_card(M, Nn)
    tn = np.array([math.tan(2 * math.pi * a / 5) if a else 0.0 for a in range(5)]) / math.tan(2 * math.pi / 5)
    A, B = -ch * M * tn[M % 5] / q ** 2, ch * M / q ** 2
    U, V = np.zeros((N, N), complex), np.zeros((N, N), complex)
    np.add.at(U, (M % N + 0 * Nn, Nn % N + 0 * M), A)
    np.add.at(V, (M % N + 0 * Nn, Nn % N + 0 * M), B)
    G, Sp = np.abs((np.fft.ifft2(U) * N * N).real), np.abs((np.fft.ifft2(V) * N * N).imag)
    h = math.pi / N                                                      # every point is within h of the grid in each angle
    eG = h * float((np.abs(A) * (M + np.abs(Nn))).sum()) + tail(R)
    eS = h * float((np.abs(B) * (M + np.abs(Nn))).sum()) + tail(R)
    low = G[Sp <= 0.033 + eS].min() - eG
    g = low > 0.240
    print("DECISIVE: on the whole torus of twists, where the spectator sum is at most 0.033 the geometric sum exceeds %.2f (errors "
          "%.3f and %.3f included), so more than 0.240: %s" % (math.floor(100 * low) / 100, eG, eS, g))
    ok = c and k and s and ins and npl > 0 and g
    print("DECISIVE: every number of the card tested agrees with mine: %s" % bool(ok))
    return ok


if __name__ == "__main__":
    sys.exit(0 if main("--control" in sys.argv) else 1)
