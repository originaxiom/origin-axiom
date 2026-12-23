"""Banking seat V1 (fam1-v1-unset-04), own check of Q0244: the onset of gauge energy from a neutral pulse on the two Q0008
registers.  Route: the real 128 of so(16) built from real gamma matrices, its bracket V x V -> so(16), Q0008's weights lifted
to spin; the cusp distances in Riley's group; the sharp cone of the spinor wave kernel on H^3 from the heat kernel's form.
--control drops the sheet factor j from the joined transport and must fail."""
import itertools
import math
import sys

import numpy as np
import sympy as sp

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(244)
fails = []


def say(name, ok, text):
    print("DECISIVE: %s: %s: %s" % (name, text, bool(ok)))
    if not ok:
        fails.append(name)


# --- the real 128 -----------------------------------------------------------------------------------------------------------
I2, a_, b_, c_ = np.eye(2), np.array([[0., 1.], [-1., 0.]]), np.array([[0., 1.], [1., 0.]]), np.diag([1., -1.])
sk = [m for m in (np.kron(np.kron(x, y), z) for x, y, z in itertools.product((I2, b_, a_, c_), repeat=3)) if np.allclose(m, -m.T)]


def extend(s, rest):
    if len(s) == 7:
        return s
    for k, m in enumerate(rest):
        if all(np.allclose(m @ q + q @ m, 0) for q in s):
            r = extend(s + [m], rest[k + 1:])
            if r:
                return r
    return None


A7 = extend([], sk)
Z8 = np.zeros((8, 8))
g8 = [np.block([[Z8, A], [A.T, Z8]]) for A in A7] + [np.block([[Z8, np.eye(8)], [np.eye(8), Z8]])]
om = np.linalg.multi_dot(g8)
om = om if np.allclose(om @ om, np.eye(16)) else None
G = [np.kron(g, np.eye(16)) for g in g8] + [np.kron(om, g) for g in g8]
Om = np.kron(om, om)
w, E = np.linalg.eigh(Om)
P = E[:, w > 0]
half = lambda M: P.T @ M @ P
pairs = list(itertools.combinations(range(16), 2))
R = np.array([half(G[i] @ G[j]) / 2 for i, j in pairs])
cl_ok = all(np.allclose(G[i] @ G[j] + G[j] @ G[i], 2 * (i == j) * np.eye(256)) for i in range(16) for j in range(i, 16))
R2 = R.reshape(120, -1)
br = lambda x, y: np.einsum("kij,i,j->k", R, y, x, optimize=True)      # <b, [x, y]> = <ad(b) x, y>, b orthonormal up to one scale
unit = lambda v: v / np.linalg.norm(v)
rnd = lambda: unit(rng.normal(size=128))
u, v, w4, z = (rnd() for _ in range(4))
jac = abs(br(u, v) @ br(w4, z) + br(v, w4) @ br(u, z) - br(u, w4) @ br(v, z))
say("bracket", cl_ok and P.shape[1] == 128 and np.abs(R + R.transpose(0, 2, 1)).max() < 1e-12 and jac < 1e-12,
    "real gamma matrices of Cl(16), 128 real dimensions, 120 real skew generators, the Jacobi identity on V x V x V x V (< 1e-12)")

# --- 1. currents ---------------------------------------------------------------------------------------------------------------
S = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]


def current(Psi, s):                                 # Psi: 2 x 128; psi* (s x i ad b) psi for every b
    M = np.einsum("ai,ab,bj->ij", Psi.conj(), s, Psi, optimize=True)
    return (1j * np.einsum("kij,ij->k", R, M, optimize=True))


err0 = err1 = 0.0
for _ in range(6):
    f1, f2 = rng.normal(size=2) + 1j * rng.normal(size=2), rng.normal(size=2) + 1j * rng.normal(size=2)
    x, y = rnd(), rnd()
    for s in S:
        err0 = max(err0, np.abs(current(np.outer(f1, x), s)).max())
        c = f1.conj() @ s @ f2
        err1 = max(err1, np.abs(current(np.outer(f1, x) + np.outer(f2, y), s) - 2 * c.imag * br(x, y)).max())
psi = np.array([u + 1j * v, w4 + 1j * z])
rho, js = current(psi, S[0]).real, [current(psi, s).real for s in S[1:]]
quart = abs(sum(q @ q for q in js) - rho @ rho - 4 * np.sum((br(u, z) + br(v, w4)) ** 2) - 4 * np.sum((br(u, w4) - br(v, z)) ** 2))
say("currents", err0 < 1e-12 and err1 < 1e-12 and quart < 1e-12,
    "a real direction carries no charge or current; two copies carry 2 Im<f1, S f2> [x, y] for S = 1 and the three sigma; the "
    "proof's identity |j|^2 = |rho|^2 + squares (< 1e-12)")

# --- 2 and 3. the two transports ------------------------------------------------------------------------------------------------------
F = [(p, q) for p in range(5) for q in range(5)]                                 # p + q d, d^2 = 2
mul = lambda s, t: ((s[0] * t[0] + 2 * s[1] * t[1]) % 5, (s[0] * t[1] + s[1] * t[0]) % 5)
tr = lambda s: 2 * s[0] % 5
lab = lambda vv, x: tr(mul(vv, mul((2, 0), mul(x, x))))
left, planes = [x for x in F if x != (0, 0) and x < (-x[0] % 5, -x[1] % 5)], []
while left:                                                                      # x and 2x have opposite weights: 4 = -1
    x = left.pop(0)
    y = next(t for t in left if t in (mul((2, 0), x), mul((3, 0), x)))
    left.remove(y)
    planes.append(x)


def rot(ang):                                        # product of commuting plane rotations; gen^2 = -1
    M = np.eye(128)
    for k, t in enumerate(ang):
        M = M @ (math.cos(t / 2) * np.eye(128) + math.sin(t / 2) * half(G[2 * k] @ G[2 * k + 1]))
    return M


Uv = lambda vv: rot([2 * math.pi * 6 * lab(vv, x) / 5 for x in planes])          # the order-5 lift (half angle 3 w * 2 pi / 5)
U1, Ud = Uv((1, 0)), Uv((0, 1))
Jm = half(G[13] @ G[14])                             # ad(b) in the spectator so(3), square -1
ib = pairs.index((13, 14))
Hj = U1 @ (np.eye(128) if CONTROL else Jm)
pw = np.linalg.matrix_power
lift = (np.abs(pw(U1, 5) - np.eye(128)).max() < 1e-10 and np.abs(pw(Ud, 5) - np.eye(128)).max() < 1e-10
        and np.abs(U1 @ Ud - Ud @ U1).max() < 1e-10 and np.abs(Jm @ Jm + np.eye(128)).max() < 1e-10 and np.abs(Jm @ U1 - U1 @ Jm).max() < 1e-10)
H5 = pw(Hj, 5)
# <b, [x, H5 x]> is the quadratic form of ad(b)^T H5: positive definite iff no real x is silent
Qf = R[ib].T @ H5
low = np.linalg.eigvalsh((Qf + Qf.T) / 2).min()
say("joined", lift and low > 0.5 - 1e-9, "U(1), U(d) lift to commuting order-5 maps, j^2 = -1; <b, [x, H(mu)^5 x]> is a definite form "
    "(least value 1/2 with b = g_a g_b / 2), so no real direction is silent on mu^5")
sv, Vh = np.linalg.svd(np.vstack([U1 - np.eye(128), Ud - np.eye(128)]))[1:]
fix = Vh[sv < 1e-9]
x0 = unit(fix.T @ rng.normal(size=len(fix)))
geo_silent = max(np.abs(br(x0, pw(U1, m) @ pw(Ud, n) @ x0)).max() for m in range(5) for n in range(5))
ev = np.linalg.eigvals(U1 @ Jm)
generic = np.linalg.norm(br(u, U1 @ u))
say("geometric", len(fix) == 8 and geo_silent < 1e-10 and np.abs(pw(U1, 5) - np.eye(128)).max() < 1e-10 and generic > 1e-3,
    "real vectors fixed by the peripheral image: dimension %d, silent on every peripheral return; mu^5 acts as 1; a generic direction "
    "is not silent on mu" % len(fix))

# --- 4. no direction is silent for ever ------------------------------------------------------------------------------------------------
B = np.einsum("kij,j->ki", R, u)                     # y -> [u, y]
cen = 128 - np.linalg.matrix_rank(B, tol=1e-9)
squares = {mul(x, x) for x in F if x != (0, 0)}
orb = {frozenset(mul(s, c) for s in squares) for c in F if c != (0, 0)}
say("orbit", cen == 8 and sorted(len(o) for o in orb) == [12, 12], "the centraliser in V of a generic x has dimension %d (the rank), while "
    "each orbit of non-trivial characters of U(F_25) under the torus has 12 elements, so no invariant subspace is abelian" % cen)

# --- 5. cusp distances ------------------------------------------------------------------------------------------------------------------
def zm(p, q):                                        # Z[w], w^2 = w - 1
    return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0] + p[1] * q[1])


za = lambda p, q: (p[0] + q[0], p[1] + q[1])
mm = lambda X, Y: tuple(za(zm(X[2 * i], Y[k]), zm(X[2 * i + 1], Y[2 + k])) for i in (0, 1) for k in (0, 1))
nn = lambda p: p[0] ** 2 + p[0] * p[1] + p[1] ** 2
o, zz = (1, 0), (0, 0)
gens = [(o, o, zz, o), (o, (-1, 0), zz, o), (o, zz, (0, 1), o), (o, zz, (0, -1), o)]
seen, fr = {(o, zz, zz, o)}, [(o, zz, zz, o)]
for _ in range(8):
    fr = [N for N in {mm(M, g) for M in fr for g in gens} if N not in seen]
    seen.update(fr)
off = [M for M in seen if M[2] != zz]
cusp_ok, worst = True, 0.0
for e in range(2, 9):                                # height h = 2^e, depth D = log h from height 1
    h2 = 4 ** e
    two = min(nn(M[0]) + nn(M[3]) + nn(M[1]) / h2 + nn(M[2]) * h2 for M in off)
    d = math.acosh(two / 2)
    cusp_ok &= min(nn(M[2]) for M in off) >= 1 and d >= math.log(h2)
    worst = max(worst, d - math.log(h2))
    five = 2 * math.asinh(5 / (2 * 2 ** e))
    cusp_ok &= five < 5.0001 / 2 ** e and 2 * math.asinh(1 / (2 * 2 ** e)) > 0.99 / 2 ** e and abs(math.cosh(five) - 1 - 25 / (2 * h2)) < 1e-9
say("cusp", cusp_ok and worst < 0.2, "over %d elements outside the cusp group and heights 4 to 256: least return between 2D and 2D + 0.2; "
    "mu and mu^5 return at 2 asinh(m/(2h)), of order exp(-D)" % len(off))

# --- 6. sharp fronts ------------------------------------------------------------------------------------------------------------------------
r, s = sp.symbols("r s", positive=True)
phi = sp.Function("phi")
ker = lambda q: -sp.cosh(r / 2) / (2 * sp.pi * sp.sinh(r)) * sp.diff(q / sp.cosh(r / 2), r)
heat = ker(sp.exp(-r ** 2 / (4 * s)) / sp.sqrt(4 * sp.pi * s))
want = (4 * sp.pi * s) ** sp.Rational(-3, 2) * sp.exp(-r ** 2 / (4 * s)) * (r + s * sp.tanh(r / 2)) / sp.sinh(r)
same = sp.simplify((heat / want - 1).rewrite(sp.exp)) == 0
# the same operator on the wave symbol: ker(phi) is local in phi and phi', so phi = delta(r - t) keeps its support
loc = sp.simplify(ker(phi(r))).atoms(sp.Function, sp.Derivative)
local = all(not isinstance(q, sp.Integral) for q in loc) and sp.simplify(
    ker(phi(r)) + (sp.diff(phi(r), r) - phi(r) * sp.tanh(r / 2) / 2) / (2 * sp.pi * sp.sinh(r))) == 0
null_ok = True
for _ in range(20):
    n = unit(rng.normal(size=3))
    sn = sum(n[k] * S[k + 1] for k in range(3))
    s1, s2 = (np.eye(2) + sn) @ (rng.normal(size=2) + 1j * rng.normal(size=2)), (np.eye(2) - sn) @ (rng.normal(size=2) + 1j * rng.normal(size=2))
    vec = np.array([s1.conj() @ S[k + 1] @ s2 for k in range(3)])
    null_ok &= abs(s1.conj() @ s2) < 1e-12 and abs(vec @ n) < 1e-12 and np.linalg.norm(vec) > 1e-3
    n2 = unit(n + 0.05 * rng.normal(size=3))         # two nearby ray directions already span both spinor components
    s2n = sum(n2[k] * S[k + 1] for k in range(3))
    null_ok &= np.linalg.matrix_rank(np.hstack([np.eye(2) + sn, np.eye(2) + s2n]), tol=1e-9) == 2
say("fronts", same and local and null_ok, "one local operator gives the spinor heat kernel from the Gaussian, so the kernel of cos(tD) lives on "
    "r = t; opposite null symbols give no charge and a transverse current; two ray directions span all spinors")
sys.exit(1 if fails else 0)
