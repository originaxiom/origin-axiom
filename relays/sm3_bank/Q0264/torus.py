"""sm3 (fam1-v1-unset-06), Q0264: the flat torus determinant D(a, b | tau) = |theta_1(z)/eta|^2 exp(-2 pi a^2 Im tau),
z = b - a tau, by its q-product (no theta function called), its derivatives, critical points and maximum."""
import mpmath as mp


def D(a, b, tau):
    """log D; real a, b"""
    y = mp.im(tau)
    s = -a
    s = s - mp.floor(s)                                                  # z = b + s tau up to the lattice, 0 <= s < 1
    x = b if s == -a else b                                              # an integer shift of s leaves D unchanged
    zeta = mp.expjpi(2 * (x + s * tau))
    q = mp.expjpi(2 * tau)
    v = mp.log(abs(1 - zeta))
    qn, n = q, 1
    while abs(qn / zeta) > mp.mpf(10) ** (-mp.mp.dps - 5):
        v += mp.log(abs((1 - qn * zeta) * (1 - qn / zeta)))
        qn *= q
    return 2 * v - 2 * mp.pi * y * (s * s - s + mp.mpf(1) / 6)


def theta_form(a, b, tau):
    """the card's own formula, with the theta series summed here"""
    q = mp.expjpi(tau)
    z = mp.pi * (b - a * tau)
    th1 = 2 * mp.fsum((-1) ** n * mp.exp(mp.mpc(0, 1) * mp.pi * tau * (n + mp.mpf(1) / 2) ** 2) * mp.sin((2 * n + 1) * z) for n in range(40))
    e = lambda c, sg: 1 + 2 * mp.fsum(sg ** n * q ** (n * n) for n in range(1, 40))
    th2 = 2 * mp.fsum(mp.exp(mp.mpc(0, 1) * mp.pi * tau * (n + mp.mpf(1) / 2) ** 2) for n in range(40))
    eta = abs(th2 * e(0, 1) * e(0, -1) / 2) ** (mp.mpf(1) / 3)
    return 2 * mp.log(mp.exp(-mp.pi * a * a * mp.im(tau)) * abs(th1) / eta)


def jet(a, b, tau):
    """gradient and Hessian of log D by central differences at 50 digits (step 1e-12, error about 1e-24)"""
    h = mp.mpf(10) ** -12
    f = {(i, j): D(a + i * h, b + j * h, tau) for i in (-1, 0, 1) for j in (-1, 0, 1)}
    g = ((f[1, 0] - f[-1, 0]) / (2 * h), (f[0, 1] - f[0, -1]) / (2 * h))
    H = ((f[1, 0] - 2 * f[0, 0] + f[-1, 0]) / h ** 2, (f[1, 1] - f[1, -1] - f[-1, 1] + f[-1, -1]) / (4 * h * h),
         (f[0, 1] - 2 * f[0, 0] + f[0, -1]) / h ** 2)
    return f[0, 0], g, H


def top(H):
    m, r = (H[0] + H[2]) / 2, mp.sqrt((H[0] - H[2]) ** 2 / 4 + H[1] ** 2)
    return m + r


def study(tau, grid=24):
    """2-torsion values, the best one's top eigenvalue of D's Hessian, and the global maximum by a grid and Newton"""
    hf = mp.mpf(1) / 2
    pts = [(hf, mp.mpf(0)), (mp.mpf(0), hf), (hf, hf)]
    val = [D(a, b, tau) for a, b in pts]
    k = max(range(3), key=lambda i: val[i])
    v, g, H = jet(*pts[k], tau)
    lam = mp.exp(v) * top(H)                                             # the gradient vanishes there
    res = dict(product=mp.exp(sum(val)), best=mp.exp(v), at=pts[k], lam=lam)
    # the grid: is anything above the best 2-torsion value, and where
    G = [(D(mp.mpf(i) / grid, mp.mpf(j) / grid, tau), i, j) for i in range(grid) for j in range(grid) if (i, j) != (0, 0)]
    m, i, j = max(G)
    res["grid_above"] = m > v + mp.mpf(10) ** -20
    a, b = mp.mpf(i) / grid, mp.mpf(j) / grid
    if lam > 0:
        if not m > v:                                                    # step off the saddle along the unstable direction
            e = top(H)
            d = (H[1], e - H[0]) if abs(H[1]) > 1e-20 else ((1, 0) if H[0] > H[2] else (0, 1))
            n = mp.sqrt(d[0] ** 2 + d[1] ** 2)
            a, b = max(((pts[k][0] + s * d[0] / n, pts[k][1] + s * d[1] / n) for s in
                        [mp.mpf(t) / 400 for t in range(1, 100)]), key=lambda p: D(*p, tau))
    else:
        a, b = pts[k]
    for _ in range(60):
        v2, g, H = jet(a, b, tau)
        det = H[0] * H[2] - H[1] ** 2
        da, db = -(H[2] * g[0] - H[1] * g[1]) / det, -(H[0] * g[1] - H[1] * g[0]) / det
        if max(abs(da), abs(db)) < mp.mpf(10) ** -26:
            break
        a, b = a + da, b + db
    res.update(peak=(a % 1, b % 1), peak_value=mp.exp(v2), grad=mp.exp(v2) * mp.sqrt(g[0] ** 2 + g[1] ** 2),
               peak_lam=mp.exp(v2) * top(H), grid_below=mp.exp(m) <= mp.exp(v2) * (1 + mp.mpf(10) ** -20))
    return res
