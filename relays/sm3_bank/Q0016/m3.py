"""card Q0016's quantities from its definitions (sm3): Y_f, rho, t, s_L, a, S, F, in the two readings"""
import numpy as np

SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]


def dot_sigma(h):
    return sum(h[i] * SIG[i] for i in range(3))


def Y(H, M):
    return np.array([[np.trace(SIG[a] @ H @ SIG[b] @ M) / 2 for b in range(3)] for a in range(3)])


def F_of(t, S):
    if t <= S / (2 * (1 + S)):
        return S * S / (2 * (1 + 2 * S))
    if t <= S:
        return S * t / (1 + 2 * t)
    return t * t / (1 + 2 * t)


def trial(h, Mu, Md, reading):
    Hu = dot_sigma(np.conj(h)) if reading == 1 else dot_sigma(h)
    Hd = dot_sigma(h)
    Yu, Yd = Y(Hu, Mu), Y(Hd, Md)
    Uu, su, _ = np.linalg.svd(Yu)
    Ud, sd, _ = np.linalg.svd(Yd)
    rho = max(su[1] / su[0], sd[1] / sd[0])
    r = abs(h @ h) / np.vdot(h, h).real
    t = r / (1 + np.sqrt(max(0.0, 1 - r * r)))
    ru = np.linalg.svd(Mu)[2][0].conj()          # top right singular vectors
    rd = np.linalg.svd(Md)[2][0].conj()
    sL = abs(ru[0] * rd[1] - ru[1] * rd[0])
    a = abs(np.vdot(Uu[:, 0], Ud[:, 0]))
    S = np.sin(max(0.0, np.arccos(np.clip((1 + sL) / (3 - sL), -1, 1)) - np.arccos(np.clip(a, -1, 1))) / 2)
    return rho, F_of(t, S), a


def cn(rng, *shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def sample(rng, mode):
    """my own reading of the card's six named modes"""
    h, Mu, Md = cn(rng, 3), cn(rng, 2, 2), cn(rng, 2, 2)
    e = 10 ** rng.uniform(-4, -1)
    if mode == 1:                                # nearly null Higgs: h . h ~ 0
        x = rng.normal(size=3); y = rng.normal(size=3); y -= (y @ x) / (x @ x) * x; y *= np.linalg.norm(x) / np.linalg.norm(y)
        h = x + 1j * y + e * cn(rng, 3)
    elif mode == 2:                              # nearly real Higgs
        h = rng.normal(size=3) + 1j * e * rng.normal(size=3)
    elif mode == 3:                              # nearly rank-one channels
        Mu = np.outer(cn(rng, 2), cn(rng, 2).conj()) + e * cn(rng, 2, 2)
        Md = np.outer(cn(rng, 2), cn(rng, 2).conj()) + e * cn(rng, 2, 2)
    elif mode in (4, 5):                         # equal (4) or orthogonal (5) top right vectors
        v = cn(rng, 2); v /= np.linalg.norm(v)
        w = np.array([-np.conj(v[1]), np.conj(v[0])])
        vd = v if mode == 4 else w
        for k in (0, 1):
            x = cn(rng, 2); y = cn(rng, 2); s1, s2 = sorted(np.abs(rng.normal(size=2)) + 0.05, reverse=True)
            vv = v if k == 0 else vd
            ww = np.array([-np.conj(vv[1]), np.conj(vv[0])])
            x /= np.linalg.norm(x); y = y - np.vdot(x, y) * x; y /= np.linalg.norm(y)
            M = s1 * np.outer(x, vv.conj()) + s2 * np.outer(y, ww.conj()) + e * cn(rng, 2, 2)
            if k == 0:
                Mu = M
            else:
                Md = M
    return h, Mu, Md
