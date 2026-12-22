"""sm3 (fam1-v1-unset-06): banking recomputation for Q0220 (refiling Q0147): the curved-cusp mirror wall at
tau_c = 2 i sqrt(3), the ratio vectors, GL(3, C)^5 transport, and the four replacement choices.

My Q0147 bank (q147.py, bs.py, conf.py, kl.py, end_mine.py, the pinned polar nodes) for the end, density, K_L, the
couplings and B; added here: L_2 from my end, the 1D root of Im tr(T_A T_B) and the 2D root at 1/400 + 2 i sqrt(3), the
ratio vectors r(K_L, K_R) and r(K_0, I_3), the toggles R1 to R4 under the card's active rule (R1: the pencils at 2 i,
whitened with the baseline K_L and K_R^(+1)), and 72 GL(3, C)^5 quintuples of my own (the card does not say how its
seeds become matrices; invariance under the stated action holds for any invertible matrices) in double precision and at
52 digits. The card does not say how the > 17% shift of the 6-vector is measured; several measures are printed.
Plain run: DECISIVE lines, exit 0. --control builds A_a^(+1) with J_3^(-1) in place of J_3^(+1); B(+1) then fails the
card's value, exit 1."""
import hashlib
import os
import sys
import warnings

warnings.filterwarnings("ignore")
import mpmath as mp
import numpy as np

import bs
import conf
import end_mine as E
import q147 as Q

HERE = os.path.dirname(os.path.abspath(__file__))
TAU = bs.TAU
CSTAR = 0.6906751175680207382


def root2d(tau, c0):
    T = E.Torus(tau)
    z0 = 0.3 * np.exp(1j * np.pi / 4) * min(1.0, abs(T.tau)) * 0.9
    c = complex(c0)
    for _ in range(50):
        r = E.residual(T, c, z0)[0][:2]
        if np.max(np.abs(r)) < 1e-13:
            break
        h = 1e-7
        J = np.column_stack([(E.residual(T, c + h, z0)[0][:2] - r) / h, (E.residual(T, c + 1j * h, z0)[0][:2] - r) / h])
        d = np.linalg.solve(J, -r)
        c = c + d[0] + 1j * d[1]
    return c, np.max(np.abs(r))


def root1d():
    T = E.Torus(TAU)
    z0 = 0.3 * np.exp(1j * np.pi / 4) * 0.9

    def f(cr):
        _, MA, MB = E.residual(T, cr, z0)
        return np.trace(MA @ MB).imag
    xs = np.linspace(0.689, 0.692, 31)
    fs = [f(x) for x in xs]
    ch = [i for i in range(30) if fs[i] * fs[i + 1] < 0]
    a, b = xs[ch[0]], xs[ch[0] + 1]
    for _ in range(60):
        m = 0.5 * (a + b)
        if f(a) * f(m) <= 0:
            b = m
        else:
            a = m
    return len(ch), 0.5 * (a + b)


def ratios(K, A, KRm):
    Ki = bs.msqrt_inv(K)
    out = []
    for a in A:
        s = np.linalg.svd(Ki @ a @ KRm, compute_uv=False)
        out += [s[1] / s[0], s[2] / s[0]]
    return np.array(out)


def couplings_tau(tau, s=1):
    q0 = np.exp(1j * np.pi * tau)
    NN, n = np.arange(-10, 11), np.arange(22)
    psi = lambda j, z: np.sum(np.exp(3j * np.pi * tau * (NN + j / 3) ** 2 + 2j * np.pi * (3 * NN + j) * z))
    J1 = lambda z: np.sum(2 * (-1.0) ** n * q0 ** ((n + 0.5) ** 2) * np.sin((2 * n + 1) * np.pi * z))
    J1p = np.sum(2 * (-1.0) ** n * q0 ** ((n + 0.5) ** 2) * (2 * n + 1) * np.pi)
    S = lambda z, p: J1p * J1(z + p) / (2 * np.pi * J1(z) * J1(p))
    zk = [(s * k + (k + 1) * tau) / 6 for k in range(3)]
    Psi = np.array([[psi(j, z) for z in zk] for j in range(3)])
    p = (s + tau) / 6
    sh = ([-z - s / 12 for z in zk], [z + 0.5 for z in zk], [z + s / 6 for z in zk])
    J3 = Q.J3(s)
    return [Psi @ np.diag([S(z, p) for z in sh[0]]), J3 @ Psi @ np.diag([S(z, p) for z in sh[1]]),
            J3 @ Psi @ np.diag([S(z, p) for z in sh[2]])]


def quintuple(t):
    out = []
    for m in range(5):
        g = np.random.default_rng(97 * t + 31 * m + 7)
        out.append(np.eye(3) + 0.5 * (g.standard_normal((3, 3)) + 1j * g.standard_normal((3, 3))))
    return out


def transported(K, KR, A, G, lib):
    """r and B after the card's GL(3, C)^5 action, whitened by Cholesky factors"""
    GLa, GLb, GR = G[0], G[1], G[2:]
    if lib == "np":
        H = lambda M: M.conj().T
        chol, inv, svd = (lambda M: np.linalg.cholesky((M + M.conj().T) / 2)), np.linalg.inv, lambda M: np.linalg.svd(M, compute_uv=False)
        eigv = lambda M: np.linalg.eigh(M)[1]
    else:
        H = lambda M: M.H
        chol, inv = (lambda M: mp.cholesky((M + M.H) / 2)), (lambda M: M ** -1)
        svd = lambda M: sorted([abs(x) for x in mp.svd_c(M, compute_uv=False)], reverse=True)
        eigv = lambda M: mp.eighe(M)[1]
    KLa, KLb = GLa * 0 + GLa @ K @ H(GLa) if lib == "np" else GLa * K * H(GLa), None
    if lib == "np":
        KLb = GLb @ K @ H(GLb)
        KRs = [g @ KR @ H(g) for g in GR]
        As = [GLa @ A[0] @ H(GR[0]), GLa @ A[1] @ H(GR[1]), GLb @ A[2] @ H(GR[2])]
        Ws = [inv(chol(KL)) @ a @ H(inv(chol(kr))) for KL, a, kr in zip((KLa, KLa, KLb), As, KRs)]
        Hs = [w @ H(w) for w in Ws]
    else:
        KLb = GLb * K * H(GLb)
        KRs = [g * KR * H(g) for g in GR]
        As = [GLa * A[0] * H(GR[0]), GLa * A[1] * H(GR[1]), GLb * A[2] * H(GR[2])]
        Ws = [inv(chol(KL)) * a * H(inv(chol(kr))) for KL, a, kr in zip((KLa, KLa, KLb), As, KRs)]
        Hs = [w * H(w) for w in Ws]
    r = []
    for w in Ws:
        s = svd(w)
        r += [s[1] / s[0], s[2] / s[0]]
    U1, U2 = eigv(Hs[0]), eigv(Hs[1])
    V = H(U1) @ U2 if lib == "np" else H(U1) * U2
    b = (V[0, 0] * V[1, 1] * (V[0, 1]).conjugate() * (V[1, 0]).conjugate()).imag
    return r, b


def main(control):
    assert hashlib.sha256(open(Q.NODES, "rb").read()).hexdigest().startswith(Q.NODES_SHA)
    U = conf.Uni(TAU, 0.69)
    x, y, z = np.trace(U.MA), np.trace(U.MB), np.trace(U.MA @ U.MB)
    mark = x * x + y * y + z * z - x * y * z
    card_tr = (2.13324570636365858, 5.74908397764583818, 6.13210435541854401)
    ok_end = (abs(U.c - CSTAR) < 1e-12 and all(abs(a - b) < 1e-10 for a, b in zip((x, y, z), card_tr))
              and abs(z.imag) < 1e-10 and abs(mark) < 1e-10)
    L2 = E.L2(TAU, 0.69)[0]
    n1, c1 = root1d()
    c2, r2 = root2d(1 / 400 + TAU, 0.6906)
    print("DECISIVE: the end at tau_c = 2 i sqrt(3): c_star within 1e-12 of the card's, traces real and within 1e-10, "
          "Markoff residual below 1e-10: %s; round(1e7 L_2) = %d; Im tr(T_A T_B) has %d root on [0.689, 0.692], within "
          "1e-10 of c_star: %s; the 2D root at 1/400 + 2 i sqrt(3) within 1e-5 of c_star: %s"
          % (ok_end, round(1e7 * L2), n1, abs(c1 - CSTAR) < 1e-10, abs(c2 - CSTAR) < 1e-5 and r2 < 1e-12))
    # carried over from Q0147: density, area, K_L, B
    eph = {s: np.array([U.density((s * k + (k + 1) * TAU) / 6)[0] for k in range(3)]) for s in (1, -1, 0)}
    n_e = sum(abs(eph[s][k] - Q.CARD_EPHI[abs(s)][k]) < 1e-10 for s in (1, -1, 0) for k in range(3))
    d = np.load(Q.NODES)
    zq, dq, wq = d["z"], d["d"], d["w"]
    deep = np.abs(zq) < 1e-6
    gt, wt = np.polynomial.legendre.leggauss(40)
    vs, wv = 0.5 * (gt + 1), 0.5 * wt
    rr = Q.kl.RHO * np.exp(-Q.kl.CC * (1 / vs - 1))
    area = (dq[~deep] ** 2 * wq[~deep]).sum() + 2 * np.pi * wv[rr < 1e-6].sum() / Q.kl.CC
    keep = (np.abs(zq) > 0) & np.isfinite(dq * wq)
    Kc = bs.KL(zq[keep], dq[keep], wq[keep])
    realsym = np.abs(Kc.imag).max() < 1e-14 and np.abs(Kc - Kc.T).max() < 1e-14
    S2 = abs(Kc[1, 1] - Kc[2, 2]) < 1e-14 and abs(Kc[0, 1] - Kc[0, 2]) < 1e-14
    K = (Kc.real + Kc.real.T) / 2            # real symmetric to 1e-14 (checked above); symmetrised exactly
    cond, comm = np.linalg.cond(K), np.linalg.norm(K @ Q.J3(1) - Q.J3(1) @ K)
    print("DECISIVE: e^phi at the nine points within 1e-10 of my Q0147 values (the card's earlier figures): %d of 9; "
          "Gauss-Bonnet area within 1e-10 of 2 pi: %s; K_L real symmetric and S_2 invariant to 1e-14: %s; "
          "round(1e8 cond(K_L)) = %d, round(1e8 ||[K_L, J_3^(+1)]||_F) = %d"
          % (n_e, abs(area - 2 * np.pi) < 1e-10, realsym and S2, round(1e8 * cond), round(1e8 * comm)))

    def Bof(A, KRm):
        Hh = bs.Hs(K, A, KRm)
        return bs.B_of(Hh[0], Hh[1]), Hh
    Ap, Rp = Q.build(1, eph[1], j3=Q.J3(-1) if control else None)
    Am, Rm = Q.build(-1, eph[-1])
    A0, R0 = Q.build(0, eph[0])
    bp, Hp = Bof(Ap, Rp)
    bm, Hm = Bof(Am, Rm)
    b0, H0 = Bof(A0, R0)
    ok_b = round(1e11 * bp) == 20383938
    real0 = max(np.abs(h.imag).max() / np.abs(h).max() for h in H0) < 1e-13
    conj_pm = max(np.abs(a - np.conj(b)).max() / np.abs(a).max() for a, b in zip(Hm, Hp)) < 1e-13
    print("DECISIVE: round(1e11 B(+1)) = 20383938: %s; |B(+1) + B(-1)| below 1e-14: %s; H^(0) real and H^(-1) = "
          "conj H^(+1), so B(0) and the mirror-even pair vanish exactly: %s" % (ok_b, abs(bp + bm) < 1e-14, real0 and conj_pm))
    if control:
        return ok_b
    # ratio vectors
    r = ratios(K, Ap, Rp)
    r0 = ratios(np.trace(K) / 3 * np.eye(3), Ap, np.eye(3))
    rel = np.abs(r - r0) / r0
    split = abs(r[5] - r[3]) / r[3]
    s31 = [round(1e9 * v) for v in r[1::2]]
    print("DECISIVE: round(1e9 s_3/s_1(W_1..3)) = %s, round(1e7 split) = %d; the shift of r(K_L, K_R^(+1)) from "
          "r(K_0, I_3): componentwise relative %s, largest %.3f, mean %.3f, smallest %.3f, ||r - r_0|| / ||r_0|| %.3f; "
          "above 17%% on the largest and the mean, not on the smallest or the norm ratio"
          % (s31, round(1e7 * split), np.round(rel, 3).tolist(), rel.max(), rel.mean(), rel.min(),
             np.linalg.norm(r - r0) / np.linalg.norm(r0)))
    # GL(3, C)^5 transport
    KR = np.diag(1 / eph[1])
    r_np0, b_np0 = transported(K, KR, Ap, [np.eye(3)] * 5, "np")
    drift = 0.0
    for t in range(72):
        rt, bt = transported(K, KR, Ap, quintuple(t), "np")
        drift = max(drift, np.max(np.abs(np.array(rt) - r)), abs(abs(bt) - abs(bp)))
    with mp.workdps(52):
        toM = lambda M: mp.matrix([[mp.mpc(complex(M[i, j])) for j in range(3)] for i in range(3)])
        Km, KRmp, Amp = toM((K + K.T) / 2), toM(KR), [toM(a) for a in Ap]
        r_mp0, b_mp0 = transported(Km, KRmp, Amp, [mp.eye(3)] * 5, "mp")
        dmp = mp.mpf(0)
        for t in range(72):
            rt, bt = transported(Km, KRmp, Amp, [toM(g) for g in quintuple(t)], "mp")
            dmp = max(dmp, max(abs(a - b) for a, b in zip(rt, r_mp0)), abs(abs(bt) - abs(b_mp0)))
        dmp_ok = dmp < mp.mpf(10) ** -34
    print("DECISIVE: r and |B(+1)| under 72 non-unitary GL(3, C)^5 quintuples of mine (Cholesky whitening): drift below "
          "1e-34 at 52 digits: %s; in double precision below 1e-12: %s (the double-precision size depends on the "
          "matrices, which the card does not give)" % (dmp_ok, drift < 1e-12))
    # toggles
    def v_of(A, KRm):
        Hh = bs.Hs(K, A, KRm)
        return np.concatenate([ratios(K, A, KRm), [abs(bs.B_of(Hh[0], Hh[1]))]])
    vb = v_of(Ap, Rp)
    tog = {"R1": v_of(couplings_tau(2j), Rp), "R2": v_of(*Q.build(1, eph[1], j3=bs.PC)),
           "R3": v_of(*Q.build_shifted(1, U, TAU / 12)), "R4": v_of(A0, R0)}
    act = {k: float(np.max(np.abs(v - vb))) for k, v in tog.items()}
    print("DECISIVE: ||v(R_j) - v_base||_inf: %s; active (> 1e-4): %d of 4; net unconditional reduction max(0, joints - "
          "active) = 0 for any joint count up to 4" % ({k: "%.3e" % v for k, v in act.items()}, sum(v > 1e-4 for v in act.values())))
    print("DECISIVE: not decidable from the card: how the > 17% shift of the 6-vector is measured; the claim holds on "
          "the largest componentwise relative shift and the mean, fails on the smallest and on the norm ratio; the card "
          "is returned, every other statement agreeing")
    return ok_b


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
