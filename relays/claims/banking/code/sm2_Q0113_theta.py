"""sm2 (fam1-v1-unset-05): recomputation of Q0113 from the card's definitions alone (mpmath, numpy, standard library).
Run: python3 relays/claims/banking/code/sm2_Q0113_theta.py [--control]
Theta vectors at 40 digits. The Weil matrices from (N, r) with r = r_eff, as Q0117's card defines them: L = diag(zeta^(r inv2 j^2)),
S_inv = G_r^-1 [zeta^(r a c)], G_r = sum zeta^(-r inv2 b^2), C_3 = S_inv^H L^H, Pi_q = (I + w^-q C_3 + w^q C_3^H)/3. For S the
automorphy factor is fitted and the Weil matrix tested among S_inv, S_inv^H. Maxima of V_odd are located on a double-precision grid
over F and refined at 40 digits. Decisive lines print booleans and values to 9 or 10 digits only.
Control: alpha (and beta) replaced by its conjugate in the odd weight, and r_eff + 1 in the Weil matrices."""
import sys, math, itertools
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np
mp.mp.dps = 40
CTRL = '--control' in sys.argv
ok = {}
def lattice(name):
    if name == "L'_15":
        return dict(N=15, Q=lambda u, v: 2 * u * u + u * v + 2 * v * v, g=(Fr(4, 15), Fr(-1, 15)), r=4, gam=(1 + 1j * math.sqrt(15)) / 4,
                    gamm=(1 + 1j * mp.sqrt(15)) / 4)
    N = int(name.split('_')[1]); c = Fr(N + 1, 4)
    return dict(N=N, Q=lambda u, v, c=c: u * u + u * v + c * v * v, g=(2 * c / N, Fr(-1, N)), r=(N + 1) // 2, gam=None,
                gamm=(1 + 1j * mp.sqrt(N)) / 2)
NAMES = ['L_3', 'L_7', 'L_11', 'L_15', 'L_19', "L'_15"]
R = 9
def theta(lat, tau):
    N, Q, g, gam = lat['N'], lat['Q'], lat['g'], lat['gamm']
    if CTRL: gam = mp.conj(gam)
    ev, od = [], []
    for j in range(N):
        c0, c1 = (j * g[0]) % 1, (j * g[1]) % 1; se = so = mp.mpc(0)
        for m, n in itertools.product(range(-R, R + 1), repeat=2):
            u, v = m + c0, n + c1; q = Q(u, v)
            t = mp.exp(2j * mp.pi * tau * mp.mpf(q.numerator) / q.denominator)
            se += t; so += (mp.mpf(u.numerator) / u.denominator + mp.mpf(v.numerator) / v.denominator * gam) * t
        ev.append(se); od.append(so)
    return mp.matrix(ev), mp.matrix(od)
def weil(lat):
    N = lat['N']; r = lat['r'] + (1 if CTRL else 0); inv2 = (N + 1) // 2; z = lambda e: mp.exp(2j * mp.pi * (e % N) / N)
    L = mp.diag([z(r * inv2 * j * j) for j in range(N)])
    G = sum(z(-r * inv2 * b * b) for b in range(N))
    S = mp.matrix([[z(r * a * c) / G for c in range(N)] for a in range(N)])
    C3 = S.H * L.H
    w = mp.exp(2j * mp.pi / 3); I = mp.eye(N)
    Pi = {q: (I + w ** (-q) * C3 + w ** q * C3.H) / 3 for q in range(3)}
    return L, S, Pi
def nrm(v): return mp.sqrt(sum(abs(x) ** 2 for x in v))
tiny = mp.mpf(10) ** -30
t0 = mp.mpc('0.23', '1.37'); omp = mp.mpc(0.5, mp.sqrt(3) / 2)
eq, lock, l3 = {}, {}, None
for nm in NAMES:
    lat = lattice(nm); L, S, Pi = weil(lat)
    e0, o0 = theta(lat, t0); e1, o1 = theta(lat, t0 + 1); eS, oS = theta(lat, -1 / t0)
    T_ok = nrm(e1 - L * e0) / nrm(e0) < tiny and (nrm(o0) < tiny or nrm(o1 - L * o0) / nrm(o0) < tiny)
    S_ok = {}
    for mname, M in (('S_inv', S), ('S_inv^H', S.H)):
        res = []
        for a, b in ((eS, e0), (oS, o0)):
            Mb = M * b
            if nrm(b) < tiny: res.append(nrm(a) < tiny); continue
            lam = sum(mp.conj(Mb[i]) * a[i] for i in range(lat['N'])) / sum(abs(x) ** 2 for x in Mb)
            res.append(nrm(a - lam * Mb) / nrm(a) < tiny)
        S_ok[mname] = all(res)
    eq[nm] = (T_ok, [k for k, v in S_ok.items() if v])
    ew, ow = theta(lat, omp)
    lk = []
    for vec, q in ((ew, 2), (ow, 1)):
        if nrm(vec) < tiny: lk.append('zero'); continue
        lk.append(nrm(vec - Pi[q] * vec) / nrm(vec) < tiny)
    lock[nm] = lk
    if nm == 'L_3': l3 = nrm(o0) < tiny and nrm(ow) < tiny
print('DECISIVE: T equivariance at tau_0 and the Weil matrices carrying S (to 1e-30): %s; L_3 odd vector zero (tau_0, omega_+): %s' % (eq, l3))
print('DECISIVE: at omega_+, even vector in Pi_2 and odd in Pi_1 (to 1e-30; zero where the vector vanishes): %s' % lock)
ok['equivariance'] = l3 and all(v[0] and v[1] for v in eq.values())
ok['locking'] = all(lock[nm] == [True, True] for nm in NAMES if nm != 'L_3') and lock['L_3'][0] is True
# V_odd on F
def V(lat, tau): return mp.im(tau) ** 2 * sum(abs(x) ** 2 for x in theta(lat, tau)[1])
def Vnp(lat, X, Y):
    N, Q, g = lat['N'], lat['Q'], lat['g']; gam = lat['gamm']; gam = complex(mp.conj(gam) if CTRL else gam)
    T = X + 1j * Y; out = np.zeros_like(X)
    for j in range(N):
        c0, c1 = float((j * g[0]) % 1), float((j * g[1]) % 1); s = np.zeros_like(T)
        for m, n in itertools.product(range(-6, 7), repeat=2):
            u, v = m + c0, n + c1; q = float(Q(Fr(u).limit_denominator(1000), Fr(v).limit_denominator(1000)))
            s = s + (u + v * gam) * np.exp(2j * np.pi * T * q)
        out += np.abs(s) ** 2
    return Y ** 2 * out
def dV(lat, x, y, d):
    f = lambda xx, yy: V(lat, mp.mpc(xx, yy))
    return mp.diff(f, (x, y), d)
ext = {}
for nm in ['L_7', 'L_11', 'L_15', 'L_19', "L'_15"]:
    lat = lattice(nm)
    xs = np.linspace(-0.5, 0.5, 81); ys = np.linspace(0.85, 4.0, 316); X, Y = np.meshgrid(xs, ys)
    inF = X ** 2 + Y ** 2 >= 1 - 1e-12
    Vg = np.where(inF, Vnp(lat, X, Y), -1); i_ = np.unravel_index(np.argmax(Vg), Vg.shape)
    gx, gy = float(X[i_]), float(Y[i_])
    if nm in ('L_7', "L'_15"):
        vo, vi, v65 = V(lat, omp), V(lat, mp.mpc(0, 1)), V(lat, mp.mpc(0, mp.mpf(6) / 5))
        gridmax_at_corner = abs(abs(gx) - 0.5) < 1e-9 and abs(gy - math.sqrt(3) / 2) < 0.02
        ext[nm] = ('boundary', bool(vo > vi > v65), bool(gridmax_at_corner and float(vo) >= Vg.max() - 1e-9))
        continue
    y = mp.mpf(gy) if abs(gx) < 1e-9 else mp.mpf(2)
    for _ in range(40):                                  # Newton on V_y along x = 0
        d1, d2 = dV(lat, 0, y, (0, 1)), dV(lat, 0, y, (0, 2)); step = d1 / d2; y -= step
        if abs(step) < mp.mpf(10) ** -32: break
    vyy, vxx, vy = dV(lat, 0, y, (0, 2)), dV(lat, 0, y, (2, 0)), dV(lat, 0, y, (0, 1)); vstar = V(lat, mp.mpc(0, y))
    yh = np.linspace(0.866, 4.0, 315); vh = Vnp(lat, np.full_like(yh, 0.5), yh)
    ys_ = mp.mpf(float(yh[int(np.argmax(vh))]))             # start from the maximum along x = 1/2 on the grid
    for _ in range(40):                                  # the critical point on x = 1/2
        d1, d2 = dV(lat, mp.mpf(1) / 2, ys_, (0, 1)), dV(lat, mp.mpf(1) / 2, ys_, (0, 2)); step = d1 / d2; ys_ -= step
        if abs(step) < mp.mpf(10) ** -32: break
    syy, sxx = dV(lat, mp.mpf(1) / 2, ys_, (0, 2)), dV(lat, mp.mpf(1) / 2, ys_, (2, 0))
    ext[nm] = ('interior', mp.nstr(y, 10), mp.nstr(vstar, 10), bool(vyy < 0 and vxx < 0 and abs(vy) < mp.mpf(10) ** -18),
               bool(abs(gx) < 1e-9 and abs(gy - float(y)) < 0.02 and float(vstar) >= Vg.max() - 1e-9), bool(syy < 0 and sxx > 0))
print('DECISIVE: V_odd on F: L_7, L\'_15 (boundary, V(omega_+) > V(i) > V(6i/5), grid maximum at omega_+): %s, %s' % (ext['L_7'], ext["L'_15"]))
print('DECISIVE: V_odd on F: L_11, L_15, L_19 (interior, y*, V*, strict maximum on x = 0 with |V_y| < 1e-18, the grid\'s maximum there, saddle on x = 1/2): %s, %s, %s'
      % (ext['L_11'], ext['L_15'], ext['L_19']))
want_y = {'L_11': '1.510994739', 'L_15': '2.267789662', 'L_19': '2.910076101'}
ok['V_odd'] = (ext['L_7'][1:] == (True, True) and ext["L'_15"][1:] == (True, True)
               and all(ext[nm][1][:11] == want_y[nm] and all(ext[nm][3:]) for nm in want_y) and ext['L_15'][2] == '0.1043626076')
print('RESULT:', ', '.join('%s %s' % (k, 'holds' if v else 'fails') for k, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
