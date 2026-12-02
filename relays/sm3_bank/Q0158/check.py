"""sm3 (fam1-v1-unset-06): banking recomputation for Q0158 (step 5's scale joint), the parts decidable from its card.

Frame C at the fixed end L_2 = 11/5, sector by sector with S (sec.py, on my frame in ../Q0163); r_2 = s2/s3 and
r_1 = s1/s3 averaged over the 24 points; a table of r on F_+ (grid_r.py -> r_grid.json, pinned; double precision below
height 7.5, 30 + 2y digits above; beyond 16 the exponential tails); closed geodesics of the card's words, gamma = W^T,
reduced to F (../Q0163/geod.py). The arc length of L R^256 below height 2 is found from its exact crossings (mpmath).
Plain run: DECISIVE lines, exit 0. --control reads the down sector's slopes as the up sector's; S1 then fails, exit 1.
"""
import sys, os, json, hashlib, itertools, warnings
warnings.filterwarnings("ignore")
import numpy as np
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "Q0163"))
import sec
import rint
import geod

L = 2.2


def slopes(x, s):
    a, b = sec.r_mp(x, 12, L, s), sec.r_mp(x, 16, L, s)
    return [-(np.log(b[i]) - np.log(a[i])) / (2 * np.pi * 4) for i in range(2)]


def below2_exact(n):
    mp.mp.dps = 60

    def red(z):
        while True:
            z = z - mp.nint(z.real)
            if abs(z) < 1:
                z = -1 / z
            else:
                return z
    g = (mp.matrix([[1, 1], [0, 1]]) * mp.matrix([[1, 0], [n, 1]])).T
    a, b, c, d = g[0, 0], g[0, 1], g[1, 0], g[1, 1]
    tr = a + d
    ell = 2 * mp.acosh(tr / 2)
    s = mp.sqrt(tr ** 2 - 4)
    z1, z2 = ((a - d) + s) / (2 * c), ((a - d) - s) / (2 * c)
    C, R = (z1 + z2) / 2, abs(z1 - z2) / 2
    f = lambda sp: red(C + R * mp.expjpi(2 * mp.atan(mp.e ** sp) / mp.pi)).imag - 2
    N = 2000
    xs = [k * ell / N for k in range(N + 1)]
    fs = [f(x) for x in xs]
    cr = [mp.findroot(f, (xs[k], xs[k + 1]), solver="bisect", tol=1e-30) for k in range(N) if (fs[k] <= 0) != (fs[k + 1] <= 0)]
    pts = [xs[0]] + cr + [xs[-1]]
    return float(sum(pts[i + 1] - pts[i] for i in range(len(pts) - 1) if f((pts[i] + pts[i + 1]) / 2) <= 0))


def main(control):
    assert hashlib.sha256(open(os.path.join(HERE, "r_grid.json"), "rb").read()).hexdigest()[:16] == "3b435866cafc9d9f"
    # S1
    sl = {s: [slopes(x, s) for x in (0.0, 0.25)] for s in ("up", "down")}
    if control:
        sl["up"] = sl["down"]
    want = {"up": (0.1, 0.5), "down": (0.2, 0.55)}
    s1 = all(abs(v[i] - want[s][i]) < 5e-4 for s in sl for v in sl[s] for i in range(2))
    print("DECISIVE: S1, the exponents -d ln r / (2 pi dy) on y = 12..16 at Re tau = 0 and 1/4 lie within 5e-4 of (1/10, 1/2) "
          "up and (1/5, 11/20) down: %s" % s1)
    # S2b, geometry
    d256 = below2_exact(256)
    p, wt, _, _ = geod.pieces("R" * 256 + "L", h=0.005)
    z = geod.reduce(p)
    ybar = (z.imag * wt).sum() / wt.sum()
    print("DECISIVE: S2b, L R^256's arc length below height 2 (exact crossings) within 1e-3 of 2 ln 2: %s; within 1e-3 of "
          "the card's 1.3665: %s; its mean height within 0.01 of 36.31: %s"
          % (abs(d256 - 2 * np.log(2)) < 1e-3, abs(d256 - 1.3665) < 1e-3, abs(ybar - 36.31) < 0.01))
    Ru, Rd = rint.R("up"), rint.R("down")
    lnav, lin = {}, {}
    for n in (64, 256):
        p, wt, _, _ = geod.pieces("R" * n + "L", h=0.005)
        z = geod.reduce(p)
        for nm, Rs in (("up", Ru), ("down", Rd)):
            l = Rs.ln(z.real, z.imag)
            lnav[(n, nm)] = [(l[i] * wt).sum() / wt.sum() for i in range(2)]
            lin[(n, nm)] = [(np.exp(l[i]) * wt).sum() / wt.sum() for i in range(2)]
    k = {nm: (lnav[(256, nm)][1] - lnav[(64, nm)][1]) / (lnav[(256, nm)][0] - lnav[(64, nm)][0]) for nm in ("up", "down")}
    r256 = lin[(256, "up")][1] / lin[(256, "up")][0]
    print("DECISIVE: S2b, differential log slopes between n = 64 and 256 within 2e-3 of the card's 4.9613 (up) and 2.7438 "
          "(down): %s; the linear up ratio <r_1>/<r_2> on L R^256 within 1e-3 of the card's 0.1333: %s"
          % (abs(k["up"] - 4.9613) < 2e-3 and abs(k["down"] - 2.7438) < 2e-3, abs(r256 - 0.1333) < 1e-3))
    # S2a
    words = ["".join(w) for w in itertools.product("LR", repeat=10) if len(set(w)) > 1]
    acc = {}
    for w in words:
        p, wt, _, _ = geod.pieces(w[::-1], h=0.01)
        z = geod.reduce(p)
        l = Ru.ln(z.real, z.imag)
        acc[w] = (wt.sum(), (z.imag * wt).sum(), wt[z.imag <= 2].sum(), (np.exp(l[0]) * wt).sum(), (np.exp(l[1]) * wt).sum(), w.count("L"))
    res = {}
    for pp in (0.5, 0.125):
        W = {w: pp ** a[5] * (1 - pp) ** (10 - a[5]) for w, a in acc.items()}
        S = lambda i: sum(W[w] * acc[w][i] for w in acc)
        res[pp] = (S(1) / S(0), S(2) / S(0), S(4) / S(3))
    nclass = len({min(w[i:] + w[:i] for i in range(10)) for w in words})
    print("DECISIVE: S2a over %d words (%d rotation classes), weights p^#L (1-p)^#R ell per word: mean height within 1e-3 of "
          "1.5371 (p = 1/2): %s and of 2.4228 (p = 1/8): %s; arc below height 2 within 1e-3 of 0.83175: %s"
          % (len(words), nclass, abs(res[0.5][0] - 1.5371) < 1e-3, abs(res[0.125][0] - 2.4228) < 1e-3, abs(res[0.5][1] - 0.83175) < 1e-3))
    print("DECISIVE: S2a, the linear up ratio <r_1>/<r_2> within 1e-3 of the card's 0.12431 (p = 1/2): %s, of 0.1279 "
          "(p = 1/8): %s; mine lies between 0.120 and 0.125 at p = 1/2: %s"
          % (abs(res[0.5][2] - 0.12431) < 1e-3, abs(res[0.125][2] - 0.1279) < 1e-3, 0.120 < res[0.5][2] < 0.125))
    print("DECISIVE: not decidable from the card: the Gramian's r2 and r1 and sqrt(m_K), the cutoff Y at which S3's slopes are "
          "quoted, and the area family's differential log-slopes; the card is returned")
    return s1


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
