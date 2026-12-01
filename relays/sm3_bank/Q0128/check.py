"""sm3 (fam1-v1-unset-06): banking recomputation for Q0128, from the card's definitions (standard library, numpy,
mpmath at 50 digits; integer power series exactly).

E1 the spin lifts, Phi's equivariance, the box of integer solutions and their Vieta orbits; E2 the thetas and eta at
omega, the product series, the systole and nome brackets; E3 c_0(2; y) recomputed from the lattice sum (its x-average)
against the closed form, E_2(omega) from its q-series, the spin series; E4 the Jacobi jet determinant as an integer
series and its values at omega. Residuals are printed as bounds only. Plain run: DECISIVE lines, exit 0. --control
plants theta_01 without its sign (-1)^n (the product and spin series then fail; |theta_01| at omega is unchanged) and
doubles J_Theta(omega)'s corner entry (the 16 law and the brackets then fail), and the run exits 1.
"""
import sys
import numpy as np
import mpmath as mp

mp.mp.dps = 50


def bound(x):
    for n in (40, 30, 20, 12):
        if x < mp.mpf(10) ** -n:
            return "below 1e-%d" % n
    return "above 1e-12"


# ---------- integer power series (lists of ints, truncated)
def smul(a, b, N):
    out = [0] * (N + 1)
    for i, x in enumerate(a[:N + 1]):
        if x:
            for j, y in enumerate(b[:N + 1 - i]):
                if y:
                    out[i + j] += x * y
    return out


def spow(a, e, N):
    r = [1] + [0] * N
    for _ in range(e):
        r = smul(r, a, N)
    return r


def mm2(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def inv2(A):
    return [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]


def tr2(A):
    return A[0][0] + A[1][1]


def scal(e, A):
    return [[e * x for x in row] for row in A]


def e1():
    L = [[1, 1], [0, 1]]
    R = [[1, 0], [1, 1]]
    A0 = mm2(L, R)
    B0 = inv2(mm2(R, L))
    K = mm2(mm2(A0, B0), mm2(inv2(A0), inv2(B0)))
    lifts = {}
    ok_tr = True
    for e1_ in (1, -1):
        for e2_ in (1, -1):
            A, B = scal(e1_, A0), scal(e2_, B0)
            Kab = mm2(mm2(A, B), mm2(inv2(A), inv2(B)))
            ok_tr &= Kab == K and tr2(Kab) == -2
            lifts[(e1_, e2_, e1_ * e2_)] = (tr2(A), tr2(B), tr2(mm2(A, B)))
    Phi = {(1, 1, 1): (1, 1), (1, -1, -1): (1, 0), (-1, 1, -1): (0, 1), (-1, -1, 1): (0, 0)}
    thL = lambda ab: (ab[0], (ab[1] + ab[0] + 1) % 2)
    thR = lambda ab: ((ab[0] + ab[1] + 1) % 2, ab[1])
    # Nielsen n_L(A, B) = (A, B A), n_R(A, B) = (B A, B) on the signs (eps_1, eps_2, eps_1 eps_2)
    nL = lambda s: (s[0], s[0] * s[1], s[1])
    nR = lambda s: (s[0] * s[1], s[1], s[0])
    eqv = all(Phi[nL(s)] == thL(Phi[s]) and Phi[nR(s)] == thR(Phi[s]) for s in Phi)
    mixed = [s for s in Phi if s != (1, 1, 1)]
    perms = set()
    todo = [tuple(range(3))]
    perms.add(tuple(range(3)))
    gens = [tuple(mixed.index(f(s)) for s in mixed) for f in (nL, nR)]
    while todo:
        p = todo.pop()
        for g in gens:
            q = tuple(g[i] for i in p)
            if q not in perms:
                perms.add(q)
                todo.append(q)
    fixed = all(nL((1, 1, 1)) == (1, 1, 1) for _ in [0]) and nR((1, 1, 1)) == (1, 1, 1)
    # the box: x^2 + y^2 + z^2 = xyz, |entries| <= 3000, by solving the quadratic in z
    B = 3000
    sols = set()
    ys = np.arange(-B, B + 1, dtype=np.int64)
    for x in range(-B, B + 1):
        if x == 0:
            continue
        D = (x * ys) ** 2 - 4 * (x * x + ys * ys)
        m = D >= 0
        r = np.sqrt(D[m].astype(float)).round().astype(np.int64)
        for rr in (r - 1, r, r + 1):
            good = rr * rr == D[m]
            for sgn in (1, -1):
                num = x * ys[m][good] + sgn * rr[good]
                ev = num % 2 == 0
                z = num[ev] // 2
                yy = ys[m][good][ev]
                keep = np.abs(z) <= B
                for y, zz in zip(yy[keep].tolist(), z[keep].tolist()):
                    if zz != 0 and x * x + y * y + zz * zz == x * y * zz:
                        sols.add((x, y, zz))
    pos = [s for s in sols if all(v > 0 for v in s)]
    mix = [s for s in sols if not all(v > 0 for v in s)]
    div3 = all(v % 3 == 0 for s in sols for v in s)
    sigma4 = all((1 if s[0] > 0 else -1) * (1 if s[1] > 0 else -1) * (1 if s[2] > 0 else -1) == 1 for s in sols)
    # orbits inside the box under v_L, v_R and their inverses
    vL = lambda t: (t[0], t[2], t[0] * t[2] - t[1])
    vLi = lambda t: (t[0], t[0] * t[1] - t[2], t[1])
    vR = lambda t: (t[2], t[1], t[1] * t[2] - t[0])
    vRi = lambda t: (t[1] * t[0] - t[2], t[1], t[0])

    def orbit(start):
        seen, todo = {start}, [start]
        while todo:
            t = todo.pop()
            for f in (vL, vLi, vR, vRi):
                u = f(t)
                if max(abs(v) for v in u) <= B and u not in seen:
                    seen.add(u)
                    todo.append(u)
        return seen
    o_pos = orbit((3, 3, 3))
    o_mix = orbit((3, -3, -3))
    Cmap = lambda t: vRi(vL(t))
    cyc = {(3, -3, -3), Cmap((3, -3, -3)), Cmap(Cmap((3, -3, -3)))}
    # the tie-case identity and the sandwich, symbolically on integers (a, b) and in the box
    tie = all((3 * a - 2) * (9 * b * b - 3 * a - 2) - 4 == 9 * (3 * a * b * b - a * a - 2 * b * b) for a in range(1, 40) for b in range(1, 40))
    return dict(ok_tr=ok_tr, lifts=lifts, eqv=eqv, s3=len(perms), fixed=fixed, n=(len(pos), len(mix), len(sols)), div3=div3,
                sigma4=sigma4, orbits=(len(o_pos) == len(pos) and o_pos == set(pos), len(o_mix) == len(mix) and o_mix == set(mix)),
                cyc=sorted(cyc), tie=tie)


def thetas(tau, control=False):
    p = mp.exp(1j * mp.pi * tau)
    t00 = mp.jtheta(3, 0, p)
    t01 = mp.jtheta(3, 0, p) if control else mp.jtheta(4, 0, p)
    t10 = 2 * mp.exp(1j * mp.pi * tau / 4) * mp.nsum(lambda n: p ** (n * (n + 1)), [0, mp.inf])
    eta = mp.exp(1j * mp.pi * tau / 12) * mp.qp(p ** 2)
    return t00, t01, t10, eta


def e2(control):
    w = (-1 + 1j * mp.sqrt(3)) / 2
    t00, t01, t10, eta = thetas(w, control)
    eq = max(abs(abs(t00) - abs(t01)), abs(abs(t00) - abs(t10)))
    cube = ((abs(t00) ** 4 + abs(t01) ** 4 + abs(t10) ** 4) / abs(eta) ** 4) ** 3
    cs = 3 ** (mp.mpf(1) / 8) * mp.gamma(mp.mpf(1) / 3) ** (mp.mpf(3) / 2) / (2 * mp.pi)
    N = 60
    th00 = [0] * (N + 1)
    th01 = [0] * (N + 1)
    for n in range(-8, 9):
        if n * n <= N:
            th00[n * n] += 1
            th01[n * n] += 1 if control else (-1) ** abs(n)
    S = [0] * (N + 1)
    for n in range(0, 9):
        if n * (n + 1) <= N:
            S[n * (n + 1)] += 1
    prod = [1] + [0] * N
    for n in range(1, N // 2 + 1):
        f = [0] * (N + 1)
        f[0], f[2 * n] = 1, -1
        prod = smul(prod, f, N)
    lhs = smul(smul(spow(th00, 4, N), spow(th01, 4, N), N), spow(S, 4, N), N)      # theta_10^4 = 16 p S^4
    rhs = spow(prod, 12, N)
    prod_ok = lhs[:N] == rhs[:N]          # 16 p (...) through p^60
    spin = [a - b - (16 * c if i >= 1 else 0) for i, (a, b, c) in
            enumerate(zip(spow(th00, 4, N), spow(th01, 4, N), [0] + spow(S, 4, N)[:N]))]
    sys_ = (7 - 3 * mp.sqrt(5)) / 2
    nome = mp.exp(-mp.pi * mp.sqrt(3))
    br = (int(mp.floor(sys_ * 10 ** 6)), int(mp.floor(nome * 10 ** 6)), int(mp.floor(sys_ / nome)))
    lsys = 2 * mp.acosh(mp.mpf(3) / 2)
    return dict(eq=eq, cube=cube, cs=abs(abs(eta) - cs), prod_ok=prod_ok, spin=all(v == 0 for v in spin), br=br,
                lsys=abs(mp.exp(-lsys) - sys_))


def e3():
    y = mp.mpf("1.3")
    closed = 2 * mp.zeta(4) * (y / mp.pi) ** 2 + mp.pi * (mp.zeta(3) / mp.pi ** 2) / y

    # the x-average of sum' pi^-2 Gamma(2) y^2 / |m + n tau|^4: n = 0 exactly; each n != 0 row by its closed sum
    def row(n, x):
        a, b = n * x, abs(n) * y
        # sum_m 1/((m + a)^2 + b^2)^2 = -d/d(b^2) sum_m 1/((m + a)^2 + b^2)
        f = lambda bb: (mp.pi / mp.sqrt(bb)) * mp.sinh(2 * mp.pi * mp.sqrt(bb)) / (mp.cosh(2 * mp.pi * mp.sqrt(bb)) - mp.cos(2 * mp.pi * a))
        return -mp.diff(f, b * b)
    K = 64
    xs = [mp.mpf(k) / K for k in range(K)]
    tot = 2 * mp.zeta(4) * y ** 2
    for n in range(1, 40):
        tot += 2 * y ** 2 * mp.fsum(row(n, x) for x in xs) / K
    tail = 2 * y ** 2 * mp.pi / (2 * y ** 3) * (mp.zeta(3) - mp.fsum(mp.mpf(1) / n ** 3 for n in range(1, 40)))
    c0 = (tot + tail) / mp.pi ** 2
    ycoef = 2 * (2 * mp.zeta(4) / mp.pi ** 2) * (mp.pi * mp.zeta(3) / mp.pi ** 2)
    w = (-1 + 1j * mp.sqrt(3)) / 2
    q = mp.exp(2j * mp.pi * w)
    E2 = 1 - 24 * mp.nsum(lambda n: n * q ** n / (1 - q ** n), [1, mp.inf])
    E2h = E2 - 3 / (mp.pi * mp.im(w))
    return dict(c0=abs(c0 - closed) / closed, ycoef=abs(ycoef - 2 * mp.pi * mp.zeta(3) / 45), E2=abs(E2 - 2 * mp.sqrt(3) / mp.pi),
                E2h=abs(E2h))


def e4(control):
    N = 180
    J = [[[0] * (N + 1) for r in range(3)] for m in range(3)]
    for k in range(-14, 15):
        if k * k <= N:
            for r in range(3):
                J[k % 3][r][k * k] += k ** r
    def det3(M):
        t = lambda a, b, c: smul(smul(a, b, N), c, N)
        terms = [(1, t(M[0][0], M[1][1], M[2][2])), (1, t(M[0][1], M[1][2], M[2][0])), (1, t(M[0][2], M[1][0], M[2][1])),
                 (-1, t(M[0][2], M[1][1], M[2][0])), (-1, t(M[0][0], M[1][2], M[2][1])), (-1, t(M[0][1], M[1][0], M[2][2]))]
        out = [0] * (N + 1)
        for s, v in terms:
            out = [o + s * x for o, x in zip(out, v)]
        return out
    d = det3(J)
    th = [0] * (N + 1)
    for n in range(-8, 9):
        if 3 * n * n <= N:
            th[3 * n * n] += 1
    pr = [1] + [0] * N
    for n in range(1, N // 6 + 1):
        f = [0] * (N + 1)
        f[0], f[6 * n] = 1, -1
        pr = smul(pr, f, N)
    rhs = [0, 0] + [2 * v for v in smul(th, spow(pr, 8, N), N)][:N - 1]
    ser_ok = d == rhs
    w = (-1 + 1j * mp.sqrt(3)) / 2
    u = mp.exp(1j * mp.pi * w / 3)
    Jn = mp.matrix(3, 3)
    for m in range(3):
        for r in range(3):
            Jn[m, r] = mp.nsum(lambda k: (3 * k + m) ** r * u ** ((3 * k + m) ** 2) if True else 0, [-mp.inf, mp.inf])
    if control:
        Jn[0, 0] = Jn[0, 0] * 2
    eta = mp.exp(1j * mp.pi * w / 12) * mp.qp(mp.exp(2j * mp.pi * w))
    cube = (abs(mp.det(Jn)) / abs(eta) ** 9) ** 3
    sv = sorted(mp.svd_c(Jn, compute_uv=False), reverse=True)
    r2, r3 = sv[1] / sv[0], sv[2] / sv[0]
    # invariance under random unitaries U_L J U_R^H
    rng = np.random.default_rng(7)
    drift = mp.mpf(0)
    for _ in range(6):
        Ms = []
        for __ in range(2):
            Z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
            Qm, Rm = np.linalg.qr(Z)
            Qm = Qm @ np.diag(np.diag(Rm) / np.abs(np.diag(Rm)))
            Ms.append(mp.matrix([[mp.mpc(complex(Qm[i, j])) for j in range(3)] for i in range(3)]))
        X = Ms[0] * Jn * Ms[1].H
        s2 = sorted(mp.svd_c(X, compute_uv=False), reverse=True)
        drift = max(drift, max(abs(a - b) for a, b in zip(s2, sv)))
    return dict(ser_ok=ser_ok, cube=cube, br=(int(mp.floor(r2 * 10 ** 6)), int(mp.floor(r3 * 10 ** 6))), drift=drift)


def main(control):
    a = e1()
    print("DECISIVE: E1: K_bdry and tr[A, B] = -2 on all four lifts %s; trace triples %s; Phi equivariant under n_L -> theta_L "
          "and n_R -> theta_R %s; the moves permute the three mixed lifts as a group of order %d, fixing (1, 1, 1) %s; box "
          "|entries| <= 3000: %s solutions (positive, mixed, all), all divisible by 3 %s, signs in Sigma_4 %s, each class one "
          "orbit under v_L, v_R inside the box %s; C cycles %s; the tie-case identity %s"
          % (a["ok_tr"], sorted(a["lifts"].values()), a["eqv"], a["s3"], a["fixed"], list(a["n"]), a["div3"], a["sigma4"],
             list(a["orbits"]), a["cyc"], a["tie"]))
    b = e2(control)
    print("DECISIVE: E2: |theta_00| = |theta_01| = |theta_10| at omega %s; ((sum |theta|^4)/|eta|^4)^3 = 432 %s; |eta(omega)| = "
          "3^(1/8) Gamma(1/3)^(3/2)/(2 pi) %s; theta_00^4 theta_01^4 theta_10^4 = 16 p prod(1 - p^(2n))^12 through p^60 %s; "
          "exp(-l_sys) = (7 - 3 sqrt 5)/2 %s; brackets (exp(-l_sys), |q_mod|, ratio) %s"
          % (bound(b["eq"]), bound(abs(b["cube"] - 432)), bound(b["cs"]), b["prod_ok"], bound(b["lsys"]), list(b["br"])))
    c = e3()
    print("DECISIVE: E3: c_0(2; y) from the lattice sum's x-average equals the card's closed form (relative) %s; its square's "
          "y^1 coefficient = 2 pi zeta(3)/45 %s; E_2(omega) = 2 sqrt 3/pi %s, E_2_hat(omega) = 0 %s; theta_00^4 - theta_01^4 - "
          "theta_10^4 = 0 through p^60 %s" % (bound(c["c0"]), bound(c["ycoef"]), bound(c["E2"]), bound(c["E2h"]), b["spin"]))
    d = e4(control)
    print("DECISIVE: E4: det J_Theta = 2 u^2 theta_00(u^3) prod(1 - u^(6n))^8 through u^180 %s; (|det J_Theta(omega)| / "
          "|eta(omega)|^9)^3 = 16 %s; floor(10^6 sigma_2/sigma_1), floor(10^6 sigma_3/sigma_1) = %s; bi-unitary drift %s"
          % (d["ser_ok"], bound(abs(d["cube"] - 16)), list(d["br"]), bound(d["drift"])))
    ok = (a["ok_tr"] and a["eqv"] and a["s3"] == 6 and a["fixed"] and a["n"] == (70, 210, 280) and a["div3"] and a["sigma4"]
          and all(a["orbits"]) and a["cyc"] == sorted({(3, -3, -3), (-3, 3, -3), (-3, -3, 3)}) and a["tie"]
          and b["eq"] < 1e-40 and abs(b["cube"] - 432) < 1e-40 and b["cs"] < 1e-40 and b["prod_ok"] and b["lsys"] < 1e-40
          and b["br"] == (145898, 4333, 33) and c["c0"] < 1e-20 and c["ycoef"] < 1e-40 and c["E2"] < 1e-40 and c["E2h"] < 1e-40
          and b["spin"] and d["ser_ok"] and abs(d["cube"] - 16) < 1e-40 and d["br"] == (481251, 412668) and d["drift"] < 1e-12)
    print("DECISIVE: the card's statements hold on my recomputation: %s" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
