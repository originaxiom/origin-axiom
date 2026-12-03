"""sm3 (fam1-v1-unset-06): banking recomputation for Q0170 (the spin 1 + 3 bijection and the mixed-sign Markoff orbit,
Chowla-Selberg's 432 and the systole-nome brackets, E_2_hat(omega) = 0 and P-631's y^1 coefficient, the level-3 theta
Wronskian).

Standard library integers for the box, the descent and the q-series; sympy for the tie identity; mpmath at 100 digits at
tau = omega; the theta characteristic maps checked on the theta functions at z = 1/7 + 2i/11 and 1/5 - i/13 with
tau = 3/10 + 11i/10 (my own points).
Plain run: DECISIVE lines, exit 0. --control drops E_2_hat's -3 / (pi y) and flips the sign in the Jacobi spin sum
(theta_00^4 - theta_01^4 + theta_10^4); both fail, exit 1.
"""
import sys, math
import sympy as sp
import mpmath as mp

mp.mp.dps = 100


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def minv(A):
    return [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]


def part1():
    L, R = [[1, 1], [0, 1]], [[1, 0], [1, 1]]
    A0, B0 = mm(L, R), minv(mm(R, L))
    tr = lambda A: A[0][0] + A[1][1]
    lifts = []
    for e1 in (1, -1):
        for e2 in (1, -1):
            A = [[e1 * x for x in r] for r in A0]
            B = [[e2 * x for x in r] for r in B0]
            K = mm(mm(A, B), mm(minv(A), minv(B)))
            lifts.append((K, (tr(A), tr(B), tr(mm(A, B)))))
    Kb = mm(mm(A0, B0), mm(minv(A0), minv(B0)))
    Phi = {(1, 1, 1): (1, 1), (1, -1, -1): (1, 0), (-1, 1, -1): (0, 1), (-1, -1, 1): (0, 0)}
    vL = lambda s: (s[0], s[2], s[0] * s[2])
    vR = lambda s: (s[2], s[1], s[1] * s[2])
    tL = lambda c: (c[0], (c[1] + c[0] + 1) % 2)
    tR = lambda c: ((c[0] + c[1] + 1) % 2, c[1])
    equi = all(Phi[vL(s)] == tL(Phi[s]) and Phi[vR(s)] == tR(Phi[s]) for s in Phi)
    mixed = [s for s in Phi if s != (1, 1, 1)]
    perms = {tuple(range(3))}
    gens = [tuple(mixed.index(f(s)) for s in mixed) for f in (vL, vR)]
    front = list(perms)
    while front:
        new = []
        for p in front:
            for g in gens:
                q = tuple(g[p[i]] for i in range(3))
                if q not in perms:
                    perms.add(q)
                    new.append(q)
        front = new
    return Kb, lifts, equi, len(perms)


def theta(a, b, z, tau):
    return mp.fsum(mp.exp(mp.pi * 1j * (n + mp.mpf(a) / 2) ** 2 * tau + 2 * mp.pi * 1j * (n + mp.mpf(a) / 2) * (z + mp.mpf(b) / 2))
                   for n in range(-40, 41))


def char_maps():
    tau = mp.mpc(mp.mpf(3) / 10, mp.mpf(11) / 10)
    zs = [mp.mpc(mp.mpf(1) / 7, mp.mpf(2) / 11), mp.mpc(mp.mpf(1) / 5, -mp.mpf(1) / 13)]
    tL = lambda c: (c[0], (c[1] + c[0] + 1) % 2)
    tR = lambda c: ((c[0] + c[1] + 1) % 2, c[1])
    ok = True
    for c in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        # L: theta_c(z | tau + 1) = const * theta_{tL(c)}(z | tau)
        r = [theta(*c, z, tau + 1) / theta(*tL(c), z, tau) for z in zs]
        ok &= abs(r[0] - r[1]) < mp.mpf(10) ** -80
        # R: theta_c(z / (tau + 1) | tau / (tau + 1)) = const * exp(pi i z^2 / (tau + 1)) theta_{tR(c)}(z | tau)
        r = [theta(*c, z / (tau + 1), tau / (tau + 1)) / (mp.exp(mp.pi * 1j * z * z / (tau + 1)) * theta(*tR(c), z, tau))
             for z in zs]
        ok &= abs(r[0] - r[1]) < mp.mpf(10) ** -80
    return ok


def markoff(Bx=3000):
    sols = set()
    for x in range(-Bx, Bx + 1):
        for y in range(-Bx, Bx + 1):
            if x == 0 and y == 0:
                continue
            Dd = (x * y) ** 2 - 4 * (x * x + y * y)
            if Dd < 0:
                continue
            r = math.isqrt(Dd)
            if r * r != Dd or (x * y + r) % 2:
                continue
            for z in ((x * y + r) // 2, (x * y - r) // 2):
                if abs(z) <= Bx:
                    sols.add((x, y, z))
    base = {(3, 3, 3), (3, -3, -3), (-3, 3, -3), (-3, -3, 3)}
    reach = True
    for s in sols:
        v = list(s)
        while tuple(v) not in base:
            i = max(range(3), key=lambda k: abs(v[k]))
            o = [v[k] for k in range(3) if k != i]
            nv = o[0] * o[1] - v[i]
            if abs(nv) >= abs(v[i]):
                reach = False
                break
            v[i] = nv
    pos = sum(1 for s in sols if min(s) > 0)
    return pos, len(sols) - pos, len(sols), all(t % 3 == 0 for s in sols for t in s), reach


def series(control):
    N = 61

    def mul(A, B, n):
        C = [0] * n
        for i, x in enumerate(A[:n]):
            if x:
                for j, y in enumerate(B[:n - i]):
                    C[i + j] += x * y
        return C

    def pw(A, k, n):
        out = [1] + [0] * (n - 1)
        for _ in range(k):
            out = mul(out, A, n)
        return out
    th3, th4, s2 = [0] * N, [0] * N, [0] * N
    for n in range(-10, 11):
        if n * n < N:
            th3[n * n] += 1
            th4[n * n] += (-1) ** abs(n)
        if -10 <= n < 10 and n * n + n < N:
            s2[n * n + n] += 1
    t2 = [0] + pw(s2, 4, N)[:N - 1]
    t3, t4 = pw(th3, 4, N), pw(th4, 4, N)
    spin = [t3[i] - t4[i] + (1 if control else -1) * t2[i] for i in range(N)]
    pr = [1] + [0] * (N - 1)
    for n in range(1, N):
        f = [1] + [0] * (N - 1)
        if 2 * n < N:
            f[2 * n] = -1
        pr = mul(pr, f, N)
    trip = mul(mul(t3, t4, N), t2, N) == [0] + [16 * c for c in pw(pr, 12, N)][:N - 1]
    M = 181

    def ent(m, r):
        c = [0] * M
        for k in range(-14, 15):
            if k % 3 == m and k * k < M:
                c[k * k] += k ** r
        return c
    J = [[ent(m, r) for r in range(3)] for m in range(3)]
    d = [0] * M
    for perm, sg in [((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)]:
        p = mul(mul(J[0][perm[0]], J[1][perm[1]], M), J[2][perm[2]], M)
        d = [x + sg * y for x, y in zip(d, p)]
    th00u = [0] * M
    for n in range(-10, 11):
        if 3 * n * n < M:
            th00u[3 * n * n] += 1
    pu = [1] + [0] * (M - 1)
    for n in range(1, 31):
        f = [1] + [0] * (M - 1)
        if 6 * n < M:
            f[6 * n] = -1
        pu = mul(pu, f, M)
    wr = d == [0, 0] + [2 * c for c in mul(th00u, pw(pu, 8, M), M)][:M - 2]
    return sum(1 for x in spin if x != 0), trip, wr


def at_omega(control):
    w = mp.mpc(-mp.mpf(1) / 2, mp.sqrt(3) / 2)
    p = mp.expjpi(w)
    T3 = mp.fsum(p ** (n * n) for n in range(-40, 41))
    T4 = mp.fsum((-1) ** n * p ** (n * n) for n in range(-40, 41))
    T2 = mp.fsum(mp.expjpi(w * (n + mp.mpf(1) / 2) ** 2) for n in range(-40, 40))
    eta = mp.expjpi(w / 12) * mp.fprod(1 - p ** (2 * n) for n in range(1, 200))
    eq = max(abs(abs(T3) - abs(T4)), abs(abs(T3) - abs(T2))) < mp.mpf(10) ** -90
    c432 = ((abs(T3) ** 4 + abs(T4) ** 4 + abs(T2) ** 4) / abs(eta) ** 4) ** 3
    cs = abs(abs(eta) - mp.mpf(3) ** (mp.mpf(1) / 8) * mp.gamma(mp.mpf(1) / 3) ** (mp.mpf(3) / 2) / (2 * mp.pi))
    lam = (T2 / T3) ** 4
    l = 2 * mp.acosh(mp.mpf(3) / 2)
    el, qm = mp.exp(-l), abs(p ** 2)
    q = p ** 2
    E2 = 1 - 24 * mp.fsum(n * q ** n / (1 - q ** n) for n in range(1, 300))
    E2h = E2 - (0 if control else 3 / (mp.pi * mp.im(w)))
    y1 = 4 * mp.zeta(4) * mp.zeta(3) / mp.pi ** 3
    u = mp.expjpi(w / 3)
    Jn = mp.matrix(3, 3)
    for m in range(3):
        for r in range(3):
            Jn[m, r] = mp.fsum(mp.mpf(k) ** r * u ** (k * k) for k in range(-60, 61) if k % 3 == m)
    dJ = mp.det(Jn)
    sv = mp.svd_c(Jn, compute_uv=False)
    sv = sorted([sv[i] for i in range(3)], reverse=True)
    br = lambda x: (int(mp.floor(x * 10 ** 6)), int(mp.floor(x * 10 ** 6)) + 1)
    return {"moduli equal": eq, "432": abs(c432 - 432) < mp.mpf(10) ** -90, "Chowla-Selberg": cs < mp.mpf(10) ** -90,
            "mu_L^2 - mu_L + 1 = 0": abs(lam ** 2 - lam + 1) < mp.mpf(10) ** -90,
            "exp(-l_sys) = (7 - 3 sqrt 5)/2": abs(el - (7 - 3 * mp.sqrt(5)) / 2) < mp.mpf(10) ** -90,
            "exp(-l_sys) bracket": br(el), "|q_mod| = exp(-pi sqrt 3)": abs(qm - mp.exp(-mp.pi * mp.sqrt(3))) < mp.mpf(10) ** -90,
            "|q_mod| bracket": br(qm), "ratio": (int(mp.floor(el / qm)), int(mp.floor(el / qm)) + 1),
            "E_2 = 2 sqrt 3 / pi": abs(E2 - 2 * mp.sqrt(3) / mp.pi) < mp.mpf(10) ** -90, "E_2_hat = 0": abs(E2h) < mp.mpf(10) ** -90,
            "y^1 = 2 pi zeta(3) / 45 != 0": abs(y1 - 2 * mp.pi * mp.zeta(3) / 45) < mp.mpf(10) ** -90 and y1 > 0,
            "det J = 2 theta_00 eta^8": abs(dJ - 2 * T3 * eta ** 8) < mp.mpf(10) ** -90,
            "(|det J| / |eta|^9)^3 = 16": abs((abs(dJ) / abs(eta) ** 9) ** 3 - 16) < mp.mpf(10) ** -90,
            "sigma_2/sigma_1 bracket": br(sv[1] / sv[0]), "sigma_3/sigma_1 bracket": br(sv[2] / sv[0])}


def main(control):
    Kb, lifts, equi, s3 = part1()
    a, b = sp.symbols("a b")
    tie = sp.expand((3 * a - 2) * (9 * b ** 2 - 3 * a - 2) - (27 * a * b ** 2 - 9 * a ** 2 - 18 * b ** 2 + 4)) == 0
    vieta = sp.expand((b ** 2 - 3 * a * b * b + a ** 2 + b ** 2) - (a ** 2 + (2 - 3 * a) * b ** 2)) == 0
    print("DECISIVE: K_bdry %s; lifts (K, traces) %s; Phi equivariant under L and R: %s, theta maps confirmed on theta: %s; "
          "group on the mixed triples of order %d; Markoff box <= 3000 (positive, mixed, total, all divisible by 3, all descend to "
          "the four base triples) %s; tie identity %s; P(b) = f(b) of the Vieta quadratic %s"
          % (Kb, lifts, equi, char_maps(), s3, markoff(), tie, vieta))
    nz, trip, wr = series(control)
    print("DECISIVE: theta_00^4 - theta_01^4 - theta_10^4 nonzero p-coefficients through p^60: %d; theta_00^4 theta_01^4 "
          "theta_10^4 = 16 p prod (1 - p^2n)^12 through p^60: %s; det J_Theta = 2 u^2 theta_00(u^3) prod (1 - u^6n)^8 through "
          "u^180: %s" % (nz, trip, wr))
    R = at_omega(control)
    print("DECISIVE: at omega %s" % R)
    return nz == 0 and R["E_2_hat = 0"]


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
