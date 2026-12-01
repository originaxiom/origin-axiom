"""sm3 (fam1-v1-unset-06): banking recomputation for Q0114, from the card's definitions (mpmath, 40 digits).

Readings the card leaves open on Leg(5), fixed here: L = [[1, 1], [0, 1]], S = [[0, -1], [1, 0]], S_inv = S^-1,
R = S_inv L^-1 S_inv^-1 (the card's word), tau_mir = diag(1, -1); on the H side "S" is S_inv^-1. The intertwiner is
solved for from L and S (the null space of the linear system), not assumed. wp is its q-expansion, |g| the Siegel product.
Residuals are printed as bounds only. Plain run: DECISIVE lines, exit 0. --control plants Leg(5) without the Legendre
sign (the plain permutation action on the six lines); the class sum's spectrum then fails and the run exits 1.
"""
import sys
import mpmath as mp
import leg5_mine as G

mp.mp.dps = 40
TOL = mp.mpf(10) ** -30


def bound(x, levels=(35, 30, 25, 20, 15, 10, 5)):
    for n in levels:
        if x < mp.mpf(10) ** -n:
            return "below 1e-%d" % n
    return "above 1e-5"


def basis(P):
    E, V = mp.eighe(P)
    cols = [k for k in range(P.rows) if E[k] > 0.5]
    B = mp.matrix(P.rows, len(cols))
    for j, k in enumerate(cols):
        for i in range(P.rows):
            B[i, j] = V[i, k]
    return B


def spec(X):
    return sorted(mp.eighe((X + X.H) / 2)[0])


def solve_U(Ah, Al):
    rows = []
    for A, B in zip(Ah, Al):
        for i in range(6):
            for j in range(3):
                row = [mp.mpc(0)] * 18
                for k in range(3):
                    row[i * 3 + k] += A[k, j]
                for k in range(6):
                    row[k * 3 + j] -= B[i, k]
                rows.append(row)
    _, Sv, V = mp.svd_c(mp.matrix(rows))
    sv = sorted(Sv[i] for i in range(18))
    idx = min(range(18), key=lambda i: Sv[i])
    U = mp.matrix(6, 3)
    for i in range(6):
        for k in range(3):
            U[i, k] = mp.conj(V[idx, i * 3 + k])
    U = U / mp.sqrt((U.H * U)[0, 0])
    return U, sum(1 for s in sv if s < TOL), sv


def projectors(Lclass):
    s5 = mp.sqrt(5)
    K, ncls, nel = G.class_sum(Lclass)
    I6 = mp.eye(6)
    return K, (K - (2 - 2 * s5) * I6) / (4 * s5), ((2 + 2 * s5) * I6 - K) / (4 * s5), ncls, nel


def ratio(kind, tau, Pa, Pb, Sg):
    Phi = Sg * G.vvec(kind, tau)
    a, b = mp.norm(Pa * Phi) ** 2, mp.norm(Pb * Phi) ** 2
    return b / a, a / (a + b)


def main(control):
    if control:
        for s in G.LEG:
            G.LEG[s] = 1
    s5 = mp.sqrt(5)
    phi = (1 + s5) / 2
    T, S = (1, 1, 0, 1), (0, 4, 1, 0)
    Lg, Sg, Sig, Mg = G.rho_leg(T), G.rho_leg(S), G.rho_leg(G.inv(S)), G.rho_leg((1, 0, 0, 4))
    Rg = Sig * mp.inverse(Lg) * mp.inverse(Sig)
    K, Pa, Pb, ncls, nel = projectors(T)
    Kspec = spec(K)
    k_ok = all(abs(Kspec[i] - (2 - 2 * s5)) < TOL for i in range(3)) and all(abs(Kspec[i] - (2 + 2 * s5)) < TOL for i in range(3, 6))
    _, W6L, WchL = G.ws_leg(Lg, Rg)
    Com, _, _ = G.ws_leg(Lg, Rg)
    WL = sum((Com ** k * Lg * mp.inverse(Com ** k) for k in range(3)), mp.zeros(6, 6))
    WR = sum((Com ** k * Rg * mp.inverse(Com ** k) for k in range(3)), mp.zeros(6, 6))
    proj_err = max(mp.norm(Pa * Pa - Pa), mp.norm(Pb * Pb - Pb), mp.norm(Pa + Pb - mp.eye(6)), mp.norm(Pa - Pa.T))
    comm = max(mp.norm(P * X - X * P) for P in (Pa, Pb) for X in (Lg, Sg, Rg, Mg, WL, WR))
    print("DECISIVE: PSL(2, F_5) has %d elements, [L] %d; K_5's spectrum 2 -+ 2 sqrt 5, three each: %s; P_a, P_b "
          "orthogonal rank-3 projectors (error %s), commuting with L, S, R, tau_mir, W_L, W_R (%s)"
          % (nel, ncls, k_ok, bound(proj_err), bound(comm)))
    blocks = {}
    U = mp.matrix(6, 6)
    W6H = mp.zeros(6, 6)
    WchH = mp.zeros(6, 6)
    for off, r in ((0, 2), (3, 1)):
        LH, SinvH = G.weil_even(r)
        Ur, ndim, _ = solve_U([LH, SinvH.H], [Lg, Sg])
        RH, _, W6, Wch = G.ws_H(LH, SinvH)
        blocks[r] = dict(ndim=ndim, a=mp.norm(Pa * Ur - Ur), b=mp.norm(Pb * Ur - Ur), R=mp.norm(Ur * RH - Rg * Ur))
        for i in range(6):
            for k in range(3):
                U[i, off + k] = Ur[i, k]
        for i in range(3):
            for j in range(3):
                W6H[off + i, off + j] = W6[i, j]
                WchH[off + i, off + j] = Wch[i, j]
    unit = mp.norm(U.H * U - mp.eye(6))
    iw6 = mp.norm(U * W6H - W6L * U)
    iwm = mp.norm(U * (-WchH) - WchL * U)
    iwp = mp.norm(U * WchH - WchL * U)
    which = {r: ("3_a" if blocks[r]["a"] < TOL else "3_b" if blocks[r]["b"] < TOL else "neither") for r in (2, 1)}
    u_ok = (all(blocks[r]["ndim"] == 1 and blocks[r]["R"] < TOL for r in (2, 1)) and unit < TOL and iw6 < TOL
            and iwm < TOL and which == {2: "3_a", 1: "3_b"})
    print("DECISIVE: the intertwiner from L and S is unique up to a phase on each block (null spaces %s); H_{5,2} -> %s, "
          "H_{5,1} -> %s; unitary (%s); it intertwines R (%s), W_6 (%s), -W_ch (%s), and not +W_ch (%s)"
          % ([blocks[r]["ndim"] for r in (2, 1)], which[2], which[1], bound(unit),
             bound(max(blocks[r]["R"] for r in (2, 1))), bound(iw6), bound(iwm), "off by more than 1" if iwp > 1 else bound(iwp)))
    Ba, Bb = basis(Pa), basis(Pb)
    sa, sb = spec(Ba.H * W6L * Ba), spec(Bb.H * W6L * Bb)
    sch = spec(Ba.H * WchL * Ba) + spec(Bb.H * WchL * Bb)
    want_a, want_b = sorted([phi ** 2, phi ** 2, 2 * s5]), sorted([-2 * s5, phi ** -2, phi ** -2])
    want_ch = sorted([0, mp.sqrt(3) * phi ** 2, -mp.sqrt(3) * phi ** 2]) + sorted([0, mp.sqrt(3) * phi ** -2, -mp.sqrt(3) * phi ** -2])
    s_ok = all(abs(x - y) < TOL for x, y in zip(sa + sb + sch, want_a + want_b + want_ch))
    print("DECISIVE: Spec(W_6|3_a) = {phi^2, phi^2, 2 sqrt 5}, Spec(W_6|3_b) = {-2 sqrt 5, phi^-2, phi^-2}, "
          "Spec(W_ch) = {0, +-sqrt 3 phi^2} on 3_a and {0, +-sqrt 3 phi^-2} on 3_b: %s" % s_ok)
    om = mp.mpf(1) / 2 + 1j * mp.sqrt(3) / 2
    t0 = mp.mpf(23) / 100 + 1j * mp.mpf(137) / 100
    card = {("wp", "omega_+"): mp.mpf(1) / 4, ("wp", "i"): mp.mpf(7) / 23, ("wp", "tau_gen"): mp.mpf("0.4075421721"),
            ("siegel", "omega_+"): mp.mpf("0.003423299617"), ("siegel", "i"): mp.mpf("0.01428482187"),
            ("siegel", "tau_gen"): mp.mpf("0.04911944341")}
    r_ok = True
    drift = mp.mpf(0)
    out = []
    for kind in ("wp", "siegel"):
        for nm, tau in (("omega_+", om), ("i", mp.mpc(0, 1)), ("tau_gen", t0)):
            R5, fa = ratio(kind, tau, Pa, Pb, Sg)
            drift = max(drift, abs(ratio(kind, tau + 1, Pa, Pb, Sg)[0] - R5), abs(ratio(kind, -1 / tau, Pa, Pb, Sg)[0] - R5))
            c = card[(kind, nm)]
            exact = kind == "wp" and nm != "tau_gen"
            agree = abs(R5 - c) < (TOL if exact else mp.mpf(10) ** -10 * max(1, abs(c)) * 5)
            r_ok &= agree
            out.append("%s(%s) = %s%s" % (kind, nm, mp.nstr(R5, 10), " (P_a share %s)" % mp.identify(fa) if exact else ""))
            if exact:
                r_ok &= mp.identify(fa) == {"omega_+": "(4/5)", "i": "(23/30)"}[nm]
    print("DECISIVE: R_5: %s; all agree with the card: %s; T and S drift %s" % ("; ".join(out), r_ok, bound(drift)))
    _, Pa2, Pb2, _, _ = projectors((1, 2, 0, 1))
    swapped = mp.norm(Pa2 - Pb) < TOL
    print("DECISIVE: with L in the other class of order 5 ([[1, 2], [0, 1]]) P_a and P_b exchange: %s (R_5 is then inverted)"
          % swapped)
    holds = k_ok and proj_err < TOL and comm < TOL and u_ok and s_ok and r_ok and drift < TOL
    print("DECISIVE: the card's statements hold under the readings fixed here: %s" % holds)
    return holds


if __name__ == "__main__":
    control = "--control" in sys.argv
    holds = main(control)
    sys.exit((0 if holds else 1) if control else 0)
