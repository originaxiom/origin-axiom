"""Banking seat V1 (fam1-v1-unset-04), own check of Q0245: whole paired bands of the joined Dirac operator carry a spatial
gauge current of each sign.  Route: the heat kernel tested as a 2 x 2 matrix function in the upper half-space frame against a
Dirac operator built from the metric's connection; images enumerated in Riley's group; the spin lift of the Weil weights built
on 64 dimensions.  --control replaces the spinor parallel transport by the identity and must fail."""
import itertools
import sys

import mpmath as mp
import numpy as np
import sympy as sp

CONTROL = "--control" in sys.argv[1:]
mp.mp.dps = 50
fails = []


def say(name, ok, text):
    print("DECISIVE: %s: %s: %s" % (name, text, bool(ok)))
    if not ok:
        fails.append(name)


# --- 1. the kernel on H^3 ------------------------------------------------------------------------------------------------
I2 = mp.eye(2)
S = [mp.matrix([[0, 1], [1, 0]]), mp.matrix([[0, -1j], [1j, 0]]), mp.matrix([[1, 0], [0, -1]])]   # frame x, y, t
# Levi-Civita of t^-2(dx^2+dy^2+dt^2) in e_i = t d_i: nabla_{e_i} e_i = e_t, nabla_{e_i} e_t = -e_i (i = x, y).
# spin connection W_i = -(1/2) sigma_i sigma_t, fixed by [W_i, sigma(Y)] = sigma(nabla_i Y)
W = [-S[i] * S[2] / 2 for i in (0, 1)] + [mp.zeros(2)]


def nrm(M):
    return max(abs(M[i, j]) for i in range(M.rows) for j in range(M.cols))


conn = 0
for i in (0, 1):
    want = [mp.zeros(2)] * 3
    want[i], want[2] = S[2], -S[i]
    for y in range(3):
        conn = max(conn, nrm(W[i] * S[y] - S[y] * W[i] - want[y]))


def transport(p, q):
    """spinor parallel transport from q to p in the frame e_i"""
    if CONTROL:
        return I2.copy()
    v = (p[2] + q[2]) * I2 + (p[0] - q[0]) * S[0] * S[2] + (p[1] - q[1]) * S[1] * S[2]
    return v / mp.sqrt((p[2] + q[2]) ** 2 + (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)


def dist(p, q):
    e = sum((a - b) ** 2 for a, b in zip(p, q))
    return 2 * mp.asinh(mp.sqrt(e / (4 * p[2] * q[2])))


def k(s, r):
    return (4 * mp.pi * s) ** mp.mpf("-1.5") * mp.exp(-r * r / (4 * s)) * (r + s * mp.tanh(r / 2)) / mp.sinh(r)


def dirac(f, step):
    def out(p):
        tot = mp.zeros(2)
        for a in range(3):
            up, dn = list(p), list(p)
            up[a] += step
            dn[a] -= step
            tot += S[a] * (p[2] * (f(up) - f(dn)) / (2 * step) + W[a] * f(p))
        return 1j * tot
    return out


q0 = [mp.mpf("0.13"), mp.mpf("-0.21"), mp.mpf("1.1")]
heat = 0
eps = mp.mpf(10) ** -11
for s, p in ((mp.mpf("0.3"), ["0.9", "0.4", "1.7"]), (mp.mpf("0.8"), ["-0.5", "0.6", "0.7"]), (mp.mpf("1.5"), ["1.4", "-1.2", "0.9"])):
    p = [mp.mpf(x) for x in p]

    def K(pp, ss=s):
        return k(ss, dist(pp, q0)) * transport(pp, q0)
    D2 = dirac(dirac(K, eps), eps)(p)
    ds = (K(p, s + eps) - K(p, s - eps)) / (2 * eps)
    heat = max(heat, nrm(ds + D2) / nrm(K(p)))
r, s = sp.symbols("r s", positive=True)
g = (r + s * sp.tanh(r / 2)) / sp.sinh(r)           # k = const s^(-3/2) exp(-r^2/4s) g
L = -r / (2 * s)
rad = (sp.diff(g, s) + g * (-sp.Rational(3, 2) / s + r ** 2 / (4 * s ** 2))
       - (sp.diff(g, r, 2) + 2 * L * sp.diff(g, r) + (L ** 2 - 1 / (2 * s)) * g)
       - 2 * sp.coth(r) * (sp.diff(g, r) + L * g) - (sp.Rational(3, 2) - sp.tanh(r / 2) ** 2 / 2) * g)
x = sp.symbols("x", positive=True)
radial = sp.simplify(sp.together(rad.rewrite(sp.exp).subs(sp.exp(r), x).subs(sp.exp(r / 2), sp.sqrt(x)).subs(sp.exp(-r / 2), 1 / sp.sqrt(x)).subs(sp.exp(-r), 1 / x)))
say("kernel", conn < mp.mpf(10) ** -40 and heat < mp.mpf(10) ** -15 and radial == 0,
    "(d/ds + D^2)(k_s U) = 0 at 3 points as 2 x 2 matrices, residual < 1e-15; the radial equation exact")

# --- 2 and 3. displacement, holonomy angle, nearest images ------------------------------------------------------------------
geo = True
for h in ("1.6", "2", "5"):
    h = mp.mpf(h)
    P, Q = [mp.mpf(0), mp.mpf(0), h], [mp.mpf(1), mp.mpf(0), h]
    U = transport(P, Q)
    al = mp.atan(1 / (2 * h))
    n = S[1]                                        # normal to the meridian's vertical plane
    c0 = mp.re((U[0, 0] + U[1, 1]) / 2)
    X = U * n
    s0 = abs(X[0, 0] + X[1, 1]) / 2
    geo &= abs(dist(P, Q) - 2 * mp.asinh(1 / (2 * h))) < mp.mpf(10) ** -40
    geo &= abs(c0 - mp.cos(al)) < mp.mpf(10) ** -40 and abs(s0 - mp.sin(al)) < mp.mpf(10) ** -40
say("transport", geo, "displacement 2 asinh(1/2h), half-angle atan(1/2h) about the normal, at h = 1.6, 2, 5; residual < 1e-40")


# Z[w], w^2 = w - 1 (w = t of the card's words): pairs (a, b) = a + b w
def zm(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0] + u[1] * v[1])


def za(u, v):
    return (u[0] + v[0], u[1] + v[1])


def mm(A, B):
    return tuple(za(zm(A[2 * i], B[j]), zm(A[2 * i + 1], B[2 + j])) for i in (0, 1) for j in (0, 1))


def zn(u):
    return u[0] * u[0] + u[0] * u[1] + u[1] * u[1]


o, z, m1 = (1, 0), (0, 0), (-1, 0)
a, ai, b, bi = (o, o, z, o), (o, m1, z, o), (o, z, (0, 1), o), (o, z, (0, -1), o)


def word(ws):
    M = (o, z, z, o)
    for w in ws:
        M = mm(M, w)
    return M


rel = word([a, bi, ai, b, a]) == word([b, a, bi, ai, b])
lon = word([b, ai, bi, a, a, bi, ai, b])            # expected -U(-2 delta), delta = 2w - 1
lon_ok = lon == (m1, (2 * -1, 4), z, m1)
seen, front = {(o, z, z, o)}, [(o, z, z, o)]
for _ in range(9):
    new = []
    for M in front:
        for w in (a, ai, b, bi):
            N = mm(M, w)
            if N not in seen:
                seen.add(N)
                new.append(N)
    front = new
h2 = 4                                              # h = 2: 2 cosh d = |a|^2 + |d|^2 + |b|^2/h^2 + |c|^2 h^2 at (0, h)
vals = {}
for M in seen:
    if zn(M[1]) == 0 and zn(M[2]) == 0:
        continue
    vals.setdefault(sp.Rational(zn(M[1]), h2) + zn(M[0]) + zn(M[3]) + zn(M[2]) * h2, []).append(M)
low = sorted(vals)[:2]
near = {tuple(M) for M in vals[low[0]]}
pm = {tuple(x) for x in (a, ai)}
neg = {tuple((-u[0], -u[1]) for u in M) for M in pm}
cmin = min(zn(M[2]) for M in seen if zn(M[2]))
say("images", rel and lon_ok and near <= pm | neg and pm <= near and low[0] == 2 + sp.Rational(1, 4) and cmin == 1,
    "Riley's relation and longitude -U(-2 delta) exact; %d group elements at h = 2: mu, mu^-1 alone nearest (2 cosh r = %s, next %s); "
    "least |c|^2 off the cusp %d, so 2 cosh d >= h^2 there" % (len(seen), low[0], low[1], cmin))

# --- 4. the coefficient -------------------------------------------------------------------------------------------------------
wts = []
for u in range(5):
    for v in range(5):
        if (u, v) <= ((-u) % 5, (-v) % 5):
            wts.append((2 * 2 * (u * u + 2 * v * v)) % 5)   # Tr(2 x^2), x = u + v d, d^2 = 2
cnt = [wts.count(t) for t in range(5)]
planes = [1] * cnt[1] + [2] * cnt[2]                # weights t and -t pair into rotation planes
z5 = np.exp(2j * np.pi / 5)
Us = np.array([z5 ** ((3 * sum(e * t for e, t in zip(es, planes))) % 5) for es in itertools.product((1, -1), repeat=len(planes))])
trU = Us.sum()
spin_ok = cnt == [1, 3, 3, 3, 3] and len(Us) == 64 and np.abs(Us ** 5 - 1).max() < 1e-12 and abs(trU + 1) < 1e-10
j = np.array([[0, 1], [-1, 0]], dtype=complex)
coef = True
for h in (2.0, 5.0):
    al = np.arctan(1 / (2 * h))
    for eta in (1, -1):
        for rev in (1, -1):                         # either convention for transport against deck action
            tot = {"n": 0, "x": 0, "t": 0, "0": 0}
            for sg in (1, -1):
                U = np.array(transport([mp.mpf(0), mp.mpf(0), mp.mpf(h)], [mp.mpf(sg * rev), mp.mpf(0), mp.mpf(h)]).tolist(), dtype=complex)
                js = j if sg == 1 else np.linalg.inv(j)
                inner = 1j * (Us ** sg).sum() * np.trace(j @ js)
                for key, B in (("n", S[1]), ("x", S[0]), ("t", S[2]), ("0", I2)):
                    tot[key] += eta * np.trace(np.array(B.tolist(), dtype=complex) @ U) * inner
            coef &= abs(abs(tot["n"]) - 8 * np.sin(al)) < 1e-10 and abs(tot["n"].imag) < 1e-10
            coef &= max(abs(tot["0"]), abs(tot["x"]), abs(tot["t"])) < 1e-10
geom = abs(1j * trU * np.trace(j)) < 1e-10          # geometric bundle: mu acts as Us x 1
gap = min(abs(u * v - e) for u in Us for v in (1j, -1j) for e in (1, -1))
say("coefficient", spin_ok and coef and geom, "Weil weights 1 zero and 3 of each other, tr U_s = -1 on 64; the two images give "
    "8 sin(alpha) on sigma(n), 0 on the identity and the other two directions, both spin signs and both conventions; the "
    "geometric bundle gives 0")
say("cusp gap", gap > 0.3, "U_s x j has no eigenvalue +1 or -1 (distance > 0.3), so neither spin sign leaves a fixed cusp mode")

# --- 5. flatness at s = 0 and the sign step ----------------------------------------------------------------------------------
kk = s ** sp.Rational(-3, 2) * sp.exp(-r ** 2 / (4 * s)) * (r + s * sp.tanh(r / 2)) / sp.sinh(r)
flat = True
for m in range(6):
    poly = sp.simplify(sp.diff(kk, s, m) * sp.exp(r ** 2 / (4 * s)) * s ** (2 * m + 2))
    flat &= sp.limit(poly, s, 0) == 0               # each derivative is exp(-r^2/4s) times at most a power of 1/s
say("flatness", flat, "derivatives 0 to 5 of k_s(r) are exp(-r^2/4s) times a power of 1/s at most 2m + 2, so vanish at s = 0")

# --- 6. neutrality of whole bands ---------------------------------------------------------------------------------------------
rng = np.random.default_rng(245)
eps2 = np.array([[0, 1], [-1, 0]], dtype=complex)
sn = [np.array(M.tolist(), dtype=complex) for M in S]
d = 6
J = np.kron(eps2, np.eye(d))
neu, spa = 0, 0
for _ in range(20):
    v = rng.normal(size=(2 * d, 2)) + 1j * rng.normal(size=(2 * d, 2))
    Q, _r = np.linalg.qr(np.hstack([v, J @ v.conj()]))
    P = Q @ Q.conj().T
    R = rng.normal(size=(d, d))
    T = 1j * (R - R.T)
    neu = max(neu, abs(np.trace(np.kron(np.eye(2), T) @ P)))
    spa = max(spa, max(abs(np.trace(np.kron(M, T) @ P)) for M in sn))
say("neutrality", neu < 1e-10 and spa > 0.1, "a J-invariant projector has zero charge for every real skew generator (< 1e-10) "
    "and a spatial current that is not zero in general")
sys.exit(1 if fails else 0)
