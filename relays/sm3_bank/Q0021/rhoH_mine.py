"""rho_H from my own frame-C Higgs triplet c(tau) (coefficients of S on q_i, q_j, q_k), and its equivalence with rho_T."""
import mpmath as mp


def triplet(t):
    q = mp.exp(1j * mp.pi * t)
    # theta_2 by its series with the analytic e^(i pi t/4): mpmath's jtheta(2, 0, q) takes the principal fourth root
    # of q, which jumps when Re t crosses an odd integer (as at t + 1)
    s2, n = mp.mpf(0), 0
    while True:
        term = q ** (n * (n + 1))
        s2 += term
        if abs(term) < mp.mpf(10) ** (-mp.mp.dps - 5) and n > 2:
            break
        n += 1
    t2 = 2 * mp.exp(1j * mp.pi * t / 4) * s2
    t3, t4 = mp.jtheta(3, 0, q), mp.jtheta(4, 0, q)
    eta = mp.exp(1j * mp.pi * t / 12) * mp.qp(q ** 2)
    e3 = 24 * eta ** 3
    return mp.matrix([-(t2 ** 2 * (t3 ** 4 + t4 ** 4)) / e3, t4 ** 2 * (t2 ** 4 + t3 ** 4) / e3,
                      1j * t3 ** 2 * (t2 ** 4 - t4 ** 4) / e3])


def rho_H():
    mp.mp.dps = 40
    taus = [mp.mpc("0.11", "1.31"), mp.mpc("-0.23", "1.07"), mp.mpc("0.37", "1.52"), mp.mpc("0.02", "1.9")]
    C = mp.matrix(3, 3)
    CT = mp.matrix(3, 3)
    CS = mp.matrix(3, 3)
    for k in range(3):
        c, cT = triplet(taus[k]), triplet(taus[k] + 1)
        cS = triplet(-1 / taus[k]) / (taus[k] ** mp.mpf(1.5) * mp.exp(-3j * mp.pi / 4))
        for i in range(3):
            C[i, k], CT[i, k], CS[i, k] = c[i], cT[i], cS[i]
    RT = CT * mp.inverse(C)
    RS = CS * mp.inverse(C)
    t4 = taus[3]
    resT = mp.norm(triplet(t4 + 1) - RT * triplet(t4))
    resS = mp.norm(triplet(-1 / t4) - t4 ** mp.mpf(1.5) * mp.exp(-3j * mp.pi / 4) * RS * triplet(t4))
    return RT, mp.exp(-3j * mp.pi / 4) * RS, max(resT, resS)


def rho_T_numeric(power=21):
    z = lambda k: mp.exp(2j * mp.pi * k / 24)
    rut = mp.matrix([[1j, 0, 0], [0, 0, 1], [0, 1, 0]])
    rus = mp.matrix([[0, 0, -1j], [0, -1j, 0], [-1j, 0, 0]])
    return rut * z(power), rus * z(-3 * power)


def intertwiner_dim(A, B):
    """dimension of {X : X A_g = B_g X for g in the generators}, by the singular values of the linear map"""
    rows = []
    for Ag, Bg in zip(A, B):
        for i in range(3):
            for j in range(3):
                row = [mp.mpc(0)] * 9
                for k in range(3):
                    row[i * 3 + k] += Ag[k, j]          # (X A)_ij = sum_k X_ik A_kj
                    row[k * 3 + j] -= Bg[i, k]          # (B X)_ij = sum_k B_ik X_kj
                rows.append(row)
    M = mp.matrix(rows)
    U, S, V = mp.svd_c(M)
    small = [s for s in S if abs(s) < mp.mpf(10) ** -20]
    X = None
    if small:
        k = min(range(len(S)), key=lambda i: abs(S[i]))
        X = mp.matrix(3, 3)
        for i in range(3):
            for j in range(3):
                X[i, j] = mp.conj(V[k, i * 3 + j])
    return len(small), X


def main(control):
    RT, RS, res = rho_H()
    At, As = rho_T_numeric(20 if control else 21)
    dim, X = intertwiner_dim([At, As], [RT, RS])
    inv = X is not None and abs(mp.det(X)) > mp.mpf(10) ** -10
    print("DECISIVE: rho_H from my Higgs triplet: its transformation laws hold at a fourth tau to 1e-30: %s"
          % (res < mp.mpf(10) ** -30))
    print("DECISIVE: intertwiners rho_T -> rho_H: dimension %d, invertible %s" % (dim, inv))
    holds = res < mp.mpf(10) ** -30 and dim >= 1 and inv
    print("DECISIVE: rho_H is equivalent to rho_T: %s" % holds)
    return holds
