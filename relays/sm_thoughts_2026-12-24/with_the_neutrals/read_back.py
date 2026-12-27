"""WITH_THE_NEUTRALS.md, section 3: a law and a history are drawn at random; only the eighteen things are kept; the thirteen numbers are read off from them again, and the five relations are what is left over.
python3 read_back.py [--control]     control: tables of no such form; there the relations must fail."""
import sys
import numpy as np
from numpy.linalg import eigh, norm
CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(1218); cx = lambda *n: rng.normal(size=n) + 1j * rng.normal(size=n)
PAIRS = ((0, 1), (0, 2), (1, 2)); e2 = lambda x: x[0] * x[1] + x[0] * x[2] + x[1] * x[2]


def draw():
    """history: p, C real; law: the rest. Out come the things alone, and beside them the thirteen numbers that were put in"""
    p, C = rng.normal(size=2), rng.normal(size=(2, 2)); c = cx(1)[0] * C; a, b, a1, g, x, y, z, w1, w2 = cx(9); u = abs(cx(1)[0]) ** 2
    Md = np.block([[np.array([[a]]), b * p[None]], [np.zeros((2, 1)), c]]); Me = np.block([[np.array([[a1]]), np.zeros((1, 2))], [g * p[:, None], -c.T]]); Dn = np.block([[np.array([[x]]), y * p[None]], [np.zeros((2, 1)), z * C]]); W = np.diag([w1, w2, w2])
    if CONTROL: Md, Me, Dn = cx(3, 3), cx(3, 3), cx(3, 3)
    m, v = eigh(Md @ Md.conj().T); l, V = eigh(Me.conj().T @ Me); n = V.T @ Dn @ np.linalg.solve(W, Dn.T) @ V; n = (n + n.T) / 2
    things = dict(u=u, m=m, t=np.abs(v[0]) ** 2, l=l, size=[abs(n[i, i]) for i in range(3)] + [abs(n[q]) for q in PAIRS], phase=[np.angle(n[i, i] * n[j, j] * np.conj(n[i, j]) ** 2) for i, j in PAIRS])
    cc = c @ c.T.conj(); q = p / norm(p); nn = np.trace(cc).real - (q @ (c.T.conj() @ c) @ q).real                             # n: the size of c on the direction that p does not have
    A = z * z / w2 / abs(c[0, 0] / C[0, 0]) ** 2
    return things, dict(u=u, a=abs(a) ** 2, b=abs(b) ** 2 * p @ p, s=np.trace(cc).real, d=abs(np.linalg.det(c)) ** 2, n=nn, a1=abs(a1) ** 2, g=abs(g) ** 2 * p @ p, A=abs(A))


def read(T):
    m, t, l = T["m"], T["t"], T["l"]; a = 1 / np.sum(t / m); A_ = np.sum(t * m); s = np.sum(m) - A_; d = np.prod(m) / a; b = A_ - a; n = (e2(m) - a * s - d) / b; a1 = np.prod(l) / d; g = np.sum(l) - s - a1
    long = (e2(l) - a1 * s - g * n - d) / e2(l); r = np.sqrt(s * s / 4 - d + 0j); k = (s / 2 - r, s / 2 + r)
    sq = np.array([(l[i] - k[0]) * (l[i] - k[1]) / np.prod(l[i] - np.delete(l, i)) for i in range(3)]).real                    # the closed step's parts, squared
    x = np.array([l[i] + l[j] for i, j in PAIRS]); f = np.array([T["size"][3 + q] ** 2 / (sq[i] * sq[j]) for q, (i, j) in enumerate(PAIRS)]); BB, RE, GG = np.linalg.solve(np.stack([x * x, 2 * x, np.ones(3)], 1), f)
    best = (9, None)
    if BB > 0 and GG > 0:
        B = np.sqrt(BB); im = np.sqrt(max(BB * GG - RE * RE, 0))
        for sign in (1, -1):                                                                                                   # the angle between B and G is known but for its sense
            G = (RE - sign * 1j * im) / B; w = {q: B * (l[q[0]] + l[q[1]]) + G for q in PAIRS}; th = [T["phase"][i] + 2 * np.angle(w[q]) for i, q in enumerate(PAIRS)]; ang = [(th[0] + th[1] - th[2]) / 2, (th[0] + th[2] - th[1]) / 2, (th[1] + th[2] - th[0]) / 2]
            for flip in (0, np.pi):                                                                                            # half a sum of three phases: known but for a half turn, for all three at once
                nu = [T["size"][i] * np.exp(1j * (ang[i] + flip)) for i in range(3)]
                As = [(nu[i] - (2 * B * l[i] + G) * sq[i]) / l[i] for i in range(3)]; off = (abs(As[1] - As[0]) + abs(As[2] - As[0])) / sum(map(abs, As))
                if off < best[0]: best = (off, abs(As[0]))
    return dict(u=T["u"], a=a, b=b, s=s, d=d, n=n, a1=a1, g=g, A=best[1]), abs(long), best[0]


N = 400; worst = {}; r1, r2 = [], []
for _ in range(N):
    T, put = draw(); got, long, four = read(T); r1.append(long); r2.append(four)
    if not CONTROL:
        for k in put: worst.setdefault(k, []).append(abs(got[k] / put[k] - 1) if got[k] is not None else 9)
if CONTROL:
    print("tables of no such form, %d draws: the long relation is off by %.1e at the least, %.2f in the middle; the four by %.1e at the least, %.2f in the middle" % (N, min(r1), np.median(r1), min(r2), np.median(r2))); sys.exit(1 if min(r1) > 1e-8 and min(r2) > 1e-4 else 0)
print("%d laws and histories at random. What is read off the eighteen things against what was put in, off by (middle, worst):" % N)
print("   " + "  ".join("%s %.0e %.0e" % (k, np.median(v), max(v)) for k, v in worst.items()))
print("   the long relation off by %.0e (worst %.0e); the four of the neutral states by %.0e (worst %.0e)" % (np.median(r1), max(r1), np.median(r2), max(r2)))
