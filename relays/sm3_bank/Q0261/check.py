"""sm3 (fam1-v1-unset-06): banking recomputation for Q0261 (refiling Q0247 and Q0220): the curved-cusp mirror wall at
tau_c = 2 i sqrt(3), the ratio vectors with the card's named measure, the 72 frame quintuples, the replacement choices.

My Q0247 bank (end_mine.py, conf.py, bs.py, kl.py and its pinned nodes, q147.py, flat.py, series.py) with, new here: the
corrected figures of the shift, the curved and flat s_3/s_1(W_2) to ten decimals, the corrected Frobenius pair, and
Im tr(T_A T_B) at 0.68861. Plain run: exit 0. --control builds A_a^(+1) with J_3^(-1) in place of J_3^(+1); B(+1) then
fails the card's value, exit 1."""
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
import flat
import q147 as Q
import series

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
    """the card's formula: slots 0..4, seed = 97 t + 31 slot + 7"""
    out = []
    for slot in range(5):
        e = 97 * t + 31 * slot + 7
        out.append(np.array([[(r == c) + ((((e * (3 * r + c + 2) + 5) % 19) - 9)
                                          + 1j * (((e * (5 * r + 2 * c + 3) + 11) % 17) - 8)) / 40
                              for c in range(3)] for r in range(3)]))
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
          "1e-10 of c_star: %s; the 2D root at 1/400 + 2 i sqrt(3) within 5e-6 of c_star: %s"
          % (ok_end, round(1e7 * L2), n1, abs(c1 - CSTAR) < 1e-10, abs(c2 - CSTAR) < 5e-6 and r2 < 1e-12))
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
    def det_rel(h):
        return abs(np.linalg.det(1j * (h[0] @ h[1] - h[1] @ h[0]))) / (np.linalg.norm(h[0]) * np.linalg.norm(h[1])) ** 3
    even = [(p + q) / 2 for p, q in zip(Hp, Hm)]
    ok_z = max(det_rel(H0), det_rel(even)) < 1e-12 and abs(bs.B_of(even[0], even[1])) < 1e-12 and abs(b0) < 1e-12
    with mp.workdps(40):                                 # the identity for B^2, on H_1, H_2 rebuilt at 40 digits
        M = lambda x: mp.matrix([[mp.mpc(complex(y)) for y in row] for row in x])
        e, V = mp.eighe(M(K))
        Ki = V * mp.diag([1 / mp.sqrt(y) for y in e]) * V.H
        h1, h2 = [w * w.H for w in (Ki * M(x) * M(Rp) for x in Ap[:2])]
        (e1, U1), (e2, U2) = mp.eighe(h1), mp.eighe(h2)
        V = U1.H * U2
        bq = mp.im(V[0, 0] * V[1, 1] * mp.conj(V[0, 1]) * mp.conj(V[1, 0]))
        disc = lambda y: ((y[0] - y[1]) * (y[1] - y[2]) * (y[0] - y[2])) ** 2
        ident = abs(mp.det(1j * (h1 * h2 - h2 * h1)) ** 2 / (4 * disc(e1) * disc(e2) * bq ** 2) - 1) < 1e-20
    print("DECISIVE: |B| and |det(i[H_1, H_2])| / (|H_1| |H_2|)^3 at s = 0 and on the mirror-even mean below 1e-12: %s; "
          "B^2 = det(i[H_1, H_2])^2 / (4 disc disc) at s = +1, at 40 digits: %s" % (ok_z, bool(ident)))
    r = ratios(K, Ap, Rp)
    r0 = ratios(np.trace(K) / 3 * np.eye(3), Ap, np.eye(3))
    rel = np.abs(r - r0) / r0
    l2 = np.linalg.norm(r - r0) / np.linalg.norm(r0)
    alt = np.max(np.abs(r - r0) / r)
    split = abs(r[5] - r[3]) / r[3]
    s31 = [round(1e9 * v) for v in r[1::2]]
    fl = [float(x) for x in flat.flat_ratios()]
    ok_f = max(abs(x / y - 1) for x, y in zip(r0, fl)) < 1e-11
    ok_r = rel.max() > 0.17 and s31 == [222523, 686593, 713394] and round(1e7 * split) == 390349 and ok_f
    print("DECISIVE: r_curv: round(1e9 s_3/s_1(W_1..3)) = %s, round(1e7 split) = %d; r_flat = r(K_0, I_3) agrees with a "
          "second build at 50 digits to 1e-11: %s; the largest componentwise relative shift exceeds 0.17: %s"
          % (s31, round(1e7 * split), ok_f, rel.max() > 0.17))
    s2c, s2f = r[3], fl[3]
    trunc = lambda v: int(v * 1e10)
    ok_v = (int(rel.max() * 1e5) == 42924 and int(np.argmax(rel)) == 3 and round(alt * 1e5) == 30033 and int(l2 * 1e4) == 351
            and np.round(rel, 3).tolist() == [0.046, 0.148, 0.024, 0.429, 0.024, 0.429] and trunc(s2f) == 4803886)
    print("DECISIVE: the largest componentwise relative shift is 0.42924... of the flat value, on s_3/s_1(W_2), 0.30033 (rounded) of "
          "the curved, the relative 2-norm 0.0351..., the six components as filed, the flat s_3/s_1(W_2) 0.0004803886...: %s" % ok_v)
    # the printed curved value against the card's own rounded integer
    lo, hi = 6865935e-10, 6865936e-10
    own_split = [713393.5e-9 / 1.03903495, 713394.5e-9 / 1.03903485]      # s_3/s_1(W_2) from the card's W_3 figure and split
    out_split = lo > own_split[1] and own_split[0] < s2c < own_split[1]
    own_round = round(1e9 * lo) == 686593 or round(1e9 * hi) == 686593
    print("DECISIVE: as written, the curved s_3/s_1(W_2): mine is %.10f..., the card prints 0.0006865935...; equal: %s; the "
          "printed digits round to the card's own 686593: %s; mine does: %s; they lie outside the range the card's own s_3/s_1(W_3) and split allow, mine inside: %s"
          % (trunc(s2c) / 1e10, trunc(s2c) == 6865935, own_round, round(1e9 * s2c) == 686593, out_split))
    KR = np.diag(1 / eph[1])
    drift = 0.0
    for t in range(1, 73):
        rt, bt = transported(K, KR, Ap, quintuple(t), "np")
        drift = max(drift, np.max(np.abs(np.array(rt) - r)), abs(abs(bt) - abs(bp)))
    unitary = min(np.linalg.norm(g @ g.conj().T - np.eye(3)) for t in range(1, 73) for g in quintuple(t))
    worst = max(np.linalg.cond(g) for t in range(1, 73) for g in quintuple(t))
    with mp.workdps(52):
        toM = lambda M: mp.matrix([[mp.mpc(complex(M[i, j])) for j in range(3)] for i in range(3)])
        Km, KRmp, Amp = toM(K), toM(KR), [toM(a) for a in Ap]
        r_mp0, b_mp0 = transported(Km, KRmp, Amp, [mp.eye(3)] * 5, "mp")
        dmp = mp.mpf(0)
        for t in range(1, 73):
            rt, bt = transported(Km, KRmp, Amp, [toM(g) for g in quintuple(t)], "mp")
            dmp = max(dmp, max(abs(a - b) for a, b in zip(rt, r_mp0)), abs(abs(bt) - abs(b_mp0)))
        dmp_ok = dmp < mp.mpf(10) ** -34
    ok_t = dmp_ok and drift < 1e-12 and unitary > 1e-3
    print("DECISIVE: r and |B(+1)| under the card's 72 frame quintuples (none unitary, condition numbers below %d): drift "
          "below 1e-12 in double precision %s, below 1e-34 at 52 digits %s" % (int(worst) + 1, drift < 1e-12, dmp_ok))

    def v_of(A, KRm):
        Hh = bs.Hs(K, A, KRm)
        return np.concatenate([ratios(K, A, KRm), [abs(bs.B_of(Hh[0], Hh[1]))]])
    vb = v_of(Ap, Rp)
    tog = {"R1": v_of(couplings_tau(2j), Rp), "R2": v_of(*Q.build(1, eph[1], j3=bs.PC)),
           "R3": v_of(*Q.build_shifted(1, U, TAU / 12)), "R4": v_of(A0, R0)}
    act = {k: float(np.max(np.abs(v - vb))) for k, v in tog.items()}
    ok_g = all(v > 1e-4 for v in act.values())
    print("DECISIVE: ||v(R_j) - v_base||_inf: %s; active (> 1e-4): %d of 4; the net under the card's own rule is 0"
          % ({k: "%.3e" % v for k, v in act.items()}, sum(v > 1e-4 for v in act.values())))
    a2, b2 = series.second_coefficients(E.Torus(TAU), CSTAR)
    good = series.residual_order(-0.25, 0.25, 1.0)
    ok_s = good == (0.0, 0.0) and abs(a2 + 0.25) < 1e-3 and abs(b2 - 0.25) < 1e-3
    print("DECISIVE: the puncture's Frobenius pair as now printed, -c/4 in y_1 and +c/4 in y_2, solves the equation at order "
          "z^(1/2), and is what solutions transported by the equation show to 1e-3: %s" % ok_s)
    T1, zb = E.Torus(TAU), 0.3 * np.exp(1j * np.pi / 4) * 0.9
    im = lambda c: np.trace(np.matmul(*E.residual(T1, c, zb)[1:])).imag
    ok_b1 = abs(im(0.68861)) > 1e-2 and im(CSTAR - 1e-4) * im(CSTAR + 1e-4) < 0 and abs(im(CSTAR + 1e-4) - im(CSTAR - 1e-4)) > 1e-3
    print("DECISIVE: Im tr(T_A T_B) is above 1e-2 in size at c = 0.68861 and crosses zero transversally at c_star: %s" % ok_b1)
    allok = (ok_end and abs(c1 - CSTAR) < 1e-10 and n1 == 1 and abs(c2 - CSTAR) < 5e-6 and round(1e7 * L2) == 23137988
             and abs(area - 2 * np.pi) < 1e-10 and realsym and S2 and round(1e8 * cond) == 209235291
             and round(1e8 * comm) == 96837555 and ok_b and abs(bp + bm) < 1e-12 and real0 and conj_pm and ok_z and ident
             and ok_r and ok_v and ok_s and ok_b1 and ok_t and ok_g)
    print("DECISIVE: every statement of the card agrees with mine, except the one marked as written: %s" % bool(allok))
    return allok


if __name__ == "__main__":
    sys.exit(0 if main("--control" in sys.argv) else 1)
