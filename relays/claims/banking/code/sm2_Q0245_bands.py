#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0245, the spatial gauge current of whole joined D^2 bands. mpmath and the standard library.

    python3 relays/claims/banking/code/sm2_Q0245_bands.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0245_bands.py --control  # the geometric register (no sheet factor j): the images give nothing, exit 1

  * Upper half-space with frame z d_x, z d_y, z d_z. A_p = [[sqrt z, w/sqrt z], [0, 1/sqrt z]]; right translates by exp(t c/2) are the frame directions, with
    c = (s1, -s2, s3), so D = i (z sum c_a d_a - c_3). Spin parallel transport from q to p along the geodesic is the unitary part of A_p^-1 A_q.
  * K = k_s(r) transport is put into d_s K + D^2 K at 60 digits by central differences. Diagonal value against the Plancherel density l^2 + 1/4.
  * For a deck element g the holonomy at p is the unitary part of A_p^-1 g A_p, here for mu, mu^-1 and every other element that is near.
  * The internal part: weights Tr(2 x^2) of the even Weil thirteen, the spin character of U(1) with half weights 3w mod 5, the lift of the sheet
    representation to SU(2) on Riley's generators, R_b = 1 (x) j.
  * The sum: images from the peripheral lattice Z + 2 sqrt(-3) Z, and for the rest d >= 2 ln h, since a lower-left entry c in Z[omega] has |c| >= 1.
What is by hand (in the verdict): the domain and discrete spectrum, the vanishing temporal charge, the sign argument, the initial evolution.
"""
import sys, itertools
import mpmath as mp

CONTROL = "--control" in sys.argv
mp.mp.dps = 60; I = mp.mpc(0, 1); ok = {}; E2 = mp.eye(2)
s1, s2, s3 = mp.matrix([[0, 1], [1, 0]]), mp.matrix([[0, -I], [I, 0]]), mp.matrix([[1, 0], [0, -1]]); c_ = (s1, -1 * s2, s3); nm = lambda M: mp.mnorm(M, "f"); tr = lambda M: M[0, 0] + M[1, 1]
def Ap(p): x, y, z = p; r = mp.sqrt(z); return mp.matrix([[r, mp.mpc(x, y) / r], [0, 1 / r]])
def polar(M):                                               # M = P V, P positive, V unitary; cosh(distance) = tr(M M*)/2
    H = M * M.H; t = mp.re(tr(H)); P = (H + E2) / mp.sqrt(t + 2); return mp.inverse(P) * M, mp.acosh(t / 2)      # det H = 1
def ks(r, s): return (4 * mp.pi * s) ** (-mp.mpf(3) / 2) * mp.exp(-r * r / (4 * s)) * (r + s * mp.tanh(r / 2)) / mp.sinh(r)
# ---------------------------------------------------------------- the heat kernel in the Dirac operator itself
q0 = (mp.mpf("0.3"), mp.mpf("-0.2"), mp.mpf("0.9")); eps = mp.mpf(10) ** -12
def K(p, s): V, r = polar(mp.inverse(Ap(p)) * Ap(q0)); return ks(r, s) * V
def D(f):
    def g(p):
        out = -1 * c_[2] * f(p)
        for a in range(3):
            u, v = list(p), list(p); u[a] += eps; v[a] -= eps; out += p[2] * c_[a] * (f(tuple(u)) - f(tuple(v))) / (2 * eps)
        return I * out
    return g
worst = mp.mpf(0); wrong = mp.mpf(1)
for p, s in (((mp.mpf("1.1"), mp.mpf("0.4"), mp.mpf("1.7")), mp.mpf("0.6")), ((mp.mpf("-0.5"), mp.mpf("0.9"), mp.mpf("0.5")), mp.mpf("0.25")), ((mp.mpf("0.31"), mp.mpf("-1.7"), mp.mpf("2.2")), mp.mpf("1.3"))):
    f = lambda u, s=s: K(u, s); d2 = D(D(f))(p); ds = (K(p, s + eps) - K(p, s - eps)) / (2 * eps); worst = max(worst, nm(ds + d2) / nm(d2))
    g = lambda u, s=s: (lambda V, r: (4 * mp.pi * s) ** (-mp.mpf(3) / 2) * mp.exp(-r * r / (4 * s) + s * 0) * r / mp.sinh(r) * V)(*polar(mp.inverse(Ap(u)) * Ap(q0)))     # without the tanh term
    gs = (g(p, s + eps) - g(p, s - eps)) / (2 * eps); wrong = min(wrong, nm(gs + D(D(g))(p)) / nm(d2))
ok["heat equation"] = worst < mp.mpf(10) ** -18 and wrong > 1e-3
pl = lambda s: mp.quad(lambda l: (l * l + mp.mpf(1) / 4) * mp.exp(-s * l * l), [0, 2, 8, 40]) / (2 * mp.pi ** 2)
ok["diagonal value"] = all(abs(pl(s) / ((4 * mp.pi * s) ** (-mp.mpf(3) / 2) * (1 + s / 2)) - 1) < 1e-20 for s in (mp.mpf(1) / 2, mp.mpf(2)))
print("d_s K + D^2 K = 0 for K = k_s(r) times transport, relative residual below 1e-18 at three points: %s (without the tanh term it fails: %s); diagonal value agrees with the Plancherel density: %s" % (worst < mp.mpf(10) ** -18, wrong > 1e-3, ok["diagonal value"]))
# ---------------------------------------------------------------- the deck group
om = mp.mpc(mp.mpf(1) / 2, mp.sqrt(3) / 2); a = mp.matrix([[1, 1], [0, 1]]); b = mp.matrix([[1, 0], [om, 1]]); inv = mp.inverse
W = lambda *g: g[0] if len(g) == 1 else g[0] * W(*g[1:])
def longitude(a, b): A, B = inv(a), inv(b); return W(b, A, B, a, a, B, A, b)
def relation(a, b): A, B = inv(a), inv(b); w = W(b, A, B, a); return nm(a * w - w * b)
lam = longitude(a, b); ok["Riley"] = relation(a, b) < 1e-50 and nm(lam + mp.matrix([[1, -2 * I * mp.sqrt(3)], [0, 1]])) < 1e-50 and nm(a * lam - lam * a) < 1e-50
def hol(g, h, w0=0): A = Ap((mp.re(mp.mpc(w0)), mp.im(mp.mpc(w0)), h)); return polar(inv(A) * g * A)
spin = True; heights = [mp.mpf(3) / 2, mp.mpf(2), mp.mpf(5)]
for h in heights:
    al = mp.atan(1 / (2 * h)); r = 2 * mp.asinh(1 / (2 * h)); Vp, rp = hol(a, h); Vm, rm = hol(inv(a), h); n = (Vp - mp.cos(al) * E2) / (I * mp.sin(al))
    spin &= max(abs(rp - r), abs(rm - r), nm(n - n.H), nm(n * n - E2), abs(tr(n)), nm(Vm - (mp.cos(al) * E2 - I * mp.sin(al) * n)), abs(tr(n * s1)), abs(tr(n * s3))) < 1e-45      # n is normal to the x and z directions
ok["spin transport"] = bool(spin)
print("Riley's relation, longitude -U(-2 sqrt(-3)): %s; holonomies of mu^+-1 are cos(alpha) +- i sin(alpha) sigma(n), n normal to the vertical plane, tan(alpha) = 1/(2h), r = 2 asinh(1/(2h)): %s" % (ok["Riley"], ok["spin transport"]))
# ---------------------------------------------------------------- the internal part
half = {tuple(x) for x in itertools.product(range(5), repeat=2)}; lab = {min(x, (-x[0] % 5, -x[1] % 5)) for x in half}
wts = [2 * 2 * (x * x + 2 * y * y) % 5 for x, y in lab]      # Tr(2 (x + y d)^2), d^2 = 2
ok["weights"] = len(lab) == 13 and [wts.count(k) for k in range(5)] == [1, 3, 3, 3, 3]
z5 = mp.expjpi(mp.mpf(2) / 5); planes = [1] * 3 + [2] * 3
def trU(m): return mp.fprod(z5 ** (3 * w * m) + z5 ** (-3 * w * m) for w in planes)      # U(m), order-five lift, dimension 64 = 2^6
ok["tr U_s"] = max(abs(trU(m) + 1) for m in (1, 2, 3, 4)) < 1e-50 and abs(trU(0) - 64) < 1e-50
j = mp.matrix([[0, 1], [-1, 0]]); good = []
for k in range(1, 5):                                       # a -> j, b -> r^k j in SU(2): the lift of the sheet representation
    rk = mp.diag([z5 ** k, z5 ** -k]); sb = rk * j
    if relation(j, sb) < 1e-50: good.append((k, nm(longitude(j, sb) - E2) < 1e-50))
ok["sheet lift"] = len(good) > 0 and all(x for _, x in good) and nm(j * j + E2) == 0
J = E2 if CONTROL else j                                    # the sheet factor of H(mu)
Tb = lambda sgn: I * trU(sgn) * tr(j * (J if sgn > 0 else inv(J)))      # tr T_b H(mu^sgn), T_b = i (1 (x) j)
ok["internal traces"] = abs(Tb(1) - 2 * I) < 1e-50 and abs(Tb(-1) + 2 * I) < 1e-50
print("thirteen weights 0 once and 1, 2, 3, 4 three times each: %s; tr U_s = -1: %s; b -> r^k j solves the relation for %d values of k, longitude to 1: %s; tr T_b H(mu^+-1) = +-2i: %s" % (ok["weights"], ok["tr U_s"], len(good), ok["sheet lift"], ok["internal traces"]))
# ---------------------------------------------------------------- the images
add = canc = gap = lim = True
for h in heights:
    al = mp.atan(1 / (2 * h)); Vp, r = hol(a, h); Vm, _ = hol(inv(a), h); n = (Vp - mp.cos(al) * E2) / (I * mp.sin(al))
    sp_ = tr(n * Vp) * Tb(1) + tr(n * Vm) * Tb(-1); te = tr(Vp) * Tb(1) + tr(Vm) * Tb(-1); add &= abs(abs(sp_) - 8 * mp.sin(al)) < 1e-45 and abs(mp.im(sp_)) < 1e-45; canc &= abs(te) < 1e-45
    dist = sorted((2 * mp.asinh(abs(m + 2 * I * mp.sqrt(3) * k) / (2 * h)), m, k) for m in range(-60, 61) for k in range(-20, 21) if (m, k) != (0, 0))
    r2 = min(dist[2][0], 2 * mp.log(h)); gap &= {(m, k) for _, m, k in dist[:2]} == {(1, 0), (-1, 0)} and r2 > r + mp.mpf(1) / 10
    # orbit points in a ball of radius R: disjoint balls of radius rho = r/2 give at most vol(R + rho)/vol(rho); |trace of an image| <= 2 * 128
    vol = lambda R: mp.pi * (mp.sinh(2 * R) - 2 * R); rho = r / 2
    def rest(s): return mp.fsum(256 * vol(r2 + i + 1 + rho) / vol(rho) * max(ks(r2 + i, s), ks(r2 + i + 1, s)) for i in range(60)) / ks(r, s)
    lim &= rest(mp.mpf(1) / 2000) < 1e-6 and rest(mp.mpf(1) / 4000) < rest(mp.mpf(1) / 2000) ** mp.mpf("1.5")
ok["images add"] = bool(add); ok["temporal images cancel"] = bool(canc); ok["next image is farther"] = bool(gap); ok["ratio tends to 8 sin(alpha)"] = bool(lim)
print("at h = 3/2, 2, 5: spatial images of mu and mu^-1 add to 8 sin(alpha): %s; temporal ones cancel: %s; every other image is farther by over 0.1: %s; all of them together are below 1e-6 of k_s(r) at s = 1/2000 and fall faster than k_s: %s" % (add, canc, gap, lim))
print("DECISIVE: k_s(r) times spin transport solves the heat equation of D^2 on hyperbolic space, with the right diagonal value: %s" % (ok["heat equation"] and ok["diagonal value"]))
print("DECISIVE: the meridian's two holonomies are cos(alpha) +- i sin(alpha) sigma(n), and tr T_b H(mu^+-1) = +-2i on the joined register (tr U_s = -1, longitude to 1 in the sheet lift): %s" % all(ok[k] for k in ("Riley", "spin transport", "weights", "tr U_s", "sheet lift", "internal traces")))
print("DECISIVE: the two nearest images add to 8 sin(alpha) for sigma(n) (x) T_b and cancel for 1 (x) T_b; all others are farther, so |F(s)|/k_s(r) tends to 8 sin(alpha): %s" % all(ok[k] for k in ("images add", "temporal images cancel", "next image is farther", "ratio tends to 8 sin(alpha)")))
good_ = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every computable step reproduces; the analytic steps hold by hand" if good_ else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good_ else 1)
