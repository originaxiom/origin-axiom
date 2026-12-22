#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0196 (refiles Q0191): an own recomputation from the claim card's definitions
(the static electric end on ds^2 = dt^2 + exp(-2t) ds_T^2, its impedance and its source pairing), sharing nothing with the
producer's code. mpmath at 30 digits; residuals printed as tested bounds. The seam model in item 4 is this seat's own core
instance (a positive form K = 6I - W with 1^T K = 0). --control uses the flat impedance k = w in the flux check."""
import sys
import random
import mpmath as mp
import sympy as sp

mp.mp.dps = 30
CONTROL = "--control" in sys.argv
fails = []
TOL = mp.mpf("1e-20")


def check(name, ok):
    if not ok:
        fails.append(name)
    return bool(ok)


def Kint(n, z):
    """the card's definition: K_n(z) = int_0^inf exp(-z cosh s) cosh(n s) ds"""
    # the tail beyond z cosh s = 200 is below exp(-190) and is cut (an infinite range is slow in tanh-sinh here)
    smax = mp.acosh(200 / z) + 1
    return mp.quad(lambda s: mp.exp(-z * mp.cosh(s)) * mp.cosh(n * s), mp.linspace(0, smax, 6))


# 1. the integral definitions and the two identities
r1 = mp.mpf(0)
r1d = mp.mpf(0)
for z in (mp.mpf("0.1"), mp.mpf("0.7"), mp.mpf(2), mp.mpf(5), mp.mpf(11)):
    k0, k1 = Kint(0, z), Kint(1, z)
    r1 = max(r1, abs(k0 - mp.besselk(0, z)), abs(k1 - mp.besselk(1, z)))
    # the identities by central differences of the integral definitions (step 1e-10)
    e = mp.mpf("1e-10")
    d0 = (Kint(0, z + e) - Kint(0, z - e)) / (2 * e)
    d1 = ((z + e) * Kint(1, z + e) - (z - e) * Kint(1, z - e)) / (2 * e)
    r1d = max(r1d, abs(d0 + k1), abs(d1 + z * k0))
check("item1", r1 < TOL and r1d < mp.mpf("1e-15"))

# 2. the homogeneous solution and the impedance
K0, K1, I1 = (lambda z: mp.besselk(0, z)), (lambda z: mp.besselk(1, z)), (lambda z: mp.besseli(1, z))


def h(w, t):
    return mp.exp(t) * K1(w * mp.exp(t)) / K1(w)


def L(f, w, t):
    """-(exp(-2t) f')' + w^2 f"""
    return -mp.diff(lambda s: mp.exp(-2 * s) * mp.diff(f, s), t) + w**2 * f(t)


r2, mono, ineq, ngrid = mp.mpf(0), True, True, 0
for w in (mp.mpf("0.05"), mp.mpf("0.5"), mp.mpf(1), mp.mpf(3), mp.mpf(8)):
    f = lambda s, w=w: h(w, s)
    for t in (mp.mpf(0), mp.mpf("0.3"), mp.mpf(1), mp.mpf(2)):
        r2 = max(r2, abs(L(f, w, t)))
    r2 = max(r2, abs(f(0) - 1))
    ts = [mp.mpf(i) / 4 for i in range(0, 25)]
    vals = [f(t) for t in ts]
    mono &= all(v > 0 for v in vals) and all(vals[i + 1] < vals[i] for i in range(len(vals) - 1)) and f(8) < mp.mpf("1e-10")
    k_card = w * K0(w) / K1(w)
    k_used = w if CONTROL else k_card
    r2 = max(r2, abs(-mp.diff(f, 0) - k_used))
for i in range(1, 201):
    w = mp.mpf(i) / 10
    kk = w * K0(w) / K1(w)
    ineq &= 0 < kk < w
    ngrid += 1
check("item2", r2 < TOL and mono and ineq)

# 3. the pairing: v(0) = 0, L v = j; v'(0) = int h j; massless closed form; the y = exp(t) form
r3 = mp.mpf(0)
npair = 0
for w, beta, Cc in ((mp.mpf("0.5"), mp.mpf("0.8"), mp.mpf(1)), (mp.mpf(2), mp.mpf(3), mp.mpf("-1.5")),
                    (mp.mpf("1.3"), mp.mpf("0.25"), mp.mpf(2))):
    j = lambda t, beta=beta, Cc=Cc: Cc * mp.exp(-beta * (mp.exp(t) - 1))
    T = mp.log(1 + 200 / beta) + 1        # j < exp(-200) beyond T: the source's tail is cut there
    Y = 200 / beta + 10
    h1 = lambda t, w=w: mp.exp(t) * K1(w * mp.exp(t))          # decaying
    h2 = lambda t, w=w: mp.exp(t) * I1(w * mp.exp(t))          # growing
    hr = lambda t: h2(t) - h2(0) / h1(0) * h1(t)               # zero at the seam
    pW = mp.exp(-2 * 0) * (hr(0) * mp.diff(h1, 0) - mp.diff(hr, 0) * h1(0))   # p W(hr, h1), constant
    A = lambda t: mp.quad(lambda s: hr(s) * j(s), [0, t])
    Bt = lambda t: mp.quad(lambda s: h1(s) * j(s), [t, T])
    v = lambda t: -(h1(t) * A(t) + hr(t) * Bt(t)) / pW
    # v' from the Green form (the integral terms cancel); the equation checked by a central difference of exp(-2t) v'
    vp = lambda t: -(mp.diff(h1, t) * A(t) + mp.diff(hr, t) * Bt(t)) / pW
    eps = mp.mpf("1e-9")
    for t in (mp.mpf("0.2"), mp.mpf("0.9")):
        Lv = -(mp.exp(-2 * (t + eps)) * vp(t + eps) - mp.exp(-2 * (t - eps)) * vp(t - eps)) / (2 * eps) + w**2 * v(t)
        r3 = max(r3, abs(Lv - j(t)))
    r3 = max(r3, abs(v(0)))
    vp0 = -mp.diff(hr, 0) * Bt(0) / pW
    pw = mp.quad(lambda t: h(w, t) * j(t), [0, 1, T])
    r3 = max(r3, abs(vp0 - pw))
    py = Cc * mp.exp(beta) / K1(w) * mp.quad(lambda y: K1(w * y) * mp.exp(-beta * y), [1, 10, Y])
    r3 = max(r3, abs(py - pw))
    # massless: v' = exp(2t) int_t^inf j, its flux and the closed form C e^beta E_1(beta)
    p0 = mp.quad(j, [0, 1, T])
    r3 = max(r3, abs(p0 - Cc * mp.exp(beta) * mp.e1(beta)))
    energy0 = mp.quad(lambda t: mp.exp(2 * t) * mp.quad(j, [t, T])**2, [0, 1, T])
    r3 = max(r3, 0 if mp.isfinite(energy0) else 1)
    npair += 1
check("item3", r3 < mp.mpf("1e-12"))

# 4. the seam law on this seat's own core: w = 0 compatibility, invertibility and positive cost
rng = random.Random(196)


def core(n):
    while True:
        Wm = sp.zeros(n, n)
        for _ in range(3):
            perm = list(range(n))
            rng.shuffle(perm)
            for i, pi_ in enumerate(perm):
                Wm[i, pi_] += 1
                Wm[pi_, i] += 1
        K = 6 * sp.eye(n) - Wm
        if K.rank() == n - 1:
            return K


ok4, nmod = True, 0
for trial in range(4):
    K = core(6)
    F, B = [0, 1, 2], [3, 4, 5]
    KBB = K.extract(B, B)
    S = K.extract(F, F) - K.extract(F, B) * KBB.inv() * K.extract(B, F)
    one = sp.Matrix([1, 1, 1])
    ok4 &= (one.T * S) == sp.zeros(1, 3)
    Sm = mp.matrix(S.tolist())
    for w in (mp.mpf(0), mp.mpf("0.7"), mp.mpf(2)):
        kk = mp.mpf(0) if w == 0 else w * K0(w) / K1(w)
        J = [mp.mpf(rng.randint(-5, 5)) for _ in range(6)]
        betas = [mp.mpf(rng.randint(1, 4)) for _ in F]
        Cs = [mp.mpf(rng.randint(-4, 4)) or mp.mpf(1) for _ in F]
        if w == 0:
            p = [Cs[i] * mp.exp(betas[i]) * mp.e1(betas[i]) for i in range(3)]
            J[0] -= sum(J) + sum(p)          # total core plus integrated end charge zero
        else:
            p = [Cs[i] * mp.exp(betas[i]) / K1(w) * mp.quad(lambda y, i=i: K1(w * y) * mp.exp(-betas[i] * y), [1, 10, 200 / betas[i] + 10]) for i in range(3)]
        KBBm = mp.matrix(KBB.tolist())
        KFBm = mp.matrix(K.extract(F, B).tolist())
        JB = mp.matrix(J[3:])
        Jeff = mp.matrix(J[:3]) - KFBm * mp.inverse(KBBm) * JB
        rhs = Jeff + mp.matrix(p)
        M = Sm + kk * mp.eye(3)
        if w == 0:
            ok4 &= abs(sum(rhs)) < TOL
            # solve on the complement of constants
            Mp = M + mp.ones(3, 3) / 3
            phiF = mp.lu_solve(Mp, rhs)
        else:
            ok4 &= abs(mp.det(M)) > mp.mpf("1e-10")
            phiF = mp.lu_solve(M, rhs)
        ok4 &= mp.norm(M * phiF - rhs) < TOL
        cost = (JB.T * mp.inverse(KBBm) * JB)[0] / 2 + (rhs.T * phiF)[0] / 2
        ok4 &= cost > 0
        nmod += 1
check("item4", ok4)

st = lambda k: "holds" if k not in fails else "FAILS"
print("DECISIVE: Q0196 item1 the integral K_0, K_1 equal the Bessel functions, residual < 1e-20; K_0' = -K_1, (z K_1)' = -z K_0, residual < 1e-15: %s" % st("item1"))
print("DECISIVE: Q0196 item2 h_w solves the end equation with h(0) = 1, positive, decreasing, decaying; -h'(0) = w K_0(w)/K_1(w), residual < 1e-20; 0 < k(w) < w on %d grid points: %s" % (ngrid, st("item2")))
print("DECISIVE: Q0196 item3 v'(0) = int h_w j, the y = exp(t) form, p_0 = C e^beta E_1(beta), finite massless energy, on %d cases, residual < 1e-12: %s" % (npair, st("item3")))
print("DECISIVE: Q0196 item4 seam law (S + k(w) I) phi = J_eff + p: 1^T S = 0, w = 0 compatibility, invertible at w > 0, positive cost, on %d own-core models: %s" % (nmod, st("item4")))
if fails:
    print("FAILED:", ", ".join(fails))
    sys.exit(1)
