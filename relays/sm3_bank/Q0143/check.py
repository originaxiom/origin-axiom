"""sm3 (fam1-v1-unset-06): banking recomputation for Q0143 (G_T, rho_H ~ rho_T by an explicit unitary, the 64-dictionary
anomaly sweep, I-31, and uniform-scalar realizability).

rho_T exactly as monomial matrices over mu_24; the Halphen-Serre triplet from branch-free theta series in mpmath at 60
digits (eta^3 = theta_2 theta_3 theta_4 / 2), R_T and R_S solved on 3 of 5 rational points of my own and checked on all
5; the intertwiner as the null vector of U rho_T(g) - rho_H(g) U (g = t, s) by SVD, scaled to unitary.
Reading the card leaves unstated: realizability is an element (omega^a, (-1)^b, exp(i alpha Y)) of the centres of SU(3),
SU(2) and U(1)_Y acting on each field f as zeta^{s_f}; reported is the largest order of zeta up to 24.
Plain run: DECISIVE lines, exit 0. --control takes chi_eta^20 in place of chi_eta^21; the group and the intertwiner then
fail, exit 1.
"""
import sys, itertools
import mpmath as mp

mp.mp.dps = 60
I3 = ((0, 1, 2), (0, 0, 0))


def mono_mul(A, B):
    pa, ea = A
    pb, eb = B
    return (tuple(pb[pa[i]] for i in range(3)), tuple((ea[i] + eb[pa[i]]) % 24 for i in range(3)))


def mono_det(A):
    p, e = A
    inv = sum(1 for i in range(3) for j in range(i + 1, 3) if p[i] > p[j])
    return (sum(e) + 12 * (inv % 2)) % 24


def mono_pow(A, k):
    out = I3
    for _ in range(k):
        out = mono_mul(out, A)
    return out


def mat(A):
    M = mp.matrix(3, 3)
    for i in range(3):
        M[i, A[0][i]] = mp.expjpi(mp.mpf(A[1][i]) / 12)
    return M


def theta(tau):
    q = lambda e: mp.expjpi(tau * e)
    t2 = mp.fsum(q((n + mp.mpf(1) / 2) ** 2) for n in range(-60, 60))
    t3 = mp.fsum(q(n * n) for n in range(-60, 61))
    t4 = mp.fsum((-1) ** n * q(n * n) for n in range(-60, 61))
    return t2, t3, t4


def c(tau):
    t2, t3, t4 = theta(tau)
    eta3 = t2 * t3 * t4 / 2
    v = [-(t2 ** 2) * (t3 ** 4 + t4 ** 4), (t4 ** 2) * (t2 ** 4 + t3 ** 4), mp.mpc(0, 1) * (t3 ** 2) * (t2 ** 4 - t4 ** 4)]
    return mp.matrix([x / (24 * eta3) for x in v])


PTS = [mp.mpc(mp.mpf(1) / 3, 1), mp.mpc(mp.mpf(1) / 5, mp.mpf(6) / 5), mp.mpc(-mp.mpf(1) / 4, mp.mpf(9) / 10),
       mp.mpc(mp.mpf(2) / 7, mp.mpf(3) / 2), mp.mpc(0, mp.mpf(5) / 4)]


def solve_R(f):
    C0, C1 = mp.matrix(3, 3), mp.matrix(3, 3)
    for k in range(3):
        a, b = c(PTS[k]), f(PTS[k])
        for r in range(3):
            C0[r, k], C1[r, k] = a[r], b[r]
    R = C1 * mp.inverse(C0)
    return R, max(mp.norm(f(p) - R * c(p)) for p in PTS)


def intertwiner(pairs):
    rows = []
    for A, H in pairs:
        for i in range(3):
            for j in range(3):
                r = [mp.mpc(0)] * 9
                for k in range(3):
                    r[3 * i + k] += A[k, j]
                    r[3 * k + j] -= H[i, k]
                rows.append(r)
    _, S, V = mp.svd_c(mp.matrix(rows))
    null = sum(1 for k in range(9) if S[k] < mp.mpf(10) ** -40)
    v = [mp.conj(V[8, k]) for k in range(9)]
    U = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3):
            U[i, j] = v[3 * i + j]
    sc = mp.sqrt(mp.re((U * U.H)[0, 0]))
    U = U / sc
    unit = mp.mnorm(U * U.H - mp.eye(3), 1)
    res = max(mp.mnorm(U * A * U.H - H, 1) for A, H in pairs)
    return null, unit, res


W = {"SU3": (2, 1, 1, 0, 0, 0), "SU2": (3, 0, 0, 1, 0, 0), "grav": (6, 3, 3, 2, 1, 1)}
C3, C2, Y6 = (1, -1, -1, 0, 0, 0), (1, 0, 0, 1, 0, 0), (1, -4, 2, -3, 6, 0)


def max_order(s, k, top=24):
    best = 1
    for n in range(2, top + 1):
        L = 6 * n
        if any(all((C3[f] * a * 2 * n + C2[f] * b * 3 * n + Y6[f] * x - s[f] * 6) % L == 0 for f in range(k))
               for a in range(3) for b in range(2) for x in range(L)):
            best = n
    return best


def main(control):
    k = 20 if control else 21
    ut, us = ((0, 2, 1), (6, 0, 0)), ((2, 1, 0), (18, 18, 18))
    scal = lambda A, e: (A[0], tuple((x + e) % 24 for x in A[1]))
    Tt, Ts = scal(ut, k % 24), scal(us, (-3 * k) % 24)
    G, front = {I3}, [I3]
    while front:
        new = []
        for X in front:
            for g in (Tt, Ts):
                Y = mono_mul(X, g)
                if Y not in G:
                    G.add(Y)
                    new.append(Y)
        front = new
    Z = sorted(g[1][0] for g in G if g[0] == (0, 1, 2) and len(set(g[1])) == 1)
    det_ok = mono_det(Tt) == 9 % 24 and mono_det(Ts) == (-3 * 9) % 24
    s2 = mono_pow(Ts, 2)
    rel = mono_pow(mono_mul(Ts, Tt), 3) == s2 and mono_pow(Ts, 8) == I3 and mono_mul(s2, Tt) == mono_mul(Tt, s2)
    print("DECISIVE: |G_T| = %d, scalar subgroup Z = %s (as zeta_24 exponents; mu_4 is [0, 6, 12, 18]), det rho_T = chi_eta^9 on "
          "t and s: %s, (st)^3 = s^2, s^8 = 1, s^2 central: %s" % (len(G), Z, det_ok, rel))

    RT, rT = solve_R(lambda p: c(p + 1))
    RS, rS = solve_R(lambda p: c(-1 / p) / (mp.exp(mp.mpf(3) / 2 * mp.log(p)) * mp.expjpi(-mp.mpf(3) / 4)))
    null, unit, res = intertwiner([(mat(Tt), RT), (mat(Ts), mp.expjpi(-mp.mpf(3) / 4) * RS)])
    print("DECISIVE: R_T and R_S fit all five points below 1e-50: %s; intertwiner space dimension %d, U unitary below 1e-40: %s, "
          "||U rho_T(g) U^H - rho_H(g)|| < 1e-30 on t and s: %s" % (max(rT, rS) < mp.mpf(10) ** -50, null,
                                                                  unit < mp.mpf(10) ** -40, res < mp.mpf(10) ** -30))

    D = list(itertools.product((1, -1), repeat=6))
    n = lambda G_, s, kk=6: 9 * sum(W[G_][i] * s[i] for i in range(kk)) % 24
    su3 = [s for s in D if n("SU3", s) == 0]
    fc = lambda s: all(3 * sum(W[G_][i] * s[i] for i in range(6)) % 4 == 0 for G_ in W)
    u = (1,) * 6
    mdet = -9 * (2 * u[0] + u[1] + u[2]) % 24
    print("DECISIVE: SU(3)^2-free %d/64, SU(2)^2-free %d/64 (values %s), gravity-free given SU(3)^2-free %d/%d (%d without nu^c), "
          "F_c Z-anomaly-free %d/64, F_S cubic zero %d/64; I-31: n_SU3 %d, m_det %d, K_W mod 4 %s, F_c free %s, A %d; largest "
          "uniform-scalar order over the 64 dictionaries with nu^c %d, without %d"
          % (len(su3), sum(n("SU2", s) == 0 for s in D), sorted({n("SU2", s) for s in D}),
             sum(n("grav", s) == 0 for s in su3), len(su3), sum(n("grav", s, 5) == 0 for s in su3), sum(fc(s) for s in D),
             sum(sum(W["grav"][i] * s[i] for i in range(6)) == 0 for s in D), n("SU3", u), mdet,
             [kk for kk in range(4) if 6 * kk % 24 == mdet], fc(u), sum(W["grav"][i] * u[i] for i in range(6)),
             max(max_order(s, 6) for s in D), max(max_order(s, 5) for s in D)))
    return len(G) == 96 and Z == [0, 6, 12, 18] and null == 1 and res < mp.mpf(10) ** -30


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
