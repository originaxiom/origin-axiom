#!/usr/bin/env python3
"""The Eisenstein series of m004 at general s: the formulas that steps 7 and 8 of THE_EISENSTEIN_SERIES.md rest on
(the analysis is THE_ANALYSIS.md beside this file; L200, B1295; the advisor seat, 2026-12-29).

E(P, s) = sum over the cosets Gamma_inf gamma of gamma^*(t^s dx). Each check is against a computation that shares none
of the formula it tests:
  (a) the transform of the term, in closed form with Bessel functions of order s - 1, s, s + 1, against quadrature
      (Hankel integrals), at real and complex s;
  (b) the local factors of the sum over c at odd primes, to the power v_p + 2, and at 2: the sum at 2^k is not zero at
      k = 0 and at k(mu) alone, the power at which mu leaves 2^(k-1) O*, as THE_ANALYSIS.md's Lemma 3 proves by hand;
  (c) the sum over c in closed form, W2(mu, s) D_s(conj nu) / L(chi, 1 + s), against the direct sum over the cosets,
      at s = 2.5, and the constant term's W2(0, s) L(chi, s) / L(chi, 1 + s) at s = 3.5;
  (d) the whole series at s = 3 at one point, summed over the cosets, against its Fourier expansion;
  (e) at s = 0 the expansion is 2 dx + d(2 psi), psi = sum c_mu t K1(2 pi |mu| t) e(<mu, z>) with eisenstein_check.py's
      c_mu, in all three components, and each mode is harmonic; and t^s dx is coclosed for every s;
  (f) the two meridians A and B are conjugate in the group, so a homomorphism to R that vanishes on A vanishes.
--plant replaces chi by its conjugate in the closed form; then (c) must fail, and the script exits 1.
numpy, scipy, mpmath, sympy. About a minute."""
import sys, math, pathlib, importlib.util, itertools
import numpy as np, mpmath as mp, sympy as sp

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("eisenstein_check", HERE / "eisenstein_check.py")
EC = importlib.util.module_from_spec(spec); spec.loader.exec_module(EC)
SQ3, val, norm, times, divides, primary, mu_of = EC.SQ3, EC.val, EC.norm, EC.times, EC.divides, EC.primary, EC.mu_of
PLANT = "--plant" in sys.argv
RESULTS = []

def report(name, ok, detail):
    RESULTS.append(ok)
    print("DECISIVE: %s: %s (%s)" % (name, "PASS" if ok else "FAIL", detail))

def chi(p):
    v = val(*primary(p)); c = v.conjugate() / v
    return c.conjugate() if PLANT else c

# ---------------------------------------------------------------- (a) the transform at general s
def Psi_hat(mu, t, s):
    """the transform over w of [t^2 dwbar - wbar^2 dw - 2 t wbar dt] rho^(-2-s), rho = |w|^2 + t^2, as (dz, dzbar, dt) coefficients"""
    r = abs(mu); mb = complex(mu).conjugate(); C = 2 * mp.pi ** (2 + s) * t ** (1 - s) / mp.gamma(2 + s); b = 2 * mp.pi * r * t
    return (C * mb ** 2 * r ** (s - 1) * mp.besselk(s - 1, b), C * r ** (1 + s) * mp.besselk(1 + s, b), C * 2j * mb * r ** s * mp.besselk(s, b))

def Psi_quad(mu, t, s):
    """the same three numbers by Hankel integrals (Jacobi-Anger in the angle, quadrature in the radius)"""
    r0 = abs(mu); e = complex(mu).conjugate() / r0; a = 2 + s; x = lambda r: 2 * mp.pi * r0 * r
    H = lambda n, p: mp.quadosc(lambda r: r ** p * (r * r + t * t) ** (-a) * mp.besselj(n, x(r)), [0, mp.inf], omega=2 * mp.pi * r0)
    J0 = 2 * mp.pi * H(0, 1); J1 = -2j * mp.pi * e * H(1, 2); J2 = -2 * mp.pi * e ** 2 * H(2, 3)
    return (-J2, t * t * J0, -2 * t * J1)

def check_a():
    worst = 0
    with mp.workdps(20):
        for s in (mp.mpf("0.7"), mp.mpf("1.5"), mp.mpc("0.6", "0.8")):
            for mu, t in ((mu_of(1, 2), 0.8), (mu_of(0, 4), 1.3), (mu_of(2, -2), 0.5)):
                A, B = Psi_hat(mu, t, s), Psi_quad(mu, t, s)
                worst = max(worst, max(abs(complex(x) - complex(y)) / max(1e-30, abs(complex(y))) for x, y in zip(A, B) if abs(complex(y)) > 1e-12))
    report("(a) the transform at s = 0.7, 1.5, 0.6+0.8i, three modes each, against quadrature", worst < 1e-8, "worst relative difference below 1e-8" if worst < 1e-8 else "%.1e" % worst)

# ---------------------------------------------------------------- the exponential sums, fast
PRIMES = EC.primes_upto(31)                                   # every prime of Z[w] of norm up to 961, up to units
ROWS = {}
for (c4, d4) in EC.R: ROWS.setdefault(c4, set()).add(d4)

def prime_divisors(c): return [p for p in PRIMES if norm(p) <= norm(c) and divides(p, c)]

def allowed_coprime(c, X, Y):
    """the mask of d = X + Y w with (c, d) a bottom row of the group: (c, d) mod 4 in the image's rows, and (c, d) = 1"""
    ok4 = ROWS.get((c[0] % 4, c[1] % 4), set()); m = np.array([(int(x) % 4, int(y) % 4) in ok4 for x, y in zip(X, Y)], bool)
    for p in prime_divisors(c):
        q = val(X, Y) / val(*p); qy = q.imag / (SQ3 / 2); qx = q.real + qy / 2
        m &= ~((np.abs(qx - np.round(qx)) < 1e-7) & (np.abs(qy - np.round(qy)) < 1e-7))
    return m

def Kplain(c, mus):
    """sum over d mod c Lambda with (c, d) a bottom row of e(<mu, d/c>): the untwisted sum of the series itself"""
    X, Y = EC.reps_of(*c); m = allowed_coprime(c, X, Y); w = val(X[m], Y[m]) / val(*c)
    return np.exp(2j * np.pi * (np.outer(w.real, mus.real) + np.outer(w.imag, mus.imag))).sum(0)

def G(c, mu):
    """c^-2 T(c): the twisted sum of eisenstein_check.py, which depends only on the ideal (c)"""
    return complex((val(*c) ** -2 * EC.Ksum2(*c, np.array([mu]), 2))[0])

# ---------------------------------------------------------------- (b) the local factors
def nbar_of(m1, m2): return EC.cj(EC.nu_xy(m1, m2))
def vp(p, n):
    a = 0
    while divides(p, n):
        q = val(*n) / val(*p); n = (round(q.real + q.imag / SQ3), round(q.imag / (SQ3 / 2))); a += 1
    return a

def power(p, k):
    q = (1, 0)
    for _ in range(k): q = times(q, p)
    return q

def check_b():
    worst = 0; zero_beyond = True
    for (m1, m2) in ((1, 2), (0, 6), (2, 2), (1, 8), (0, 14)):
        mu = mu_of(m1, m2); n = nbar_of(m1, m2); g1 = G((1, 0), mu)
        for p in PRIMES[:6]:
            if norm(p) % 2 == 0: continue
            a = vp(p, n); x = chi(p)
            for k in range(0, a + 3):
                if norm(power(p, k)) > 4000: break
                got = G(power(p, k), mu) / g1
                # the local factor (1 - x N^-1 T)(1 + x T + ... + x^a T^a) with T = N^-s, read off coefficient by coefficient
                N = norm(p); want = (x ** k if k <= a else 0) - (x * x ** (k - 1) / N if 1 <= k <= a + 1 else 0)
                worst = max(worst, abs(got - want)); zero_beyond &= (k < a + 2) or abs(got) < 1e-10
    fin = True
    for (m1, m2) in ((0, 0), (1, 2), (0, 4), (2, 2), (0, 8), (0, 16), (4, 8), (0, 32), (8, 0), (1, 0), (0, 2)):
        mu = mu_of(m1, m2); k0 = k_at_2(mu); want = {0} | ({k0} if k0 else set())
        got = {k for k in range(6) if abs(G(power((2, 0), k), mu)) > 1e-9}
        fin &= got == want and (not k0 or abs(abs(G(power((2, 0), k0), mu)) - 2) < 1e-9)
    ok = worst < 1e-9 and zero_beyond and fin
    report("(b) local factors at the odd primes up to norm 13, to the power v_p + 2; at 2, on eleven modes, not zero at k = 0 and k(mu) alone", ok,
           "the factor is (1 - chi(p) N(p)^-1-s) sum_j<=a (chi(p) N(p)^-s)^j" if ok else "worst %.1e, finite %s" % (worst, fin))

# ---------------------------------------------------------------- (c) the sum over c in closed form, against the direct sum
OSTAR = 2 / complex(0, SQ3)                                # O* = (2/sqrt-3) O, the dual of O under <mu, w> = Re(conj(mu) w)
def in_2k_ostar(mu, k):
    q = mu / (2 ** k * OSTAR); y = q.imag / (SQ3 / 2); x = q.real + y / 2
    return abs(x - round(x)) < 1e-9 and abs(y - round(y)) < 1e-9

def k_at_2(mu):
    """the one k >= 1 at which the sum at 2^k is not zero (Lemma 3): 1 + the largest j with mu in 2^j O*; None for mu = 0 or outside O*"""
    if abs(mu) < 1e-12 or not in_2k_ostar(mu, 0): return None
    k = 0
    while in_2k_ostar(mu, k + 1): k += 1
    return k + 1

def W2(mu, s):
    """the factor at 2, summed directly to one power past the last that Lemma 3 allows"""
    top = (k_at_2(mu) or 0) + 1
    return sum(G(power((2, 0), k), mu) * 4.0 ** (-k * s) for k in range(top + 1))

def D_s(n, s):
    out = 1
    for p in PRIMES:
        if norm(p) % 2 == 0 or norm(p) > norm(n): continue
        a = vp(p, n)
        if a: out *= sum((chi(p) * norm(p) ** (-s)) ** j for j in range(a + 1))
    return out

_Lc = {}
def Lchi(s):
    """L(chi, s) = L(f, s + 1), f = eta(2t)^3 eta(6t)^3, by eisenstein_check.py's functional equation"""
    if s not in _Lc: _Lc[s] = complex(EC._Lf(s + 1))
    return _Lc[s]

def A_closed(m1, m2, s):
    mu = mu_of(m1, m2)
    if (m1, m2) == (0, 0): return W2(0j, s) * Lchi(s) / Lchi(s + 1)
    return W2(mu, s) * D_s(nbar_of(m1, m2), s) / Lchi(s + 1)

HALF = lambda Nmax: [(x, y) for x in range(-40, 41) for y in range(-40, 41) if 0 < x * x - x * y + y * y <= Nmax and (x > 0 or (x == 0 and y > 0))]

def A_direct(mods, s, Nmax):
    mus = np.array([mu_of(*m) for m in mods]); tot = np.zeros(len(mods), complex)
    for c in HALF(Nmax): tot += val(*c) ** -2 * norm(c) ** (-s) * Kplain(c, mus)
    return tot

def check_c():
    mods = [(1, 2), (0, 2), (0, 4), (2, 2), (1, 4), (0, 6), (0, 16), (8, 0)]          # the last two have their factor at 2 at 2^3
    d = A_direct(mods, 2.5, 400); w = np.array([A_closed(*m, 2.5) for m in mods]); e1 = np.abs(d - w).max()
    d0 = A_direct([(0, 0)], 3.5, 400)[0]; w0 = A_closed(0, 0, 3.5); e0 = abs(d0 - w0)
    ok = e1 < 1e-6 and e0 < 1e-6
    report("(c) the sum over the cosets, eight modes at s = 2.5 and the constant term at s = 3.5, against the closed form", ok,
           "both to 1e-6, the direct sum taken to norm 400" if ok else "modes %.1e, constant %.1e" % (e1, e0))

# ---------------------------------------------------------------- (d) the whole series at s = 3
def series_direct(z, t, s, X):
    """sum over the cosets of gamma^*(t^s dx), as (dx, dy, dt) coefficients, truncated at |c|^2 rho <= X"""
    out = np.array([t ** s, 0.0, 0.0])
    for c in HALF(int(X / t ** 2) + 1):
        cc = val(*c); R = math.sqrt(X) / 1.0; ctr = -cc * z
        ys = np.arange(math.floor((ctr.imag - R) / (SQ3 / 2)) - 1, math.ceil((ctr.imag + R) / (SQ3 / 2)) + 2)
        Xs, Ys = [], []
        for y in ys:
            x0 = ctr.real + y / 2; xs = np.arange(math.floor(x0 - R) - 1, math.ceil(x0 + R) + 2); Xs.append(xs); Ys.append(np.full(len(xs), y))
        Xd, Yd = np.concatenate(Xs), np.concatenate(Ys); w = z + val(Xd, Yd) / cc; rho = np.abs(w) ** 2 + t * t
        keep = norm(c) * rho <= X; Xd, Yd, w, rho = Xd[keep], Yd[keep], w[keep], rho[keep]
        m = allowed_coprime(c, Xd, Yd); w, rho = w[m], rho[m]
        pre = -norm(c) ** (-s) * t ** s * rho ** (-s) * cc ** -2 / rho ** 2
        al, be, ga = -pre * np.conj(w) ** 2, pre * t * t, -2 * pre * t * np.conj(w)          # the dz, dzbar, dt coefficients of c^-2 [..]
        a_, b_ = (al + np.conj(be)) / 2, (be + np.conj(al)) / 2                                 # of the real part
        out += np.array([(a_ + b_).sum().real, (1j * (a_ - b_)).sum().real, ga.real.sum()])
    return out

def series_expanded(z, t, s, M=6):
    """the Fourier expansion at real s, as (dx, dy, dt) coefficients"""
    A0 = A_closed(0, 0, s); k = -math.pi * t ** (-s) / (4 * SQ3 * (1 + s))
    a, b, g = k * np.conj(A0), k * A0, 0j                                                        # dz, dzbar, dt
    out = np.array([t ** s + (a + b).real, (1j * (a - b)).real, 0.0])
    for m1 in range(-M, M + 1):
        for m2 in range(-4 * M, 4 * M + 1):
            mu = mu_of(m1, m2)
            if (m1, m2) == (0, 0) or abs(mu) > M: continue
            Ap, Am = A_closed(m1, m2, s), A_closed(-m1, -m2, s)
            P1 = [complex(x) for x in Psi_hat(mu, t, s)]; P2 = [complex(x) for x in Psi_hat(-mu, t, s)]
            Pc = (np.conj(P2[1]), np.conj(P2[0]), np.conj(P2[2]))                                   # the transform of the conjugate form
            ez = np.exp(2j * np.pi * (mu.real * z.real + mu.imag * z.imag)); f = -t ** s / (4 * SQ3) * ez
            al = f * (Ap * P1[0] + np.conj(Am) * Pc[0]); be = f * (Ap * P1[1] + np.conj(Am) * Pc[1]); ga = f * (Ap * P1[2] + np.conj(Am) * Pc[2])
            out += np.array([(al + be).real, (1j * (al - be)).real, ga.real])
    return out

def check_d():
    z, t, s = complex(0.31, 0.47), 1.0, 3.0
    d1 = series_direct(z, t, s, 250); d2 = series_direct(z, t, s, 500); e = series_expanded(z, t, s)
    err = np.abs(d2 - e).max(); trunc = np.abs(d2 - d1).max()
    ok = err < 1e-8 and trunc < 1e-8
    report("(d) the whole series at s = 3 at one point, summed over the cosets, against its expansion, all three components", ok,
           "to 1e-8, the direct sum's truncation and the modes past |mu| = 6 below that" if ok else "difference %.1e, truncation %.1e" % (err, trunc))

# ---------------------------------------------------------------- (e) s = 0
def check_e():
    worst = 0
    for (m1, m2) in ((1, 2), (0, 2), (0, 4), (2, 2), (1, 4), (0, 6), (-1, 2), (3, 6)):
        mu = mu_of(m1, m2); t = 0.9; cm = EC.coefficient(m1, m2)
        Ap, Am = A_closed(m1, m2, 0.0), A_closed(-m1, -m2, 0.0)
        P1 = [complex(x) for x in Psi_hat(mu, t, 0)]; P2 = [complex(x) for x in Psi_hat(-mu, t, 0)]; Pc = (np.conj(P2[1]), np.conj(P2[0]), np.conj(P2[2]))
        half = [-1 / (8 * SQ3) * (Ap * P1[i] + np.conj(Am) * Pc[i]) for i in range(3)]               # one half of the mode at z = 0
        r = abs(mu); b = 2 * math.pi * r * t; K1, K0 = float(mp.besselk(1, b)), float(mp.besselk(0, b))
        dpsi = (cm * t * K1 * 1j * math.pi * np.conj(mu), cm * t * K1 * 1j * math.pi * mu, -cm * b * K0)   # d(c t K1 e(<mu,z>)) at z = 0
        worst = max(worst, max(abs(x - y) for x, y in zip(half, dpsi)))
    A0 = A_closed(0, 0, 0.0); const = 1 + (-math.pi / (4 * SQ3) * 2 * A0).real; imag = abs(A0.imag)
    # the mode depends on y through e(<mu, z>) too: check the full Laplacian of t K1(2 pi |mu| t) e(<mu, z>) symbolically
    T, Xs, Ys, r1, r2 = sp.symbols("t x y m1 m2", positive=True)
    rr = sp.sqrt(r1 ** 2 + r2 ** 2); U = T * sp.besselk(1, 2 * sp.pi * rr * T) * sp.exp(2 * sp.pi * sp.I * (r1 * Xs + r2 * Ys))
    lapU = sp.simplify((T ** 2 * (sp.diff(U, Xs, 2) + sp.diff(U, Ys, 2) + sp.diff(U, T, 2)) - T * sp.diff(U, T)) / U)
    S = sp.symbols("s"); f = T ** S; codiff = sp.simplify(-T ** 3 * sp.diff(T ** -3 * T ** 2 * f, Xs))   # d*(f dx) in the metric (dx^2+dy^2+dt^2)/t^2
    ok = worst < 1e-10 and abs(const - 2) < 1e-10 and imag < 1e-12 and sp.simplify(lapU) == 0 and codiff == 0
    report("(e) at s = 0: the constant term is 2 dx, each mode is half of d(2 c_mu t K1 e), the modes are harmonic, t^s dx is coclosed", ok,
           "c_mu as eisenstein_check.py derives it, in dz, dzbar and dt" if ok else "modes %.1e, constant %.6f, laplacian %s, codiff %s" % (worst, const, lapU, codiff))

# ---------------------------------------------------------------- (f) the meridians
def check_f():
    w = complex(-0.5, SQ3 / 2); A = np.array([[1, 1], [0, 1]], complex); B = np.array([[1, 0], [-w, 1]], complex)
    gens = {"A": A, "a": np.linalg.inv(A), "B": B, "b": np.linalg.inv(B)}; found = None
    for L in range(1, 5):
        for word in itertools.product("AaBb", repeat=L):
            g = np.eye(2, dtype=complex)
            for ch in word: g = g @ gens[ch]
            h = g @ A @ np.linalg.inv(g)
            for target, name in ((B, "B"), (np.linalg.inv(B), "B^-1")):
                if min(np.abs(h - target).max(), np.abs(h + target).max()) < 1e-12: found = ("".join(word), name); break
            if found: break
        if found: break
    report("(f) the meridian A is conjugate to the other generator", found is not None, "g A g^-1 = %s with g = %s" % (found[1], found[0]) if found else "no word up to length 4")

if __name__ == "__main__":
    for f in (check_a, check_b, check_c, check_d, check_e, check_f): f()
    print("ALL CHECKS PASS" if all(RESULTS) else "A CHECK FAILED")
    raise SystemExit(0 if all(RESULTS) else 1)
